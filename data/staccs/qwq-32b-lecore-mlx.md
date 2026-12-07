# staccs/QwQ-32B-lecore-mlx

## Resumen

QwQ-32B-lecore-mlx es una cuantizacion de precision mixta del modelo Qwen/QwQ-32B, un transformer denso de 32.763.876.352 parametros desarrollado originalmente por el equipo Qwen. Esta version la publica el usuario staccs bajo el paraguas de su ecosistema "leCore Unicron" y esta empaquetada en formato MLX para su ejecucion en Apple Silicon. El objetivo es claro: reducir un modelo de razonamiento de 32B a unos 12,99 GB de pesos manteniendo un comportamiento aceptable, de modo que quepa en Macs con memoria unificada de gama alta.

La particularidad tecnica es que el ancho de bits no es uniforme: cada tensor lineal recibe 2, 3 o 4 bits segun una medicion de dano (divergencia KL frente a fp16) por byte ahorrado. El resultado es una mezcla con 157 tensores a 2 bits, 218 a 3 bits y 73 a 4 bits, con embeddings a 4 bits y lm_head a 6 bits, todo con group size 64. El repo ocupa 16 GB e incluye, ademas de los pesos, unos "circuitos" Qwencoin/Leanify que el autor describe como verificables in-weight.

Es relevante ahora porque QwQ-32B es una referencia abierta para razonamiento de tipo thinking, y las cuantizaciones agresivas por debajo de 4 bits son escasas y dificiles de evaluar. Esta ficha recoge los datos medidos por el autor (perplejidad y un subconjunto de MMLU) y advierte de que no hay benchmarks exhaustivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (qwen2), cuantizacion de precision mixta MLX |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso fija max-kv-size 8192) |
| Tipos de cuantizacion | MLX affine, group size 64; mezcla 2/3/4 bits en lineales (157/218/73 tensores), embeddings 4 bits, lm_head 6 bits; 3,172 bpw efectivos |
| Idiomas soportados | en (segun la model card) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (MLX), 3 shards |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/QwQ-32B: un transformer denso de tipo qwen2 con 32.763.876.352 parametros, orientado a razonamiento con modo thinking. Esta publicacion no reentrena ni modifica los pesos base: el autor afirma "0 base bits modified" y que solo se realizo cuantizacion. Por tanto, no hay datos nuevos de entrenamiento, RLHF ni DPO en esta ficha; cualquier informacion de ese tipo corresponde al modelo original de Qwen.

La innovacion esta en el proceso de cuantizacion. Cada tensor lineal del decoder se cuantizo por separado a 2, 3 y 4 bits y se midio el dano como KL(fp16 || cuantizado) sobre las distribuciones de siguiente token, usando una mezcla de calibracion de 3066 tokens de entrenamiento de WikiText-2, 1022 tokens de codigo Python y una sonda estructurada propia (prosa, codigo, SQL, markdown). Despues se asignaron bits de forma codiciosa: se parte de 4 bits en todo y se aplica repetidamente la degradacion con menor dano medido por byte ahorrado hasta encajar en el presupuesto de tamano. La conversion se hizo con `mlx_lm.convert` y un `quant_predicate` por capa. El repo incluye ademas shards de "circuitos" Qwencoin (SHA-256 y QWork/1) y Leanify/1 con warrants en Lean 4, cuya funcion real no esta documentada tecnicamente en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento multi-paso en modo thinking (heredado de QwQ-32B), con etiquetas think en la plantilla de chat.
- Resolucion de problemas de matematicas y logica, segun el perfil del modelo base.
- Generacion y comprension de codigo, con perplejidad medida sobre codigo Python (4,7021 en el slice de evaluacion).
- Conversacion multi-turno mediante la plantilla `chat_template.jinja` incluida.
- Inferencia local en Apple Silicon con `mlx-lm`, incluida generacion por linea de comandos.
- Servido como API compatible con OpenAI `/v1` mediante el wrapper `qwencoin` del autor, o con vLLM sobre los safetensors.
- Capacidades de tool calling y function calling: no confirmadas en la informacion proporcionada para esta build.
- Capacidades de vision o audio: no disponibles; el modelo base es solo texto.
- Multilingue: la model card declara solo ingles; no se confirma soporte de otros idiomas en esta build.

## Casos de uso

- Razonamiento local en Mac: un desarrollador con un Mac de 36 GB o mas puede ejecutar un modelo de 32B en modo thinking sin conexion, usando `mlx_lm.generate` con los pesos de 12,99 GB y subiendo el limite de memoria wired del GPU.
- Prototipado de agentes de razonamiento: la ventana de contexto configurable (el ejemplo usa 8192 tokens de KV) permite cadenas de pensamiento largas en local antes de mover la carga a produccion.
- Asistencia de codigo en el portatil: la perplejidad sobre codigo Python (4,7021 frente a 3,4185 en bf16) sugiere que sigue siendo util para autocompletado y explicacion de codigo, aunque con degradacion medible.
- Evaluacion de tecnicas de cuantizacion: el repo documenta el metodo de asignacion de bits y las mediciones, por lo que sirve como caso de estudio reproducible para investigadores que comparan precision mixta frente a cuantizacion uniforme.
- Servido de API interna: los safetensors se pueden cargar con `vllm serve` para exponer un endpoint compatible con OpenAI en un entorno controlado, con un minimo declarado de 18 GiB de RAM/VRAM.
- Educacion y divulgacion: el espacio "circuit inspector" y los comandos `qwencoin doctor` permiten inspeccionar y verificar los circuitos incluidos, util para talleres sobre integridad de pesos.
- Chat conversacional de bajo coste: el despliegue alojado en aichat.fyi permite probar el modelo sin instalar nada, adecuado para demos rapidas.

