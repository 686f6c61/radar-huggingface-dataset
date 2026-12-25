# Xylolabs/kanana-2-3b-instruct-MLX-4bit

## Resumen

kanana-2-3b-instruct-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo kakaocorp/kanana-2-3b-instruct, desarrollado por Kakao (kakaocorp) y empaquetado por Xylolabs para ejecucion en Apple Silicon mediante la libreria mlx-lm. El modelo base es un SLM (Small Language Model) de 3.000 millones de parametros, entrenado desde cero por Kakao en clusters de TPU y afinado con supervisión y aprendizaje por refuerzo para tareas de instrucciones y razonamiento.

La relevancia de esta ficha radica en que permite ejecutar un modelo conversacional de 3B en equipos Apple con memoria unificada, reduciendo el peso del repositorio a unos 2,0 GB y manteniendo una fidelidad de salida del 88,79% en top-1 respecto al modelo en BF16, segun las mediciones del autor de la cuantizacion. La serie Kanana-2 incluye variantes de 3B, 1,3B y 0,9B, con soporte nativo de contexto de hasta 32.768 tokens gracias al uso de Sliding Window Attention en la variante 1,3B y en la arquitectura general de la serie.

La cuantizacion MLX-4bit esta pensada para despliegues locales en macOS con chips de la serie M, y comparte la licencia Kanana Open License del modelo base, por lo que su uso comercial queda sujeto a las condiciones de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3 segun tags; variante cuantizada del modelo base de Kakao) |
| Parametros totales | Aproximadamente 3.000 millones (segun el modelo base kanana-2-3b-instruct) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (soporte nativo del modelo base) |
| Tipos de cuantizacion | 4 bits en formato MLX; existen versiones 3, 6 y 8 bits del mismo autor |
| Idiomas soportados | no disponible (el modelo base esta optimizado para coreano, con mejoras del tokenizador Kanana-2) |
| Licencia | kanana-open-license (other) |
| Formato de pesos | safetensors en formato MLX (repositorio de 2,0 GB) |

## Arquitectura y entrenamiento

El modelo original kanana-2-3b-instruct es un SLM transformer entrenado desde cero por Kakao en clusters de TPU, seguido de un post-entrenamiento con supervised fine-tuning y aprendizaje por refuerzo. La serie Kanana-2 introduce un tokenizador propio (Kanana-2 tokenizer) que mejora la eficiencia de tokenizacion en coreano en mas de un 30% frente a la generacion anterior, y soporta contextos nativos de hasta 32.768 tokens. La variante 1,3B emplea Sliding Window Attention con un esquema 3:1 de capas de atencion local y completa (ventana de 1024 tokens) y YaRN en las capas de atencion completa, aunque el modelo base de esta ficha es la variante de 3B.

La version MLX-4bit es una cuantizacion post-entrenamiento generada por Xylolabs a partir del checkpoint `6a5d788996` de kakaocorp/kanana-2-3b-instruct. El autor de la cuantizacion ha publicado metricas de fidelidad medias en una GPU NVIDIA H200 usando BF16 como referencia sobre 80 fragmentos de WikiText-2, 35 fragmentos de chat sintetico y 39 fragmentos de prosa no vista, todos a 512 tokens. No se dispone de informacion sobre datos especificos de entrenamiento, composicion del dataset ni detalles del proceso de RLHF/DPO del modelo base mas alla de lo indicado.

## Capacidades

- Generacion de texto conversacional e instrucciones en un solo turno y multi-turno.
- Razonamiento y follow-through de instrucciones complejas, segun el post-entrenamiento con SFT y RL del modelo base.
- Generacion de codigo y soporte general de tareas tecnicas, si bien no hay benchmarks especificos publicados para esta variante.
- Capacidades multilingues limitadas a lo que soporte el modelo base (no se detalla la lista de idiomas).
- Contexto largo de 32.768 tokens para resumir, responder preguntas sobre documentos o mantener conversaciones extensas.
- Ejecucion local en Apple Silicon mediante mlx-lm, con un comando de generacion directo.
- Disponibilidad en cuatro niveles de cuantizacion (3, 6, 8 y 4 bits) para elegir el equilibrio entre memoria y fidelidad.
- No se ha documentado soporte explicito de tool calling, function calling ni modo de vision o audio en la informacion disponible.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede ejecutarse con `mlx_lm.generate` en portatiles Apple con memoria unificada, ofreciendo respuestas de chat sin enviar datos a la nube y con menos de 2,0 GB de pesos.
- Procesamiento de documentos extensos en local: la ventana de 32.768 tokens permite resumir articulos, contratos o informes largos sin fragmentacion agresiva, manteniendo la privacidad en el dispositivo.
- Prototipado rapido de agentes y asistentes: la generacion con `mlx_lm` y la disponibilidad en safetensors permiten integrar el modelo en scripts y pipelines de prueba en entornos de desarrollo Apple.
- Clasificacion y extraccion de informacion en lote: para tareas de NLP sobre texto en coreano o mixto, el tokenizador Kanana-2 reduce el numero de tokens por documento, lo que abarata el procesamiento.
- Generacion asistida de codigo y consultas tecnicas: el modelo base esta orientado a instrucciones y razonamiento, por lo que puede usarse como copiloto de programacion en editores locales, aunque sin garantias de tool calling.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica BENCHMARKS.md y accuracy-by-size.csv, lo que lo convierte en un caso de estudio util para medir degradacion de fidelidad entre 3, 4, 6 y 8 bits.
- Despliegue en entornos con restricciones de memoria: la variante de 4 bits (1,99 GB) equilibra tamanio y calidad, adecuada para equipos de 8 GB de memoria unificada; la de 3 bits (1,59 GB) queda reservada para configuraciones mas ajustadas.

