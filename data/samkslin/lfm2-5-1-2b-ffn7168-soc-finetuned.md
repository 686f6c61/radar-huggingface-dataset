# samkslin/lfm2.5-1.2b-ffn7168-soc-finetuned

## Resumen

El modelo `lfm2.5-1.2b-ffn7168-soc-finetuned` es una variante podada y cuantizada del modelo LFM2.5-1.2B-Instruct de Liquid AI, publicada por el usuario samkslin. Se trata de una adaptacion orientada a despliegue eficiente en CPU, en la que se han recortado los canales de la red feed-forward (FFN) de 8192 a 7168 sin aplicar ninguna actualizacion de optimizador despues del podado, es decir, sin reentrenamiento posterior a la poda.

El modelo hereda la arquitectura y el entrenamiento del LFM2.5-1.2B-Instruct original de Liquid AI, un transformer denso de aproximadamente 1.070 millones de parametros (1.069.677.312 segun los pesos en safetensors). La modificacion principal consiste en reducir el ancho de las capas FFN, lo que disminuye el trafico de pesos en decodificacion empaquetada en un 8,60% respecto al modelo padre sin comprimir, manteniendo el rendimiento en un benchmark publico de CPU del 76,78%.

La relevancia de esta ficha radica en que ejemplifica una estrategia de compresion agresiva (poda de canales mas cuantizacion Q4_0) para llevar un modelo conversacional de ~1B parametros a entornos con recursos limitados. El resultado se distribuye unicamente en formato GGUF, con un unico archivo `q4_0.gguf` de 639.127.936 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de LFM2.5-1.2B-Instruct); FFN podada de 8192 a 7168 canales |
| Parametros totales | 1.069.677.312 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (proyectores y proyeccion de salida), Q6_K (embedding original atado) |
| Idiomas soportados | No disponible |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (`q4_0.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de la revision `b9d816ab510f9a28dca37cb182e9da8b0226e13c` de LiquidAI/LFM2.5-1.2B-Instruct. Sobre esa base se aplica una poda conjunta de canales en las capas feed-forward, reduciendo su ancho de 8192 a 7168. La model card indica explicitamente que no se realizaron actualizaciones de optimizador tras la poda, por lo que el ajuste se limita a la eliminacion de canales y a la recuantizacion, sin una fase de recuperacion supervisada.

En cuanto a la cuantizacion, los proyectores se almacenan en Q4_0 y se conserva el embedding atado original en Q6_K; en el acelerador objetivo, la matriz atada se convierte a Q4_0 para la proyeccion de salida. El autor no detalla la composicion del dataset de entrenamiento original ni si hubo fases de RLHF o DPO, ya que esa informacion corresponde al modelo base de Liquid AI y no se reproduce en esta ficha.

## Capacidades

- Generacion de texto conversacional, heredada del modelo Instruct de Liquid AI.
- Razonamiento y respuesta a instrucciones en formato de dialogo (pipeline etiquetado como conversational).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integracion con infraestructura de inferencia estandar.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en CPU con recursos limitados: el modelo esta optimizado para inferencia en CPU (benchmark publico de CPU al 76,78%) y su tamano de 0,6 GB permite ejecutarlo en equipos sin GPU dedicada mediante llama.cpp u Ollama.
- Asistentes conversacionales ligeros: al ser una variante Instruct, puede gestionar dialogos multi-turno en aplicaciones de chat embebidas donde el coste por inferencia es critico.
- Prototipado rapido en local: su reducido peso permite iterar sobre prompts y flujos conversacionales en portatiles sin necesidad de infraestructura cloud.
- Filtrado y clasificacion de texto en edge: la baja huella de memoria (639 MB en GGUF) lo hace apto para tareas de preprocesado o etiquetado en dispositivos con RAM limitada.
- Evaluacion comparativa de tecnicas de compresion: sirve como referencia para estudiar el impacto de la poda de canales FFN sin reentrenamiento sobre el rendimiento conversacional.
- Integracion en pipelines de CI/CD para pruebas de regresion de modelos: su tamano permite incluirlo en entornos de test automatizados donde otros modelos de mayor tamano no caben.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Benchmark publico de CPU (release exacta) | 76,78% | Metrica reportada por el autor; no se especifica el conjunto de tareas |
| Trafico de pesos en decodificacion empaquetada | -8,60% vs. padre sin comprimir | Reduccion medida respecto a LFM2.5-1.2B-Instruct original |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,6-1 GB en cuantizacion Q4_0 (el archivo GGUF pesa 639.127.936 bytes).
- GPU recomendadas: no se especifican; el modelo esta orientado a CPU. Cualquier GPU consumer con al menos 2 GB de VRAM podria alojarlo, aunque no hay datos de rendimiento en GPU.
- Cabe en GPU consumer: si, practicamente cualquier GPU moderna con 2 GB o mas de VRAM; tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere soporte en plataformas de inferencia gestionada.
- Latencia y throughput: no disponibles; el autor solo reporta la puntuacion del benchmark de CPU y la reduccion de trafico de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| lfm2.5-1.2b-ffn7168-soc-finetuned (este) | 1.069.677.312 | No disponible | lfm-open-license-v1.0 | GGUF Q4_0 | FFN podada, sin reentrenamiento |
| LiquidAI/LFM2.5-1.2B-Instruct (padre) | ~1,2B | No disponible | lfm-open-license-v1.0 | Safetensors/GGUF | Modelo original sin poda |
| Otros modelos ~1B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La poda de canales FFN se realizo sin actualizaciones de optimizador, lo que puede degradar la calidad respecto al modelo padre en tareas no cubiertas por el benchmark de CPU reportado.
- Solo se distribuye en formato GGUF Q4_0; no hay pesos en safetensors ni otras cuantizaciones disponibles en este repositorio.
- La licencia lfm-open-license-v1.0 impone restricciones que deben revisarse antes de uso comercial; la model card la etiqueta como "other".
- No se especifican los idiomas soportados ni la longitud de contexto, lo que limita la planificacion de despliegues multilingues o de contexto largo.
- Riesgo de alucinacion: inherente a los modelos de ~1B parametros; no hay evaluaciones de fidelidad publicadas.
- Sesgos conocidos: no documentados en la informacion disponible.
- El rendimiento del 76,78% corresponde a un benchmark de CPU no especificado, por lo que no es directamente comparable con metricas estandar de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samkslin/lfm2.5-1.2b-ffn7168-soc-finetuned
- Modelo base (revision fijada): https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct/tree/b9d816ab510f9a28dca37cb182e9da8b0226e13c
- Repositorio del modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
