# xiaobaiyuan666/Qwen3-4B-Instruct-2507-Uncensored-GGUF-Q6_K

## Resumen

XBY · Qwen3-4B-Instruct-2507 Uncensored GGUF Q6_K es una cuantización en formato GGUF de un fine-tuning sin censura ("uncensored") del Qwen3-4B-Instruct-2507, publicado por el usuario xiaobaiyuan666 (XBY). El modelo deriva de su versión MLX de 8 bits, que fue desconvertida a F16 y posteriormente recuantizada a Q6_K para su uso directo con llama.cpp. Tiene 4.022.468.096 parámetros y ocupa unos 3,3 GB en disco, lo que lo hace apto para ejecución local en equipos de consumo.

La propuesta del autor es ofrecer una alternativa local con menos rechazos a peticiones que los modelos instruct estándar. No obstante, el propio autor advierte de que la etiqueta "Uncensored" es solo el nombre de la serie y que las respuestas todavía pueden contener rechazos. El proyecto incluye una pequeña batería de benchmarks propios (no comparables con benchmarks estándar como MMLU o HumanEval) y mediciones de rendimiento en un Apple M5 Max.

Es relevante como ejemplo de la cadena habitual de redistribución de un modelo abierto: Qwen3-4B-Instruct-2507 original → conversión MLX 8-bit → fine-tuning "uncensored" → deconversión a F16 → cuantización GGUF Q6_K. La doble cuantización puede introducir degradaciones adicionales en la calidad de salida, algo que el autor reconoce explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decodificador Qwen3); detalles internos no disponibles |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha del modelo; la configuración de ejemplo usa 4096 tokens |
| Tipos de cuantizacion | GGUF Q6_K (recuantizado desde MLX 8-bit vía F16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único `Qwen3-4B-Instruct-2507-Uncensored-Q6_K.gguf`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Instruct-2507, un transformer decodificador de 4 000 millones de parámetros de la familia Qwen3. Sobre esa base, XBY realizó un ajuste "uncensored" cuyo procedimiento de entrenamiento no está documentado en la ficha. El checkpoint GGUF se ha obtenido a partir de la versión MLX 8-bit del autor: se desconvertió a F16 y después se recuantizó a Q6_K.

El autor advierte de que la conversión intermedia a F16 conserva el error de cuantización original y que la segunda cuantización puede modificar las respuestas generadas. No hay información pública sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en esta variante.

## Capacidades

- Generación de texto conversacional e instrucciones generales en inglés (sin confirmar otros idiomas).
- Razonamiento y código: el autor prueba tareas de reparación de funciones Python, con resultados muy limitados (1/9 reparaciones estrictas en su benchmark).
- Recuperación en contexto largo: prueba de búsqueda de una aguja en 7 034 tokens con resultado 1/1 según el autor.
- Pensamiento explícito desactivable: el autor recomienda usar `--reasoning off` y `--reasoning-format none` en la configuración de ejemplo, lo que indica que el modelo puede emitir etiquetas think si se permite.
- Soporte de tool calling y function calling: no documentado explícitamente en la ficha, aunque el tag `endpoints_compatible` y el uso de `--jinja` con llama-server sugieren compatibilidad con plantillas de chat estructuradas.
- Uso como servidor HTTP local vía llama-server con soporte multi-stream (el autor reporta 70,78 tokens/s con dos streams).

## Casos de uso

- Asistente conversacional local en equipos Apple Silicon: con 3,3 GB, el GGUF Q6_K cabe residente en memoria y el autor reporta 51,2 tokens/s extremo a extremo en un M5 Max con primera token en 118,2 ms. Adecuado para usar como copiloto de escritura offline.
- Experimentación con modelos sin censura en entornos controlados: para investigadores que quieren estudiar comportamiento de rechazo o jugabilidad adversarial de prompts sin depender de APIs externas.
- Búsqueda y resumen de documentos largos moderados: la prueba de aguja en 7 034 tokens es favorable; útil para resumir contratos, actas o documentación técnica dentro de ventanas de pocos miles de tokens.
- Prototipado de agentes con llama-server: la combinación de `--jinja` con plantilla de chat y la API compatible con endpoints permite integrarlo rápidamente en esqueletos de agentes, con la advertencia de que el rendimiento en código es débil.
- Generación de código en editor local: como autocompletado o generador de funciones simples en VS Code mediante plugins que hablen con llama.cpp; el autor solo pasa 1/9 tareas de reparación estricta de Python, así que no es apto para tareas complejas.
- Evaluación de pipelines de cuantización: por su cadena documentada MLX 8-bit → F16 → Q6_K, sirve como caso de estudio para medir cuánto afecta la recuantización a la calidad de output en modelos de 4B.
- Despliegue en entornos sin GPU dedicada: al ser GGUF, se ejecuta en CPU con llama.cpp en servidores modestos y en Raspberry Pi 5 con cuantizaciones menores, aunque esta versión Q6_K es pesada para CPU de un solo hilo.

## Benchmarks y rendimiento

El autor publica únicamente sus propias mediciones, no comparables con benchmarks estandarizados del sector. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

| Prueba del autor | Resultado |
|---|---|
| Comprobación de formato | 4/5 |
| Palabras clave en preguntas cotidianas | 12/12 |
| Reparaciones estrictas de Python | 1/9 |
| Casos totales superados | 159/576 |
| Velocidad extremo a extremo (1 stream) | 51,20 tokens/s |
| Velocidad de decodificación | 54,09 tokens/s |
| Throughput agregado (2 streams) | 70,78 tokens/s |
| Búsqueda en contexto largo (7 034 tokens) | 1/1 |
| Primera token | 118,2 ms |

Las mediciones se realizaron en un Apple M5 Max con 128 GiB de memoria unificada, con llama.cpp compilado para Metal, `--temp 0`, `--seed 42` y ventana de 4 096 tokens. La tasa de casos superados (159/576, aproximadamente 27,6 %) indica que el modelo tiene dificultades considerables en la mayoría de las pruebas internas del autor.

## Requisitos de hardware

- VRAM o memoria unificada para inferencia: el fichero Q6_K ocupa 3,3 GB; con KV cache para 4 096 tokens cabe holgadamente en 6–8 GB de memoria unificada o VRAM.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060/4060/4070, RTX 4090, A10, L4, A100, H100) vía llama.cpp con backend CUDA o ROCm. En Apple Silicon, cualquier chip M1/M2/M3/M4 de 16 GB o superior.
- Cabe en GPU de consumo: sí, desde una RTX 3060 de 12 GB o una RTX 4060 Ti de 16 GB; en 8 GB con ventanas pequeñas también es viable.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (importando el GGUF con Modelfile), LM Studio y cualquier frontend compatible con GGUF. vLLM no consume GGUF de forma nativa y requeriría conversión a safetensors.
- Latencia y throughput estimados: 51,20 tokens/s extremo a extremo y 54,09 tokens/s de decodificación en M5 Max con un stream; 70,78 tokens/s con dos streams según el autor. En RTX 4090 se espera un rendimiento del mismo orden o superior, aunque no hay mediciones publicadas. El primer token en M5 Max es de 118,2 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XBY · Qwen3-4B-Instruct-2507 Uncensored GGUF Q6_K | 4,02 B | No disponible (config. ejemplo 4096) | GGUF Q6_K | Apache 2.0 | Solo en HF, 0 descargas |
| Qwen3-4B-Instruct-2507 (original) | 4,02 B | 262 144 tokens nativos según documentación de Qwen (no verificado en esta ficha) | safetensors, GGUF en varias cuantizaciones | Apache 2.0 | Amplia |
| xiaobaiyuan666/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit | 4,02 B | No disponible | MLX 8-bit | Apache 2.0 | HF, autor del presente modelo |
| Qwen3-4B-Thinking-2507 | 4,02 B | 262 144 tokens nativos según documentación de Qwen | safetensors, GGUF | Apache 2.0 | Amplia |

