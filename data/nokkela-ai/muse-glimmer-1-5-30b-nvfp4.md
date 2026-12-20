# nokkela-ai/Muse-Glimmer-1.5-30B-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-NVFP4 es una copia independiente (fork) publicada por nokkela-ai del modelo multimodal Muse Glimmer 1.5 de 30B de Meta Superintelligence Labs, en su variante cuantizada NVFP4 obtenida mediante quantization-aware distillation (QAD) y empaquetada como checkpoint de ModelOpt con el codificador visual también cuantizado. El modelo original combina un transformer causal denso de 29,6B parámetros (52 capas, dimensión oculta 6656, atención GQA con ratio 16:1 y patrón de atención local/global) con un codificador de percepción ViT-G/14 de ~1,8B parámetros, y soporta entradas de texto, imagen y vídeo con salida de texto.

La relevancia de esta variante concreta es de despliegue: el formato NVFP4 está pensado para aprovechar los Tensor Cores NVFP4 nativos de las GPU NVIDIA Blackwell, reduciendo el peso del modelo a un repositorio de 17,4 GB frente a los ~60 GB que ocuparían los pesos en BF16. El modelo base está orientado a flujos agénticos y generación de código, con contexto declarado de 1M+ tokens, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye codificador visual de ~1,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | NVFP4 (QAD/ModelOpt); el modelo base ofrece tambien INT4w/INT8a |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint ModelOpt NVFP4); el modelo base dispone de GGUF con Q4_1/Q8_0 |
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido; ventana deslizante 2048 |
| Cabezas Q / KV | 32 / 2 (GQA 16:1), dimension de cabeza 128 |
| FFN | SwiGLU, dimension intermedia 19.968 |
| Codificacion posicional | RoPE (theta = 500.000), solo en capas locales |
| Vocabulario | 202.048 (200.000 BPE + 2.048 especiales) |
| Tokens visuales maximos por imagen | 4.096 |
| Modalidades | Entrada: texto + imagen + video; salida: texto |
| Fecha de corte de conocimiento | 2026-02-28 |
| Tamano del repositorio | 17,4 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con atención híbrida: tres capas locales con ventana deslizante de 2048 tokens seguidas de una capa global, patrón que se repite a lo largo de las 52 capas. Usa GQA con 32 cabezas de consulta y 2 de clave/valor (ratio 16:1) y RoPE con theta de 500.000 aplicado únicamente en las capas locales, una configuración coherente con el objetivo de extender el contexto más allá del millón de tokens sin disparar el coste de atención. El codificador de percepción es un ViT-G/14 de 50 capas y anchura 1536 con patch de 14, con hasta 4096 tokens visuales por imagen.

La cuantización de esta variante se obtuvo por quantization-aware distillation (QAD) desde el modelo BF16, no por PTQ puro: los pesos del LLM (lineales, embeddings y lm_head) están en NVFP4 con bloques 1x16 y escalas FP8 por bloque más escala tensorial FP32; las activaciones se cuantizan a NVFP4 solo en las capas FFN, mientras que las proyecciones de atención y la lm_head permanecen en BF16. La caché KV usa NVFP4 en las 13 capas globales (sin escala global) y BF16 en las 39 capas locales. El codificador visual se cuantizó con PTQ mixto (W4A16 NVFP4 en la proyección ascendente del MLP y MXFP8 en atención y proyección descendente). La model card menciona además un drafter DFlash-2 de ~2,8B parámetros y 5 capas en W4A16 para decodificación especulativa, que acelera la inferencia en hardware compatible.

## Capacidades

