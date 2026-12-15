# tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ3_M-2.00GB

## Resumen

Qwen3-4B-Instruct-2507-JEH-IQ3_M-2.00GB es una cuantización GGUF de tipo importance-matrix (imatrix) del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por JE Horizon LLC bajo el usuario tjarvis91. El objetivo es permitir la ejecución del modelo base de 4.022.468.096 parámetros en una GPU de 8 GB de VRAM, reduciendo el fichero de pesos de 8,05 GB en FP16 a 2,00 GB (una reducción de 4,02×) mediante cuantización IQ3_M.

La cuantización emplea una mezcla mixta de tipos: Q6_K para los pesos de valor de atención y Q5_K para los pesos de clave de atención en las capas 0–13 y 26–35, calibrada con una matriz de importancia de 24 ventanas de 512 tokens cada una. El autor reporta una perplejidad de 11,9437 frente a 11,2169 del modelo original en FP16 (+6,48 %) sobre un extracto fijo de WikiText-2 raw, y una velocidad mediana de generación de 82,4 tokens/s en una RTX 5050.

Es relevante ahora porque demuestra que un modelo de 4B con contexto de 16.384 tokens puede desplegarse íntegramente en GPUs de consumo de 8 GB (el autor midió un pico de 4.350 MiB de VRAM total en placa, con 2.304 MiB dedicados al búfer KV), sin necesidad de hardware de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-4B-Instruct-2507; cuantización GGUF IQ3_M) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 16.384 tokens (configuración de ejecución reportada por el autor) |
| Tipos de cuantizacion | IQ3_M (mezcla: Q6_K para value weights y Q5_K para key weights en capas 0–13 y 26–35) |
| Idiomas soportados | Inglés (según la model card y los tags del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero único, 2.003.445.248 bytes) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base Qwen/Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.022 millones de parámetros. Esta publicación no entrena un modelo nuevo: convierte los pesos originales a GGUF en FP16 y aplica cuantización con `llama-quantize` usando una matriz de importancia guardada (`llama-imatrix`) calibrada con 24 ventanas de 512 tokens. La mezcla IQ3_M asigna Q6_K a los pesos de valor de atención y Q5_K a los pesos de clave de atención en las capas 0–13 y 26–35, preservando mayor precisión en esas proyecciones.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición de su dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta cuantización no los detalla. El autor indica que las mediciones se realizaron con `llama.cpp` build 12974 (72a780e6a) y que la verificación del artefacto se ancla a la revisión `9372c7844c4dce819266a52653db0c3c9b17d81a` con SHA-256 `783541c1a43dc87f898594de985257b68ba1563222d46a86bcf0cd6c221adbc3`.

## Capacidades

