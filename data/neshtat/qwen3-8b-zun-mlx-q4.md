# neshtat/Qwen3-8B-ZUN-MLX-Q4

## Resumen

Qwen3-8B-ZUN-MLX-Q4 es una cuantizacion en 4 bits del checkpoint Qwen/Qwen3-8B, publicada por el usuario neshtat (NESHTAT) en formato MLX para Apple Silicon. Se trata de una conversion del modelo original de 8.190 millones de parametros en BF16 a cuantizacion afin de 4 bits en grupos de 64, sin fine-tuning: el modelo base, la arquitectura y el tokenizador son los del equipo Qwen, mientras que el autor solo aporta la conversion a MLX y los archivos de pesos asociados.

El problema que resuelve es el de ejecutar un modelo de 8B en Macs con memoria unificada: los pesos pasan de los aproximadamente 16 GB del BF16 a 4,61 GB en el repositorio publicado, lo que permite inferencia local en equipos donde el checkpoint original no entra comodamente. Es relevante ahora porque MLX es la via nativa de Apple para inferencia en GPU de silicio de Apple y este tipo de conversiones son la forma habitual de llevar modelos de la familia Qwen3 a portatiles y equipos de escritorio con Apple Silicon.

No hay informacion publicada sobre composicion del dataset de entrenamiento, datos de preentrenamiento o resultados de benchmarks estandar; la model card solo documenta verificaciones locales de instrucciones realizadas por el autor en un MacBook Pro M5 Max de 36 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (modelo base Qwen/Qwen3-8B) |
| Parametros totales | 8.190 millones (segun la model card; recuento no verificado por la plataforma) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el autor indica que el contexto completo no se probo) |
| Tipos de cuantizacion | 4 bits, cuantizacion afin en grupos de 64 (MLX) |
| Idiomas soportados | no disponible como lista oficial; la model card menciona verificaciones locales en ruso, ingles y Python |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`), 4,61 GB de pesos; tamano del repo 4,6 GB |

## Arquitectura y entrenamiento

El modelo es una conversion directa del checkpoint Qwen/Qwen3-8B (BF16, 8.19B parametros) mediante cuantizacion afin de 4 bits en grupos de 64, realizada con MLX. No se aplico ningun proceso de fine-tuning ni de ajuste posterior: se conservan los pesos, el tokenizador y la plantilla de chat del modelo original del equipo Qwen. La model card indica que los terminos de Apache 2.0 y los cambios respecto al original estan en los archivos `LICENSE` y `NOTICE` del repositorio.

Los detalles del entrenamiento original de Qwen3-8B (numero de tokens, composicion del dataset, uso de RLHF o DPO, innovaciones como el modo de razonamiento) no se detallan en la informacion proporcionada; unicamente se documenta que el modelo base soporta una plantilla de chat con una opcion de razonamiento que el autor desactiva en sus ejemplos mediante `--chat-template-config '{"enable_thinking":false}'`. La model card tambien incluye un archivo `SHA256SUMS` para verificar la integridad de los pesos.

## Capacidades

- Generacion de texto en modo conversacional, con plantilla de chat compatible con `mlx_lm.generate`.
- Modo de razonamiento desactivable mediante la configuracion de plantilla de chat (etiquetas think).
- Instrucciones generales y tareas de conocimiento: el autor reporta 20/30 comprobaciones cortas superadas en su bateria local.
- Aritmetica basica y logica: el autor reporta 3/5 en aritmetica y 3/5 en logica.
- Generacion de codigo Python: el autor reporta 0/5 en su bateria local, aunque atribuye parte de los fallos al limite de 64 tokens y a explicaciones extra.
- Capacidades multilingues parciales: verificaciones locales en ruso (5/5) e ingles (5/5).
- Formato y seguimiento de instrucciones: 4/5 en comprobaciones de formato.
- No hay informacion sobre tool calling, function calling, soporte de agentes, vision o audio en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo cabe en 4,61 GB de pesos y pico de memoria MLX de 4,95 GB medido por el autor en un M5 Max de 36 GB, lo que permite ejecutar un 8B en portatiles con memoria unificada sin GPU dedicada.
- Asistentes conversacionales offline: con `HF_HUB_OFFLINE=1` y la plantilla de chat del modelo, se puede desplegar un asistente de chat sin conexion en entornos con requisitos de privacidad, usando `mlx_lm.generate` con la plantilla de razonamiento desactivada para respuestas directas.
- Prototipado rapido de funcionalidades basadas en LLM: el tiempo medio hasta texto visible de 42,8 ms medido por el autor permite iterar sobre prompts e interfaces interactivas con baja latencia percibida.
- Traduccion y redaccion en ingles y ruso: la model card documenta 5/5 en comprobaciones en ingles y 5/5 en ruso, lo que lo hace adecuado para tareas basicas de redaccion y traduccion entre esos idiomas, siempre con revision humana.
- Clasificacion y extraccion de informacion sencilla con prompts cortos: util como primer filtro en pipelines locales donde no se justifica una API externa.
- Entorno de desarrollo en Python para experimentos con MLX: fijando las versiones documentadas (`mlx==0.33.0`, `mlx-lm==0.32.2`, `transformers==5.27.1`) en un virtualenv de Python 3.12, sirve como referencia reproducible para probar cuantizaciones de 4 bits en Apple Silicon.
- Evaluacion comparativa de cuantizaciones: por su correspondencia con Qwen3-8B, es util para medir la perdida de calidad de Q4 frente a BF16 en tareas concretas antes de adoptar una cuantizacion en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni equivalentes). La model card solo incluye resultados locales del autor en un MacBook Pro M5 Max de 36 GB, decodificacion greedy, con razonamiento desactivado, comparando con Qwen3-4B-Instruct-2507 Q8 (checkpoint y plantilla de chat distintos):

| Metrica | 8B Q4 | 4B Q8 |
|---|---|---|
| Archivo de pesos | 4,61 GB | 4,27 GB |
| Pico de memoria MLX, 30 prompts | 4,95 GB | 4,53 GB |
| Mediana de tiempo hasta texto visible | 42,8 ms | 38,2 ms |
| Comprobaciones cortas superadas | 20/30 | 20/30 |
| Respuestas que alcanzan el limite de tokens | 3 | 5 |

Desglose de las cinco comprobaciones por categoria (8B / 4B): ruso 5/4, ingles 5/5, aritmetica 3/1, logica 3/3, Python 0/3, formato 4/4. El autor advierte que el limite de 64 tokens y las explicaciones adicionales penalizan la puntuacion; por ejemplo, el 8B calculo correctamente -7 // 3 pero no devolvio solo el numero. Seis prompts se reutilizaron de la comprobacion inicial. En una prueba separada de conteo con 64 tokens, el 8B produjo 87,6 tokens/s y el 4B 88,4 tokens/s. El autor indica que no se probaron el contexto completo, el modo de razonamiento ni Macs con menos memoria.

## Requisitos de hardware

- VRAM/memoria: 4,61 GB de pesos; pico de memoria MLX de 4,95 GB medido con 30 prompts en un MacBook Pro M5 Max de 36 GB.
- GPU recomendadas: Apple Silicon con GPU integrada y memoria unificada; no es un formato ejecutable en CUDA sin reconversion (el formato es MLX, no GGUF ni safetensors estandar para vLLM).
- Cabida en consumer GPU: no aplica a GPUs dedicadas de NVIDIA o AMD por el formato MLX; en Apple Silicon se midio en un M5 Max con 36 GB de memoria unificada. No se probaron Macs con menos memoria (el autor lo indica expresamente).
- Opciones de despliegue: `mlx_lm.generate` con `mlx==0.33.0`, `mlx-lm==0.32.2` y `transformers==5.27.1` en Python 3.12; verificacion de integridad con `shasum -a 256 -c SHA256SUMS`; ejecucion offline con `HF_HUB_OFFLINE=1`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 42,8 ms hasta texto visible en decodificacion greedy; 87,6 tokens/s en una prueba de conteo de 64 tokens, ambos en M5 Max de 36 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-ZUN-MLX-Q4 | 8.190 M (repositorio de 4,6 GB en 4 bits) | no disponible | 20/30 en comprobaciones locales del autor; 87,6 tokens/s en M5 Max | Apache 2.0 | MLX, safetensors |
| Qwen3-4B-Instruct-2507 Q8 (usado como comparacion en la model card) | no disponible | no disponible | 20/30 en las mismas comprobaciones; 88,4 tokens/s en la prueba de conteo; 4,27 GB de pesos | no disponible | no disponible |
| Qwen/Qwen3-8B (modelo base) | 8.190 M | no disponible | no disponible | Apache 2.0 | BF16, safetensors |

La comparativa entre el 8B Q4 y el 4B Q8 no es equivalente en precision ni en checkpoint, tal como advierte la propia model card. No hay informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion de 4 bits en grupos de 64: la perdida de precision frente al BF16 no esta cuantificada con benchmarks estandar; el autor solo reporta comprobaciones locales.
- Sin fine-tuning: las limitaciones del modelo base Qwen3-8B se trasladan intactas.
- Rendimiento bajo en Python en la bateria local del autor (0/5), aunque el propio autor atribuye parte del resultado al limite de 64 tokens y a explicaciones excesivas.
- Contexto completo, modo de razonamiento y equipos con menos memoria no fueron probados segun la model card; el comportamiento en esos escenarios es desconocido.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos conocidos no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los archivos `LICENSE` y `NOTICE` con los cambios respecto al modelo original.
- El recuento de parametros no esta verificado por la plataforma; no debe inferirse el tamano de los pesos ni el uso de VRAM a partir de ese dato.
- Formato MLX: no es directamente desplegable en vLLM, llama.cpp, Ollama o TGI; requiere Apple Silicon o reconversion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin revisiones de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/neshtat/Qwen3-8B-ZUN-MLX-Q4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Revision del checkpoint original: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Model card en ruso: https://huggingface.co/neshtat/Qwen3-8B-ZUN-MLX-Q4/README.ru.md
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
