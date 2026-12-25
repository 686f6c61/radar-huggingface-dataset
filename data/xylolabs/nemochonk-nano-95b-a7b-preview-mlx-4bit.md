# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-4bit es una cuantización de 4 bits en formato MLX de Mistral 5 Nano Preview, un modelo de mezcla de expertos (MoE) desarrollado por Mistral AI en colaboración con NVIDIA (Nemotron Coalition). El modelo original cuenta con 95.200 millones de parámetros totales y 6.700 millones activos por token, lo que permite servir inferencia de nivel frontera en una sola GPU (H100 o H200) con una ventana de contexto de 1 millón de tokens.

La versión publicada por Xylolabs, disponible en Hugging Face bajo el ID `Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit`, aplica cuantización MXFP4 a los expertos enrutados (manteniendo los pesos bit-exactos en OCP MXFP4 con `group_size=32`), cuantización afín de 8 bits a las proyecciones de texto no enrutadas (`group_size=64`) y mantiene los pesos de visión en BF16. El resultado es un repositorio de 56,62 GB orientado a Apple Silicon, con un peso medio de 4,52 bits por parámetro y una divergencia KL media de 0,00183 frente a la referencia nativa MXFP4 + BF16.

Su relevancia radica en combinar capacidades multimodales (entrada de texto e imagen, salida de texto), razonamiento ajustable (low, high, max) y un contexto de 1M de tokens en un paquete lo suficientemente pequeño para un único acelerador. Además, al estar cuantizado en MLX y contar con un cargador Metal independiente, permite ejecutar el modelo localmente en hardware Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia `mistral_large5` |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, bit-exacto, `group_size=32`), afín 8-bit (proyecciones de texto no enrutadas, `group_size=64`), BF16 (pesos de visión); media de 4,52 bits por parámetro |
| Idiomas soportados | Aproximadamente 50 idiomas (según la model card del modelo base); lista explícita no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | Safetensors en formato MLX; tokenizador `tekken.json` (n4-v6, vocabulario de ~262k) |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |

## Arquitectura y entrenamiento

El modelo original es un transformer MoE de la familia `mistral_large5` con 95,2B de parámetros totales y 6,7B activos por token. Utiliza el tokenizador n4-v6 con un vocabulario de aproximadamente 262.000 tokens. Según la model card, Mistral 5 Nano Preview es el primer modelo preentrenado de forma conjunta con NVIDIA a través de la Nemotron Coalition. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO en la información proporcionada.

La versión de Xylolabs es una cuantización post-entrenamiento con un esquema mixto: los expertos enrutados conservan la precisión nativa OCP MXFP4 sin pérdida adicional, las proyecciones de texto no enrutadas usan cuantización afín calibrada de 8 bits y los pesos de visión permanecen en BF16. El repositorio incluye un cargador Metal independiente para Apple Silicon (`mlx_mistral_large5.py`), ya que el soporte de `mistral_large5` en `mlx-lm` seguía pendiente en el momento de la publicación.

## Capacidades

- Generación de texto, razonamiento y matemáticas.
- Entrada multimodal de imagen y texto, con salida de texto.
- Generación y comprensión de código.
- Razonamiento multi-paso con esfuerzo ajustable por petición: low, high y max.
- Ventana de contexto de 1M de tokens para documentos largos y sesiones agénticas extendidas.
- Compatibilidad con chat instructivo mediante `mistral-common` y `ChatCompletionRequest`.
- Capacidades multilingües en aproximadamente 50 idiomas.
- No se especifica en la información disponible soporte explícito de tool calling o function calling, aunque la model card incluye recomendaciones de prompting para flujos agénticos.

## Casos de uso

