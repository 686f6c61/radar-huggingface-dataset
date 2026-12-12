# quantum-suite/SkyReels-V3-R2V-Quantum-MLX

## Resumen

SkyReels-V3-R2V-Quantum-MLX es una cuantización en formato MLX del modelo SkyReels-V3-R2V-14B de Skywork, un generador de vídeo de referencia a vídeo (reference-to-video, R2V) que produce clips cortos a partir de una a cuatro imágenes de referencia y un prompt de texto. La particularidad del modelo es la consistencia de sujeto: las imágenes de referencia no son el primer fotograma del clip, sino que actúan como identidad visual (personaje, animal, objeto o lugar) que se mantiene reconocible durante toda la secuencia. La versión aquí descrita no es un lanzamiento oficial de Skywork, sino una conversión realizada por el usuario quantum-suite para ejecutarse en Apple Silicon mediante la librería MLX.

El modelo se apoya en el denoiser de 14B de Wan 2.1, un text encoder umT5-XXL y el VAE de Wan 2.1 (16 canales latentes). La conversión cuantiza el denoiser y el text encoder en tres anchos (8, 6 y 4 bits) con cuantización afín de MLX y tamaño de grupo 64, reduciendo la descarga original de 52 GB a 22,9 GB (q8), 18,2 GB (q6) o 13,5 GB (q4). El resultado es un paquete autocontenido que se instala desde las aplicaciones de Quantum Suite y se carga por ruta lógica, no como un reemplazo directo de PyTorch o diffusers.

Es relevante porque permite ejecutar un modelo de generación de vídeo de 14B en equipos Mac con memoria unificada, un escenario tradicionalmente reservado a GPUs de datacenter. A cambio, los tiempos de render son altos: un clip de 2 segundos a 848 × 480 con 8 pasos tarda unos 665 segundos en un Mac de 96 GB con la variante q8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Denoiser transformer de Wan 2.1 14B con ruta de imágenes de referencia; text encoder umT5-XXL; VAE Wan 2.1 (16 canales latentes); sampler UniPC flow (shift 5) |
| Parametros totales | 14B en el denoiser (el text encoder umT5-XXL añade parámetros adicionales; el total combinado no está desglosado en la información disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vídeo; la ventana se define por número de fotogramas y resolución, no por tokens de texto) |
| Tipos de cuantizacion | MLX affine 8, 6 y 4 bits, group size 64 (variantes q8, q6, q4); embeddings, norms, biases, modulación y VAE sin cuantizar |
| Idiomas soportados | en, zh |
| Licencia | Skywork Community License (license_name: skywork-community-license) |
| Formato de pesos | MLX (carpetas q8/, q6/, q4/ con text_encoder/, tokenizer/, transformer/ y vae/; manifiesto quantum-model.json con tamaño y SHA-256) |

## Arquitectura y entrenamiento

La arquitectura reproduce el denoiser de Wan 2.1 de 14B con una modificación clave: cada imagen de referencia se coloca sobre un lienzo blanco del tamaño del vídeo, se codifica con el VAE en un fotograma latente y se añade tras los fotogramas latentes del vídeo (hasta cuatro referencias). De este modo el denoiser atiende a las referencias en todas las capas y la salida se recorta a los fotogramas del vídeo, evitando que el clip comience por las imágenes de entrada. El pipeline emplea el text encoder umT5-XXL, el VAE de Wan 2.1 y un sampler UniPC flow con shift 5, 8 pasos por defecto y un forward por paso, sin guidance.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card se centra en la conversión a MLX y en la verificación numérica frente al código oficial de SkyReels-V3 (commit 28c771e). La innovación técnica destacable de esta versión es la cuantización afín de MLX con group size 64 aplicada a todas las capas lineales grandes del denoiser y del text encoder, manteniendo sin cuantizar embeddings, norms, biases, modulación y VAE. La conversión se validó contra la implementación PyTorch en formas pequeñas (denoiser con cuatro, una y ninguna referencia, sampler, preparación de referencias y ejecución extremo a extremo), con coincidencia hasta el redondeo de float32.

## Capacidades

- Generación de vídeo de referencia a vídeo: produce clips de 5 segundos a 24 fps en 848 × 480 o 1280 × 720 a partir de un prompt y de una a cuatro imágenes de referencia.
- Consistencia de sujeto: mantiene reconocible un personaje, animal, objeto o lugar a lo largo del clip, sin que las referencias sean el primer fotograma.
- Soporte de múltiples referencias simultáneas (hasta cuatro), útil para escenas con varios sujetos.
- Generación de vídeo sin audio.
- Comprensión de prompts en inglés y chino (idiomas declarados del modelo).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo generativo de vídeo, no un LLM conversacional.
- No se documentan capacidades de visión general, audio ni modo thinking.

## Casos de uso

