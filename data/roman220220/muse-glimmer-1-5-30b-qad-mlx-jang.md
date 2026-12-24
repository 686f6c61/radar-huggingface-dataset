# roman220220/Muse-Glimmer-1.5-30B-qad-mlx-jang

## Resumen

Muse-Glimmer-1.5-30B-qad-mlx-jang es un repositorio de cuantización (Aml/MLX) del modelo multimodal Muse Glimmer 1.5 30B de Meta, orientado a inferencia local en Apple Silicon. No es un modelo entrenado de cero: reproduce en formato MLX los pesos INT4 entrenados por Meta mediante *quantization-aware distillation* (QAD) y añade una torre de visión (ViT de 50 capas) en 8 bits, con un total de 16,9 GB (14,8 GB de texto y 2,1 GB de visión). El autor del repositorio es `roman220220` y el modelo base es `meta-models/Muse-Glimmer-1.5-30B-INT4`.

La relevancia de esta versión está en que Meta publicó los pesos INT4 en un formato empaquetado que ningún runtime carga directamente. Este repositorio copia los códigos de 4 bits entrenados sin recuantizar (el empaquetado de Meta, dos códigos por byte con nibble bajo primero leído como uint32 little-endian, coincide con el de MLX) y añade la torre de visión cuantizada de forma independiente, lo que evita la degradación que produce recuantizar los pesos ya cuantizados.

