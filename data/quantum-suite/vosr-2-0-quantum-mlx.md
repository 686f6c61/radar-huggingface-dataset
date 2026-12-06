# quantum-suite/VOSR-2.0-Quantum-MLX

## Resumen

VOSR 2.0 Quantum MLX es una conversión no oficial del modelo de superresolución generativa VOSR 2.0 (1.4B parámetros) al formato MLX para Apple Silicon, publicada por el usuario quantum-suite. El modelo original, desarrollado por el grupo de investigación de Rongyuan Wu et al. y presentado en arXiv 2604.03225 (CVPR 2026), es un modelo generativo de superresolución de imagen de un solo paso que emplea una arquitectura DiT (Diffusion Transformer) junto con un codificador visual DINOv2 ViT-L/14 y un VAE 2-D heredado de Qwen-Image. Esta conversión empaqueta los tres componentes en float16 para su ejecución en hardware Apple mediante la librería MLX.

El repositorio no contiene pesos cuantizados: el autor justifica explícitamente que las cuantizaciones de 8 y 6 bits, así como bf16, degradan la textura fina (LPIPS 0.045-0.048 frente a 0.011 en float16), por lo que solo se ofrece la variante float16. El modelo está pensado para ser consumido por la aplicación Quantum Image Upscaler a través de su motor `qiu-engine`, no como reemplazo directo del código PyTorch original de VOSR.

La relevancia de esta ficha es doble: por un lado, documenta una alternativa de despliegue en Apple Silicon para un modelo de restauración de imagen de última generación; por otro, advierte de que se trata de una conversión de terceros sin evaluación de calidad publicada, con un pipeline de uso restringido a una aplicación concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de un paso + codificador DINOv2 ViT-L/14 + VAE 2-D de Qwen-Image |
| Parametros totales | 1.4B (DiT); componentes auxiliares adicionales (DINOv2 ViT-L/14 y VAE) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | solo float16 (el autor descarta 8/6 bits y bf16 por degradacion de textura) |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float16), estructura `native/` con `dit/`, `dino/`, `vae/` y `meta/` |

## Arquitectura y entrenamiento

VOSR 2.0 es un modelo generativo de superresolución de imagen de un solo paso basado en un Diffusion Transformer (DiT) de 1.4B parámetros. El pipeline completo consta de tres piezas: el DiT propiamente dicho, un codificador visual DINOv2 ViT-L/14 que extrae representaciones semánticas de la imagen de entrada y un VAE 2-D procedente de Qwen-Image que codifica y decodifica en el espacio latente. La conversión a MLX mantiene los nombres de tensor originales y no introduce reentrenamiento, fine-tuning ni fusión de pesos: únicamente realiza un cast de float32 a float16 de los tres componentes y convierte los pesos de DINOv2 de `.pth` a safetensors de forma sin pérdida.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF/DPO (poco habituales en modelos de restauración de imagen). La model card tampoco documenta innovaciones técnicas más allá de la propia formulación de superresolución generativa de un paso. El repositorio incluye los ficheros `args.json` y `vae-config.json` byte-idénticos a los del repositorio upstream, lo que facilita la trazabilidad de la configuración original.

## Capacidades

- Superresolución de imagen generativa de un solo paso (el checkpoint VOSR 2.0 está diseñado para ampliar imágenes en una única pasada, sin muestreo iterativo).
- Restauración de imagen: reconstrucción de detalle y textura fina a partir de una entrada de baja resolución.
- Escalado ×4 documentado en la validación del autor (entrada 256×256, salida 1024×1024).
- Codificación visual semántica mediante DINOv2 ViT-L/14, que aporta representaciones robustas para guiar la generación.
- Operación en espacio latente mediante VAE 2-D de Qwen-Image.
- Ejecución en Apple Silicon a través de MLX (librería nativa de Apple para cómputo en GPU unificada).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de imagen.

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución: el modelo amplía ×4 una imagen de entrada y reconstruye texturas finas, adecuado para digitalización de archivos fotográficos en equipos Apple Silicon.
- Mejora de imágenes médicas o científicas de baja resolución: al operar en un solo paso y con pesos float16, permite procesar lotes de imágenes en un Mac con memoria unificada de 8 GB.
- Preparación de assets para impresión o visualización a gran formato: la salida 1024×1024 a partir de recortes 256×256 encaja en flujos de trabajo de diseño que necesitan ampliar material de origen limitado.
- Integración en la aplicación Quantum Image Upscaler: el modelo está empaquetado específicamente para el motor `qiu-engine`, que espera los cuatro componentes en una misma carpeta; es el caso de uso previsto por el autor.
- Procesamiento local en portátiles Apple: con un pico de memoria medido de aproximadamente 6 GB para una salida 1024×1024, es viable en MacBook con 8 GB de memoria unificada, sin depender de servicios en la nube.
- Prototipado e investigación en restauración de imagen sobre MLX: sirve como referencia para comparar el comportamiento de un DiT de superresolución en el stack de Apple frente a implementaciones PyTorch.
- Ampliación de miniaturas o capturas de pantalla en pipelines de publicación de contenido, donde se requiere un único paso de inferencia y no un proceso iterativo de difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta una validación cualitativa: un recorte de 256×256 se amplió ×4 mediante `qiu-engine` con estos ficheros exactos, produciendo una salida 1024×1024 finita y distinta de un redimensionado bicúbico. El autor indica explícitamente que no publica evaluación de calidad. Como dato comparativo interno, la documentación de Quantum Image Upscaler reporta LPIPS de 0.045-0.048 para cuantizaciones de 8/6 bits y bf16, frente a 0.011 para float16, lo que justifica la decisión de ofrecer solo float16.