- Creación de contenido con personaje recurrente: a partir de dos o tres imágenes de un personaje, generar clips en escenarios nuevos manteniendo su apariencia, útil para series cortas o storyboards.
- Publicidad de producto: introducir fotos de un producto y un prompt de escena para obtener un vídeo promocional de 5 segundos con el producto reconocible.
- Contenido para redes sociales en local: renderizar clips de 848 × 480 en un Mac de 64 GB o menos, sin depender de servicios en la nube.
- Previsualización de escenas para animación: probar variaciones de iluminación, cámara y acción sobre un diseño de personaje antes de producir el clip final.
- Mascotas y marcas: generar vídeos de un animal o logotipo concreto en contextos distintos conservando su identidad visual.
- Prototipado de vídeo en investigación: usar la variante q4 (9,7 GB de pico en un Mac de 96 GB) para iteraciones rápidas a baja resolución (448 × 256, 17 fotogramas, 4 pasos) antes de lanzar renders en q8.
- Demostraciones y material docente: producir clips cortos de ejemplo en un portátil Apple Silicon sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, VBench u otros) en la información disponible. La model card sí incluye mediciones de rendimiento de la conversión:

| Variante | Configuración | Tiempo | Memoria MLX pico | Calidad frente a q8 |
|---|---|---|---|---|
| q8 | 848 × 480, 49 fotogramas (2 s), 8 pasos, 1 referencia, Mac 96 GB | 665 s | 22,5 GB | referencia |
| q6 | 448 × 256, 17 fotogramas, 4 pasos, 1 referencia, Mac 96 GB | 34 s | 13,2 GB | PSNR 34,3 dB |
| q4 | 448 × 256, 17 fotogramas, 4 pasos, 1 referencia, Mac 96 GB | 33 s | 9,7 GB | PSNR 25,1 dB (coherente a ojo) |

La model card advierte de que 5 segundos a 720p pueden superar una hora de render en un Mac. Las variantes q6 y q4 se comprobaron con un clip pequeño cada una y no se midieron más a fondo.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con memoria unificada; la model card cita un Mac de 96 GB para las mediciones y recomienda 848 × 480 como tamaño práctico en equipos de 64 GB o menos.
- VRAM/memoria estimada: pico de 22,5 GB en q8, 13,2 GB en q6 y 9,7 GB en q4 para las configuraciones medidas; el tamaño en disco es de 22,9 GB (q8), 18,2 GB (q6) y 13,5 GB (q4).
- GPU: no se documenta soporte para A100, H100 ni RTX 4090; los pesos son MLX y no son un reemplazo directo para PyTorch o diffusers. Para esas GPUs debe usarse el modelo original Skywork/SkyReels-V3-R2V-14B.
- Despliegue: aplicaciones de Quantum Suite (por ejemplo, Quantum Image Studio) mediante el almacén de modelos compartido, que descarga, verifica tamaños y hashes y carga por ruta lógica.
- Latencia y throughput: 665 s para 2 s de vídeo a 848 × 480 en q8; 33-34 s para 448 × 256 con 17 fotogramas y 4 pasos en q6/q4. No se documenta throughput en fotogramas por segundo de forma agregada.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Contexto/duración | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SkyReels-V3-R2V-Quantum-MLX (este) | 14B (denoiser) | MLX q8/q6/q4 | clips de 5 s, 24 fps, 848 × 480 o 1280 × 720 | Skywork Community License | Hugging Face (quantum-suite) |
| Skywork/SkyReels-V3-R2V-14B | 14B (denoiser) | PyTorch safetensors (52 GB) | clips de 5 s, 24 fps, 848 × 480 o 1280 × 720 | Skywork Community License | Hugging Face (Skywork) |
| Wan-AI/Wan2.1 | no disponible en la información proporcionada | PyTorch | no disponible | no disponible | Hugging Face (Wan-AI) |

La comparación con otros modelos de referencia a vídeo de la misma categoría (por ejemplo, variantes de Wan 2.2 o modelos propietarios) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Skywork: la conversión y el empaquetado los realiza quantum-suite; los términos aplicables son la Skywork Community License y las condiciones del repositorio original.
- Restricciones de licencia: la licencia es "other" con nombre skywork-community-license; debe revisarse el PDF antes de cualquier uso comercial.
- Idiomas limitados a inglés y chino; no se garantiza calidad en castellano.
- Riesgo de alucinación visual: el modelo puede generar movimientos, anatomías o físicas incoherentes, especialmente en q4 (PSNR 25,1 dB frente a q8).
- Sin audio: los clips son mudos.
- Coste de render elevado: 5 segundos a 720p pueden superar una hora en un Mac; no es adecuado para generación interactiva en tiempo real.
- Solo Apple Silicon: los pesos MLX no funcionan en CUDA ni en GPUs de datacenter; para esos entornos hay que usar el modelo original.
- Las variantes q6 y q4 solo se validaron con un clip pequeño cada una; su calidad no está medida de forma exhaustiva.
- No se documentan sesgos específicos, pero al ser un modelo generativo de vídeo entrenado con datos no descritos, pueden aparecer sesgos de representación.
- El pipeline no soporta tool calling ni agentes; no debe confundirse con un LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quantum-suite/SkyReels-V3-R2V-Quantum-MLX
- Modelo base: https://huggingface.co/Skywork/SkyReels-V3-R2V-14B
- Repositorio de código de referencia SkyReels-V3: https://github.com/SkyworkAI/SkyReels-V3
- Repositorio de Wan (text encoder, VAE y tokenizer): https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Aplicación Quantum Image Studio: https://github.com/exalandru/Quantum-Image-Studio
- Licencia Skywork Community License (PDF): https://huggingface.co/quantum-suite/SkyReels-V3-R2V-Quantum-MLX/blob/main/LICENSE.pdf
