# paradoxailab/pwm-dyn-v0.7-pems03

## Resumen

PWM-Dyn v0.7 (variante PEMS03) es un modelo de prediccion de series temporales espaciotemporales desarrollado por ParadoxAI Lab dentro de su serie Paradox World Model (modelo 15 de 56 publicados). Su tarea concreta es predecir los siguientes 12 pasos de trafico viario sobre la red de sensores de PEMS03 (Caltrans PeMS District 3, 358 sensores), con especial enfasis en escenarios de caida de sensores (sensor outages).

El modelo es extremadamente compacto: 341.156 parametros, lo que lo aleja de los LLM y lo situa en la categoria de modelos ligeros de forecasting tabular/espaciotemporal. Su relevancia radica en que aborda un problema practico de infraestructura critica (prediccion de trafico robusta ante fallos de sensores) con un coste computacional minimo y licencia Apache-2.0.

La version v0.7 introduce un mecanismo de "fallback base + outage training" que, segun la model card, reduce el error en caidas reales entre un 11% y un 22% frente a v0.6 en cinco redes, con un incremento del error en condiciones limpias de solo 0,4-1,8%. El checkpoint publicado corresponde a la semilla 200 de un ensemble de 3 semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (codigo en repositorio GitHub del autor; configuracion en `ck['cfg']`) |
| Parametros totales | 341.156 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de prediccion: 12 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision nativa) |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pt` (state dict con metadatos, configuracion y resultados embebidos) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de indicar que es un modelo de forecasting espaciotemporal para trafico, con codigo disponible en el repositorio GitHub de ParadoxAI Lab y configuracion almacenada en el propio checkpoint (`ck['cfg']`). Por el tamano (341.156 parametros) y la tarea, se trata presumiblemente de una red neuronal ligera (posiblemente basada en grafos espaciotemporales o convoluciones temporales), pero no se confirma en la informacion disponible.

El entrenamiento se realizo el 4 de noviembre de 2026 en un notebook de Kaggle (version 365414722, commit b0f6a08) sobre datos de PEMS03 (358 sensores de Caltrans PeMS District 3). La innovacion principal de v0.7 es el esquema "fallback base + outage training", que entrena al modelo para mantener predicciones utiles cuando algunos sensores dejan de reportar. No se especifica el numero de tokens ni la composicion exacta del dataset, ni si se emplearon tecnicas de regularizacion o ajuste fino especificas. Los datos de entrenamiento no se distribuyen; sus fuentes y terminos se documentan en `DATA_SOURCES.md` del repositorio.

## Capacidades

- Prediccion de los siguientes 12 pasos de trafico viario sobre la red de 358 sensores de PEMS03.
- Forecasting espaciotemporal robusto ante caidas de sensores (outage training).
- Inferencia en CPU o GPU con un checkpoint de ~1,4 MB, adecuado para entornos con recursos muy limitados.
- Metadatos y resultados embebidos en el checkpoint (`meta`, `results`), lo que facilita la trazabilidad experimental.
- No soporta generacion de texto, codigo, vision, tool calling ni agentes: es un modelo puramente numerico de series temporales.
- No dispone de capacidades multilingues ni de modo de razonamiento explicito.

## Casos de uso

- Prediccion de trafico en tiempo real para centros de gestion: el modelo genera los proximos 12 pasos a partir del estado actual de los 358 sensores, con un coste de inferencia minimo que permite ejecutarlo en un servidor modesto o incluso en el borde.
- Tolerancia a fallos de sensores en carreteras: gracias al entrenamiento con caidas, puede seguir produciendo predicciones utiles cuando un subconjunto de sensores deja de reportar, algo habitual en infraestructura de campo.
- Alimentacion de sistemas de alerta temprana de congestion: sus predicciones a corto plazo pueden integrarse en paneles de control o sistemas de aviso para operadores de trafico.
- Benchmarking de metodos de forecasting espaciotemporal: al ser un modelo pequeno con resultados documentados (MAE limpio 14,60 y MAE con caidas reales 18,39 en ParadoxBench-1.2), sirve como linea base reproducible para comparar propuestas de investigacion.
- Simulacion y evaluacion de estrategias de gestion de trafico: las predicciones a 12 pasos permiten probar escenarios contrafactuales en entornos de simulacion antes de desplegar cambios en la red.
- Investigacion academica en modelos "world model" aplicados a infraestructura: el modelo forma parte de una serie publicada con reglas y resultados abiertos, lo que facilita la replicacion y el analisis comparativo.
- Deteccion de anomalias en la red de sensores: comparar las predicciones del modelo con las lecturas reales puede senalar sensores defectuosos o eventos atipicos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ParadoxBench-1.2 (condiciones limpias) | MAE | 14,60 | Ensemble de 3 semillas |
| ParadoxBench-1.2 (caidas reales, Track G) | MAE | 18,39 | Ensemble de 3 semillas; este archivo es la semilla 200 |

Segun la model card, v0.7 reduce el error en caidas reales entre un 11% y un 22% frente a v0.6 en cinco redes, con un empeoramiento de solo 0,4-1,8% en condiciones limpias. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB; el checkpoint pesa 1.399.041 bytes (~1,4 MB) y el modelo tiene 341.156 parametros, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) o incluso CPU moderna es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier modelo disponible en el mercado.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `map_location="cpu"`), descarga via `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en CPU y sub-milisegundo en GPU.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna de la misma serie, la model card menciona v0.6 (con error en caidas reales entre un 11% y un 22% superior) y enlaza a los modelos #14 (pwm-dyn-v0.7-pems04) y #16 (pwm-dyn-v0.7-pems07) de la misma familia, pero no se incluyen sus especificaciones ni resultados en esta ficha. Tampoco se dispone de comparativas con otros modelos publicos de forecasting de trafico (por ejemplo, basados en grafos espaciotemporales) en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en la red PEMS03 (358 sensores de Caltrans PeMS District 3); no se garantiza su transferencia a otras redes sin reentrenamiento.
- El horizonte de prediccion es fijo de 12 pasos; no se documenta soporte para horizontes mayores.
- La arquitectura no esta descrita en la model card; para reproducirla o modificarla es necesario consultar el repositorio GitHub del autor.
- Los datos de entrenamiento no se distribuyen, lo que limita la replicacion completa del pipeline.
- El checkpoint publicado es una sola semilla (200) de un ensemble de 3 semillas; los resultados reportados (MAE 14,60 y 18,39) corresponden al ensemble, no necesariamente a este archivo individual.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones linguisticas porque el modelo no procesa lenguaje natural; el riesgo principal es el error de prediccion en condiciones fuera de distribucion.
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el uso en produccion de infraestructura critica debe validarse con datos locales.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/paradoxailab/pwm-dyn-v0.7-pems03
- Repositorio GitHub: https://github.com/paradoxailab/paradox-world-model
- Resultados completos: https://github.com/paradoxailab/paradox-world-model/blob/main/RESULTS.md
- Documentacion v0.7 realworld: https://github.com/paradoxailab/paradox-world-model/blob/main/v0.7-realworld/README.md
- Indice de la serie: https://github.com/paradoxailab/paradox-world-model/blob/main/models/series/README.md
- Fuentes de datos: https://github.com/paradoxailab/paradox-world-model/blob/main/DATA_SOURCES.md
- Citacion: https://github.com/paradoxailab/paradox-world-model/blob/main/CITATION.cff
- Modelo anterior (#14): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.7-pems04
- Modelo siguiente (#16): https://huggingface.co/PARADOXAIlabs/pwm-dyn-v0.7-pems07
- Serie completa: https://huggingface.co/PARADOXAIlabs/paradox-world-model-series
- Sitio del autor: https://paradoxailab.com
