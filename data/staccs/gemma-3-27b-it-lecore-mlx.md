# staccs/gemma-3-27b-it-lecore-mlx

## Resumen

`gemma-3-27b-it-lecore-mlx` es una cuantizacion mixta en formato MLX del modelo `google/gemma-3-27b-it`, publicada por el usuario staccs bajo el marco de herramientas leCore. No es un modelo nuevo ni reentrenado: se parte de los pesos originales de Gemma 3 27B Instruct (tomados del espejo publico `unsloth/gemma-3-27b-it`) y se aplica unicamente cuantizacion, con la particularidad de que el ancho de bits de cada capa lineal se elige por medicion individual en lugar de aplicar un unico esquema uniforme.

La innovacion principal es el metodo de asignacion de bits: cada tensor lineal del decodificador se cuantiza de forma aislada a 2, 3 y 4 bits, se mide el dano como divergencia KL frente a la distribucion fp16 sobre un conjunto de calibracion (WikiText-2 train, codigo Python y sondas estructuradas), y despues se asignan bits de forma codiciosa priorizando la rebaja con menor dano por byte ahorrado. El resultado es un histograma de capas muy desigual (57 tensores a 2 bits, 271 a 3 bits, 106 a 4 bits), con embeddings a 4 bits y `lm_head` a 6 bits.

El modelo resultante ocupa unos 11,79 GB de pesos y esta pensado para ejecutarse en Apple Silicon mediante `mlx-lm`. Es relevante para quienes quieran servir Gemma 3 27B en hardware de consumo con memoria unificada, a costa de perder la torre de vision (el export es solo texto) y de asumir una licencia Gemma con sus restricciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text), cuantizacion mixta MLX |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso emplea `--max-kv-size 8192`) |
| Tipos de cuantizacion | Mixta por tensor: 2, 3 y 4 bits en lineales (grupo 64), embeddings 4 bits, `lm_head` 6 bits; media 3,491 bpw |
| Idiomas soportados | Ingles (segun la model card); el modelo base Gemma 3 es multilingue, pero esta ficha no documenta otros idiomas |
| Licencia | Gemma Terms of Use (con Prohibited Use Policy) |
| Formato de pesos | safetensors (3 shards, ~11,79 GB), libreria `mlx` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 3 27B Instruct: un transformer decoder-only de Google con 27.009.346.304 parametros. Sobre esta base no hay reentrenamiento ni ajuste fino: la model card indica explicitamente que solo se realizo cuantizacion. El pipeline de entrenamiento original de Gemma 3 (datos, RLHF, etc.) no se detalla en la informacion disponible.

La contribucion tecnica de este export es el esquema de cuantizacion. Para cada tensor lineal del decodificador se mide el dano a 2, 3 y 4 bits mediante divergencia KL sobre un mix de calibracion de 3066 tokens de WikiText-2 train, 1022 tokens de codigo Python y sondas estructuradas (prosa, codigo, SQL, markdown). La asignacion de bits es codiciosa: se parte de 4 bits en todas las capas y se aplican rebajas sucesivas minimizando el dano por byte ahorrado hasta encajar en el presupuesto de tamano. La conversion se hizo con `mlx_lm.convert` y un `quant_predicate` por capa. El repo incluye ademas shards laterales de "circuitos" (`model-qwencoin-circuits.safetensors` y `model-leanify-circuits.safetensors`) asociados al ecosistema Qwencoin/Leanify, cuyo papel funcional no se detalla en la informacion disponible.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a instrucciones heredados de Gemma 3 27B Instruct.
- Generacion de codigo, incluyendo Python, SQL y markdown (se emplearon en la calibracion y se midio perplejidad especifica de codigo).
- Matematicas y razonamiento de varios pasos (evaluado con GSM8K en la model card).
- Capacidades multilingues del modelo base: no documentadas en este export, que declara solo ingles.
- Vision: no disponible; la torre de vision fue eliminada en este export (texto unicamente).
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes: no documentado en la informacion disponible.
- Etiquetas think: no documentadas en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: con ~11,79 GB de pesos, el modelo cabe en equipos Apple Silicon de 32-36 GB de memoria unificada y permite conversaciones multi-turno sin conexion, usando `mlx_lm.generate` con `--max-kv-size` ajustado a la ventana deseada.
- Generacion de codigo en estaciones de trabajo: la perplejidad medida sobre codigo Python (5,4731 frente a 4,9757 en bf16) sugiere degradacion moderada, adecuada para autocompletado y generacion de scripts en local sin GPU dedicada.
- Prototipado rapido de aplicaciones LLM: al exponerse mediante `mlx-lm`, sirve para validar prompts, plantillas de chat y flujos antes de migrar a un despliegue mayor.
- Evaluacion de tecnicas de cuantizacion: el repo documenta histograma de bits, bpw y perplejidad, por lo que es util como referencia reproducible para comparar esquemas mixtos frente a cuantizacion uniforme.
- Servicio de inferencia en entornos con restricciones de memoria: el tamano reducido permite desplegar un modelo de 27B donde un bf16 (~54 GB) no cabria, por ejemplo en una sola GPU de 24-32 GB o en memoria unificada.
- Tareas de procesamiento de texto por lotes (resumen, extraccion, clasificacion): el modelo mantiene MMLU cercano al esquema de 3 bits uniforme (75,1% frente a 75,3%) y puede ejecutarse en pipelines locales sin dependencia de API.
- Educacion e investigacion: permite estudiar el impacto de la precision mixta por capa en un modelo abierto de 27B con licencia Gemma.

