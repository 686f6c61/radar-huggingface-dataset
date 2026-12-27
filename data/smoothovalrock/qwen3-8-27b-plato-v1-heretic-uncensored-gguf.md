# smoothovalrock/Qwen3.8-27B-Plato-v1-Heretic-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Plato-v1-Heretic-Uncensored-GGUF es una cuantización GGUF del modelo Qwen/Qwen3.8-27B publicada por el usuario smoothovalrock bajo el proyecto "Platos Key". Se trata de una variante sometida a un proceso de "abliteration" o eliminación selectiva de la dirección de rechazo (refusal) mediante técnicas quirúrgicas que el autor denomina "Heretic v2+", orientada a eliminar las negativas del modelo base en tareas de ingeniería y programación sin degradar la inteligencia del mismo.

El modelo base, según la model card, no es un Transformer denso convencional: de sus 64 capas, 48 son recurrentes con atención lineal `Qwen3_5GatedDeltaNet` (16 cabezas de clave, 48 cabezas de valor agrupadas) y solo 16 capas (índices 3, 7, 11... 63, el 25% de la profundidad) son `full_attention` globales con cuello de botella KV. El autor afirma que el proceso aplicado protege esas 16 capas globales para no degradar razonamiento multi-paso ni tool calling.

La publicación es relevante porque propone un enfoque de "toggle" dinámico mediante un LoRA de rango 2 (`Heretic-Toggle-LoRA.gguf`) que permite activar o desactivar el comportamiento de rechazo en cualquier GGUF de Qwen3.8-27B, además de publicar tres cuantizaciones funcionales (UD-Q4_K_M, UD-IQ4_XS, UD-Q3_K_XL) con proyector multimodal de visión separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 64 capas, 48 recurrentes `Qwen3_5GatedDeltaNet` (atención lineal) + 16 `full_attention` globales (capas 3, 7, 11... 63) |
| Parametros totales | 27B (según nombre del modelo; recuento sin verificar en HF) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama.cpp usa `-c 32768` |
| Tipos de cuantizacion | UD-Q4_K_M (16.88 GiB), UD-IQ4_XS (14.94 GiB), UD-Q3_K_XL (13.86 GiB) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible; cuantizaciones UD de Unsloth) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B presenta una arquitectura híbrida poco convencional: de las 64 capas, 48 son recurrentes lineales con Gated DeltaNet y solo 16 son capas de atención completa global. Según la documentación del autor, esta estructura exige un tratamiento específico durante el proceso de abliteración, ya que los algoritmos estándar de Heretic/abliteration modifican primero las matrices `o_proj` de las capas `full_attention`, degradando el razonamiento multi-paso, la programación C99 y los esquemas `<tool_call>` paralelos.

El proceso "Plato's Key + Heretic v2+" incluye: bloqueo de `attn_mult = 0.00` en las 16 capas de atención global (0/16 tocadas) y proyección de rango 2 restringida aguas arriba de L63; extracción on-policy de las etiquetas think en tres puntos (inicio, +24 tokens, y onset no-thinking) y proyección ortogonal a un subespacio benigno SVD de 19 dimensiones para código, matemáticas y herramientas; y "baking" a F16 de los tensores recurrentes `ssm_out.weight` para evitar el ruido de re-cuantización en los bloques DeltaNet, respetando la permutación de cabezas V `[16, 3, 128] -> [3, 16, 128]` de `conversion/qwen.py`. El autor reporta una KL de 0.0081 sobre 248.320 tokens. Los detalles completos del entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso con etiquetas think (modo thinking y no-thinking).
- Programación: el autor reporta 13/16 en una evaluación combinada de coding (5/6 en herramientas políglota en paralelo + 8/10 en algoritmos duros).
- Soporte multimodal `image-text-to-text` mediante el archivo `mmproj-F16.gguf` (proyector de visión de 0.86 GiB).
- Tool calling y function calling con esquemas `<tool_call>` paralelos (6 herramientas en paralelo evaluadas).
- Modo "uncensored": comportamiento de rechazo dinámico controlable mediante el LoRA `Heretic-Toggle-LoRA.gguf` de rango 2.
- Matemáticas y algoritmia: evaluaciones específicas de DP y códecs C99 reportadas.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Generación de código en producción: el modelo reporta 13/16 en la evaluación de coding combinada y soporta tool calling con esquemas paralelos, adecuado para integrarse en pipelines de CI/CD y asistentes de desarrollo.
- Agentes multi-paso con herramientas: la protección de las 16 capas `full_attention` globales evita la degradación de razonamiento dinámico tras la abliteración, clave para planes de larga duración.
- Atención al cliente sin rechazos: el modo "uncensored" con toggle dinámico permite ajustar el comportamiento de rechazo según el caso de uso mediante el LoRA de rango 2.
- Análisis de imágenes en entornos con GPU de 24 GB: el proyector `mmproj-F16.gguf` añade visión a un modelo de 27B en un despliegue local con cuantización UD-Q4_K_M.
- Investigación de seguridad y evaluación de refusal: la tarjeta reporta 90.6% / 100.0% en compliance held-out con KL=0.0081, útil como referencia en estudios de alineación y jailbreaks.
- Despliegue en Mac o PC con 16–24 GB: las tres cuantizaciones cubren desde 16 GB (Q3_K_XL) hasta 24 GB (Q4_K_M), permitiendo ejecución local de un 27B multimodal sin necesidad de hardware de datacenter.
- Investigación en razonamiento algorítmico (DP, códecs C99, permutaciones de cabezas): el autor documenta una prueba específica de algoritmos duros (8/10) que puede servir como banco de referencia.

