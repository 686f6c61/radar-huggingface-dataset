# sh-anurag/Use-Salesforce-Agentforce-for-Service-Without-Hurting-CSAT

## Resumen

El repositorio `sh-anurag/Use-Salesforce-Agentforce-for-Service-Without-Hurting-CSAT` no contiene un modelo de IA entrenado, sino un articulo tecnico en formato de model card que describe una arquitectura de despliegue de agentes de soporte sobre Salesforce Agentforce for Service. El autor, `sh-anurag`, publica el documento bajo licencia CC-BY-4.0 y lo aloja en Hugging Face con la etiqueta `region:us`.

El texto aborda un problema operativo concreto de equipos de soporte B2B SaaS en 2026: el volumen de tickets crece mientras la plantilla se mantiene plana, y los chatbots basados en reglas han fracasado por sus arboles de decision rigidos. La propuesta combina un motor de razonamiento LLM (Atlas) con acciones deterministas de Salesforce (Flows, Apex, APIs externas) y grounding sobre registros autenticados de CRM y perfiles de Data 360.

El documento reporta tasas de resolucion verificada del 35-45% en 60 dias y costes por resolucion de 0,40-0,80 USD frente a 12-25 USD por ticket asistido por humano. No incluye pesos, arquitectura de red neuronal, parametros ni datos de entrenamiento, por lo que no es evaluable como modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene documentacion, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (no hay pesos en el repositorio) |

## Arquitectura y entrenamiento

El documento describe una arquitectura de sistema, no de red neuronal. El componente de razonamiento es el motor LLM denominado Atlas, integrado en Salesforce Agentforce for Service, que se conecta a Flows, acciones Apex y APIs externas autenticadas. El grounding se realiza mediante consultas en tiempo real a Casos abiertos, entitlements de SLA y telemetria de producto a traves de Data 360, complementado con busqueda vectorial sobre la base de conocimiento (RAG).

El blueprint de despliegue consta de cuatro fases: agrupacion de casos historicos de los ultimos 90 dias por intencion y volumen, auditoria y depuracion del corpus RAG, combinacion de guardrails deterministas con razonamiento LLM, y evaluacion en modo sombra durante dos semanas antes de la exposicion al cliente. No se reportan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Ejecucion de acciones de extremo a extremo: provisionar asientos de licencia, actualizar contactos de facturacion o generar etiquetas RMA dentro de Service Cloud.
- Grounding contextual sobre registros CRM autenticados, entitlements de SLA y telemetria de producto en tiempo real.
- Escalado estructurado a especialistas con resumen de conversacion y metadatos de diagnostico adjuntos al Caso.
- Aplicacion de guardrails deterministas para logica de negocio critica: sentimiento negativo, topes de reembolso, divulgaciones de cumplimiento y flags de SLA empresarial.
- Busqueda vectorial sobre corpus de conocimiento (RAG) para grounding de respuestas.
- No se documentan capacidades de generacion de codigo, matematicas, vision, audio ni soporte multilingue del motor subyacente.

## Casos de uso

- Atencion al cliente automatizada de tier-1: el agente resuelve solicitudes de alta frecuencia como reseteos de acceso, cambios de asientos de suscripcion, seguimiento de pedidos y recuperacion de facturas, ejecutando la mutacion del registro en Service Cloud sin intervencion humana.
- Escalado asistido de tier-2: cuando una solicitud cruza una frontera de politica, el agente compila un resumen estructurado y adjunta diagnostico al Caso, reduciendo el tiempo medio de gestion (AHT) del agente humano al eliminar la repeticion del problema.
- Contencion de costes de soporte: el documento cifra el coste por resolucion autonoma en 0,40-0,80 USD frente a 12-25 USD por ticket humano, lo que permite justificar economicamente el despliegue con tasas de resolucion verificada del 35-45%.
- Evaluacion en modo sombra: despliegue interno en la Service Console durante dos semanas para que los agentes humanos revisen respuestas sugeridas y prueben acciones Flow en seco antes de exponer la interfaz al cliente.
- Auditoria de calidad del conocimiento: depuracion de articulos obsoletos o contradictorios del corpus RAG para evitar que el agente exponga comportamiento retirado de producto.
- Medicion de impacto operativo: seguimiento de KPIs como tasa de resolucion verificada (sin tickets de seguimiento en 7 dias), AHT escalado, coste unitario por resolucion y paridad de CSAT entre resoluciones autonomas y humanas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El documento reporta metricas operativas declaradas por el autor (35-45% de resolucion verificada en 60 dias, coste de 0,40-0,80 USD por resolucion autonoma frente a 12-25 USD por ticket humano), pero no incluye evaluaciones estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- No disponible: el repositorio no contiene pesos ni requisitos de inferencia propios.
- El despliegue descrito depende de la infraestructura gestionada de Salesforce Agentforce for Service, no de GPU locales.
- No se especifican opciones de despliegue con vLLM, llama.cpp, Ollama o TGI.
- No se reportan latencias ni throughput del motor Atlas.

## Comparativa con modelos similares

No disponible: al tratarse de un articulo tecnico sobre una arquitectura de agentes y no de un modelo con pesos publicados, no existen alternativas comparables en terminos de parametros, contexto o rendimiento de benchmark.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado, sino documentacion; no es desplegable ni evaluable como modelo de IA.
- Las cifras de resolucion (35-45%) y costes (0,40-0,80 USD) son afirmaciones del autor en el texto y no estan respaldadas por datos de benchmark publicados.
- El documento tiene caracter promocional y enlaza a un consultor externo (concret.io), lo que introduce un posible sesgo comercial.
- El motor LLM subyacente (Atlas) no se describe en detalle: no se especifican parametros, contexto, idiomas ni licencia del modelo de razonamiento.
- Riesgo de alucinacion no cuantificado: el documento menciona la necesidad de depurar el corpus RAG y usar guardrails deterministas, pero no aporta tasas de error.
- La licencia CC-BY-4.0 cubre el texto del repositorio; las condiciones de uso comercial de Salesforce Agentforce dependen del contrato con Salesforce y no se detallan.
- No se documentan sesgos conocidos, limitaciones de contexto ni cobertura idiomatica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sh-anurag/Use-Salesforce-Agentforce-for-Service-Without-Hurting-CSAT
- Enlace de consultor externo citado en el documento: https://www.concret.io/agentforce-services