- Generación de texto conversacional en inglés, con soporte para modo conversacional (`-cnv`) y desactivación del modo razonamiento mediante `--reasoning off`.
- Razonamiento matemático, generación de código y respuestas factuales: el autor reporta 10/10 aciertos en diez prompts de prueba de matemáticas, código y hechos.
- Capacidad de contexto largo: hasta 16.384 tokens con flash attention y claves/valores en F16; una petición separada prefilló 15.872 tokens de prompt y generó 16 tokens a 50,8 tokens/s.
- Compatibilidad con `llama.cpp` y con endpoints compatibles (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking activado en esta cuantización.

## Casos de uso

- Asistentes conversacionales locales en equipos con GPU de 8 GB: el modelo cabe íntegramente en una RTX 5050 con 16.384 tokens de contexto y un pico de 4.350 MiB de VRAM, lo que permite desplegar un chatbot en estaciones de trabajo de consumo sin servicios en la nube.
- Procesamiento de documentos largos en local: la ventana de 16.384 tokens admite resumir o extraer información de artículos, contratos o informes extensos en una sola pasada, con un prefill medido de 15.872 tokens a 50,8 tokens/s.
- Generación de código asistida en entornos sin conexión: el modelo base Qwen3-4B-Instruct-2507 está orientado a instrucciones y el autor verificó respuestas correctas en prompts de código; es adecuado para autocompletado y explicación de fragmentos en IDE locales.
- Apoyo a tareas matemáticas y de razonamiento breve: los diez prompts de prueba de matemáticas, código y hechos obtuvieron 10/10 aciertos, lo que lo hace útil para resolución de problemas de aritmética y lógica de complejidad moderada.
- Integración en pipelines de CI/CD o scripts de automatización mediante `llama-cli` o servidores compatibles con la API de endpoints, aprovechando el formato GGUF de fichero único y la verificación por SHA-256.
- Evaluación e investigación de técnicas de cuantización: al publicar la receta exacta (imatrix de 24 ventanas de 512 tokens, mezcla Q6_K/Q5_K por capas) y las métricas de perplejidad, sirve como referencia reproducible para comparar estrategias de cuantización en modelos de 4B.
- Despliegue en portátiles y edge con 8 GB de VRAM: el bajo consumo de memoria (2.304 MiB de búfer KV y 3.801 MiB libres en el pico medido) permite ejecutar el modelo junto con otras cargas en la misma GPU.

## Benchmarks y rendimiento

| Metrica | Original (FP16) | Esta cuantizacion | Cambio |
|---|---:|---:|---:|
| Tamano del fichero de pesos (GB decimales) | 8,05 (16 bits) | 2,00 | 4,02× menor |
| Perplejidad (WikiText-2 raw, 8 ventanas de 512 tokens) | 11,2169 | 11,9437 | +6,48 % |
| Aciertos en 10 prompts de prueba (matematicas, codigo, hechos) | no disponible | 10/10 | no disponible |
| Velocidad mediana de generacion (RTX 5050) | no disponible | 82,4 tokens/s | no disponible |
| Prefill de 15.872 tokens + 16 tokens generados | no disponible | 50,8 tokens/s | no disponible |
| VRAM total en placa en el pico (RTX 5050, 16.384 tokens, FA, F16 KV) | no disponible | 4.350 MiB de 8.151 MiB | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que las cifras corresponden a mediciones de JE Horizon en el equipo indicado y que la muestra de prompts cortos no establece precisión en otras tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,00 GB de pesos en disco; en la RTX 5050 el pico medido fue de 4.350 MiB de VRAM total en placa con 16.384 tokens de contexto, flash attention y KV en F16, de los cuales 2.304 MiB corresponden al búfer KV.
- GPU recomendadas: RTX 5050 (medida por el autor); cualquier GPU con 8 GB o más de VRAM debería poder cargar todas las capas con `-ngl 999`.
- Cabe en GPU de consumo: sí, en GPUs de 8 GB como la RTX 5050; el tag `8gb-vram` está incluido explícitamente.
- Opciones de despliegue: `llama.cpp` (build 12974 o posterior, usado en las mediciones), `llama-cli` con `-ngl 999 -c 16384 -fa on -ctk f16 -ctv f16 --reasoning off -cnv`, y endpoints compatibles (tag `endpoints_compatible`). No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: mediana de 82,4 tokens/s en diez prompts cortos en RTX 5050; 50,8 tokens/s en una petición con prefill de 15.872 tokens y generación de 16 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad / rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Qwen3-4B-Instruct-2507-JEH-IQ3_M-2.00GB (esta ficha) | 4.022.468.096 | 16.384 tokens (config. de ejecución) | PPL 11,9437 (+6,48 % vs FP16); 82,4 tokens/s en RTX 5050 | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3-4B-Instruct-2507 (FP16 original) | 4.022.468.096 | no disponible en esta ficha | PPL 11,2169; fichero de 8,05 GB | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507-JEH-IQ4_XS-2.27GB (misma familia) | no disponible | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face (enlace en la model card) |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otros autores de la misma categoría (modelos de ~4B cuantizados a ~2 GB).

## Limitaciones y advertencias

- La cuantización IQ3_M introduce una degradación medible: la perplejidad aumenta un 6,48 % frente al modelo en FP16 (11,9437 frente a 11,2169) en el extracto evaluado de WikiText-2 raw.
- La evaluación se basa en una muestra pequeña: diez prompts cortos de matemáticas, código y hechos, y ocho ventanas de 512 tokens para la perplejidad; el propio autor advierte que no establece precisión en otras tareas.
- Idiomas soportados limitados al inglés según la model card y los tags del Hub; no se documenta soporte multilingüe.
- Riesgo de alucinación inherente a modelos de 4B cuantizados a 3 bits; no se han publicado evaluaciones de factualidad más allá de los diez prompts de prueba.
- La reproducibilidad de las cifras requiere los mismos prompts, entradas de calibración y ajustes de ejecución (build 12974 de `llama.cpp`, `-fa on`, `-ctk f16`, `-ctv f16`).
- Licencia Apache 2.0 heredada del modelo base; el uso comercial está permitido siempre que se conserve el aviso de licencia incluido en `LICENSE`.
- El modelo base está orientado a instrucciones y el modo razonamiento se desactiva en la receta de ejecución recomendada (`--reasoning off`); no se documentan capacidades de tool calling ni de agentes.
- La fecha de creación del repositorio (2026-12-12) y la revisión anclada deben verificarse antes de usar el artefacto en producción; se recomienda comprobar el SHA-256 indicado.

## Enlaces

- Hugging Face: https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ3_M-2.00GB
- Revisión anclada: https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ3_M-2.00GB/tree/9372c7844c4dce819266a52653db0c3c9b17d81a
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Cuantización alternativa IQ4_XS: https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ4_XS-2.27GB
- Índice de investigación JE Horizon: https://github.com/jarvist0254/research
- Comunidad (Discord): https://discord.gg/PtuHZDv5ju