El modelo conserva la modalidad texto-imagen (pipeline `image-text-to-text`), se distribuye bajo licencia Apache 2.0 y requiere un fork de `mlx-lm` (PR #78) para el diseño de posiciones de visión y para decodificación especulativa con el drafter DFlash 2 sobre modelos de ventana deslizante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas globales y de ventana deslizante, más torre de visión ViT de 50 capas y adaptador de proyección visión→texto |
| Parametros totales | 30B (según la denominación del modelo; el recuento del repositorio no está verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se menciona una ventana global de 13 capas y un límite de 16.384 tokens de vídeo por petición) |
| Tipos de cuantizacion | Lenguaje: 4-bit afín, grupo 128 (códigos QAD de Meta); torre de visión: 8-bit RTN, grupo 64; normas y adaptador de visión en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo base fue entrenado por Meta: un modelo de lenguaje cuantizado a 4 bits mediante *quantization-aware distillation* (QAD) con activaciones de 8 bits y caché KV de 4 bits en las 13 capas globales. El repositorio de `roman220220` no reentrena nada: hace un repack byte a byte de los códigos de 4 bits de Meta, convirtiendo los grupos de 256 de Meta en dos grupos de 128 de MLX con la misma escala y offset (el sesgo de MLX es offset × escala). Solo se redondean escala y sesgo, almacenados en bf16.

La torre de visión proviene de la versión BF16 y se cuantiza a 8 bits con RTN (grupo 64), manteniendo `patch_embedding` en bf16; el adaptador de visión y la proyección visión→texto vienen de la versión INT4 de Meta (entrenados por Meta junto con el modelo de lenguaje cuantizado) y se mantienen en bf16. El pipeline de vídeo (2 fotogramas por segundo, pares de fotogramas, features con pooling 2×2 y marcas de tiempo por par) sigue la referencia. Se documenta la compatibilidad con el drafter DFlash 2 para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento, con control de esfuerzo de razonamiento mediante argumento de plantilla de chat (`low`, `medium`, `high`, `xhigh`; por defecto `xhigh`).
- Comprensión de imágenes (image-text-to-text): descripción de fotos y transcripción de texto en imagen; en pruebas del autor transcribió exactamente dos imágenes con texto y describió correctamente una foto.
- Comprensión de vídeo: entrada mediante `video_url` (base64 MP4), decodificada con PyAV o ffmpeg, a 2 fps, con features agrupadas 2×2 y marcas de tiempo por par; máximo de 16.384 tokens de vídeo por petición (los vídeos más largos se muestrean con menor densidad).
- Tool calling / function calling: a través de `mlx_lm.server` una llamada a herramienta se devuelve como entrada `tool_calls` válida, con y sin drafter.
- Capacidad multilingüe: no disponible.

## Casos de uso

- Atención al cliente multimodal: el modelo acepta imágenes en formato `image_url` y texto en conversaciones multi-turno, lo que permite gestionar consultas con capturas de pantalla o fotos de producto en una app local de macOS sin salida de datos.
- Transcripción de documentos escaneados en local: la torre de visión en 8 bits mantiene alta fidelidad (similitud coseno 0,998–0,9995 frente a la torre sin cuantizar) y transcribe texto de imágenes con precisión según las pruebas del autor.
- Automatización de agentes con herramientas: el servidor `mlx_lm.server` expone una API compatible con OpenAI y devuelve `tool_calls` estructurados, adecuado para agentes multi-paso en escritorio.
- Análisis de vídeo de vigilancia o grabaciones cortas: con el fork de `mlx-lm` (PR #78) se procesan vídeos a 2 fps con marcas de tiempo por par, útil para resúmenes de escena, orden de acciones y colores.
- Asistencia a la programación en local: aunque no hay benchmarks publicados, el formato de chat y el tool calling permiten integrarlo en flujos de edición de código en Apple Silicon, con decodificación especulativa mediante el drafter DFlash 2 para reducir latencia.
- Evaluación e investigación de cuantización: el repositorio documenta PPL, divergencia KL y similitud de features frente al modelo entrenado, lo que lo convierte en un caso de estudio reproducible para investigar QAD y cuantización de torres de visión.
- Despliegue en estaciones de trabajo macOS con requisito de privacidad: todo el proceso (descarga, inferencia y API) puede ejecutarse sin conexión mediante LLMTray.

## Benchmarks y rendimiento

Datos medidos por el autor frente al modelo entrenado exacto (fórmula de desquantización de Meta, bf16 denso), 16 ventanas de 1024 tokens:

| Conjunto | PPL modelo entrenado | PPL este repositorio | KL divergencia media | Mismo token top-1 |
|---|---|---|---|---|
| wikitext-2 | 6,930 | 6,924 | 0,0013 | 98,7 % |
| Código Python | 1,944 | 1,947 | 0,0012 | 99,3 % |

Similitud coseno de features de imagen frente a la torre sin cuantizar (media / mínimo sobre tokens de imagen):

| Torre | Foto 640×480 | Texto ancho 1400×300 | Lista vertical 360×1100 |
|---|---|---|---|
| Este repositorio (8-bit) | 0,998 / 0,89 | 0,9995 / 0,98 | 0,999 / 0,95 |
| Torre de la versión INT4 de Meta (4/8-bit, post-entrenamiento) | 0,953 / 0,24 | 0,992 / 0,68 | 0,975 / 0,36 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Repositorio de 16,9 GB (texto 14,8 GB, visión 2,1 GB); el modelo está diseñado para Apple Silicon con MLX, no para CUDA.
- VRAM/unified memory estimada: no disponible de forma explícita; el tamaño de pesos de 16,9 GB implica que el equipo debe disponer al menos de esa capacidad de memoria unificada más el margen de activaciones y caché bf16.
- GPU recomendadas: Apple Silicon con MLX (no se detallan modelos concretos de chip); GPU NVIDIA no soportadas por esta build.
- Opciones de despliegue: `mlx_lm.server` con el fork `ipsupport-llc/mlx-lm` (PR #78) y drafter opcional `roman220220/Muse-Glimmer-1.5-30B-DFlash2-mlx`; para llama.cpp existe la build GGUF `roman220220/Muse-Glimmer-1.5-30B-GGUF-jang-imatrix`; la app LLMTray para macOS permite uso directo.
- Latencia y throughput: el autor indica explícitamente que aún no se han cronometrado en Mac.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantización | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-qad-mlx-jang (este) | Modelo de lenguaje + visión, para MLX | 4-bit texto (QAD), 8-bit visión | safetensors MLX | Apache 2.0 | Hugging Face, 86 descargas |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | Modelo de lenguaje + visión, pesos empaquetados por Meta | 4-bit QAD | Formato empaquetado (no cargable directamente) | Apache 2.0 | Hugging Face |
| roman220220/Muse-Glimmer-1.5-30B-GGUF-jang-imatrix | Mismo modelo para llama.cpp | GGUF imatrix | GGUF | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | Referencia sin cuantizar | bf16 | safetensors | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de 30B en la información proporcionada.

## Limitaciones y advertencias

- El stock de `mlx-lm` lee la tabla de posiciones de imagen con el diseño 1.0 (alto y ancho intercambiados), lo que degrada notablemente las imágenes (coseno de features ≈ 0,9); es obligatorio usar el fork con PR #78 hasta que se integre upstream.
- Requiere instalar `mlx-lm` desde el fork: `pip install git+https://github.com/ipsupport-llc/mlx-lm.git@main`.
- Meta entrenó con activaciones de 8 bits y caché KV de 4 bits en las 13 capas globales, pero MLX ejecuta activaciones bf16 y caché bf16, al igual que el GGUF de Meta en llama.cpp; el comportamiento no será idéntico bit a bit al original.
- El autor no ha medido latencia ni throughput en Mac; no hay datos de rendimiento en producción.
- Los idiomas soportados no están documentados en el repositorio; la licencia Apache 2.0 permite uso comercial con atribución.
- Riesgo de alucinación y sesgos heredados del modelo base de Meta; el autor remite a la model card del modelo base para el alcance, el formato de tool calling y las limitaciones.
- El alcance del recuento de parámetros no está verificado; no deben inferirse tamaño de pesos ni VRAM más allá de los 16,9 GB del repositorio.
- Límite de 16.384 tokens de vídeo por petición; los vídeos más largos se muestrean con menor densidad.

## Enlaces

- Hugging Face: https://huggingface.co/roman220220/Muse-Glimmer-1.5-30B-qad-mlx-jang
- Modelo base INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo base BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash 2: https://huggingface.co/roman220220/Muse-Glimmer-1.5-30B-DFlash2-mlx
- Build GGUF para llama.cpp: https://huggingface.co/roman220220/Muse-Glimmer-1.5-30B-GGUF-jang-imatrix
- Fork de mlx-lm: https://github.com/ipsupport-llc/mlx-lm
- Código y método: https://github.com/rromenskyi/quant-ternary
- LLMTray (macOS): https://www.ipsupport.us/llmtray/
- Releases LLMTray: https://github.com/ipsupport-llc/llmtray/releases/latest/download/LLMTray-Full.dmg
- Repositorio LLMTray: https://github.com/ipsupport-llc/llmtray
- IPSupport: https://www.ipsupport.us
