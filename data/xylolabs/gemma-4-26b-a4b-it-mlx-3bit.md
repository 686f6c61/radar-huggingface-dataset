# Xylolabs/gemma-4-26B-A4B-it-MLX-3bit

## Resumen

`Xylolabs/gemma-4-26B-A4B-it-MLX-3bit` es una cuantización a 3 bits en formato MLX de `google/gemma-4-26B-A4B-it`, el modelo multimodal de Google DeepMind dentro de la familia Gemma 4. Xylolabs convierte y cuantiza los pesos originales mediante OBS (quantization-aware) para su uso con `mlx-lm` en hardware Apple Silicon, reduciendo el repositorio a 13,2 GB para escenarios con memoria limitada.

El modelo base es un Mixture-of-Experts (MoE) de 26B parámetros totales con unos 4B activos por token (de ahí la nomenclatura A4B), multimodal (texto e imagen) y con una ventana de contexto de hasta 256K tokens. Incluye modos de razonamiento configurables (etiquetas think), soporte de function calling y system prompt nativo, lo que lo hace relevante para agentes autónomos y despliegue local en portátiles Apple.

La cuantización aplica una precisión mixta: atención y router en 8 bits, embeddings en 6 bits, las capas MLP de los extremos en 4 bits y el resto de MLP y los 30x128 expertos switch_glu en 3 bits, con el vision tower y las normalizaciones en BF16/FP32. El resultado es un compromiso agresivo entre tamaño y fidelidad: según mediciones del autor sobre WikiText-2 frente a BF16, la KL media es 2,89 con un top-1 de 51,30%, muy por debajo de la variante 4-bit (KL 1,86, top-1 59,86%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, transformer con vision tower integrado |
| Parametros totales | 26B (nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | 4B (nomenclatura A4B; recuento sin verificar) |
| Longitud de contexto | Hasta 256K tokens (modelo base) |
| Tipos de cuantizacion | MLX 3-bit con precisión mixta: 8-bit afin (atención y router, group_size=64), 6-bit (embeddings), 4-bit (MLP de capas 0–2 y 27–29), 3-bit (MLP capas 3–26 y expertos switch_glu), BF16/FP32 (vision tower, normas) |
| Idiomas soportados | Más de 140 idiomas en el modelo base; no disponibles por separado en esta cuantización |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` es un Mixture-of-Experts de tamaño medio de la familia Gemma 4 de Google DeepMind. La arquitectura combina una torre de visión que procesa imágenes con resolución y relación de aspecto variable, y un backbone de lenguaje con 30 capas y 128 expertos por bloque (`switch_glu`) activados de forma dispersa. El grupo A4B queda en el rango de "modelos medianos" con 256K de contexto, frente a los 128K de los modelos pequeños de la familia. La variante `it` es la versión instrucción-ajustada, con soporte nativo de system prompt, function calling y modos de razonamiento configurables (etiquetas think).

Esta cuantización concreta ha sido generada por Xylolabs sobre el checkpoint `4d7ae4984b7d` mediante OBS (quantization-aware), aplicando una precisión distinta por grupo de capas: la atención y el router se mantienen en 8 bits para preservar la calidad del routing MoE; los embeddings en 6 bits; las MLP de las primeras y últimas capas en 4 bits; y el núcleo (capas 3–26 y todos los expertos switch_glu) en 3 bits con group_size=64. El vision tower, embed_vision y los parámetros de norma y escala quedan en BF16/FP32. El resultado son dos archivos de pesos de aproximadamente 13,177 GB en total, clasificado por el autor como uso para memoria limitada por debajo de 4,5 bits por peso.

## Capacidades

- Generación de texto con razonamiento de varios pasos y modos de razonamiento configurables (etiquetas think).
- Comprensión de imágenes con soporte de resolución y relación de aspecto variable; el modelo base soporta además vídeo y audio (audio nativo en E2B, E4B y 12B).
- Generación de código y soporte de function calling / tool calling nativo.
- Construcción de agentes autónomos con system prompt nativo.
- Capacidades multilingües: más de 140 idiomas en el modelo base.
- Conversación multi-turno habilitada por el pipeline `image-text-to-text` y contexto de hasta 256K tokens.
- Razonamiento matemático y de dominio general gracias al ajuste por instrucciones del modelo base.

## Casos de uso

- Asistente de programación local en Mac: ejecutar `mlx-lm` con la cuantización 3-bit permite generar, revisar y completar código en una estación Apple Silicon sin salida a la nube, con contextos largos para repos medianos.
- Agente autónomo con function calling: el modelo soporta tool calling nativo y system prompt, por lo que puede integrarse como agente ejecutor de llamadas a API y pipelines de automatización.
- Análisis de documentos con imágenes en local: capturas, diagramas y facturas escaneadas se procesan con el vision tower en BF16, manteniendo la calidad visual aunque el lenguaje esté cuantizado a 3 bits.
- Atención al cliente multi-turno: la ventana de 256K tokens permite mantener historiales largos de conversación sin truncar, y el modelo base cubre más de 140 idiomas para atención internacional.
- Prototipado de IA multimodal en investigación: servir el modelo con `mlx-lm` sobre un equipo de escritorio permite comparar variantes 3/4/6/8-bit frente a BF16 usando los scripts de `BENCHMARKS.md` del autor.
- Generación de informes sobre documentos extensos: el contexto de 256K permite resumir y razonar sobre PDFs largos convertidos a texto en una sola pasada.
- Despliegue en dispositivos Apple con memoria comprometida: los 13,2 GB de pesos permiten cargar el modelo en un Mac con 16–32 GB de RAM unificada sin recurrir a servidores.
- Evaluación de la calibración de cuantizaciones: usar los datos de KL y top-1 de la model card para decidir si 3-bit es aceptable para la tarea frente a 4-bit o 6-bit.

## Benchmarks y rendimiento

Tabla de fidelidad frente a BF16 del modelo base, medida por el autor en NVIDIA H200 con `mlx-lm` (KL divergence y acuerdo top-1):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| MLX 3-bit (esta) | 13.177 | 2.891 | 51.30% | 2.380 | 60.12% | 2.499 | 56.50% | 7/7 |
| MLX 4-bit | 14.468 | 1.860 | 59.86% | 1.488 | 66.80% | 1.699 | 63.73% | 7/7 |
| MLX 6-bit | 21.647 | 0.997 | 71.93% | 0.692 | 78.81% | 0.880 | 75.31% | 7/7 |
| MLX 8-bit | 26.811 | 0.744 | 76.27% | 0.502 | 82.75% | 0.634 | 79.60% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible para esta cuantización. El informe técnico de Gemma 4 (`arxiv:2607.02770`) recoge las métricas del modelo base sin cuantizar.

## Requisitos de hardware

- VRAM/RAM unificada estimada para inferencia: los pesos ocupan 13,177 GB; con overhead de MLX y KV cache para el MoE A4B, el consumo real estará por encima, en torno a 16 GB mínimo. Para uso con contexto de decenas de miles de tokens conviene disponer de 32 GB o más.
- GPU recomendadas: equipos Apple Silicon; el autor midió la calibración en NVIDIA H200, aunque MLX está orientado a Apple. Con `mlx-lm`, un M2/M3/M4 Ultra (64–192 GB unificada) es el entorno cómodo para el contexto de 256K.
- Cabe en GPU consumer: no aplica en el sentido tradicional; en GPUs NVIDIA habría que usar otro formato (GGUF o FP). En Apple Silicon, los Mac de 16 GB son el límite inferior; los de 32 GB o más son el escenario recomendado.
- Opciones de despliegue: `mlx-lm` (la vía oficial, `mlx_lm.generate --model Xylolabs/gemma-4-26B-A4B-it-MLX-3bit --prompt "Hello"`), y el Model Zoo de Xylolabs en `modelzoo.xylolabs.com`. No se dispone de versiones GGUF, vLLM ni TGI de esta cuantización.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (tecnica) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-26B-A4B-it-MLX-3bit` (esta) | 26B totales / 4B activos | hasta 256K | KL WikiText-2 2.891, top-1 51.30% | Apache 2.0 | 3-bit MLX, 13.2 GB |
| `Xylolabs/gemma-4-26B-A4B-it-MLX-4bit` | 26B totales / 4B activos | hasta 256K | KL 1.860, top-1 59.86% | Apache 2.0 | 4-bit MLX, 14.5 GB |
| `Xylolabs/gemma-4-26B-A4B-it-MLX-6bit` | 26B totales / 4B activos | hasta 256K | KL 0.997, top-1 71.93% | Apache 2.0 | 6-bit MLX, 21.6 GB |
| `Xylolabs/gemma-4-26B-A4B-it-MLX-8bit` | 26B totales / 4B activos | hasta 256K | KL 0.744, top-1 76.27% | Apache 2.0 | 8-bit MLX, 26.8 GB |
| `google/gemma-4-26B-A4B-it` (BF16) | 26B totales / 4B activos | hasta 256K | Referencia | Apache 2.0 | Pesos originales en Hugging Face |

Las únicas alternativas directamente comparables publicadas por el mismo autor son las variantes cuantizadas en 4, 6 y 8 bits del mismo modelo base; no se dispone de datos de otros modelos de la misma categoría (MoE multimodal de ~26B) en la información disponible.

## Limitaciones y advertencias

- Esta es una cuantización agresiva a 3 bits con precisión mixta: la divergencia KL frente a BF16 es alta (2.89 en WikiText-2, 2.49 en held-out) y el acuerdo top-1 cae al 51–56%, por lo que el autor la recomienda expresamente para "memoria limitada". Para tareas de precisión conviene usar 4-bit o superior.
- El modelo base es MoE; la cuantización del router en 8-bit y de los expertos en 3-bit puede inducir un routing menos fiable en prompts poco representativos, con degradación no medible con los benchmarks disponibles.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización, ni latencia o throughput medidos; las cifras de calidad son solo frente a BF16.
- Riesgo de alucinación: como cualquier modelo de lenguaje de nueva generación sin datos de evaluación de factibilidad específicos, la cuantización puede aumentar las alucinaciones al bajar la fidelidad de la salida.
- Limitaciones de idioma: el modelo base cubre >140 idiomas, pero no hay evaluación de la degradación multilingüe específica para la cuantización 3-bit.
- Requiere biblioteca `mlx` y hardware Apple Silicon; no es directamente usable en GPU NVIDIA sin reconversión a otro formato.
- Licencia Apache 2.0 del modelo base, pero el aviso de licencia de Gemma 4 de Google (`ai.google.dev/gemma/docs/gemma_4_license`) puede imponer obligaciones adicionales de uso aceptable que deben revisarse antes de un uso comercial en producción.
- El recuento de parámetros no está verificado por Hugging Face; los 26B/4B provienen del nombre del modelo base.
- El modelo base soporta audio solo en las variantes E2B, E4B y 12B; esta variante 26B no incluye audio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-it-mlx-3bit/
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Variantes cuantizadas del mismo autor: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit, https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-6bit, https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit
- Informe técnico: https://arxiv.org/abs/2607.02770
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma 4: https://ai.google.dev/gemma/docs/core
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
