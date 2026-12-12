# OsaurusAI/Unlimited-SVG-MXFP8

## Resumen

Unlimited-SVG-MXFP8 es una cuantización calibrada en formato MXFP8 del modelo baidu/Unlimited-SVG, desarrollado por el equipo multimodal ERNIE de Baidu y empaquetado por OsaurusAI para su uso en Apple Silicon mediante MLX y la herramienta vmlx. El modelo resuelve un problema concreto: convertir imágenes raster (logos, iconos, maquetas de interfaz, gráficos, diagramas, planos de CAD e ilustraciones) en código SVG estructurado y editable.

La arquitectura combina un codificador visual DeepEncoder (sam_vit_b + clip-l-14-224) con un decodificador MoE de tipo DeepseekOCR de 3.300 millones de parámetros totales y aproximadamente 500 millones activos, con 12 capas, 64 expertos enrutados más 2 compartidos y top-6 activo. La ventana de contexto es de 32.000 tokens.

Esta versión cuantizada reduce el peso de 6,67 GB en BF16 a 3,83 GB en un único shard safetensors alineado, manteniendo el codificador visual, las normas y los routers MoE en FP16. Es relevante para desarrolladores que necesitan vectorización de imágenes en local sobre hardware Apple, con una velocidad de decodificación de unas 225 tok/s en un M5 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepseekOCRForCausalLM (model_type: deepseekocr), MoE con codificador visual DeepEncoder |
| Parametros totales | 3.336.106.240 (3,3B) |
| Parametros activos | Aproximadamente 0,5B (top-6 de 64 expertos enrutados + 2 compartidos) |
| Longitud de contexto | 32.000 tokens |
| Tipos de cuantizacion | MXFP8 calibrado (e4m3 + escala compartida e8m0, group_size=32, bits=8); variante JANG_4K mixta 4/8 bits disponible por separado |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), un único shard alineado de 3,83 GB; librería mlx |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura mixta visión-lenguaje. El codificador visual DeepEncoder combina sam_vit_b y clip-l-14-224 para comprimir la imagen de entrada, y el decodificador es un transformer MoE de 12 capas con 64 expertos enrutados y 2 compartidos, activando top-6 por token. Esta configuración mantiene un coste de cómputo bajo (unos 0,5B parámetros activos) pese a los 3,3B totales. El contexto alcanza los 32.000 tokens, suficiente para secuencias SVG largas y estructuradas.

La cuantización aplicada por OsaurusAI es MXFP8 calibrada, no un simple round-to-nearest. Según la model card, la calibración reduce la divergencia KL frente al modelo BF16 original un 23,1% en global y un 45,7% en el modo 2048×2048, y eleva la concordancia top-1 de tokens del 94,69% al 95,97%. El codificador visual, las capas de normalización y los routers MoE se mantienen en FP16 para preservar la calidad. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset original de Baidu.

## Capacidades

- Conversión de imágenes raster a SVG editable: genera código `...` estructurado a partir de logos, iconos, gráficos, diagramas, maquetas de UI, planos y ilustraciones.
- Procesamiento de imágenes a resolución 1024×1024 y 2048×2048.
- Comprensión imagen-texto (pipeline image-text-to-text) con prompt de tipo `SVG:`.
- Generación de trazos vectoriales variables según temperatura de muestreo (baja para geometría precisa, más alta para fotos naturales).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Modo thinking, visión adicional o audio: no disponible.

## Casos de uso

- Vectorización de logotipos e iconos: el modelo convierte un PNG o JPG de un logo en SVG editable, adecuado para equipos de diseño que necesitan reconstruir activos vectoriales sin redibujar manualmente.
- Reconstrucción de maquetas de interfaz: a partir de una captura de pantalla de una UI, genera SVG de los componentes, útil para prototipado rápido y documentación de diseño.
- Digitalización de planos y diagramas CAD: con temperatura baja (0,0–0,3) produce trazos geométricos precisos sobre planos de planta y esquemas técnicos.
- Generación de gráficos vectoriales para publicaciones: convierte gráficos de barras, líneas o sectores en SVG escalable para informes y webs.
- Automatización de pipelines de diseño en local: al ejecutarse sobre MLX en Apple Silicon con 3,83 GB de pesos, permite integrar la vectorización en flujos de trabajo sin depender de la nube.
- Extracción de ilustraciones para edición posterior: convierte ilustraciones raster en SVG con trazos variados (temperatura 0,5–0,8) que luego se retocan en herramientas vectoriales.
- Procesamiento por lotes de activos gráficos: la velocidad de unas 225 tok/s en M5 Max permite vectorizar conjuntos de imágenes en local con latencia baja.

