# shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-4bit-ngram8-uncensored-nsfw

## Resumen

ShoeMoney Qwen4-35B-A3B MLX 4-bit es una versión editada y cuantizada del modelo Qwen/Qwen4-35B-A3B, publicada por el ingeniero Jeremy "ShoeMoney" Schoemaker. Se trata de un modelo de lenguaje de arquitectura MoE (mezcla de expertos) con unos 35B de parámetros en el backbone lingüístico y aproximadamente 3B activos por token, al que se le ha aplicado una ablación direccional mediante la herramienta Heretic para eliminar el mecanismo de rechazo (refusal), dando lugar a una variante "uncensored/abliterated". La cuantización es MLX de 4 bits para el núcleo, manteniendo la tabla n-gram en 8 bits y la cabeza nativa de predicción multi-token (MTP).

El modelo está pensado específicamente para Apple Silicon: usa el formato MLX (safetensors) y requiere la librería `mlx`. El repositorio ocupa 45,5 GB y declara 56.823.261.843 parámetros totales en los safetensors, cifra que incluye el backbone, la tabla n-gram de unos 20B de parámetros y la cabeza MTP. Está etiquetado como `not-for-all-audiences` por su contenido NSFW y su naturaleza sin filtros.

Su relevancia actual radica en tres factores: es una de las primeras adaptaciones del Qwen4-35B-A3B a MLX con MTP nativo conservado, incorpora una tabla n-gram cuantizada a 8 bits para mejorar la fidelidad de la decodificación especulativa, y ofrece una variante sin rechazos para casos donde el filtrado del modelo base resulta limitante. La licencia es Apache 2.0, aunque el uso responsable queda enteramente en manos del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4 MoE) con 40 capas, 256 expertos enrutados por capa, tabla n-gram de ~20B y cabeza MTP nativa |
| Parametros totales | 56.823.261.843 (safetensors); ~35B en el backbone lingüístico según la model card |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit (oQ4e, grupo 32) con tabla n-gram a 8 bits; existen variantes 3-bit, 6-bit, 8-bit, GGUF y BF16 en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); también GGUF y BF16 en repos hermanos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa, con aproximadamente 3B de parámetros activos por token sobre un backbone de ~35B. A esto se le añade una tabla n-gram de unos 20B de parámetros, que actúa como mecanismo de decodificación especulativa basada en n-gramas, y una cabeza nativa de predicción multi-token (MTP) que se conserva intacta en esta release. La cuantización se realizó con oMLX v0.8.5 usando el esquema oQ4e para el núcleo a 4 bits (grupo 32) y 8 bits para la tabla n-gram.

El entrenamiento original del modelo base no se detalla en la información disponible. La edición aplicada por el autor es una ablación direccional mediante un fork de Heretic: se identifica la dirección interna que gobierna el rechazo y se elimina de todas las capas directamente en los pesos, con un ajuste posterior para preservar el resto de capacidades. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card menciona que la edición se midió con recuentos de rechazo y una puntuación KL, pero no se publican los valores numéricos en la información proporcionada.

## Capacidades

- Generación de texto conversacional y de formato largo, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento multi-paso y matemáticas, presumiblemente conservados tras la ablación (no se aportan métricas que lo confirmen).
- Generación de código, aunque no se detalla el soporte específico de tool calling ni function calling en la model card.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Decodificación especulativa nativa mediante tabla n-gram de 8 bits y cabeza MTP, orientada a acelerar la inferencia en Apple Silicon.
- Modo "sin rechazos": la ablación elimina el mecanismo de refusal, por lo que el modelo responde a peticiones que el base rechazaría.
- Contenido NSFW y sin filtros, etiquetado explícitamente como `not-for-all-audiences`.

## Casos de uso

