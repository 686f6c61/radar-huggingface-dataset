# Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit

## Resumen

Mistral-7B-Instruct-v0.3-MLX-4bit es una cuantizacion del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, publicada por Xylolabs y optimizada para el framework MLX de Apple. Se trata de una conversión de los pesos originales a cuantización afín mixta de 4 y 6 bits, pensada para ejecutarse de forma eficiente en hardware Apple Silicon (chips M1, M2, M3 y M4) mediante la librería mlx-lm. El modelo conserva el tokenizador y la plantilla de chat originales, por lo que mantiene el comportamiento conversacional del modelo base.

El modelo base es un transformer decoder-only de 7.248 millones de parámetros con una ventana de contexto de 32.000 tokens (ampliada respecto a la v0.2). Esta versión cuantizada reduce el tamaño del repositorio a 4,2 GB, lo que permite su ejecución en equipos con memoria unificada moderada, algo imposible con los pesos en bfloat16 completos.

La relevancia de esta ficha radica en que ofrece una alternativa práctica para desarrolladores que trabajan en macOS y necesitan desplegar un modelo de instrucciones de 7B sin depender de GPUs NVIDIA. La licencia Apache 2.0 facilita su uso comercial, aunque las condiciones del modelo base deben respetarse igualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | Afín mixta 4/6 bits, group size 64; 6 bits en 8 capas `mlp.down_proj` y 8 `self_attn.v_proj`, 4 bits en el resto de capas lineales, embeddings y `lm_head`; escalas, sesgos y normas en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base soporta principalmente ingles, frances, aleman, italiano, portugues y castellano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Mistral-7B-Instruct-v0.3 es un transformer decoder-only con atención de ventana deslizante (sliding window attention) y activación SwiGLU, entrenado por Mistral AI. La versión v0.3 amplía el contexto a 32.000 tokens e incorpora un tokenizador extendido con soporte para tool calling. No se dispone de información detallada en la documentación proporcionada sobre el número exacto de tokens de entrenamiento ni sobre la composición del dataset; el modelo base fue ajustado con instrucciones (instruction tuning) y presumiblemente con técnicas de alineación tipo RLHF/DPO, aunque estos detalles no se confirman en la información disponible.

