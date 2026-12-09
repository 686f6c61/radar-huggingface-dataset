# zaltahir/Unlimited-SVG-NVFP4

## Resumen

Unlimited-SVG-NVFP4 es una versión cuantizada del modelo baidu/Unlimited-SVG, desarrollada por el equipo multimodal de Baidu ERNIE. Se trata de un modelo multimodal de tipo image-text-to-text especializado en la conversión de imágenes a SVG (gráficos vectoriales escalables), capaz de generar código SVG que reproduce fielmente ilustraciones, gráficos, diagramas y fotografías de entrada. La cuantización ha sido realizada por el usuario zaltahir y publicada bajo licencia MIT.

El modelo emplea una arquitectura deepseek_vl_v2 con mezcla de expertos (MoE), con 2.125 millones de parámetros totales y un tamaño en disco de 3,01 GB tras la cuantización NVFP4, frente a los 6,67 GB del original en BF16. Esta reducción de tamaño se traduce en una mejora de velocidad de decodificación de entre 1,37× y 1,48× según el escenario, manteniendo una calidad de generación de SVG prácticamente idéntica (SSIM de 0,812 frente a 0,809 del original).

La relevancia de esta ficha radica en que demuestra un flujo de cuantización NVFP4 sobre un modelo MoE multimodal para su despliegue eficiente en GPUs Blackwell con vLLM, un caso de uso cada vez más habitual para reducir costes de inferencia sin sacrificar calidad perceptible en tareas de generación estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_vl_v2 (transformer multimodal con mezcla de expertos) |
| Parametros totales | 2.125.000.960 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configurado en el servidor vLLM) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 (atención, expertos compartidos y primera capa MLP) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base baidu/Unlimited-SVG emplea una arquitectura deepseek_vl_v2, que combina un codificador visual con un transformer de lenguaje con mezcla de expertos (MoE). La versión cuantizada mantiene intactos el codificador de visión, las embeddings y la cabeza de lenguaje (`lm_head`), mientras que los expertos enrutados se han cuantizado a NVFP4 y la atención, los expertos compartidos y la primera capa MLP se han convertido a FP8. La cuantización se realizó con las herramientas compressed-tensors y llm-compressor, y el resultado está empaquetado para su uso con vLLM.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo base en la información proporcionada. La model card del autor de la cuantización se limita a documentar el proceso de conversión, los ajustes de despliegue y las métricas comparativas de velocidad y calidad frente al original en BF16.

## Capacidades

- Generación de código SVG a partir de imágenes de entrada (image-to-svg), incluyendo ilustraciones, gráficos, diagramas y fotografías.
- Generación de SVG válido y renderizable: en las pruebas del autor se obtuvieron 24 SVG válidos de 24 muestras (8 imágenes × 3 muestras).
- Procesamiento multimodal image-text-to-text: acepta una imagen por prompt (límite configurado en el servidor de referencia).
- Generación de secuencias largas: el servidor de referencia se configura con `--max-model-len 32768`, lo que permite SVGs extensos.
- Control de temperatura para distintos tipos de contenido: 0–0,3 recomendado para gráficos, diagramas y CAD; 0,5–0,8 para fotografías.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, audio ni modo thinking.

## Casos de uso

- Vectorización automática de logotipos e ilustraciones: el modelo convierte imágenes raster en SVG editables, lo que permite a equipos de diseño obtener activos vectoriales reutilizables sin trazado manual. La fidelidad medida (SSIM 0,812) es adecuada para ilustraciones y fotografías.
- Digitalización de gráficos y diagramas técnicos: con temperaturas bajas (0–0,3), el modelo reproduce gráficos de barras, líneas y diagramas de flujo como SVG estructurado, útil para informes y documentación técnica.
- Generación de activos vectoriales para CAD y planos: la configuración de temperatura baja recomendada para CAD sugiere su uso en la conversión de bocetos o capturas de planos en geometría vectorial.
- Pipeline de conversión por lotes en servidor: con vLLM y `--max-num-seqs` ajustable (probado hasta 16 peticiones simultáneas) y un throughput de 907 tok/s con 16 peticiones, el modelo puede integrarse en servicios de conversión masiva de imágenes a SVG.
- Prototipado rápido en herramientas de diseño: la inferencia a 376 tok/s en una sola petición de 4.096 tokens permite respuestas interactivas en asistentes de diseño que sugieren versiones vectoriales de un boceto.
- Reproducción de infografías y material editorial: la ventana de contexto de 32.768 tokens permite generar SVGs complejos con muchos elementos, adecuado para infografías y páginas de revista.
- Despliegue en hardware de consumo: al ocupar solo 2,84 GiB de VRAM para los pesos, cabe en GPUs consumer como la RTX 5060 Ti de 16 GB usada en las pruebas, lo que facilita prototipos locales.