## Benchmarks y rendimiento

Resultados reportados en la model card, medidos sobre los pesos enviados desquantizados a bf16 en GPU. MMLU 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias; GSM8K 5-shot sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, con ruido de muestreo estimado de ±2-4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 75,1% | 89,0% | 89,0% |
| 3-bit affine uniforme, grupo 64 (simulado) | 75,3% | 68,0% | 74,0% |

Perplejidad en held-out (WikiText-2 test y un slice distinto de codigo Python, secuencia 512):

| Modelo | Tamano (GB) | bpw | WikiText-2 ppl (32704 tok) | Python-code ppl (8176 tok) |
|---|---|---|---|---|
| Referencia bf16 | – | 16 | 10,7867 | 4,9757 |
| Este repo (leCore Unicron mix) | 11,79 | 3,491 | 12,5122 | 5,4731 |
| MLX 3-bit uniforme, grupo 64 | 11,82 | 3,500 | 13,1617 | 5,5558 |

## Requisitos de hardware

- VRAM/RAM estimada: ~11,79 GB de pesos; la model card indica un minimo de 17 GB de RAM/VRAM para servir safetensors con vLLM/SGLang/Transformers.
- Apple Silicon: en un Mac de 36 GB puede ser necesario elevar el limite de memoria cableada de la GPU (`sudo sysctl iogpu.wired_limit_mb=30000`).
- GPU dedicadas: el formato MLX esta orientado a Apple Silicon; para CUDA se ofrece el repo GGUF hermano (`gemma-3-27b-it-lecore-GGUF`, 28,23 GB) o la ruta safetensors con vLLM.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas con cuantizacion adecuada; en Apple Silicon, en equipos de 32 GB en adelante.
- Opciones de despliegue: `mlx-lm` (nativo), `vllm serve` sobre safetensors, `SGLang`, `Transformers`, y `uvx qwencoin run` segun la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-27b-it-lecore-mlx (este) | 27,0B | no disponible | MMLU 75,1%; GSM8K 89,0%; WikiText-2 ppl 12,51 | Gemma Terms | MLX, safetensors |
| gemma-3-27b-it-lecore-GGUF | 27,0B | no disponible | no disponible | Gemma Terms | GGUF, 28,23 GB |
| google/gemma-3-27b-it (bf16) | 27,0B | no disponible | WikiText-2 ppl 10,79 (referencia) | Gemma Terms | safetensors bf16 (~54 GB) |
| MLX 3-bit uniforme (simulado) | 27,0B | no disponible | MMLU 75,3%; GSM8K 68,0%; WikiText-2 ppl 13,16 | Gemma Terms | referencia de comparacion |

## Limitaciones y advertencias

- Alucinacion: como cualquier LLM, puede generar contenido factualmente incorrecto; la cuantizacion agresiva (57 tensores a 2 bits) puede incrementar la degradacion en tareas sensibles.
- Perdida de vision: la torre de vision fue eliminada; el modelo es exclusivamente de texto pese a que el base Gemma 3 27B es multimodal.
- Idiomas: la model card declara solo ingles; el soporte multilingue del base no esta verificado en este export.
- Contexto: la longitud de contexto no se documenta; el ejemplo de uso limita la KV cache a 8192 tokens, lo que sugiere precaucion con ventanas largas.
- Benchmarks limitados: MMLU y GSM8K se calcularon sobre subconjuntos pequenos (±2-4 puntos de ruido) y no se ejecutaron benchmarks de tareas downstream; la perplejidad de contexto corto no predice del todo la calidad.
- Licencia: sujeta a Gemma Terms of Use y Prohibited Use Policy; revisar restricciones antes de uso comercial o redistribucion.
- Ecosistema Qwencoin/Leanify: los shards laterales de "circuitos" y las referencias a Qwencoin no tienen documentacion funcional en la informacion disponible; conviene tratarlos con cautela en produccion.
- Madurez: 38 descargas y 0 likes en el momento de la consulta; es un artefacto de nicho sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/gemma-3-27b-it-lecore-mlx
- Modelo base: https://huggingface.co/google/gemma-3-27b-it
- Espejo de pesos usado: https://huggingface.co/unsloth/gemma-3-27b-it
- Variante GGUF: https://huggingface.co/staccs/gemma-3-27b-it-lecore-GGUF
- Variante HRR: https://huggingface.co/staccs/gemma-3-27b-it-lecore-hrr
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Chat alojado: https://aichat.fyi/?model=staccs/gemma-3-27b-it-lecore-mlx
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/gemma-3-27b-it-lecore-mlx
- Script de ejecucion: https://aichat.fyi/run.sh
