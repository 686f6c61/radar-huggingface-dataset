# superwday-ai/k-microgrid-patchtsmixer-pilot

## Resumen

k-microgrid-patchtsmixer-pilot es un modelo experimental de regresión publicado por Super Wednesday (organización `superwday-ai` en Hugging Face) para predecir 65 objetivos físicos de una microrred eléctrica a partir de 4 observaciones cronológicas de 290 características cada una, con intervalos de 900 segundos (15 minutos). No es un modelo de lenguaje: se trata de un backbone PatchTSMixer, originalmente una arquitectura de series temporales del ecosistema Transformers de Hugging Face, al que se le ha acoplado una cabeza de regresión personalizada.

El paquete incluye código de inferencia en CPU, un ejemplo de entrada sintético, detalles de entrenamiento y resultados de evaluación. El modelo se entrenó desde cero durante una sola época sobre 40 escenarios sintéticos (28 de entrenamiento, 6 de validación, 6 de prueba), lo que da un total de 2.745.643 parámetros en pesos safetensors. Su relevancia es limitada y de carácter demostrativo: el propio autor declara que no supera a una línea base trivial de predicción de la media.

La ficha se redacta a partir de la model card y de los metadatos de Hugging Face. Cualquier dato no documentado se marca explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PatchTSMixer (backbone de series temporales) con cabeza de regresión personalizada |
| Parametros totales | 2.745.643 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4 observaciones cronológicas (entrada `input[4][290]`); intervalo de 900 s |
| Tipos de cuantizacion | no disponible (inferencia en FP32) |
| Idiomas soportados | no aplica (modelo numérico de regresión, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |
| Contrato de entrada | `gh_15slot_15min_v1` |
| Salida | 65 objetivos con unidades físicas |
| Entrenamiento | Desde cero, 40 escenarios, 1 época |
| Inferencia | CPU, FP32, un solo hilo, ficheros locales |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone PatchTSMixer, una arquitectura de mezcla de parches (patch mixing) para series temporales multivariantes, y le añade una cabeza de regresión propia. La entrada es un tensor de 4 observaciones por 290 características, en un espacio de características normalizado por capacidad; el loader aplica `(x - x_mean) / x_scale` y recorta el resultado a `[-10, 10]`. La salida pasa por una transformación inversa `signed-expm1` y se escala por objetivo para producir 65 predicciones en unidades físicas. Los nombres, orden y valores de preprocesamiento se definen en `config.json`.

El entrenamiento se realizó desde cero durante una única época sobre 40 escenarios sintéticos: 28 de entrenamiento (2.688 muestras de entrada), 6 de validación (576 muestras) y 6 de prueba (576 muestras). No se documenta el número de tokens ni la composición del dataset más allá de la división por escenarios, ni se menciona RLHF, DPO ni ajuste por preferencias (no aplica a un modelo de regresión). Tampoco se incluyen el estado del optimizador ni los datos de entrenamiento originales. El paquete incorpora `provenance.json` con hashes de identificación de fuentes y `manifest.json` con hashes SHA-256 de los ficheros.

## Capacidades

- Regresión numérica de 65 objetivos físicos de una microrred a partir de 4 observaciones de 290 características.
- Inferencia en CPU en FP32, un solo hilo, sin descarga de modelos externos.
- Validación estricta del contrato de entrada: rechaza contratos incorrectos, orden de características erróneo, formas incorrectas y valores NaN/Inf.
- Salida estructurada en JSON con `contract_id`, `target_order`, `units`, `network`, `normalized` y `physical`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto, visión o audio.
- No dispone de modo thinking ni de decodificación especulativa.

## Casos de uso

- Prototipado de pipelines de regresión de series temporales: sirve como plantilla reproducible para validar contratos de entrada/salida y transformaciones antes de entrenar un modelo propio con más datos.
- Pruebas de integración de extremo a extremo: el paquete permite verificar la paridad de salida entre un checkpoint y su empaquetado de inferencia (el autor reporta error absoluto máximo 0 en tres entradas sintéticas).
- Docencia y demostración de arquitecturas PatchTSMixer: el código de inferencia en CPU y el ejemplo sintético facilitan explicar el flujo de normalización, transformación inversa y escalado por objetivo.
- Evaluación de líneas base: al incluir métricas de una línea base de predicción de la media, permite comparar metodologías de regresión en dominios de energía.
- Generación de datos sintéticos de prueba: el `example_input.json` sirve para validar cargadores y contratos en sistemas downstream sin exponer datos reales.
- Verificación de reproducibilidad y procedencia: los ficheros `provenance.json` y `manifest.json` permiten auditar hashes y entorno de validación en flujos de cumplimiento.

## Benchmarks y rendimiento

Resultados sobre 6 escenarios de prueba y 576 muestras, comparados con una línea base que predice la media del conjunto de entrenamiento:

| Metrica | Valor |
|---|---:|
| MAE normalizado del modelo | 0.298604 |
| RMSE normalizado del modelo | 0.375961 |
| MAE normalizado de la linea base (media) | 0.239194 |

El modelo presenta un MAE superior al de la línea base, por lo que no demuestra mejora predictiva. El autor no reclama mejora en generalización ni efectividad en el mundo real. Las métricas por objetivo en unidades físicas y los resultados de la línea base están en `metrics.csv`.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está pensado para inferencia en CPU en FP32.
- GPU recomendadas: no disponible; no se documenta soporte GPU.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño de pesos (2,7 M de parámetros), aunque no se documenta ni se garantiza.
- Opciones de despliegue: ejecución local con `python infer.py --input example_input.json` usando `config.json`, `model.py`, `infer.py`, `model.safetensors` y `manifest.json`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles; la inferencia es monohilo en CPU y FP32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| k-microgrid-patchtsmixer-pilot | 2.745.643 | 4 observaciones x 290 características | Regresión de 65 objetivos de microrred | Apache-2.0 | Hugging Face |
| PatchTSMixer (IBM, referencia upstream) | no disponible en esta ficha | no disponible | Series temporales (clasificación, regresión, forecasting) | no disponible en esta ficha | Hugging Face / Transformers |
| PatchTST (referencia de la familia de patch-based models) | no disponible en esta ficha | no disponible | Series temporales | no disponible en esta ficha | Repositorios públicos |

La comparativa con alternativas concretas no está disponible en la información proporcionada; los modelos citados se incluyen solo como referencias de la familia arquitectónica.

## Limitaciones y advertencias

- Rendimiento inferior a la línea base de la media en MAE normalizado (0.298604 frente a 0.239194); no se reclama mejora predictiva.
- Entrenamiento de una sola época sobre 40 escenarios sintéticos; no es un resultado de entrenamiento con el conjunto completo ni una continuación de un checkpoint completo.
- El ejemplo de entrada es sintético y no representa un escenario real ni ground truth; sus predicciones no deben usarse para evaluar precisión.
- La validación cubre carga del paquete, contrato de entrada/salida, transformaciones y paridad de salida, pero no establece precisión ni seguridad sobre equipos reales.
- No debe usarse para decisiones de control operativo.
- La entrada debe estar en el espacio de características normalizado por capacidad; valores en kW o KRW requieren transformación previa.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas (no aplica a un modelo numérico).
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías de idoneidad; conviene revisar `NOTICE` para términos de terceros.
- El modelo se publicó originalmente como `psyrenpark/k-microgrid-patchtsmixer-pilot` y se trasladó a `superwday-ai` en diciembre de 2026; pesos, código y resultados no cambiaron.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superwday-ai/k-microgrid-patchtsmixer-pilot
- Organización del autor: https://huggingface.co/superwday-ai
- Sitio web del autor: https://www.superwday.com
- Ficheros del paquete: `config.json`, `model.py`, `infer.py`, `model.safetensors`, `manifest.json`, `provenance.json`, `metrics.csv`, `example_input.json`, `requirements.txt`, `LICENSE`, `NOTICE` (todos en el repositorio de Hugging Face)