## Benchmarks y rendimiento

Los datos disponibles provienen de las pruebas del autor de la cuantización en una RTX 5060 Ti de 16 GB con vLLM 0.33.0, comparando el original en BF16 con esta versión NVFP4.

| Metrica | BF16 original | Unlimited-SVG-NVFP4 |
|---|---|---|
| Tamano en disco | 6,67 GB | 3,01 GB |
| VRAM para pesos | 6,24 GiB | 2,84 GiB |
| Velocidad de decodificacion, 1 peticion, 4.096 tokens | 256,8 tok/s | 376,4 tok/s (1,47×) |
| Velocidad de decodificacion, 1 peticion, 12.288 tokens | 226,4 tok/s | 310,9 tok/s (1,37×) |
| Throughput, 16 peticiones simultaneas | 612 tok/s | 907 tok/s (1,48×) |
| Similitud SVG-imagen (SSIM, mayor es mejor) | 0,809 | 0,812 |
| SVGs validos (8 imagenes × 3 muestras) | 24/24 | 24/24 |
| Divergencia KL respecto al original (menor es mejor) | – | 0,039 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,84 GiB solo para los pesos en NVFP4; el consumo total depende de la caché KV y del procesador multimodal (la configuración de referencia usa `--gpu-memory-utilization 0.8`).
- GPU recomendadas: GPUs Blackwell (serie RTX 50, B100/B200) para soporte nativo de NVFP4; en GPUs anteriores vLLM recurre a los kernels Marlin.
- Cabe en GPU consumer: sí, se probó en una RTX 5060 Ti de 16 GB.
- Opciones de despliegue: vLLM 0.33.0 con `--moe-backend marlin --linear-backend marlin --attention-backend FLASHINFER`. No se ha probado la carga con transformers.
- Latencia y throughput: 376,4 tok/s en decodificación de una petición a 4.096 tokens y 907 tok/s de throughput con 16 peticiones simultáneas en la RTX 5060 Ti de referencia.
- Requiere aplicar un parche al procesador de imágenes de vLLM (`BASE_SIZE = 2048`, `IMAGE_SIZE = 2048`, `CROP_MODE = False`) para usar una vista única de 2048 × 2048 sin tiling.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG-NVFP4 (esta ficha) | 2.125 M | 32.768 | NVFP4/FP8, safetensors | MIT | Hugging Face |
| baidu/Unlimited-SVG (BF16) | 2.125 M | 32.768 (configurable) | BF16, safetensors | MIT | Hugging Face |
| Alternativas de image-to-svg | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que en la información proporcionada no se identifican otros modelos comparables de conversión de imagen a SVG con datos verificables.

## Limitaciones y advertencias

- La cuantización no ha sido probada con la librería transformers; solo se ha validado con vLLM 0.33.0.
- No se ha probado en GPUs distintas de Blackwell; en GPUs anteriores vLLM usa los kernels Marlin, pero el rendimiento no está verificado.
- No se ha probado con más de 16 peticiones simultáneas ni con temperaturas distintas de 0,6.
- Los resultados de calidad provienen de un conjunto de prueba pequeño de 8 imágenes, por lo que la generalización a otros dominios no está garantizada.
- Los gráficos obtienen una puntuación ligeramente inferior en SSIM que el original (0,96 frente a 0,97).
- El modelo base puede presentar sesgos y riesgo de alucinación propios de los modelos generativos; no se documentan análisis específicos en la información disponible.
- El límite de una imagen por prompt está impuesto por la configuración del servidor de referencia, no necesariamente por el modelo.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datos de entrenamiento originales.
- El despliegue requiere aplicar un parche manual al código de vLLM, lo que añade complejidad operativa y fragilidad ante actualizaciones de la librería.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/zaltahir/Unlimited-SVG-NVFP4
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Página del proyecto Unlimited SVG Works: https://unlimited-svg.github.io/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Cliente de ejemplo `infer_vllm.py` (referenciado en la model card del modelo base): https://huggingface.co/baidu/Unlimited-SVG#vllm
