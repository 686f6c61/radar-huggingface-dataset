# VillanovaAI/TimesFM-2.5-LoRA-Eurostat-Nights-EU

## Resumen

TimesFM-2.5-LoRA-Eurostat-Nights-EU es un adaptador LoRA sobre el modelo base google/timesfm-2.5-200m-pytorch, publicado por VillanovaAI. Se trata de un modelo especializado en prediccion de series temporales (forecasting) orientado al dominio del turismo, concretamente a las pernoctaciones (nights) mensuales registradas en Eurostat para la Union Europea. El pipeline declarado en Hugging Face es `time-series-forecasting` y la libreria asociada es `timesfm`.

El modelo parte de TimesFM 2.5, un foundation model de series temporales de aproximadamente 200 millones de parametros desarrollado por Google, y lo ajusta mediante LoRA (Low-Rank Adaptation) sobre el dataset VillanovaAI/Eurostat-Tourism-Nights-EU-Monthly. El resultado es un adaptador de bajo rango que hereda la arquitectura y el conocimiento general de TimesFM pero especializa sus predicciones en patrones estacionales y tendencias del sector turistico europeo.

Su relevancia radica en que demuestra un flujo de trabajo reproducible de fine-tuning ligero (LoRA) sobre un foundation model de series temporales para un dominio estadistico concreto, con licencia Apache 2.0 y acceso restringido (gated) que requiere aceptar condiciones en Hugging Face. El repositorio ocupa 0.0 GB, lo que es coherente con un adaptador LoRA de bajo rango y no con un modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre TimesFM 2.5 (transformer decoder-only para series temporales, segun modelo base) |
| Parametros totales | No disponible (modelo base de ~200M; adaptador LoRA de rango bajo, tamano no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de 0.0 GB, compatible con libreria `timesfm`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA montado sobre google/timesfm-2.5-200m-pytorch. TimesFM 2.5 es un foundation model de series temporales de tipo transformer decoder-only, disenado para prediccion zero-shot y few-shot de series univariadas y multivariadas. El adaptador LoRA congela los pesos del modelo base e introduce matrices de bajo rango entrenables, lo que reduce drasticamente el coste de ajuste y el tamano del artefacto publicado.

El entrenamiento se realizo sobre el dataset VillanovaAI/Eurostat-Tourism-Nights-EU-Monthly, que contiene series mensuales de pernoctaciones turisticas de Eurostat para paises de la Union Europea. No se dispone de informacion sobre el numero de tokens (o puntos temporales) de entrenamiento, la composicion exacta del dataset, hiperparametros del LoRA (rango, alpha, tasa de aprendizaje) ni si se aplicaron tecnicas de regularizacion o validacion especificas. Tampoco consta informacion sobre innovaciones tecnicas adicionales mas alla del propio ajuste LoRA.

## Capacidades

- Prediccion de series temporales univariadas y multivariadas en el dominio de pernoctaciones turisticas mensuales.
- Forecasting zero-shot y few-shot heredado del modelo base TimesFM 2.5.
- Captura de estacionalidad mensual y tendencias propias de datos Eurostat de turismo en la UE.
- Integracion con la libreria `timesfm` para carga y ejecucion del adaptador.
- No dispone de capacidades de generacion de texto, codigo, vision, audio ni tool calling, al no ser un modelo linguistico.
- No dispone de soporte de agentes ni razonamiento multi-paso en el sentido de los LLM.

## Casos de uso

- Planificacion turistica estacional: el modelo puede predecir la evolucion mensual de pernoctaciones por pais o region de la UE, permitiendo a organismos publicos y operadores anticipar picos de demanda y ajustar capacidad hotelera.
- Ajuste de inventario y precios en hosteleria: cadenas hoteleras pueden usar las predicciones para fijar tarifas dinamicas y dimensionar plantilla segun la estacionalidad esperada.
- Analisis macroeconomico regional: investigadores pueden proyectar indicadores turisticos para estudiar el impacto del turismo en el PIB regional o en el empleo.
- Evaluacion de politicas publicas: administraciones pueden comparar escenarios contrafactuales de pernoctaciones ante cambios regulatorios o de infraestructura.
- Deteccion de anomalias: comparando las predicciones del modelo con los valores observados, se pueden identificar caidas o picos atipicos en pernoctaciones (por ejemplo, por eventos climaticos o crisis sanitarias).
- Benchmarking de modelos de forecasting: sirve como referencia especializada para comparar el rendimiento de otros metodos (ARIMA, Prophet, modelos globales) en el dominio turistico europeo.
- Integracion en pipelines de datos: al estar empaquetado como adaptador LoRA compatible con `timesfm`, puede incorporarse a flujos automatizados de actualizacion de previsiones mensuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al tratarse de un adaptador LoRA sobre un modelo base de ~200M de parametros, la inferencia en precision completa (fp32) requeriria del orden de 0.8 GB solo para los pesos base, mas el adaptador y las activaciones; en fp16/bf16 seria aproximadamente la mitad.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) deberia ser suficiente para un modelo de este tamano; tambien es viable en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, previsiblemente en practicamente cualquier GPU con al menos 2-4 GB de VRAM, aunque el dato exacto no esta publicado.
- Opciones de despliegue: la libreria `timesfm` es la via principal; no consta soporte explicito para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo linguistico.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TimesFM-2.5-LoRA-Eurostat-Nights-EU | ~200M (base) + LoRA | No disponible | No disponible | Apache 2.0 | Gated en Hugging Face |
| google/timesfm-2.5-200m-pytorch | ~200M | No disponible | No disponible en esta ficha | Apache 2.0 (segun modelo base) | Publico en Hugging Face |
| Otros foundation models de series temporales (p. ej. Chronos, Moirai) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base y a la categoria generica de foundation models de series temporales, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede complicar su uso automatizado en produccion.
- Dominio muy especifico: el adaptador esta entrenado exclusivamente sobre pernoctaciones turisticas mensuales de Eurostat en la UE; su rendimiento fuera de ese dominio no esta garantizado.
- Riesgo de extrapolacion: como todo modelo de forecasting, puede producir predicciones poco fiables ante cambios estructurales (crisis, pandemias, cambios regulatorios) no presentes en los datos de entrenamiento.
- Sin datos de evaluacion publicados: no hay benchmarks ni metricas de error (MAE, RMSE, MAPE) que permitan validar su calidad frente al modelo base u otras alternativas.
- Sin informacion sobre sesgos: no consta analisis de sesgo por pais, region o tamano de serie.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso gated y la dependencia del modelo base implican revisar tambien las condiciones de google/timesfm-2.5-200m-pytorch.
- Repositorio de 0.0 GB: el artefacto publicado es muy pequeno, coherente con un LoRA, pero no se detalla el formato exacto de los pesos ni su compatibilidad con versiones concretas de la libreria `timesfm`.
- Caveat para produccion: al no haber benchmarks ni documentacion de hiperparametros, se recomienda validar el adaptador contra el modelo base en el propio conjunto de datos antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/VillanovaAI/TimesFM-2.5-LoRA-Eurostat-Nights-EU
- Modelo base: https://huggingface.co/google/timesfm-2.5-200m-pytorch
- Dataset: https://huggingface.co/datasets/VillanovaAI/Eurostat-Tourism-Nights-EU-Monthly
