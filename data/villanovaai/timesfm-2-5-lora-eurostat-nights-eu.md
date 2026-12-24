# VillanovaAI/TimesFM-2.5-LoRA-Eurostat-Nights-EU

## Resumen

TimesFM-2.5-LoRA-Eurostat-Nights-EU es un adaptador LoRA publicado por VillanovaAI sobre el modelo base google/timesfm-2.5-200m-pytorch, un modelo de forecasting de series temporales de 200 millones de parametros y arquitectura transformer tipo decoder-only. El adaptador esta ajustado para la prediccion de pernoctaciones turisticas mensuales en la Union Europea, empleando como dataset de entrenamiento VillanovaAI/Eurostat-Tourism-Nights-EU-Monthly.

El modelo resuelve un problema acotado y recurrente: generar predicciones mensuales de ocupacion turistica a partir de series historicas de Eurostat, una tarea relevante para organismos estadisticos, gestores de destino y planificadores de capacidad. Al ser un adaptador ligero sobre un modelo fundacional ya preentrenado, el coste de especializacion es bajo y el despliegue es viable en hardware modesto.

Su relevancia ahora radica en que TimesFM 2.5 es uno de los modelos fundacionales de series temporales mas usados en la comunidad open source, y este tipo de adaptadores demuestra el patron de especializacion por dominio sin reentrenamiento completo. No obstante, el modelo esta en fase temprana: el repositorio registra cero descargas y cero likes en el momento de la consulta, el tamano del repo aparece como 0.0 GB y el acceso es restringido mediante gating.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (time-series foundation model); adaptador LoRA sobre el modelo base |
| Parametros totales | 200M en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numerico de series temporales, no textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio con tamano 0.0 GB en la metadata) |

## Arquitectura y entrenamiento

El modelo base, google/timesfm-2.5-200m-pytorch, es un modelo fundacional de series temporales de 200 millones de parametros con arquitectura transformer decoder-only, disenado para realizar forecasting sobre series numericas univariadas y multivariadas sin reentrenamiento por serie. El adaptador publicado por VillanovaAI aplica LoRA (Low-Rank Adaptation) sobre ese modelo base, lo que congela los pesos originales y entrena un conjunto reducido de matrices de bajo rango para especializar la salida en series de pernoctaciones turisticas europeas.

El entrenamiento se realizo sobre el dataset VillanovaAI/Eurostat-Tourism-Nights-EU-Monthly, segun los tags del repositorio. No se dispone de informacion sobre el numero de tokens o puntos temporales, la composicion exacta del dataset, la duracion del entrenamiento, los hiperparametros del LoRA ni si se aplicaron tecnicas de ajuste adicionales como RLHF o DPO. Tampoco consta informacion sobre innovaciones tecnicas propias del adaptador. La libreria declarada es `timesfm`, lo que indica que la inferencia se ejecuta con el ecosistema de TimesFM.

## Capacidades

- Forecasting de series temporales: prediccion de valores futuros de series mensuales de pernoctaciones turisticas en la UE.
- Especializacion por dominio: ajuste LoRA orientado a datos de Eurostat (estadisticas de turismo).
- Inferencia ligera: al ser un adaptador sobre un base de 200M de parametros, requiere menos recursos que modelos de forecasting de mayor tamano.
- Integracion con el ecosistema TimesFM mediante la libreria homonima.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica (el modelo opera sobre datos numericos, no sobre texto).

## Casos de uso