## Benchmarks y rendimiento

Datos medidos por el autor sobre los pesos enviados, dequantizados a bf16 en GPU. La perplejidad se calculo sobre WikiText-2 test (32704 tokens) y un slice distinto de codigo Python (8176 tokens), secuencia 512.

| Modelo | Tamano (GB) | bpw | WikiText-2 ppl | Python-code ppl |
|---|---|---|---|---|
| Referencia bf16 | – | 16 | 7,6332 | 3,4185 |
| Este repo (leCore Unicron mix) | 12,99 | 3,172 | 12,9810 | 4,7021 |
| MLX 3-bit estandar, group 64 | 14,34 | 3,500 | 11,3413 | 4,3705 |

Benchmarks de tareas (lm-eval-harness 0.4.9, sobre los pesos enviados dequantizados a bf16):

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 77,2% | no disponible | no disponible |

Advertencias del propio autor: MMLU se midio sobre las 10 primeras preguntas de cada una de las 57 materias y GSM8K sobre los 100 primeros problemas, por lo que hay un ruido de muestreo de aproximadamente ±2 a 4 puntos. No se ejecutaron otros benchmarks de tareas posteriores. La mezcla de precision mixta obtiene peor perplejidad que el 3-bit uniforme (12,98 frente a 11,34 en WikiText-2) pese a ocupar menos (12,99 frente a 14,34 GB), lo que conviene tener en cuenta al elegir variante.

## Requisitos de hardware

- VRAM/RAM estimada: el autor declara un minimo de 18 GiB+ para los safetensors; los pesos ocupan 12,99 GB y el repo completo 16 GB.
- Apple Silicon: requiere `mlx-lm`; en un Mac de 36 GB puede ser necesario elevar el limite de memoria wired del GPU (`sudo sysctl iogpu.wired_limit_mb=30000`).
- GPU NVIDIA: los safetensors pueden servirse con vLLM o SGLang; con 18 GiB o mas de VRAM, una RTX 4090 (24 GB) o A100/H100 de 40/80 GB son opciones razonables, aunque no hay mediciones de latencia ni throughput en la informacion disponible.
- Consumer GPU: cabe en GPUs de 24 GB si se sirve en bf16 tras dequantizar; en el Mac el formato nativo MLX evita ese paso.
- Opciones de despliegue: `mlx-lm` (nativo), `vllm serve` sobre safetensors, el wrapper `qwencoin run` (con API OpenAI `/v1`), y la variante GGUF del mismo autor para llama.cpp.
- Latencia y throughput: no disponibles; no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| QwQ-32B-lecore-mlx (este repo) | 32,76B | no disponible | MLX safetensors, 3,172 bpw | Apache 2.0 | 12,99 GB, MMLU 77,2% en subconjunto |
| Qwen/QwQ-32B (base) | 32,76B | no disponible | safetensors bf16 | Apache 2.0 | Referencia de calidad; perplejidad WikiText-2 7,63 |
| QwQ-32B-lecore-GGUF (mismo autor) | 32,76B | no disponible | GGUF (llama.cpp) | Apache 2.0 | 32,96 GB, para ecosistema llama.cpp |
| MLX 3-bit estandar de QwQ-32B | 32,76B | no disponible | MLX safetensors, 3,5 bpw | Apache 2.0 | 14,34 GB, mejor perplejidad que este mix |

No se dispone de datos de benchmarks comparables de otras cuantizaciones de QwQ-32B en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2-4 bits degrada la calidad de forma medible: la perplejidad en WikiText-2 sube de 7,63 (bf16) a 12,98, y la de codigo Python de 3,42 a 4,70.
- La mezcla de precision mixta rinde peor en perplejidad que el 3-bit uniforme del mismo ecosistema, pese a ocupar menos espacio; no es una mejora gratuita.
- El unico benchmark de tarea publicado es un subconjunto de MMLU (10 preguntas por materia), con ruido de ±2 a 4 puntos; no hay HumanEval, GSM8K ni evaluaciones de razonamiento completas.
- La model card declara solo ingles; el rendimiento en castellano no esta verificado y podria degradarse mas que en ingles.
- Riesgo de alucinacion y de cadenas de razonamiento erroneas inherente al modelo base, no evaluado en esta build.
- Sesgos del modelo base no auditados en esta publicacion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre los "circuitos" Qwencoin/Leanify incluidos; su proposito y seguridad no estan documentados tecnicamente.
- El minimo de 18 GiB y la necesidad de ajustar el limite de memoria wired en macOS pueden complicar el despliegue en equipos de 32 GB.
- El repo tiene muy poca traccion (35 descargas, 1 like) y fue creado en octubre de 2026; no hay validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/QwQ-32B-lecore-mlx
- Modelo base: https://huggingface.co/Qwen/QwQ-32B
- Licencia del modelo base: https://huggingface.co/Qwen/QwQ-32B/blob/main/LICENSE
- Variante GGUF: https://huggingface.co/staccs/QwQ-32B-lecore-GGUF
- Variante gated-HRR: https://huggingface.co/staccs/QwQ-32B-lecore-hrr
- Coleccion Qwencoin Universal Models: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Coleccion Leanify: https://huggingface.co/collections/staccs/leanify-6b14afe133d79537dcc10c04
- Kernel Leanify-1: https://huggingface.co/staccs/Leanify-1-Kernel
- Space verificador de circuitos: https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Chat alojado: https://aichat.fyi/?model=staccs/QwQ-32B-lecore-mlx
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/QwQ-32B-lecore-mlx