- Investigación sobre alineación y refusal: el modelo permite estudiar cómo la ablación direccional afecta al comportamiento de rechazo sin modificar el resto de la red, comparando con el base Qwen4-35B-A3B.
- Generación creativa de ficción adulta: la ausencia de filtros permite escribir narrativa NSFW sin bloqueos, con la ventaja de la ventana de contexto del modelo base (longitud no especificada).
- Prototipado local en Mac: al estar en formato MLX 4-bit, se puede ejecutar en Apple Silicon con memoria unificada, útil para desarrolladores que trabajan sin GPU dedicada.
- Evaluación de cuantizaciones: la existencia de variantes 3/4/6/8-bit y GGUF permite comparar calidad y velocidad de decodificación en distintos regímenes de compresión.
- Pruebas de decodificación especulativa: la tabla n-gram a 8 bits y la cabeza MTP permiten medir el impacto del draft head en latencia y throughput sobre MLX.
- Análisis de sesgos y seguridad: al carecer de refusal, sirve como caso extremo para estudiar qué tipos de contenido genera un modelo sin salvaguardas, en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 45,5 GB en 4-bit, por lo que se necesita al menos ~48 GB de memoria unificada para cargarlo completo; con overhead de inferencia, se recomienda 64 GB o más.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2 Ultra, M3 Ultra, M4 Max con 64-128 GB). No está pensado para GPUs NVIDIA, ya que el formato es MLX.
- Cabe en consumer GPU: no en el sentido tradicional; requiere un Mac con memoria unificada de gama alta. Las variantes 3-bit y GGUF podrían reducir el requisito, pero no se aportan cifras exactas.
- Opciones de despliegue: `mlx-lm` (librería MLX); para la variante GGUF, llama.cpp u Ollama. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles. La presencia de MTP y tabla n-gram sugiere mejoras en decodificación especulativa, pero no se publican números.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ShoeMoney Qwen4-35B-A3B MLX 4-bit (este) | 56,8B totales / ~3B activos | no disponible | Apache 2.0 | MLX safetensors | Abliterated, NSFW, MTP nativo, tabla n-gram 8-bit |
| Qwen/Qwen4-35B-A3B (base) | ~35B backbone / ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo original con refusal intacto |
| Variantes MLX 3/6/8-bit del mismo autor | mismas | no disponible | Apache 2.0 | MLX safetensors | Distintos niveles de cuantización, sin tabla n-gram 8-bit en algunos casos |
| Variante GGUF del mismo autor | mismas | no disponible | Apache 2.0 | GGUF | Para llama.cpp/Ollama en lugar de MLX |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Ausencia total de mecanismo de rechazo: el modelo responderá a peticiones dañinas, ilegales o NSFW sin filtro; el autor lo advierte explícitamente.
- Riesgo elevado de alucinación y de contenido sensible, agravado por la eliminación de salvaguardas.
- Contenido NSFW y etiqueta `not-for-all-audiences`: no apto para entornos públicos, menores ni producción sin moderación externa.
- Idiomas soportados no especificados; no se garantiza un rendimiento multilingüe equilibrado.
- Longitud de contexto no disponible en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal y ética del contenido generado recae en el usuario.
- Requiere hardware Apple Silicon con memoria unificada alta; no es desplegable en GPUs NVIDIA sin convertir a otro formato.
- La edición por ablación puede degradar sutilmente capacidades de razonamiento o coherencia; no se aportan métricas que cuantifiquen esa posible pérdida.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-4bit-ngram8-uncensored-nsfw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MLX 3-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-3bit-uncensored-nsfw
- Variante MLX 6-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-6bit-uncensored-nsfw
- Variante MLX 8-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-8bit-uncensored-nsfw
- Variante GGUF: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw
- Variante BF16: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-bf16-uncensored-nsfw
- Fork de Heretic usado: https://github.com/shoemoney/heretic/tree/feat/qwen4-moe-official
- Heretic original: https://github.com/p-e-w/heretic
- Web del autor: https://shoemoney.com
- GitHub del autor: https://github.com/shoemoney