La comparativa de rendimiento entre esta variante y el Qwen3-4B original no está publicada: el autor solo presenta resultados internos, sin números de MMLU/HumanEval que permitan contrastar cuánto degrada el fine-tuning "uncensored" y la doble cuantización.

## Limitaciones y advertencias

- El propio autor reconoce que "Uncensored" es solo el nombre de la serie: el modelo puede rechazar peticiones.
- Doble cuantización: MLX 8-bit → F16 → Q6_K degrada la calidad respecto al original; el autor advierte explícitamente de que las respuestas pueden cambiar.
- Rendimiento pobre en tareas de código: 1 de 9 reparaciones estrictas de Python superadas; 159 de 576 casos totales aprobados en su propio benchmark.
- Sesgos y alucinaciones: no hay evaluación de sesgo ni de tasa de alucinación publicada; un fine-tuning "uncensored" sin datos verificados suele aumentar la probabilidad de respuestas inventadas o inapropiadas.
- Idiomas soportados no documentados: aunque Qwen3 es multilingüe, la ficha no declara lista de idiomas y el autor solo muestra pruebas en inglés.
- Contexto no especificado: no se indica la longitud máxima real tras la recuantización; la configuración de ejemplo usa 4 096 tokens, muy por debajo del contexto nativo de Qwen3.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad que haya validado su calidad.
- Licencia Apache 2.0 permitida para uso comercial, pero la cadena de derivación incluye un ajuste "uncensored" cuyos datos de entrenamiento no se detallan; conviene revisar la procedencia si se usa en producción.
- No se ha publicado información sobre tool calling, formatos de chat funcionales en todos los frontends ni comportamiento frente a prompts adversarios.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/xiaobaiyuan666/Qwen3-4B-Instruct-2507-Uncensored-GGUF-Q6_K
- Repositorio base MLX 8-bit del autor: https://huggingface.co/xiaobaiyuan666/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit/tree/f45614f55af70bf01ee9b7ed20fa4ca7dd833049
- Modelo original Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Conversión a MLX 8-bit de mlx-community: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-8bit/tree/0e42af58449718de7931ee04f28191fbe6c43a56
- Página del autor: https://huggingface.co/xiaobaiyuan666
- Listado de modelos del autor: https://huggingface.co/spaces/xiaobaiyuan666/xby-models
- Benchmarks del autor: `benchmarks/README.md` en el repositorio del modelo
- Resultados detallados: `benchmarks/results.json` en el repositorio del modelo
- Registro de construcción: `CHANGES.md` en el repositorio del modelo
- Checksums SHA-256: `SHA256SUMS` en el repositorio del modelo
- Licencia Apache 2.0: `LICENSE` en el repositorio del modelo
