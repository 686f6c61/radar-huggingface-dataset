# Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit

## Resumen

Kandinsky-ImageSR-2.0-MLX-4bit es una cuantización de 4 bits del modelo de superresolución de imágenes Kandinsky-ImageSR-2.0, empaquetada en formato MLX para ejecutarse de forma nativa en Apple Silicon (chips M-series). El modelo original lo desarrolla KandinskyLab y esta variante la publica Xylolabs, que mantiene una familia de builds cuantizados (MLX 4/6/8 bits, GGUF, NVFP4 y Tenstorrent-Tensix) del mismo checkpoint base.

La tarea del modelo es image-to-image: mejora de resolución nativa (×1) y reescalado ×2 y ×4 de imágenes mediante un transformer de difusión (DiT) que incorpora 26 timesteps precalculados y un VAE NHWC de FLUX.1. La variante 4 bits reduce el peso en disco a 2,278 GB, lo que permite inferencia local en equipos con memoria unificada moderada sin depender de CUDA.

Es relevante porque demuestra que es viable llevar modelos de superresolución de alta fidelidad a portátiles y equipos de sobremesa con Apple Silicon, a cambio de una degradación medible de calidad (PSNR de 32,01 dB frente a 45,35 dB en la build de 8 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) con 26 timesteps precalculados y VAE NHWC de FLUX.1 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | MLX affine 4 bits con group_size=64 |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 2,4 GB |
| Tamano de la build | 2,278 GB |
| Factores de escala | ×1, ×2 y ×4 |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión (DiT) especializado en superresolución, con 26 timesteps "baked" (precalculados) que cubren los factores ×1, ×2 y ×4. El DiT trabaja junto a un VAE de FLUX.1 en disposición NHWC y un módulo de modulación visual que sustituye la condicionamiento por texto: la model card del modelo base indica que incluye "zero-text conditioning" precalculado. El transformer original en BF16 ocupa 7,39 GiB en disco; la build de Xylolabs lo comprime a 2,278 GB mediante cuantización affine de 4 bits con group_size=64.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que la model card no los detalla. La innovación técnica destacable de esta variante es la cuantización nativa para MLX con group_size=64, que preserva los 26 timesteps y el VAE completo, y la publicación de métricas de fidelidad (MSE, coseno, PSNR, SSIM, LPIPS) para cada nivel de cuantización, algo poco habitual en builds cuantizados.

## Capacidades

- Superresolución de imágenes con factores ×1 (mejora a resolución nativa), ×2 y ×4.
- Control de "creatividad" en un rango de 0 a 8 por escala (nivel 4 por defecto), que ajusta el nivel de detalle generado frente a la fidelidad al original.
- Procesamiento por tiles con solapamiento (la medición de referencia usa 25 % de overlap y un tile por llamada), lo que permite escalar a imágenes grandes.
- Inferencia nativa en Apple Silicon mediante MLX, sin necesidad de CUDA.
- No dispone de soporte de texto, tool calling, agentes, razonamiento multilingüe ni otras capacidades de LLM: es exclusivamente un modelo de imagen.

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución en un Mac: el modelo puede aplicar ×2 o ×4 con un nivel de creatividad bajo (por ejemplo, 2-3) para recuperar detalle sin inventar contenido excesivo, aprovechando la inferencia local en MLX.
- Preparación de assets para impresión o pantallas de alta densidad: reescalado ×4 de ilustraciones y renders en un flujo de trabajo local, usando tiles con solapamiento para evitar costuras.
- Mejora de miniaturas y capturas de pantalla en pipelines editoriales: el factor ×1 con t=0,05 actúa como refinador de nitidez sin cambiar la resolución, útil para limpiar artefactos de compresión.
- Prototipado de pipelines de superresolución en investigación: la disponibilidad de builds de 4, 6 y 8 bits con métricas publicadas permite estudiar el compromiso calidad/tamaño en un mismo modelo y hardware.
- Despliegue en equipos de sobremesa con memoria unificada limitada (16-24 GB): la build de 4 bits (2,278 GB) deja margen para el VAE y los buffers de activación, algo inviable con el BF16 original de 7,39 GiB.
- Integración en aplicaciones de escritorio para macOS: al usar MLX y safetensors, se puede cargar con `snapshot_download` y ejecutar sin dependencias de CUDA, simplificando la distribución.
- Evaluación comparativa de cuantizaciones: el repositorio incluye BENCHMARKS.md y accuracy-by-size.csv, útiles para decidir entre 4, 6 y 8 bits según la tolerancia a pérdida de PSNR/SSIM.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de reconstrucción para las tres builds MLX del mismo modelo base:

| Build | Formato | Tamano (GB) | x1/x2/x4 | DiT MSE | Coseno | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | MLX | 4,244 | si | 0,001108 | 0,999783 | 45,35 | 0,99780 | 0,00075 |
| Xylolabs MLX-6bit | MLX | 3,261 | si | 0,003217 | 0,999417 | 40,38 | 0,99340 | 0,00223 |
| Xylolabs MLX-4bit | MLX | 2,278 | si | 0,029251 | 0,994928 | 32,01 | 0,96225 | 0,01246 |

