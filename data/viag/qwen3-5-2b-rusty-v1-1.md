# Viag/Qwen3.5-2B-Rusty-v1.1

## Resumen
Qwen3.5-2B-Rusty-v1.1 es un ajuste fino de Qwen/Qwen3.5-2B desarrollado por el usuario Viag, orientado de forma especifica a un arnes agentico denominado Rusty. El modelo se distribuye exclusivamente en formato GGUF (quantizaciones Q8_0 y Q4_K_M) para su ejecucion con llama.cpp y cubre tareas de manipulacion de archivos: hojas de calculo, PDF, correo, agenda, ficheros genericos, TikZ y codigo, mediante llamadas a herramientas nativas de Qwen. La model card declara 1.881.825.088 parametros y un contexto de entrenamiento de 32k tokens, con soporte de idiomas frances e ingles unicamente.

El problema que resuelve es el de disponer de un modelo pequeno (2B) que ejecute correctamente llamadas a herramientas en un bucle agentico sobre un prompt de sistema compacto, en lugar de necesitar un modelo de decenas de miles de millones de parametros. La model card reporta un 80,4% de exito global en una bateria interna de 280 tareas, frente al 17,1% del modelo base sin ajuste, lo que lo hace relevante para despliegues locales con poca VRAM y para pipelines donde la latencia y el coste importan.

La version v1.1 corresponde a un checkpoint intermedio del paso 180 de un entrenamiento GRPO de 200 pasos, posterior a una fase de SFT sobre trazas de un modelo maestro de 35B. Es importante senalar que la torre de vision del modelo base queda excluida de estos GGUF, por lo que el resultado es un modelo estrictamente de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B); detalles internos no disponibles |
| Parametros totales | 1.881.825.088 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32k tokens (contexto de entrenamiento); 8192 en el ejemplo de llama.cpp |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (solo GGUF) |
| Idiomas soportados | Frances (fr), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (biblioteca llama.cpp) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-2B, sobre el que se aplica un ajuste fino supervisado (SFT) utilizando trazas generadas por un modelo maestro de 35B, seguido de un entrenamiento con GRPO que se detiene en el paso 180 de un total de 200. La version distribuida corresponde a ese checkpoint intermedio, lo que sugiere que el run completo podria haber alcanzado puntuaciones superiores. No se detalla en la informacion disponible la composicion exacta del dataset de SFT, el numero total de tokens de entrenamiento ni el desglose de tipos de tarea.

La innovacion tecnica principal gira en torno al protocolo de interaccion: el modelo se ha entrenado con un prompt de sistema condensado de aproximadamente 1100 tokens que contiene las firmas de las herramientas, y no con el formato de prompt completo del modelo base; los esquemas de herramientas viven en el mensaje de sistema y no en un bloque de herramientas ad-hoc. Ademas, el modo de razonamiento (etiquetas think) esta siempre activo: la plantilla de chat embebida abre la etiqueta de forma sistematica e ignora `enable_thinking=false`. Las llamadas a herramientas emplean el formato nativo de Qwen con bloques de funcion y parametros, y las respuestas se devuelven agrupadas en bloques de usuario.

## Capacidades
- Generacion de texto en frances e ingles, con modo de razonamiento (etiquetas think) permanentemente activado por la plantilla.
- Llamada a herramientas y function calling en el formato nativo de Qwen, con esquemas definidos en el mensaje de sistema.
- Ejecucion agentica de pasos multiples: el arnes Rusty encadena llamadas a herramientas y reinyecta resultados en el contexto.
- Manipulacion de archivos y documentos: hojas de calculo, PDF, correo, agenda, ficheros de texto y codigo fuente.
- Generacion de codigo TikZ a partir de instrucciones, presumiblemente mediante lectura y escritura de ficheros.
- Compatibilidad de endpoints: la ficha del Hub la marca como compatible con endpoints y de uso conversacional.
- Sin capacidades de vision: la torre de vision del modelo base esta excluida de los GGUF publicados.

## Casos de uso
- Agente de automatizacion documental: el modelo lee un PDF o una hoja de calculo mediante llamadas a herramientas y devuelve un resumen o una transformacion, aprovechando el formato nativo de function calling y el contexto de hasta 32k tokens para documentos medianos.
- Orquestacion de correo y agenda: con herramientas de envio de correo y lectura de calendario, puede redactar y programar eventos o responder encuestas de disponibilidad, ya que el entrenamiento especifico en el arnes Rusty cubre estas dos categorias.
- Refactorizacion y generacion de codigo en editor: al emitir llamadas de escritura de ficheros, puede aplicarse en un bucle de CI o en un plugin de editor local con llama-server, sin necesidad de una GPU de gran formato.
- Generacion de diagramas TikZ: convierte descripciones en ficheros .tex listos para compilar, un caso dentro de las categorias del arnes Rusty que aprovecha la capacidad de escribir ficheros y no de rasterizar imagenes.
- Automatizacion de ficheros locales en entornos sin nube: al caber en Q4_K_M (1,28 GB) y Q8_0 (2,01 GB), es viable en portatiles con CPU o GPU integrada para tareas de clasificacion, renombrado y resumen de directorios.
- Pipelines de agentes multi-paso con validacion estricta de esquemas: el modelo fue entrenado con firmas de herramientas en el mensaje de sistema, de modo que encaja en frameworks que serializan su registro de herramientas en ese campo y exigen respuestas en formato nativo.
- Evaluacion comparativa de cuantizaciones en produccion: dado que la model card publica el impacto de Q4_K_M (perdida de 6,4 puntos frente a Q8_0), es un caso de uso real para decidir el compromiso memoria/precision en despliegues de borde.