## Benchmarks y rendimiento

Datos de verificación publicados en la model card (M5 Max, 16 imágenes de prueba en 6 dominios, 1024×1024 y 2048×2048):

| Metrica | MXFP8 sin calibrar (RTN) | MXFP8 calibrado (publicado) |
|---|---:|---:|
| KL frente a BF16 (global) | 0,04365 | 0,03356 (-23,1%) |
| KL frente a BF16 (2048×2048) | 0,02877 | 0,01562 (-45,7%) |
| Concordancia top-1 de tokens vs BF16 | 94,69% | 95,97% |
| Validez XML del SVG generado | — | 100% (5/5) |
| Tiempo de carga en vmlx-swift (M5 Max) | — | 2,3 s |
| Velocidad de decodificación (M5 Max) | — | ~225 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/espacio de pesos: 3,83 GB para el shard MXFP8 (frente a 6,67 GB en BF16).
- Hardware objetivo: Apple Silicon con MLX; verificado en Apple M5 Max.
- Cabe en equipos consumer Apple con memoria unificada suficiente (a partir de 8 GB, aunque se recomienda 16 GB o más para margen de contexto y procesamiento de imágenes a 2048×2048).
- GPU NVIDIA (A100, H100, RTX 4090): no disponible; el paquete está orientado a MLX, no a CUDA.
- Despliegue: librería MLX, vmlx-swift (versión mínima de Osaurus 1.0.20) y el fichero osaurus.json incluido.
- Latencia y throughput: carga en 2,3 s y ~225 tok/s de decodificación en M5 Max; la variante JANG_4K alcanza ~375 tok/s en el mismo hardware.
- vLLM, llama.cpp, Ollama o TGI: no disponibles para este paquete MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG-MXFP8 (este) | 3,3B totales / ~0,5B activos | 32K | MXFP8, MLX (Apple Silicon) | MIT | Hugging Face, 7 descargas |
| baidu/Unlimited-SVG (BF16) | 3,3B totales / ~0,5B activos | 32K | BF16, safetensors | MIT | Hugging Face (modelo base) |
| OsaurusAI/Unlimited-SVG-JANG_4K | 3,3B totales / ~0,5B activos | 32K | Mixto 4/8 bits, MLX | MIT | Hugging Face |
| Alternativas raster-a-SVG de otros autores | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a las variantes del mismo modelo base, ya que la información proporcionada no incluye otros modelos comparables de vectorización.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en conversión raster-a-SVG; no es un modelo de propósito general.
- Idiomas soportados no documentados; el rendimiento multilingüe es incierto.
- Riesgo de alucinación visual: puede generar trazos o elementos que no existen en la imagen original, especialmente con temperaturas altas.
- La validez XML del SVG se verificó solo en 5 imágenes de prueba; no hay garantía de SVG bien formado en todos los casos.
- Requiere hardware Apple Silicon con MLX; no es desplegable en GPU NVIDIA ni en entornos CUDA estándar.
- La versión mínima de Osaurus es 1.0.20; versiones anteriores pueden no cargar el bundle.
- El prompt debe incluir `SVG:` (y `<image>` en MLX/transformers en crudo); un formato incorrecto degrada la salida.
- Licencia MIT permite uso comercial, pero se recomienda mantener la atribución a Baidu ERNIE Multimodal Team y a OsaurusAI.
- Modelo con muy pocas descargas (7) y sin likes; madurez de la comunidad limitada.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/OsaurusAI/Unlimited-SVG-MXFP8
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Variante JANG_4K: https://huggingface.co/OsaurusAI/Unlimited-SVG-JANG_4K
- Osaurus: https://osaurus.ai
