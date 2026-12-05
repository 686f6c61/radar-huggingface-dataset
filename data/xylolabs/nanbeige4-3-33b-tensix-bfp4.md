# Xylolabs/Nanbeige4.3-33B-Tensix-BFP4

## Resumen

Nanbeige4.3-33B-Tensix-BFP4 es una cuantizacion del modelo base Nanbeige/Nanbeige4.3-33B, desarrollada por Xylolabs y optimizada especificamente para su ejecucion sobre aceleradores NPU de Tenstorrent con arquitectura Tensix. El modelo base, obra del equipo Nanbeige, es un transformer denso de 33.118.977.024 parametros (aproximadamente 33,1 mil millones) orientado a generacion de texto, con soporte para ingles y chino. Esta version concreta no introduce cambios arquitectonicos: su valor reside en el formato de pesos empaquetado en block floating point de 4 bits (bfloat4_b) para las capas de atencion y MLP, manteniendo el resto en bf16.

La relevancia de esta ficha es doble. Por un lado, demuestra la viabilidad de comprimir un modelo de 33B a 22,07 GB empaquetados con una divergencia KL media de solo 0,0702 frente a BF16, un valor comparable al de una cuantizacion Q4_K_M de llama.cpp (0,0608) pero disenada para el hardware Tensix. Por otro lado, expone el ecosistema de herramientas de Xylolabs (tensix-bfp-gptq, pack_tensix.py, verify_grid.py) para empaquetar y verificar matrices en ttnn, lo que facilita el despliegue en infraestructura Tenstorrent.

El modelo se publica bajo licencia Apache 2.0, heredada del modelo base, y esta pensado para entornos de inferencia sobre NPUs Tensix, no para GPU convencionales. Su adopcion es aun incipiente (202 descargas, 0 likes en el momento de la consulta), lo que refleja un ecosistema emergente pero con documentacion tecnica solida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia llama, segun tags del repo) |
| Parametros totales | 33.118.977.024 (33,1B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion y MLP; resto en bf16; referencia Q4_K_M en llama.cpp |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta bfp4/), con indice model.safetensors.index.json y quant4.json |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-33B es un transformer denso de 33,1 mil millones de parametros, etiquetado en el repositorio como familia llama. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card de esta cuantizacion no documenta el proceso de entrenamiento del modelo base, solo el de cuantizacion.

La innovacion tecnica de esta version es el esquema de cuantizacion block floating point de 4 bits (bfloat4_b) aplicado a las matrices de atencion y MLP, con el resto de pesos en bf16. El repositorio incluye un fichero quant4.json que describe el formato por capa (bfp4 o bfp8) y herramientas para empaquetar matrices en ttnn (pack_tensix.py) y verificar la ida y vuelta de valores (verify_grid.py). La evaluacion de calidad se realizo mediante divergencia KL sobre 16.220 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un resultado de 0,0702 frente a BF16.

## Capacidades

- Generacion de texto en ingles y chino, con soporte de plantilla de chat (apply_chat_template) para conversaciones multi-turno.
- Razonamiento y respuesta a preguntas generales, segun el ejemplo de la model card (capital de Francia).
- Inferencia sobre NPUs Tenstorrent Tensix mediante ttnn, con empaquetado de matrices en bfloat4_b y bfloat8_b.
- Ejecucion tambien en transformers estandar (version 5.22.2 o superior) con dtype bfloat16 y device_map auto.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o thinking mode: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a en y zh segun los metadatos del repositorio.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el modelo esta empaquetado para NPUs Tensix, por lo que encaja en centros de datos o laboratorios que ya operan hardware Tenstorrent y necesitan un modelo de 33B en 22,07 GB empaquetados.
- Generacion de texto en ingles y chino: adecuado para asistentes conversacionales bilingues en estos dos idiomas, usando la plantilla de chat incluida.
- Sustitucion de BF16 en produccion con perdida controlada: la divergencia KL de 0,0702 frente a BF16 permite reemplazar el modelo completo (66,24 GB) por la version BFP4 (22,07 GB) en entornos con restricciones de memoria DRAM en Tensix.
- Prototipado e investigacion en cuantizacion: las herramientas pack_tensix.py y verify_grid.py permiten reproducir el empaquetado y validar la fidelidad de las matrices, util para estudiar block floating point en aceleradores.
- Evaluacion comparativa de formatos: al incluir referencia Q4_K_M (20,051 GB, KL 0,0608), sirve para comparar esquemas de cuantizacion en terminos de tamano y fidelidad.
- Pipelines de inferencia con transformers: la carga en bf16 con device_map auto permite integrar el modelo en flujos existentes basados en la libreria transformers (5.22.2+).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica de calidad documentada es la divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| bfp4/ (BFP4) | 22,070 | 0,0702 |
| Q4_K_M (llama.cpp) | 20,051 | 0,0608 |
| BF16 (referencia) | 66,24 | 0 |

La KL se midio sobre 16.220 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano).

## Requisitos de hardware

- VRAM/DRAM estimada: 22,07 GB empaquetados en BFP4; 66,24 GB en BF16 para el modelo base.
- Hardware objetivo: NPUs Tenstorrent con arquitectura Tensix (tt-metal, ttnn, tt-forge), no GPU convencionales.
- GPU consumer: no aplica como destino principal; la carga en transformers con dtype bfloat16 requiere memoria suficiente para 33,1B parametros (aproximadamente 66 GB en bf16), fuera del alcance de GPUs consumer habituales.
- Despliegue: ttnn para Tensix (open_device, as_tensor, DRAM_MEMORY_CONFIG); transformers 5.22.2+ para carga en bf16; llama.cpp solo como referencia de cuantizacion Q4_K_M, no como formato de este repo.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-Tensix-BFP4 (este) | 33,1B | no disponible | BFP4 + bf16 | Apache 2.0 | Hugging Face, 202 descargas |
| Nanbeige/Nanbeige4.3-33B (base) | 33,1B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Q4_K_M de llama.cpp (referencia) | 33,1B | no disponible | Q4_K_M | Apache 2.0 (heredada) | Formato estandar llama.cpp |

No se dispone de datos de rendimiento de tareas para comparar con modelos alternativos de la misma categoria; la comparacion se limita a tamano, formato y licencia.

## Limitaciones y advertencias

- Modelo especializado en hardware Tenstorrent Tensix; no esta pensado para inferencia en GPU convencionales y su uso en ellas requiere cargar la version bf16 (aproximadamente 66 GB).
- Idiomas limitados a ingles y chino; no se documenta soporte para castellano ni otros idiomas.
- Longitud de contexto no disponible en la informacion proporcionada, lo que impide planificar cargas de contexto largo.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se documentan mitigaciones especificas en esta cuantizacion.
- La cuantizacion BFP4 introduce una divergencia KL de 0,0702 frente a BF16, superior a la de Q4_K_M (0,0608); conviene validar la calidad en la tarea concreta antes de produccion.
- La evaluacion de KL se realizo sobre texto en ingles y coreano, no sobre chino, pese a que el modelo declara soporte de zh.
- Licencia Apache 2.0 heredada del modelo base; el fichero NOTICE lista los cambios. Las herramientas pack_tensix.py y verify_grid.py provienen de tensix-bfp-gptq v0.1.0 bajo la misma licencia.
- Ecosistema emergente: 202 descargas y 0 likes, con documentacion tecnica pero sin benchmarks de tareas publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tensix-BFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix/blob/main/LICENSE