La build de 4 bits pierde aproximadamente 13,3 dB de PSNR respecto a la de 8 bits y multiplica por 16,6 el LPIPS, por lo que la degradación perceptible es significativa. No se han publicado resultados de benchmarks comparativos con otros modelos de superresolución en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: la build pesa 2,278 GB en disco; sumando el VAE de FLUX.1 y los buffers de activación para tiles de 1024×1024, se estima un uso de memoria en torno a 4-6 GB, aunque no se publica una cifra oficial.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3 y M4, en versiones base, Pro, Max y Ultra) por el uso de MLX. No está pensada para GPU NVIDIA o AMD.
- Cabe en equipos consumer con Apple Silicon desde 8-16 GB de memoria unificada; en configuraciones de 8 GB el margen es ajustado.
- Opciones de despliegue: MLX (librería nativa), descarga con `huggingface_hub.snapshot_download`. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de imagen.
- Latencia y throughput: no disponibles para esta build MLX. Como referencia del modelo base, la model card del upstream reporta en H100 80 GB con entrada 1024×1024, 25 % de overlap y un tile por llamada: ×1 en 0,327 s (eager) y 0,17 s (compiled); los tiempos de ×2 y ×4 no aparecen completos en la información proporcionada. Estas cifras no son extrapolables a Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-MLX-4bit (este) | no disponible | no aplica | PSNR 32,01 dB, SSIM 0,96225, LPIPS 0,01246 | MIT | Hugging Face, MLX |
| Kandinsky-ImageSR-2.0-MLX-6bit | no disponible | no aplica | PSNR 40,38 dB, SSIM 0,99340, LPIPS 0,00223 | MIT | Hugging Face, MLX |
| Kandinsky-ImageSR-2.0-MLX-8bit | no disponible | no aplica | PSNR 45,35 dB, SSIM 0,99780, LPIPS 0,00075 | MIT | Hugging Face, MLX |
| Kandinsky-ImageSR-2.0 (BF16) | no disponible | no aplica | no disponible en la información | MIT (según base_model) | Hugging Face, Diffusers |
| Kandinsky-ImageSR-2.0-GGUF (Q8_0) | no disponible | no aplica | no disponible | MIT | Hugging Face, GGUF |

La comparativa natural es entre las propias builds de cuantización del mismo modelo: la de 4 bits es la más ligera (2,278 GB) pero la menos fiel; la de 8 bits (4,244 GB) es la más fiel. No se dispone de datos de modelos de superresolución de otros autores (Real-ESRGAN, SwinIR, SUPIR, etc.) en la información proporcionada, por lo que no se incluye comparación cruzada.

## Limitaciones y advertencias

- La cuantización a 4 bits degrada la fidelidad de forma apreciable: PSNR de 32,01 dB frente a 45,35 dB en 8 bits y LPIPS 16,6 veces mayor. Para usos donde la calidad sea crítica, conviene usar 6 u 8 bits.
- Riesgo de alucinación visual: el parámetro "creativity" (0-8) permite que el modelo invente detalle; valores altos pueden producir texturas o rasgos inexistentes en el original. En documentación forense o médica, usar valores bajos y validar el resultado.
- Dependencia exclusiva de Apple Silicon: no es ejecutable en CUDA ni en CPU de forma práctica con MLX; el ecosistema de despliegue es más reducido que el de Diffusers o GGUF.
- No se han publicado datos sobre sesgos del dataset de entrenamiento ni sobre el comportamiento con dominios específicos (rostros, texto en imagen, imágenes médicas).
- La licencia MIT permite uso comercial sin restricciones conocidas, pero conviene verificar la licencia del modelo base y del VAE de FLUX.1, ya que el repositorio no detalla la cadena completa de licencias de los componentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación es posterior a la de actualización del modelo base; se trata de una build reciente y poco validada por la comunidad.
- No se especifican límites de resolución de entrada ni comportamiento con imágenes muy grandes más allá del procesamiento por tiles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Build MLX 8 bits: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Build MLX 6 bits: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit
- Build GGUF: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Build NVFP4: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Build Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- Benchmarks de Xylolabs: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit/blob/main/BENCHMARKS.md
- CSV de precisión por tamano: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit/blob/main/accuracy-by-size.csv
- Web de KandinskyLab: https://kandinskylab.ai/
- Repositorio GitHub de Kandinsky ImageSR: https://github.com/kandinskylab/kandinsky-image-sr
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- GGUF Q8_0 oficial: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- INT8 ConvRot oficial: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- W4A8 ConvRot oficial: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Nodo de ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Guía de ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Superresolución de vídeo Kandinsky 6.0 (relacionado): https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Demo de vídeo: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- GitHub de vídeo: https://github.com/kandinskylab/kandinsky-video-sr