## Benchmarks y rendimiento

El autor de la cuantizacion publica metricas de fidelidad frente al modelo BF16 de referencia, medidas en una NVIDIA H200 sobre 80 fragmentos de WikiText-2, 35 de chat sintetico y 39 de prosa no vista (512 tokens). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamanio | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX-8bit | 3,38 GB | 0,00296 | 0,00297 | 0,00296 | 0,00296 | 97,42% | 7/7 |
| MLX-6bit | 2,58 GB | 0,00645 | 0,00659 | 0,00651 | 0,00652 | 95,89% | 7/7 |
| **MLX-4bit** | 1,99 GB | 0,04280 | 0,05182 | 0,04911 | 0,04791 | 88,79% | 7/7 |
| MLX-3bit | 1,59 GB | 0,20069 | 0,22717 | 0,20392 | 0,21059 | 77,03% | 6/7 |

La cuantizacion de 3 bits esta indicada por el autor para configuraciones con memoria limitada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 2,0 GB, por lo que se necesita al menos esa cantidad mas el espacio del contexto; con 8 GB de memoria unificada en Apple Silicon deberia caber la variante de 4 bits, y 3 bits (1,59 GB) para equipos mas ajustados.
- GPU recomendadas: chips Apple de la serie M (M1, M2, M3, M4 y superiores) por ser el objetivo de MLX; no se recomienda su uso en GPU NVIDIA/AMD con esta variante, que es especifica de mlx-lm.
- Cabe en GPU de consumo: si, en Apple Silicon de gama de entrada y media con memoria unificada de 8 GB o mas.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate --model Xylolabs/kanana-2-3b-instruct-MLX-4bit --prompt "Hello"`), ecosistema MLX en macOS; para entornos CUDA habria que usar el modelo base o variantes en otros formatos.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---:|---:|---|---|---|
| kanana-2-3b-instruct-MLX-4bit (esta ficha) | ~3B | 32.768 | MLX safetensors (4-bit) | kanana-open-license | 1,99 GB, top-1 88,79% vs BF16; orientado a Apple Silicon |
| kanana-2-3b-instruct (base) | ~3B | 32.768 | safetensors (BF16) | kanana-open-license | Referencia de calidad; requiere mas memoria |
| Xylolabs/kanana-2-3b-instruct-MLX-8bit | ~3B | 32.768 | MLX safetensors (8-bit) | kanana-open-license | 3,38 GB, top-1 97,42% |
| Xylolabs/kanana-2-3b-instruct-MLX-3bit | ~3B | 32.768 | MLX safetensors (3-bit) | kanana-open-license | 1,59 GB, top-1 77,03% |

No se dispone de datos en la informacion proporcionada sobre la comparativa con otros modelos de la misma categoria (por ejemplo, Qwen, Llama o Gemma en 3B) por lo que la comparativa se limita a las variantes de la misma familia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo se entrena sin datos de usuarios de Kakao, pero no se detallan evaluaciones de sesgo.
- Riesgo de alucinacion: presente como en cualquier SLM de 3B; las metricas de fidelidad publicadas se refieren a divergencia respecto al BF16, no a veracidad.
- Degradacion por cuantizacion: la variante de 4 bits reduce el top-1 al 88,79% frente al 97,42% de 8 bits; la de 3 bits cae al 77,03% y falla 1 de 7 respuestas, por lo que no es adecuada para tareas de alta precision.
- Contexto e idiomas: el contexto maximo es de 32.768 tokens; la lista de idiomas soportados no esta publicada y el modelo esta optimizado principalmente para coreano.
- Restricciones de licencia: la Kanana Open License puede imponer condiciones al uso comercial; debe revisarse el archivo LICENSE antes de integrar el modelo en produccion.
- Compatibilidad: al ser una cuantizacion MLX, no funciona directamente en vLLM, TGI ni llama.cpp con GPU NVIDIA/AMD; habria que recurrir al modelo base o a otras variantes.
- Uso en produccion: no se publican benchmarks estandar (MMLU, HumanEval, GSM8K) ni mediciones de latencia o throughput que permitan estimar el rendimiento en cargas reales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-4bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Variante 8 bits: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-3bit
- Benchmarks: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-4bit/blob/main/BENCHMARKS.md
- Datos de accuracy por tamanio: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-4bit/blob/main/accuracy-by-size.csv
- Coleccion Kanana-2 en Hugging Face: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog de Kakao sobre Kanana-2 SLM: https://tech.kakao.com/posts/826
- Repositorio del autor de la cuantizacion (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