## Benchmarks y rendimiento
Los datos de la model card provienen de una bateria interna llamada Rusty, con 280 tareas de test intactas, prompt condensado, razonamiento siempre activo, temperatura 0 y los fallos contados como errores. Los GGUF se midieron con llama-server sobre GPU y el checkpoint bf16 con vLLM.

| Formato | Exito global | Realistic (60 tareas) | Llamadas fuera de esquema | Respuestas vacias |
|---|---:|---:|---:|---:|
| bf16 (vLLM, referencia) | 80,4% (225/280) | 70,0% | 1,4% | 1 |
| Q8_0 (llama.cpp) | 80,4% (225/280) | 70,0% | 2,4% | 1 |
| Q4_K_M (llama.cpp) | 73,9% (207/280) | 63,3% | 2,1% | 5 |

Referencias con el mismo protocolo indicadas en la model card: modelo base 17,1%, tras SFT 68,2% y Rusty-V1 (GRPO con 28 pasos) 75,7%. La comparacion emparejada refleja que Q8_0 mantiene la puntuacion del bf16 (12 tareas ganadas y 12 perdidas), mientras que Q4_K_M pierde 6,4 puntos (12 ganadas y 30 perdidas, McNemar p = 0,008). No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2,3-2,5 GB para Q8_0 y 1,5-1,8 GB para Q4_K_M, incluyendo overhead de contexto; el fichero de pesos mide 2.012.010.752 bytes y 1.285.208.320 bytes respectivamente.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo RTX 3050, RTX 4060, RTX 4090) es suficiente en Q8_0; con 2 GB libres basta para Q4_K_M. Tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente todo el catalogo actual; incluso en moviles o Apple Silicon con cuantizacion baja.
- Opciones de despliegue: llama.cpp (llama-server, tal como muestra la model card), cualquier frontend compatible con GGUF como Ollama o llama-compatible; vLLM solo para el checkpoint bf16 original, no para los GGUF.
- Contexto operativo del ejemplo: 8192 tokens con `--jinja` para activar la plantilla de chat embebida, aunque el entrenamiento cubre hasta 32k.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Rusty (280 tareas) | Licencia | Formato |
|---|---|---:|---:|---|---|
| Qwen3.5-2B-Rusty-v1.1 Q8_0 | 1,88B | 32k | 80,4% | Apache-2.0 | GGUF |
| Qwen3.5-2B-Rusty-v1.1 Q4_K_M | 1,88B | 32k | 73,9% | Apache-2.0 | GGUF |
| Qwen3.5-2B base | no disponible | no disponible | 17,1% | Apache-2.0 | no disponible |
| Rusty-V1 (GRPO 28 pasos) | no disponible | no disponible | 75,7% | Apache-2.0 | no disponible |
| Checkpoint tras SFT | no disponible | no disponible | 68,2% | Apache-2.0 | no disponible |

No se dispone de comparativas frente a otros modelos de 2B con soporte de function calling fuera del propio linaje publicado en la model card.

## Limitaciones y advertencias
- Cobertura linguistica reducida: solo frances e ingles; el rendimiento en castellano no esta documentado.
- Sin vision: la torre de vision del modelo base se ha eliminado, por lo que no procesa imagenes.
- Dependencia fuerte del formato de prompt: fue entrenado con un prompt de sistema condensado de ~1100 tokens y esquemas de herramientas dentro del mensaje de sistema; usar el prompt completo del modelo base o bloques de herramientas alternativos degrada la fiabilidad.
- Razonamiento no desactivable: la plantilla de chat abre siempre las etiquetas think e ignora `enable_thinking=false`, lo cual anade latencia y consumo de tokens en tareas simples.
- Cuantizacion Q4_K_M: perdida estadisticamente significativa de 6,4 puntos frente a Q8_0 (McNemar p = 0,008) y mayor tasa de respuestas vacias (5 frente a 1); para produccion sensible conviene Q8_0.
- Checkpoint intermedio: v1.1 corresponde al paso 180 de un run GRPO de 200 pasos, por lo que no es el punto final del entrenamiento.
- Riesgo de alucinacion inherente a modelos de 2B, agravado en tareas largas de agente; no se documentan mitigaciones.
- Llamadas fuera de esquema: 2,4% en Q8_0 y 2,1% en Q4_K_M, lo que exige validacion en el lado del arnes.
- Trazabilidad limitada: sin publicacion de datos de entrenamiento, composicion del dataset ni benchmarks estandar.
- Licencia Apache-2.0 permite uso comercial, pero no se documentan clausulas adicionales ni avisos de los datos de entrenamiento de terceros.

## Enlaces
- Hugging Face: https://huggingface.co/Viag/Qwen3.5-2B-Rusty-v1.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
