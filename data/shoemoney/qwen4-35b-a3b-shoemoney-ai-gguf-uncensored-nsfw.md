# shoemoney/qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw

## Resumen

ShoeMoney Qwen4-35B-A3B es una edición modificada del modelo Qwen/Qwen4-35B-A3B publicada por Jeremy "ShoeMoney" Schoemaker en formato GGUF. El cambio principal consiste en una abliteración direccional realizada con una bifurcación de la herramienta Heretic, que elimina la "dirección de rechazo" de los pesos del modelo para reducir drásticamente las respuestas de negativa reflexiva. Además, conserva intacta la cabeza nativa de predicción multi-token (MTP) del modelo original.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros en el backbone lingüístico, unos 3.000 millones activos por token, 256 expertos enrutados en cada una de sus 40 capas, una tabla n-gram de unos 20.000 millones de parámetros y una cabeza nativa de predicción multi-token. Se distribuye en siete tamaños de cuantización GGUF (Q2_K a Q8_0) generados con una imatrix de WikiText-2.

La relevancia de esta ficha radica en que documenta un caso de model editing orientado a eliminar salvaguardas, con implicaciones técnicas (abliteración, preservación de MTP) y éticas (ausencia total de mecanismos de rechazo). La model card incluye un aviso explícito de "cero rechazos" y advertencias de uso responsable, además de un homenaje a Philipp Emanuel Weidmann, creador de Heretic.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 256 expertos enrutados por capa, 40 capas, cabeza MTP nativa y tabla n-gram de ~20B parámetros |
| Parámetros totales | 56.376.690.560 (según safetensors); ~35B en el backbone lingüístico |
| Parámetros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (con imatrix WikiText-2 y NextN) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también MLX 3/4/6/8-bit y BF16 en repos separados) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 256 expertos enrutados en cada una de las 40 capas y unos 3.000 millones de parámetros activos por token sobre un backbone de ~35.000 millones. Incorpora una cabeza nativa de predicción multi-token (MTP) que actúa como draft head para decodificación especulativa, y una tabla n-gram de aproximadamente 20.000 millones de parámetros. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset del modelo original.

La modificación de ShoeMoney consiste en una abliteración direccional aplicada con una bifurcación de Heretic: se identifica la dirección interna que gobierna el rechazo y se elimina de todas las capas directamente en los pesos, ajustando después para preservar el resto del comportamiento del modelo. La model card afirma que se mantiene la cabeza MTP nativa y que las cuantizaciones GGUF se generaron con una imatrix de WikiText-2. No se especifican detalles sobre RLHF, DPO ni otros procesos de alineación del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones sin mecanismos de rechazo reflexivo (cero rechazos según el autor).
- Preservación de la cabeza MTP nativa para decodificación especulativa y mayor throughput.
- Soporte de cuantizaciones GGUF compatibles con llama.cpp y ecosistema derivado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales: edición de pesos orientada a contenido NSFW y sin filtros; etiquetas heretic, abliterated y uncensored.

## Casos de uso

- Investigación sobre alineación y abliteración: permite estudiar empíricamente cómo la eliminación de la dirección de rechazo afecta al comportamiento del modelo, comparando con el modelo base sin modificar.
- Evaluación de robustez de salvaguardas: útil para equipos de seguridad que quieran medir la eficacia de sus propios filtros externos sobre un modelo sin rechazo interno.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa adulta donde el modelo base podría negarse; el autor lo orienta explícitamente a contenido NSFW.
- Despliegue local con llama.cpp u Ollama: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecución en hardware de consumo con la tabla n-gram y MTP conservados.
- Fine-tuning posterior sobre dominio específico: al estar liberado bajo Apache 2.0 y en GGUF, sirve como base para ajustes con LoRA en entornos con recursos limitados.
- Benchmarking de decodificación especulativa: la preservación de la cabeza MTP permite medir ganancias de throughput frente a versiones sin draft head en pipelines de inferencia.
- Experimentación con mezclas de expertos: los 256 expertos enrutados y ~3B activos permiten estudiar enrutamiento y eficiencia en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona métricas de conteo de rechazos y una puntuación KL del método Heretic, pero no incluye tablas numéricas de MMLU, HumanEval, GSM8K ni comparativas cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización; Q2_K y Q3_K_M caben en GPUs de 24 GB o menos con offload parcial; IQ4_XS y Q4_K_M requieren aproximadamente 20-24 GB; Q5_K_M y Q6_K en torno a 28-36 GB; Q8_0 supera los 40 GB.
- El repo completo ocupa 511,2 GB, por lo que conviene descargar solo la cuantización deseada.
- GPU recomendadas: RTX 4090 (24 GB) para IQ4_XS/Q4_K_M; A100 40/80 GB o H100 para Q6_K/Q8_0; configuraciones multi-GPU para BF16.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantizaciones Q4 o inferiores, con posible offload a RAM para Q5+.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponibles; la cabeza MTP nativa debería mejorar el throughput frente a variantes sin draft head, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ShoeMoney Qwen4-35B-A3B (esta ficha) | 56,4B totales | ~3B | no disponible | Apache 2.0 | GGUF, MLX, BF16 | Abliterado, sin rechazos, MTP nativa |
| Qwen/Qwen4-35B-A3B (base) | ~35B backbone | ~3B | no disponible | Apache 2.0 | safetensors | Modelo original con salvaguardas |
| Otras variantes Heretic de Qwen | no disponible | no disponible | no disponible | Apache 2.0 | GGUF | Depende de la comunidad |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Eliminación total de mecanismos de rechazo: el autor advierte explícitamente de "cero rechazos" y de que no queda red de seguridad; el modelo puede generar contenido dañino, ilegal o NSFW sin filtro.
- Riesgo elevado de alucinación y de respuestas dañinas en producción; requiere filtros externos obligatorios.
- Sesgos conocidos: no documentados en la información disponible; al derivar del modelo base, hereda los suyos.
- Idiomas soportados y longitud de contexto no disponibles, lo que dificulta planificar despliegues multilingües o de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales sobre material NSFW o dañino; la responsabilidad recae en el desplegador.
- El repo es de gran tamaño (511,2 GB); verificar hashes SHA-256 antes de ejecutar copias no descargadas del repo oficial.
- La model card incluye recursos de ayuda en crisis y un homenaje a Philipp Emanuel Weidmann; se recomienda leerla completa antes de usar el modelo.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MLX 4-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-uncensored-nsfw
- Variante MLX 3-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-3bit-uncensored-nsfw
- Variante MLX 6-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-6bit-uncensored-nsfw
- Variante MLX 8-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-8bit-uncensored-nsfw
- Variante MLX 4-bit + n-gram 8-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-4bit-ngram8-uncensored-nsfw
- Variante BF16: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-bf16-uncensored-nsfw
- Heretic (fork del autor): https://github.com/shoemoney/heretic/tree/feat/qwen4-moe-official
- Heretic original: https://github.com/p-e-w/heretic
- Web del autor: https://shoemoney.com
- GitHub del autor: https://github.com/shoemoney
- LinkedIn: https://www.linkedin.com/in/shoemoney
- X: https://x.com/shoemoney
- YouTube: https://youtube.com/shoemoney
