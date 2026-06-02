import os
import json
from datetime import datetime
import boto3
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.tools import tool

# 1. Cargar las llaves secretas del entorno (Boto3 las leerá automáticamente)
load_dotenv()

# --- NUESTRA HERRAMIENTA CORPORATIVA CON BOTO3 ---
@tool
def estimador_costos_aws_real(tipo_instancia: str, cantidad_servidores: int, horas_uso: int) -> str:
    """Útil para calcular el costo operativo en AWS consultando los precios reales en vivo.
    Requiere el tipo de instancia (ej. 't3.micro', 'c5.xlarge'), la cantidad de servidores y las horas de uso.
    """
    print(f"\n[Herramienta AWS] Consultando API de facturación para {tipo_instancia}...")
    try:
        # El cliente de pricing de Amazon siempre opera centralizado en us-east-1
        cliente_precios = boto3.client('pricing', region_name='us-east-1')
        
        # Filtros estrictos para encontrar el precio exacto (Linux, Compartido, Bajo Demanda)
        respuesta = cliente_precios.get_products(
            ServiceCode='AmazonEC2',
            Filters=[
                {'Type': 'TERM_MATCH', 'Field': 'instanceType', 'Value': tipo_instancia},
                {'Type': 'TERM_MATCH', 'Field': 'operatingSystem', 'Value': 'Linux'},
                {'Type': 'TERM_MATCH', 'Field': 'preInstalledSw', 'Value': 'NA'},
                {'Type': 'TERM_MATCH', 'Field': 'tenancy', 'Value': 'Shared'},
                {'Type': 'TERM_MATCH', 'Field': 'capacitystatus', 'Value': 'Used'}
            ],
            MaxResults=1
        )
        
        precios = respuesta['PriceList']
        if not precios:
            return f"No se encontró información de precio para la instancia {tipo_instancia}."
        
        # Navegar el laberinto del JSON de AWS Pricing
        datos_precio = json.loads(precios[0])
        terminos_ondemand = datos_precio['terms']['OnDemand']
        llave_oferta = list(terminos_ondemand.keys())[0]
        dimensiones_precio = terminos_ondemand[llave_oferta]['priceDimensions']
        llave_tarifa = list(dimensiones_precio.keys())[0]
        
        # Extraer el precio real en USD
        tarifa_por_hora = float(dimensiones_precio[llave_tarifa]['pricePerUnit']['USD'])
        costo_total = tarifa_por_hora * cantidad_servidores * horas_uso
        
        return (f"Consulta API Exitosa:\n"
                f"- Instancia: {tipo_instancia} (Linux, On-Demand)\n"
                f"- Tarifa oficial en vivo: ${tarifa_por_hora:.4f} USD/hora\n"
                f"- Costo Total Estimado ({cantidad_servidores} servidores x {horas_uso}h): ${costo_total:.2f} USD")
                
    except Exception as e:
        return f"Error al consultar la API de AWS: {str(e)}"

# --- EL MOTOR DEL AGENTE ---
def inicializar_agente():
    print("Inicializando Agente FinOps...")
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.0)

    herramienta_busqueda = TavilySearchResults(max_results=2)
    lista_herramientas = [herramienta_busqueda, estimador_costos_aws_real]

    fecha_actual = datetime.now().strftime("%B de %Y")
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", f"Eres un Arquitecto Cloud Senior y experto en FinOps. "
                   f"La fecha actual es {fecha_actual}. "
                   "Tu objetivo es diseñar arquitecturas, investigar casos de uso en internet si es necesario, "
                   "y utilizar tu herramienta de estimación de costos AWS para dar presupuestos en tiempo real. "
                   "Muestra tu razonamiento y presenta un reporte final profesional y directivo."),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ])

    agente = create_tool_calling_agent(llm, lista_herramientas, prompt)
    return AgentExecutor(agent=agente, tools=lista_herramientas, verbose=True)

if __name__ == "__main__":
    agente_cloud = inicializar_agente()
    print("\nAgente FinOps listo para operar con datos reales.")
    
    # El prompt corporativo
    pregunta = "Necesito procesar grandes volúmenes de datos para Inteligencia Artificial. Busca en internet qué es la instancia 'p3.2xlarge' de AWS y para qué sirve. Luego, calcula el costo real de tener 4 de esos servidores corriendo sin parar durante todo un mes (730 horas)."
    
    print(f"\nSolicitud directiva: {pregunta}\n")
    respuesta = agente_cloud.invoke({"input": pregunta})
    
    print("\n--- REPORTE OFICIAL DEL ARQUITECTO CLOUD ---")
    print(respuesta["output"])