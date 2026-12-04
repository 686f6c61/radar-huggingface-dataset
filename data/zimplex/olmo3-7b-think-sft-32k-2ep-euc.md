# zimplex/olmo3-7b-think-sft-32k-2ep-euc

## Resumen

olmo3-7b-think-sft-32k-2ep-euc es un ajuste fino supervisado (SFT) del modelo AllenAI Olmo-3-1025-7B, desarrollado por el usuario zimplex. El modelo parte de la base abierta OLMo 3 de 7.298.011.136 parametros y se entrena sobre el conjunto de datos allenai/Dolci-Think-SFT-7B, orientado a generar cadenas de razonamiento (modo thinking) antes de la respuesta final. El entrenamiento se realizo con una longitud de contexto de 32.768 tokens y dos epocas completas, finalizando en el paso de optimizador 43.138.

La particularidad tecnica del checkpoint es el uso de una cabeza de salida euclidiana (Euclidean output head), una variante de la capa de proyeccion final que se exporta junto con los pesos. El modelo se distribuye con licencia Apache 2.0 y esta etiquetado unicamente para ingles, con pipeline de text-generation y formato safetensors.

Es relevante ahora porque forma parte del ecosistema OLMo 3, una familia de modelos completamente abiertos (pesos, datos y receta de entrenamiento), y porque demuestra la reproducibilidad de recetas de post-entrenamiento sobre modelos abiertos. No obstante, el autor indica explicitamente que las evaluaciones finales de benchmarks estan pendientes y que no se reclaman resultados de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Olmo-3-1025-7B) con cabeza de salida euclidiana |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer decoder-only de OLMo-3-1025-7B de AllenAI, sobre la que se aplica un ajuste fino supervisado. La innovacion declarada es el uso de una cabeza de salida euclidiana en lugar de la proyeccion estandar, exportada como parte del checkpoint. El entrenamiento se realizo con el proyecto HypPostTraining (rama think-track), revision b0f3e742ed7218c7db8eecde249ca635e139b1c0, con contexto de 32.768 tokens y dos epocas, alcanzando el paso de optimizador 43.138.

El dataset de entrenamiento es allenai/Dolci-Think-SFT-7B, un conjunto de SFT orientado a razonamiento con etiquetas think. No se especifican en la informacion disponible el numero total de tokens procesados, la composicion detallada del dataset ni si se aplicaron fases de RLHF o DPO posteriores. La carga del modelo requiere el proyecto HypPostTraining completo y la superposicion de los ficheros de loader incluidos en el snapshot (loader_reference/), ya que la implementacion de la cabeza euclidiana no es compatible con el cargador estandar de transformers sin ese codigo.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento en modo thinking: el modelo produce cadenas de razonamiento (etiquetas think) antes de la respuesta final, segun la receta de Dolci-Think-SFT.
- Generacion de codigo y matematicas: capacidad heredada del modelo base y del dataset de SFT, aunque no hay evaluaciones publicadas que la cuantifiquen.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente; el modo thinking es compatible con flujos multi-paso, pero no se documenta integracion de agentes.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: cabeza de salida euclidiana y exportacion con loader propio; no se documentan vision ni audio.

## Casos de uso

- Investigacion en post-entrenamiento: sirve como referencia reproducible de una receta SFT con contexto de 32K y dos epocas sobre OLMo 3, util para comparar variantes de cabeza de salida (euclidiana frente a estandar) en experimentos controlados.
- Generacion de razonamiento trazable: en tareas de analisis donde se necesita inspeccionar el razonamiento intermedio, el modo thinking permite auditar la cadena de pasos antes de la respuesta final.
- Experimentos academicos con modelos completamente abiertos: al derivar de OLMo 3 (pesos y datos abiertos), encaja en estudios que requieren reproducibilidad de extremo a extremo y licencia permisiva.
- Prototipado de asistentes en ingles: para demos y pruebas de concepto de chatbots con contexto largo (hasta 32K tokens), siempre que se acepte la ausencia de benchmarks publicados.
- Evaluacion de tecnicas de cabeza de salida: el checkpoint permite medir el impacto de la cabeza euclidiana frente a la lineal estandar en tareas de razonamiento, como base para articulos tecnicos.
- Base para ajustes posteriores: puede servir como punto de partida para SFT adicional o DPO en dominios concretos, dado que la licencia Apache 2.0 permite uso comercial y modificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las evaluaciones finales estan pendientes y que no se reclaman resultados de precision.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 7.298 millones de parametros, una estimacion orientativa en precision completa (fp16/bf16) ronda los 14-15 GB de pesos, y en cuantizacion de 8 bits alrededor de 7-8 GB, aunque estas cifras no estan confirmadas por el autor.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, cabria esperar GPUs con al menos 16-24 GB de VRAM para fp16 (por ejemplo, A100, H100 o RTX 4090), sin confirmacion oficial.
- Compatibilidad con GPU de consumo: probable en tarjetas con 24 GB o mas en cuantizacion, pero no verificado; el cargador requiere el proyecto HypPostTraining, lo que complica el uso con herramientas estandar.
- Opciones de despliegue: la model card solo documenta la carga mediante el evaluador eval_think.py del proyecto HypPostTraining; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| olmo3-7b-think-sft-32k-2ep-euc | 7.298.011.136 | 32.768 (entrenamiento) | Apache 2.0 | SFT sobre OLMo 3 con cabeza euclidiana; sin benchmarks publicados |
| allenai/Olmo-3-1025-7B | no disponible | no disponible | Apache 2.0 (base abierta) | Modelo base del que deriva este checkpoint |
| Modelos de 7B con modo thinking (familia generica) | ~7B | variable | variable | No se dispone de datos concretos en la informacion proporcionada para una comparacion cifrada |

No se dispone de datos de rendimiento comparables en la informacion proporcionada; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Ausencia de benchmarks: el autor declara que las evaluaciones finales estan pendientes; no hay evidencia publicada de calidad o rendimiento.
- Solo ingles: la model card etiqueta el modelo unicamente para ingles, sin soporte multilingue documentado.
- Carga no estandar: requiere el proyecto HypPostTraining y la superposicion de ficheros de loader; no es cargable directamente con transformers sin ese codigo, lo que limita su integracion en pipelines convencionales.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano; sin evaluaciones que lo acoten.
- Sesgos: no documentados; al derivar de OLMo 3 y Dolci-Think-SFT, puede heredar sesgos de esos datos, pero no se detallan.
- Licencia: Apache 2.0 permite uso comercial, pero exige preservar la atribucion y los avisos de licencia de AllenAI y del dataset de origen.
- Estado del artefacto: checkpoint de investigacion con 0 descargas y 0 likes en el momento de la consulta; no recomendado para produccion sin validacion propia.
- Limitaciones de contexto: el contexto de 32.768 tokens corresponde al entrenamiento; no se documenta el contexto nativo del modelo base ni el comportamiento mas alla de esa ventana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zimplex/olmo3-7b-think-sft-32k-2ep-euc
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/Dolci-Think-SFT-7B
- Proyecto HypPostTraining (rama think-track): https://github.com/HirenMadhu/HypPostTraining/tree/think-track
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