Esta versión de Xylolabs aplica una cuantización afín mixta de 4 y 6 bits con group size 64, optimizada mediante una optimización de pesos de segundo orden por capas en dos pasadas (OBS, incluyendo `lm_head`) sobre 192 secuencias de texto de 1024 tokens. Las capas más sensibles (`mlp.down_proj` y `self_attn.v_proj`) se mantienen en 6 bits para preservar la fidelidad, mientras que el resto se cuantiza a 4 bits. Las escalas, sesgos y normas permanecen en bfloat16. Esta estrategia busca minimizar la divergencia KL respecto a la referencia BF16.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del ajuste de instrucciones del modelo base.
- Razonamiento y respuesta a preguntas en contextos de hasta 32.000 tokens.
- Generación de código y asistencia en tareas de programación, aunque sin garantías específicas de benchmarks en esta cuantización.
- Soporte de tool calling / function calling, gracias al tokenizador extendido de la v0.3 del modelo base.
- Capacidades multilingües limitadas a los idiomas del modelo base (principalmente inglés, francés, alemán, italiano, portugués y castellano); no se confirman otros idiomas en la información disponible.
- Ejecución nativa en Apple Silicon mediante MLX, con integración en mlx-lm.
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información proporcionada.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 32.000 tokens) ejecutándose íntegramente en un Mac con chip M-series, sin conexión a la nube, gracias a su formato MLX y su tamaño de 4,2 GB.
- Prototipado rápido de aplicaciones de IA en Apple Silicon: desarrolladores que trabajan en Xcode o en entornos Python nativos de macOS pueden integrar mlx-lm y este modelo para validar flujos conversacionales antes de migrar a producción en GPU.
- Generación de código en entornos de desarrollo locales: el modelo puede integrarse en editores o scripts de automatización para sugerir fragmentos de código y explicar funciones, aprovechando el soporte de tool calling del modelo base.
- Atención al cliente automatizada en despliegues de borde: con una ventana de 32.000 tokens, puede mantener el historial completo de una conversación de soporte en memoria y responder con coherencia en un equipo de sobremesa.
- Análisis y resumen de documentos largos: la ventana de contexto permite procesar informes, contratos o artículos extensos en una sola pasada, generando resúmenes o respuestas extractivas.
- Educación y tutoría interactiva: el modelo puede actuar como tutor conversacional en local, respondiendo preguntas y explicando conceptos sin enviar datos del usuario a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Evaluación comparativa de cuantizaciones: investigadores pueden usar esta versión junto con la de 8 bits del mismo autor para medir el impacto de la cuantización en la calidad de las respuestas en tareas concretas.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente a una referencia BF16 GGUF del mismo modelo, medidas sobre WikiText-2 (80 fragmentos de 512 tokens) y texto held-out (40 fragmentos de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 7,70 GB | 0,000540 | 98,60% | 0,000732 | 98,65% |
| MLX 4-bit | 4,20 GB | 0,021049 | 93,50% | 0,025143 | 93,57% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores miden la divergencia respecto a la referencia, no la calidad absoluta del modelo en tareas.

## Requisitos de hardware

- Memoria necesaria para inferencia: aproximadamente 4,2 GB de pesos en 4 bits, más overhead de activaciones y caché KV; se recomienda al menos 8 GB de memoria unificada para contextos moderados y 16 GB o más para contextos cercanos a 32.000 tokens.
- Hardware objetivo: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con MLX. No está pensado para GPUs NVIDIA ni para CPU x86 convencional mediante MLX.
- Cabe en equipos consumer Apple: MacBook Air/Pro con 8 GB o 16 GB de memoria unificada pueden ejecutarlo; los modelos con 16 GB o más ofrecen mayor margen para contextos largos.
- Opciones de despliegue: mlx-lm (versión 0.32.2 recomendada por el autor) mediante el comando `mlx_lm.generate`; también puede integrarse en aplicaciones Python que usen la API de mlx-lm.
- Alternativas del mismo autor: versión MLX 8-bit (7,70 GB) y versión GGUF para llama.cpp/Ollama, según los enlaces de la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit | 7,25 B | 32.000 | MLX 4/6-bit mixta | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit | 7,25 B | 32.000 | MLX 8-bit | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Mistral-7B-Instruct-v0.3-GGUF | 7,25 B | 32.000 | GGUF (varias) | Apache 2.0 | Hugging Face, llama.cpp/Ollama |
| mistralai/Mistral-7B-Instruct-v0.3 (base) | 7,25 B | 32.000 | bfloat16 | Apache 2.0 | Hugging Face, transformers |

La comparativa se limita a las variantes del mismo modelo base y autor, ya que no se dispone de datos de rendimiento en tareas que permitan una comparación rigurosa con otros modelos de 7B. Las diferencias principales entre las variantes son el tamaño en disco, la fidelidad de la cuantización y el ecosistema de ejecución (MLX frente a GGUF).

## Limitaciones y advertencias

- Al ser una cuantización de 4 bits, existe una pérdida de fidelidad medible: la divergencia KL frente a la referencia BF16 es de 0,021 en WikiText-2 y la coincidencia top-1 es del 93,5%, lo que implica que aproximadamente 1 de cada 15 tokens predichos difiere de la referencia.
- Riesgo de alucinación inherente al modelo base; la cuantización puede amplificar ligeramente este comportamiento en tareas de razonamiento o generación factual.
- El modelo base está entrenado principalmente en inglés y unos pocos idiomas europeos; el rendimiento en castellano y otros idiomas no está garantizado ni documentado en esta versión.
- Aunque la licencia es Apache 2.0, deben respetarse las condiciones del modelo base de Mistral AI; se recomienda revisar la licencia original antes de un uso comercial.
- Dependencia del ecosistema MLX: no es directamente ejecutable en GPUs NVIDIA ni en entornos CUDA; para esos casos debe usarse la variante GGUF o los pesos originales.
- La ventana de contexto de 32.000 tokens puede requerir memoria adicional significativa para la caché KV, especialmente en equipos con 8 GB de memoria unificada.
- No se han publicado evaluaciones de seguridad, sesgos ni robustez específicas para esta cuantización.
- El repositorio tiene un número muy bajo de descargas (52) y ninguna valoración, lo que reduce la validación comunitaria disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Versión MLX 8-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit
- Versión GGUF: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF
- Repositorio MLX: https://github.com/ml-explore/mlx
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit/blob/main/accuracy-by-size.csv