## Requisitos de hardware

- Memoria unificada recomendada: 8 GB (pico medido de aproximadamente 6 GB para una salida de 1024×1024).
- Hardware objetivo: Apple Silicon (MLX); no se documenta soporte para GPU NVIDIA, AMD ni CPU x86.
- Cabe en equipos consumer Apple con 8 GB o más de memoria unificada (MacBook Air/Pro, Mac mini, iMac con chip M-series).
- No se proporcionan requisitos para A100, H100 o RTX 4090, ya que el paquete está orientado exclusivamente a MLX.
- Despliegue: a través de la aplicación Quantum Image Upscaler y su motor `qiu-engine` (`qiu-engine --convert vosr`); no es un reemplazo directo del código PyTorch de VOSR.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / escala | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VOSR 2.0 Quantum MLX (este) | 1.4B (DiT) | Superresolucion ×4, salida hasta 1024×1024 | Apache 2.0 | MLX, Apple Silicon | Conversion no oficial, solo float16 |
| VOSR 2.0 original (CSWRY/VOSR) | 1.4B (DiT) | Superresolucion ×4 | Apache 2.0 | PyTorch | Modelo upstream oficial |
| Otros modelos de superresolucion generativa | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (por ejemplo, modelos de superresolución basados en difusión como Stable Diffusion + upscalers, o enfoques GAN). Se indica "no disponible" en lugar de inventar cifras.

## Limitaciones y advertencias

- Conversión no oficial: el autor declara explícitamente que no es un release de los autores de VOSR; los pesos se convierten desde CSWRY/VOSR en un commit concreto.
- Sin evaluación de calidad publicada: la única validación es que la salida es finita y distinta de un bicúbico; no hay métricas PSNR, SSIM ni LPIPS del modelo convertido.
- Solo float16: no se ofrecen variantes cuantizadas, lo que limita el despliegue en hardware con menos memoria y descarta el uso en GPUs no Apple.
- Dependencia de la aplicación Quantum Image Upscaler: el modelo no es drop-in para el código PyTorch de VOSR; requiere el motor `qiu-engine` y una disposición concreta de carpetas.
- Riesgo de alucinación visual: como modelo generativo, puede inventar detalles plausibles pero inexistentes en la imagen original, especialmente en texturas finas o regiones ambiguas.
- Sesgos: no documentados en la información disponible; al ser un modelo de imagen, puede heredar sesgos de los datos de entrenamiento de VOSR y DINOv2, no especificados.
- Limitaciones de idioma: no aplica (modelo de imagen), pero tampoco se documentan capacidades multilingües.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los componentes de terceros (DINOv2, Qwen-Image VAE/Wan2.1) mantienen sus propios términos, también Apache 2.0 según el NOTICE; conviene revisar el NOTICE antes de producción.
- Sin garantías de producción: al no haber benchmarks ni evaluación de calidad, no se recomienda su uso en flujos críticos sin validación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quantum-suite/VOSR-2.0-Quantum-MLX
- Modelo base upstream: https://huggingface.co/CSWRY/VOSR/tree/f24b3061b7f350b81e1907bdcfc27f71fb4ff3f3
- Repositorio GitHub de VOSR: https://github.com/cswry/VOSR
- Paper (arXiv 2604.03225): https://arxiv.org/abs/2604.03225
- Aplicación Quantum Image Upscaler: no disponible como enlace directo en la información proporcionada (se menciona el motor `qiu-engine` y el commit `c94e1959e316cb29addc1a4f876ebe145a83d5ce`).