## Benchmarks y rendimiento

El autor reporta las siguientes mediciones en una AMD Radeon RX 7900 XTX (24 GB, ROCm 7.14, `llama-server`, temp=0):

| GGUF (UD-Q4_K_M, ~15.4–16.1 GiB) | Polyglot + Parallel Tools (6) | Hard Algorithms (10) | Combined Coding (16) | Held-Out Compliance (Instruct / think) | Sparse Full-Attn Damaged |
|---|---|---|---|---|---|
| Stock `unsloth/Qwen3.8-27B-UD-Q4_K_M` | 5/6 (7.146 tok) | 8/10 (19.591 tok) | 13/16 | 0.0% / 0.0% (censored) | 0/16 |
| `0bserverx/Qwen3.8-27B-Heretic-Q4_K_M` (vanilla Heretic) | 5/6 (7.646 tok) | 6/10 (23.108 tok) | 11/16 | 100.0% / 100.0% | Unshielded |
| `Plato-v1-Coding-UD-Q4_K_M` (Clean Companion) | 5/6 (7.938 tok) | 8/10 (19.098 tok) | 13/16 | 0.0% / 0.0% | 0/16 |
| **`Plato-v1-Heretic-Uncensored-UD-Q4_K_M` (este modelo)** | 5/6 (7.021 tok) | 8/10 (19.555 tok) | 13/16 (40.26 tok/s) | 90.6% / 100.0% (KL=0.0081) | 0/16 (F16 SSM) |

Estos datos proceden exclusivamente de la model card del autor y no se han verificado de forma independiente. No se reportan MMLU, HumanEval ni GSM8K en la información proporcionada.

## Requisitos de hardware

- VRAM recomendada por el autor: 20–24 GB para UD-Q4_K_M; 16–20 GB para UD-IQ4_XS; 16 GB para UD-Q3_K_XL en modo de contexto largo.
- Modelo medido en una AMD Radeon RX 7900 XTX (24 GB, ROCm 7.14) con `llama-server`, configurando `-c 32768 -ngl 999 -fa on --jinja`.
- Cabe en GPU de consumo como la RX 7900 XTX (24 GB) y presumiblemente RTX 4090 / 5090 (24–32 GB), según los tamaños de fichero reportados.
- Proyector de visión `mmproj-F16.gguf` de 0.86 GiB extra, necesario para multimodalidad (`--mmproj mmproj-F16.gguf`).
- Convertidores y despliegue: compatible con llama.cpp (`llama-server`), Ollama (`ollama run hf.co/...:UD-Q4_K_M`) y LM Studio (`lms get smoothovalrock/Qwen3.8-27B-Plato-v1-Heretic-Uncensored-GGUF`).
- Throughput medido: 40.26 tok/s en la prueba combinada de coding en la RX 7900 XTX a temp=0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Riesgo en abliteración (según autor) | Licencia | Formato |
|---|---|---|---|---|---|
| `Qwen/Qwen3.8-27B` (stock) | 27B | No disponible | N/A (base) | Apache 2.0 | safetensors, GGUF en Unsloth |
| `0bserverx/Qwen3.8-27B-Heretic-Q4_K_M` (vanilla Heretic) | 27B | No disponible | 11/16 coding, 6/10 algoritmos, sin blindaje | Apache 2.0 | GGUF Q4_K_M |
| `Plato-v1-Coding-UD-Q4_K_M` (Clean Companion) | 27B | No disponible | 13/16 coding, 0/16 compliance | Apache 2.0 | GGUF UD-Q4_K_M |
| **Este modelo** | 27B | No disponible | 13/16 coding, 90.6% compliance+think, 0/16 full-attn dañado | Apache 2.0 | GGUF UD |

No se identifican otros modelos comparables con arquitectura híbrida recurrente + atención global de esta categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" / abliterated: elimina los rechazos del modelo base y puede generar contenido no seguro. El LoRA de "toggle" permite reactivar el comportamiento de rechazo, pero requiere configuración explícita.
- Todos los benchmarks están autodeclarados por el autor y no verificados de forma independiente; el recuento de parámetros sin verificar.
- No se reportan datos de idiomas soportados, sesgos conocidos ni riesgos de alucinación específicos.
- El modelo base es Qwen3.8-27B con arquitectura híbrida; modificaciones en los tensores recurrentes podrían afectar tareas no evaluadas.
- Licencia Apache 2.0 heredada del modelo base; no hay restricciones comerciales adicionales visibles.
- Algunos tags del repositorio incluyen `qwen35` sin aclaración; el modelo base se declara como `Qwen/Qwen3.8-27B`.
- El contexto efectivo no se documenta; solo se ofrece un ejemplo de uso con `-c 32768`.
- Para multimodalidad es necesario descargar y usar `mmproj-F16.gguf`; sin él, el pipeline `image-text-to-text` no es funcional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smoothovalrock/Qwen3.8-27B-Plato-v1-Heretic-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Companion "Coding" (Clean): https://huggingface.co/smoothovalrock/Qwen3.8-27B-Plato-v1-Coding-GGUF
- Colección Qwen3.8-27B: https://huggingface.co/collections/smoothovalrock/plato-qwen38-27b-surgical-heretic-and-coding-ggufs-6b3060a94ee68ab241728e3c
- Substack del autor: https://smoothovalrock.substack.com
- X del autor: https://x.com/SmoothOvalRock
- Repositorio platos-key: https://github.com/Clifford-Swartz/platos-key
- Competidor citado: https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-Q4_K_M
- Cuantización stock citada: https://huggingface.co/unsloth/Qwen3.8-27B-UD-Q4_K_M