- Generación de texto y razonamiento con trazas más cortas que la versión 1.0, según el autor.
- Generación y edición de código en tareas complejas y flujos multi-paso.
- Comprensión de imágenes y vídeo como entrada (pipeline image-text-to-text), con hasta 4096 tokens visuales por imagen.
- Soporte de tool calling / function calling y flujos agénticos, con secuencias de llamadas a herramientas más concisas.
- Manejo de contexto largo de 1M+ tokens, reforzado con entrenamiento en contexto extendido.
- Decodificación especulativa mediante el drafter DFlash-2 para reducir latencia.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de código en local: el modelo puede ejecutar bucles agénticos de varios pasos (leer repositorio, editar ficheros, ejecutar tests) gracias a su ventana de 1M+ tokens, que permite mantener en contexto árboles de proyecto completos y transcripciones largas de herramientas sin truncar.
- Asistentes de programación sobre GPU de consumo Blackwell: al estar en NVFP4 con drafter especulativo, es adecuado para entornos de desarrollo individuales donde no hay presupuesto para un servidor de inferencia grande.
- Análisis de documentación técnica con imágenes: puede ingerir capturas de diagramas de arquitectura, esquemas de circuitos o pantallazos de errores junto con el texto del repositorio, y responder preguntas que cruzan ambas modalidades.
- Revisión de vídeos de demostración o grabaciones de sesiones: al aceptar vídeo como entrada, sirve para resumir tutoriales, extraer pasos de reproducción de fallos o generar notas estructuradas a partir de grabaciones.
- Automatización de atención al cliente con contexto largo: la ventana de 1M+ tokens permite arrastrar historiales de conversación extensos y documentación de producto en una sola petición, reduciendo la necesidad de recuperación externa.
- Procesamiento de formularios y documentos escaneados en pipelines internos: la combinación de codificador visual y LLM en un único modelo simplifica el despliegue frente a soluciones OCR + LLM separadas.
- Evaluación de agentes en investigación: al ser Apache 2.0 y estar disponible en formato cuantizado, es utilizable como modelo de referencia en experimentos de agentes multi-paso con hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 17,4 GB en NVFP4, por lo que los pesos caben en una GPU de 24 GB; sumando caché KV (NVFP4 en capas globales, BF16 en locales) y activaciones, se recomienda un mínimo de 24-32 GB para contextos moderados y bastante más para aprovechar el contexto de 1M+ tokens.
- GPU recomendadas: NVIDIA Blackwell (serie RTX 50, B200) para aprovechar los Tensor Cores NVFP4 nativos; en GPU pre-Blackwell el modelo puede servirse en W4A16 con activaciones BF16/FP16, con menor rendimiento.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o superiores con soporte NVFP4 (por ejemplo, RTX 5090); en generaciones anteriores el formato NVFP4 no está acelerado de forma nativa.
- Opciones de despliegue: checkpoints ModelOpt; la model card indica que hasta que los motores upstream soporten Muse Glimmer 1.5 de forma nativa hay que seguir la guía de inicio del modelo base. El modelo base ofrece además variantes GGUF (Q4_1/Q8_0) para llama.cpp/Ollama.
- Latencia y throughput: no disponibles; el autor afirma aceleración por decodificación especulativa con DFlash-2, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4 (este) | ~29,6B | 1M+ | texto, imagen, video | Apache 2.0 | HF (fork nokkela-ai) |
| Muse-Glimmer-1.5-30B (base, BF16) | ~29,6B | 1M+ | texto, imagen, video | Apache 2.0 | HF (meta-models) |
| Muse-Glimmer-1.5-30B-NVFP4 (original) | ~29,6B | 1M+ | texto, imagen, video | Apache 2.0 | HF (meta-models) |
| Muse-Glimmer-1.5-30B INT4w/INT8a | ~29,6B | 1M+ | texto, imagen, video | Apache 2.0 | HF (coleccion Muse Glimmer 1.5) |

No se dispone de datos de benchmarks ni de comparaciones con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 solo está acelerada de forma nativa en NVIDIA Blackwell; en otro hardware se sirve en W4A16 y se pierde la ventaja de rendimiento.
- La model card advierte de una degradación de calidad ligeramente mayor en NVFP4 que en el esquema INT4w/INT8a, aunque ambos se describen como fuertemente consistentes con el modelo en precisión completa.
- El repositorio es un fork de terceros (nokkela-ai) con 0 descargas y 0 likes; no hay verificación independiente de que los pesos coincidan con el original de Meta.
- El recuento de parámetros aparece marcado como no verificado en los metadatos de Hugging Face.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad en la información disponible.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del modelo base de Meta.
- La model card indica que la integración nativa en motores de inferencia upstream aún no estaba disponible en la fecha de publicación, lo que puede complicar el despliegue en producción.
- Contexto de 1M+ tokens: la ventana efectiva puede degradarse en los extremos si no se aplica la configuración de RoPE y atención prevista.

## Enlaces

- Hugging Face (este fork): https://huggingface.co/nokkela-ai/Muse-Glimmer-1.5-30B-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante NVFP4 original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper citado en metadatos: https://arxiv.org/abs/2609.19969
- Blog sobre QAD de NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
