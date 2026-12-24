# VillanovaAI/Timestral-28M-FT-Eurostat-Turnover-IT

## Resumen

Timestral-28M-FT-Eurostat-Turnover-IT es un modelo de prediccion de series temporales de 27,8 millones de parametros, desarrollado por VillanovaAI como ajuste fino del modelo base mistralai/Timestral-28M. Esta especializado en el pronostico mensual del indice de volumen de negocio del sector turistico en Italia, a partir del conjunto de datos VillanovaAI/Eurostat-Tourism-Turnover-IT-Monthly.

El modelo resuelve la tarea concreta de forecasting economico sobre datos oficiales de Eurostat, lo que resulta relevante para analistas que trabajan con indicadores turisticos y necesitan estimaciones automaticas sin construir modelos estadisticos ad hoc. Su tamano reducido (27,8 M de parametros y un repositorio de 0,1 GB) permite inferencia en hardware modesto, incluidas CPU.

Es, por tanto, un modelo de nicho orientado a una serie estadistica especifica, no un modelo de proposito general. La informacion publica disponible es limitada: no se documentan idiomas, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de mistralai/Timestral-28M); detalles especificos no disponibles |
| Parametros totales | 27.821.184 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | mistral-modified-mit |
| Formato de pesos | safetensors |
| Libreria | timestral |
| Pipeline | time-series-forecasting |
| Repo | 0,1 GB; acceso restringido (gated) |

## Arquitectura y entrenamiento

El modelo se presenta como un ajuste fino (finetune) de mistralai/Timestral-28M, un modelo de 28 millones de parametros disenado para series temporales bajo la libreria `timestral`. La arquitectura concreta, el numero de capas, la dimension del estado oculto y el mecanismo de atencion no se detallan en la informacion proporcionada; solo se confirma su naturaleza transformer y su formato de pesos safetensors.

El entrenamiento partie del modelo base y se especializo mediante ajuste fino sobre el dataset VillanovaAI/Eurostat-Tourism-Turnover-IT-Monthly, que recoge la serie mensual del volumen de negocio del turismo en Italia. No se informa del numero de tokens o puntos de datos de entrenamiento, de la composicion del dataset ni de si se aplicaron tecnicas de RLHF, DPO o entrenamiento supervisado exclusivamente. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Prediccion de series temporales univariadas/multivariadas segun el esquema `timestral`, aplicada aqui al indice de volumen de negocio turistico mensual de Italia.
- Generacion de pronosticos mensuales a partir de contexto historico de la serie de Eurostat.
- Integracion con el ecosistema de la libreria `timestral` (carga de pesos en safetensors).
- No se documenta soporte de tool calling, function calling ni de agentes.
- No se documenta capacidad multilingue ni de generacion de texto abierto.
- No se documenta vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Pronostico mensual del volumen de negocio turistico de Italia: el modelo estima valores futuros de la serie de Eurostat a partir de datos historicos, util para informes de coyuntura sin desarrollar modelos ARIMA o Prophet propios.
- Planificacion de capacidad en el sector hotelero: agencias y cadenas turisticas pueden anticipar picos de demanda mensual usando las predicciones como senal complementaria a sus datos internos.
- Cuadros de mando economicos: integracion del modelo en pipelines de Business Intelligence que alimentan graficas de prevision con una llamada de inferencia de bajo coste (27,8 M de parametros, 0,1 GB de repositorio).
- Investigacion academica sobre forecasting economico: punto de partida reproducible para comparar modelos de series temporales ajustados a indicadores oficiales de Eurostat.
- Apoyo a la toma de decisiones publicas: organismos regionales pueden obtener estimaciones rapidas de la evolucion del turismo para presupuestos y planes estacionales.
- Prototipado en entornos con recursos limitados: su tamano permite ejecutar inferencia en CPU o GPU consumer, facilitando demos y pruebas de concepto antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 27,8 M de parametros en safetensors (precisions tipicas FP32/BF16), la inferencia ocupa del orden de 0,1-0,2 GB de pesos; el detalle exacto de precision no esta disponible.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, y previsiblemente en CPU.
- Despliegue: mediante la libreria `timestral` y el pipeline `time-series-forecasting` de Hugging Face. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Timestral-28M-FT-Eurostat-Turnover-IT | 27,8 M | No disponible | Forecasting turistico IT mensual | mistral-modified-mit | Gated en HF |
| mistralai/Timestral-28M (base) | 28 M | No disponible | Forecasting generico de series temporales | No disponible en la informacion | Publico en HF |
| Prophet (Meta) | No aplica (estadistico) | No aplica | Forecasting de series temporales | MIT | Codigo abierto |
| Chronos / TimesFM | Diversos tamanos | No disponible | Forecasting zero-shot | Licencias variadas | Codigo abierto |

La comparativa se limita a referentes genericos de forecasting; no se dispone de datos de rendimiento del modelo frente a ellos.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado a una unica serie (volumen de negocio turistico mensual de Italia); extrapolar a otros paises o sectores no esta respaldado por la informacion disponible.
- Riesgo de alucinacion o predicciones poco fiables fuera del dominio de entrenamiento, especialmente con pares fecha-valor atipicos o cambios de metodologia de Eurostat.
- No se documentan sesgos, pero al derivar de un ajuste fino sobre datos oficiales puede heredar sesgos y revisiones propias de las estadisticas publicadas.
- Licencia mistral-modified-mit: es obligatorio revisar las condiciones completas antes de uso comercial, ya que incluye modificaciones respecto a MIT puro.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar los pesos, lo que condiciona su uso en produccion y automatizacion.
- No se informa de idiomas soportados ni de longitud de contexto; cualquier aplicacion conversacional o de texto queda fuera del alcance documentado.
- Repositorio reciente (creado el 15/12/2026) y con muy pocas descargas (2), por lo que carece de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/VillanovaAI/Timestral-28M-FT-Eurostat-Turnover-IT
- Modelo base: https://huggingface.co/mistralai/Timestral-28M
- Dataset de entrenamiento: https://huggingface.co/datasets/VillanovaAI/Eurostat-Tourism-Turnover-IT-Monthly
- Perfil del autor: https://huggingface.co/VillanovaAI