- Atención al cliente automatizada: con una ventana de 1M de tokens, el modelo puede mantener conversaciones multi-turno con historiales extensos y documentación de producto adjunta sin truncar el contexto.
- Generación de código en producción: el modelo ofrece capacidades de código con 6,7B de parámetros activos, lo que reduce el coste por token en pipelines de CI/CD con alto volumen de peticiones.
- Análisis de documentos largos: permite resumir, extraer información y responder preguntas sobre informes, contratos o bases de conocimiento de cientos de miles de tokens en una sola pasada.
- Flujos agénticos de múltiples pasos: el razonamiento configurable en nivel max permite tareas complejas, mientras que el nivel low reduce la latencia en subtareas simples.
- Procesamiento de imágenes con salida de texto: la entrada multimodal sirve para descripción de capturas, extracción de datos de documentos escaneados y asistencia basada en imágenes.
- Traducción multilingüe: el modelo cubre aproximadamente 50 idiomas, adecuado para traducción y adaptación de contenido en entornos empresariales.
- Ejecución local en Apple Silicon: gracias a los pesos MLX en 4,52 bits por parámetro y al cargador Metal incluido, investigadores y desarrolladores pueden ejecutar el modelo en Macs con chip Apple sin depender de GPUs NVIDIA.
- Evaluación de cuantizaciones por investigadores: la versión publicada incluye métricas de fidelidad frente a la referencia MXFP4 + BF16, útil para estudiar el impacto de los esquemas de cuantización.

## Benchmarks y rendimiento

La model card de la cuantización publica métricas de fidelidad respecto a la referencia nativa MXFP4 + BF16 sobre WikiText-2, Mistral v15 chat y texto retenido (160×512 tokens):

| Variante | Tamaño | bpw | KL media | Wiki KL | Chat KL | Held KL | Top-1 | Comprobación de respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-4bit (MXFP4 + 8-bit) | 56,62 GB | 4,52 | 0,00183 | 0,00170 | 0,00126 | 0,00253 | 98,41% | 7/7 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 56,62 GB en disco con pesos cuantizados a una media de 4,52 bits por parámetro; para el modelo original MXFP4, la model card indica 1x H100 o 1x H200 en FP8 como hardware requerido.
- GPU recomendadas: H100 o H200 para servir el modelo base; perfiles compatibles con Apple Silicon para la versión MLX.
- ¿Cabe en GPU de consumo? No hay datos específicos para tarjetas de consumo en la información disponible; el tamaño del repo (56,62 GB) supera la VRAM de la mayoría de GPUs de consumo individuales.
- Opciones de despliegue: MLX en Apple Silicon con el cargador Metal incluido (`mlx_mistral_large5.py`); otros frameworks (vLLM, llama.cpp, Ollama, TGI) no se mencionan en la información disponible para esta cuantización.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| NemoChonk-Nano-95B-A7B-Preview-MLX-4bit | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face, MLX |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (referencia) | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face, MXFP4 nativo |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada para establecer comparaciones de rendimiento o licencia con alternativas de terceros.

## Limitaciones y advertencias

- No está diseñado para diagnóstico médico, asesoramiento legal u otras decisiones de alto riesgo sin revisión humana.
- Riesgo de alucinación: no se han publicado tasas ni evaluaciones de alucinación en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de idioma: aunque se indican aproximadamente 50 idiomas, no se detalla la lista ni el rendimiento por idioma.
- Licencia: Mistral 5 Ecosystem Open-Weight License, con condiciones de uso comercial que deben revisarse en el archivo `LICENSE.md` antes de desplegar en producción.
- El soporte de `mistral_large5` en `mlx-lm` no estaba disponible en el momento de la publicación; la ejecución depende del cargador independiente incluido en el repositorio.
- Etiquetas think: la model card no menciona explícitamente su uso, aunque el modelo dispone de esfuerzo de razonamiento configurable.
- El registro de parámetros de Hugging Face está marcado como no verificado.
- No hay datos de latencia ni throughput para dimensionar cargas de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral AI en Hugging Face: https://huggingface.co/mistralai
- Benchmark detallado: BENCHMARKS.md en el repositorio de Hugging Face del modelo
