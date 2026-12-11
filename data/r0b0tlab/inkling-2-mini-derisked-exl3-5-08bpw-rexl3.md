# r0b0tlab/Inkling-2-Mini-Derisked-EXL3-5.08bpw-REXL3

## Resumen

Inkling-2-Mini-Derisked-EXL3-5.08bpw-REXL3 es una cuantizacion en formato EXL3 (ExLlamaV3) a 5,08 bits por peso del modelo Blackfrost-AI/Inkling-2-Mini-Derisked, publicada por el usuario r0b0tlab en Hugging Face. Se trata de una variante comprimida de un modelo de arquitectura MoE con loop-transformer (denominada comercialmente "inkling2_loop" en los metadatos), orientada a tareas de imagen-texto-a-texto y conversacion. El modelo base del que deriva es un ajuste fino "derisked" (presumiblemente con tecnicas de mitigacion de riesgos o refusal reducido) del modelo original Inkling-2-Mini.

Con aproximadamente 8.930 millones de parametros totales almacenados en safetensors y un tamano de repositorio de 18,1 GB, esta ficha describe una publicacion fundamentalmente de investigacion: el tag `research-only` y el caracter gated del acceso indican que no esta pensada para despliegue comercial directo, pese a que la licencia declarada sea Apache 2.0. La cuantizacion EXL3 a 5,08 bpw busca reducir el espacio en VRAM respecto al modelo original en bf16/fp16, manteniendo una calidad cercana.

La relevancia de esta publicacion es limitada pero especifica: sirve a quien necesite ejecutar el modelo Inkling-2-Mini-Derisked en GPUs con menos memoria usando el runtime ExLlamaV3, y a investigadores que estudien el efecto de la cuantizacion EXL3 sobre arquitecturas MoE con loop-transformer. No hay informacion publica sobre benchmarks, idiomas soportados ni detalles del entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con loop-transformer (tag `inkling2_loop`, `moe`, `loop-transformer`) |
| Parametros totales | 8.932.398.208 (~8,93 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 5,08 bits por peso (REXL3) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (repo), con restriccion `research-only` declarada en tags |
| Formato de pesos | safetensors (cuantizacion EXL3) |
| Tamano del repositorio | 18,1 GB |
| Modalidad | imagen-texto-a-texto (image-text-to-text) |
| Modelo base | Blackfrost-AI/Inkling-2-Mini-Derisked |
| Acceso | restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

La informacion disponible solo permite afirmar que el modelo emplea una arquitectura de mezcla de expertos (MoE) combinada con un diseno de loop-transformer, segun los tags `moe` y `loop-transformer` y el identificador de arquitectura `inkling2_loop`. Un loop-transformer reutiliza bloques de capas de forma iterativa, lo que permite aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros; combinado con MoE, el modelo puede activar solo un subconjunto de expertos por token. No se dispone del numero de parametros activos, del numero de expertos, del numero de iteraciones del bucle ni de la configuracion de atencion.

Respecto al entrenamiento, no hay informacion en la documentacion proporcionada sobre el volumen de tokens, la composicion del dataset, el uso de RLHF/DPO ni el proceso de "derisking" aplicado por Blackfrost-AI. La unica innovacion tecnica verificable es la cuantizacion EXL3 a 5,08 bpw realizada por r0b0tlab, que emplea el formato de ExLlamaV3 (REXL3) para reducir el peso en memoria manteniendo precision cercana a la original. No se documentan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational`.
- Procesamiento conjunto de imagen y texto (pipeline `image-text-to-text`), lo que sugiere capacidad de vision-lenguaje.
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo "thinking" explicito: no disponible en la informacion.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigacion sobre cuantizacion EXL3 en arquitecturas MoE con loop-transformer: comparar la perplejidad y calidad de esta variante a 5,08 bpw frente al modelo base en bf16, para medir la degradacion introducida por la compresion.
- Despliegue en GPUs de gama alta para consumo con ExLlamaV3: al ocupar aproximadamente 18 GB en disco y una huella de VRAM cercana a ese valor, permite ejecutar el modelo en tarjetas de 24 GB como la RTX 4090, algo inviable con el modelo sin cuantizar si este supera ese umbral.
- Experimentos de vision-lenguaje controlados: usar el pipeline image-text-to-text para tareas de descripcion de imagenes o VQA en entornos de investigacion, aceptando las condiciones de acceso restringido.
- Estudio del efecto del "derisking": comparar las respuestas de esta variante con las del modelo original para analizar como el ajuste de Blackfrost-AI modifica las tasas de rechazo y el comportamiento conversacional.
- Prototipado de asistentes conversacionales con contexto multimodal en laboratorio, aprovechando el formato EXL3 para iterar rapidamente en hardware de una sola GPU.
- Evaluacion de la viabilidad de loop-transformers en produccion: medir latencia y throughput reales con ExLlamaV3 para determinar si el diseno de bucle introduce coste computacional adicional frente a transformers convencionales de tamano similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 18 GB para los pesos EXL3 a 5,08 bpw, mas overhead de cache KV y contexto (no cuantificado en la informacion).
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A6000 (48 GB), A100 (40/80 GB), H100 (80 GB). La RTX 4090 es el minimo practico para cargar los pesos completos.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 de 24 GB, con margen limitado para contexto largo.
- Opciones de despliegue: ExLlamaV3 (formato nativo EXL3). No se garantiza compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato EXL3 no es estandar en esos runners.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Derisked-EXL3-5.08bpw (este) | ~8,93 B (MoE) | no disponible | EXL3 5,08 bpw | Apache 2.0 + research-only | Vision-lenguaje, loop-transformer |
| Blackfrost-AI/Inkling-2-Mini-Derisked | ~8,93 B (MoE) | no disponible | bf16/fp16 (presumible) | no disponible | Modelo base sin cuantizar |
| Inkling-2-Mini (original) | no disponible | no disponible | no disponible | no disponible | Modelo de origen antes del derisking |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Tag `research-only`: aunque la licencia declarada sea Apache 2.0, el autor etiqueta el modelo como solo para investigacion; conviene verificar las condiciones del modelo base antes de cualquier uso comercial.
- Cuantizacion EXL3: la compresion a 5,08 bpw puede degradar ligeramente la calidad respecto al modelo base, especialmente en tareas de razonamiento complejo y generacion de codigo.
- Compatibilidad limitada: el formato EXL3 requiere ExLlamaV3; no funciona directamente en llama.cpp, Ollama, vLLM o TGI.
- Idiomas no declarados: se desconoce el soporte multilingue real y el comportamiento en castellano.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, es susceptible a fabricar contenido, agravado por la falta de benchmarks publicados.
- Sesgos: no documentados en la informacion disponible.
- "Derisking" no documentado: se desconoce que tecnicas aplico Blackfrost-AI y si elimino salvaguardas de seguridad, lo que puede implicar respuestas menos filtradas en dominios sensibles.
- Modelo con solo 2 descargas y 1 like: ecosistema minimo, sin validacion comunitaria ni issues conocidos.
- Fecha de creacion futura en los metadatos (2026-11-24): inconsistencia que sugiere que los datos del repositorio pueden no ser fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/r0b0tlab/Inkling-2-Mini-Derisked-EXL3-5.08bpw-REXL3
- Modelo base: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- ExLlamaV3 (runtime EXL3): https://github.com/turboderp-org/exllamav3