- Planificacion de capacidad turistica regional: el modelo permite proyectar pernoctaciones mensuales por region a partir de series historicas de Eurostat, facilitando la dimension de infraestructura hotelera y servicios en temporada alta.
- Analisis economico y de politicas publicas: organismos estadisticos y think tanks pueden usar las predicciones como insumo en informes de coyuntura del sector turistico, con menor esfuerzo que un modelo estadistico ajustado manualmente por serie.
- Gestion de ingresos hoteleros: cadenas y gestores de alojamiento pueden incorporar las previsiones mensuales en modelos de fijacion de precios y ocupacion, usando el adaptador sobre su pipeline de TimesFM existente.
- Deteccion temprana de cambios en la demanda: al disponer de predicciones de referencia, las desviaciones observadas permiten identificar quiebres estructurales en destinos concretos (por ejemplo, caidas por eventos o estacionalidad atipica).
- Investigacion academica en forecasting de series temporales: el adaptador sirve como punto de partida o baseline especializado para comparar metodologias de adaptacion ligera (LoRA) frente a reentrenamiento completo en dominios estadisticos.
- Automatizacion de informes de coyuntura: integrar el modelo en un pipeline periodico que ingiera nuevos datos de Eurostat y genere previsiones mensuales de forma automatica para cuadros de mando, aprovechando el bajo coste de inferencia de un modelo de 200M.
- Prototipado rapido de aplicaciones de series temporales: desarrolladores que ya usan google/timesfm-2.5-200m-pytorch pueden evaluar el adaptador en minutos sin reentrenar, para decidir si merece la pena una especializacion mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia, un modelo base de 200M de parametros en precision completa (float32) ocupa aproximadamente 0.8 GB solo en pesos, por lo que la inferencia cabe en GPUs consumer modestas. El coste adicional del adaptador LoRA es despreciable frente a los pesos del base.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es en principio suficiente para un modelo de 200M de parametros; no se dispone de recomendaciones del autor.
- GPU de datacenter: no son necesarias para inferencia, aunque A100 o H100 solo serian utiles si se procesan lotes grandes de series en paralelo.
- Opciones de despliegue: la libreria declarada es `timesfm`; no consta soporte especifico documentado para vLLM, llama.cpp, Ollama o TGI, que en general estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TimesFM-2.5-LoRA-Eurostat-Nights-EU | 200M (base) + LoRA | No disponible | No disponible | Apache 2.0 | Gated en Hugging Face |
| google/timesfm-2.5-200m-pytorch | 200M | No disponible | No disponible en la informacion proporcionada | No disponible en la info | Hugging Face (modelo base) |
| Otros adaptadores LoRA de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas. La unica comparacion directa documentada es con el modelo base google/timesfm-2.5-200m-pytorch, del que este adaptador hereda arquitectura, tamano y capacidades generales, con especializacion adicional en pernoctaciones turisticas de Eurostat.

## Limitaciones y advertencias

- Dominio muy restringido: el adaptador esta ajustado a series de pernoctaciones turisticas mensuales de Eurostat; fuera de ese dominio su rendimiento no esta garantizado y puede degradarse respecto al modelo base.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, lo que anade friccion a pipelines automatizados y a evaluaciones rapidas.
- Metadata incompleta: el repositorio figura con 0.0 GB, cero descargas y cero likes; no hay evidencia publica de validacion independiente ni de su rendimiento en produccion.
- Sesgos potenciales: el dataset de Eurostat cubre paises y regiones de la UE, por lo que el modelo puede no generalizar a mercados fuera de ese ambito o a series con estacionalidades distintas.
- Riesgo de alucinacion en sentido estadistico: como todo modelo de forecasting, puede producir predicciones plausibles pero erroneas ante cambios de regimen, eventos extraordinarios o series con pocos datos.
- Limitaciones de contexto: no se dispone de la longitud de la ventana de entrada del modelo, un dato critico para planificar series historicas largas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del gating del repositorio y la licencia del modelo base google/timesfm-2.5-200m-pytorch antes de un despliegue en produccion.
- En produccion se recomienda validar el adaptador contra baselines estadisticos (ARIMA, ETS) y contra el modelo base sin ajustar en un conjunto de series de retencion antes de adoptarlo.

## Enlaces

- Hugging Face (modelo adaptador): https://huggingface.co/VillanovaAI/TimesFM-2.5-LoRA-Eurostat-Nights-EU
- Modelo base: https://huggingface.co/google/timesfm-2.5-200m-pytorch
- Dataset de entrenamiento: https://huggingface.co/datasets/VillanovaAI/Eurostat-Tourism-Nights-EU-Monthly
- Repositorio de la libreria TimesFM: no disponible en la informacion proporcionada.
