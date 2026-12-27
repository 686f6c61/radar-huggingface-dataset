# vanch007/Kandinsky-ImageSR-2.0-mlx-bf16

## Resumen

Kandinsky-ImageSR-2.0-mlx-bf16 es una conversion nativa a MLX del modelo de superresolucion de imagen kandinskylab/Kandinsky-ImageSR-2.0, publicada por el autor vanch007. El paquete incluye el transformer completo en bfloat16 (~10,2 GB) y el VAE de 16 canales compatible con FLUX (~0,17 GB), sumando un checkpoint de 10,43 GB en safetensors MLX (VAE con pesos NHWC y transformer preconvertido) que elimina cualquier dependencia de PyTorch o Diffusers en tiempo de ejecucion.

El modelo resuelve la tarea de image-to-image de superresolucion con factores configurables (x2 y x4 en los ejemplos publicados) sobre Apple Silicon. Su relevancia actual es doble: permite ejecutar un upscaler de alta fidelidad completamente en local en Macs con memoria unificada, y lo hace con paridad numerica frente a la referencia en PyTorch, con coseno de 0,9999981, PSNR de 59,28 dB y SSIM de 0,999740 en x4 de 256 a 1024.

La ficha se centra en la variante bf16, aunque el autor publica tambien variantes de 8 bits (g64, ~6,7 GB) y 4 bits (g64, ~4,6 GB). La precision declarada es bf16 con modulacion AdaLN en fp32, tablas de condicionamiento preconcalculadas y computo VAE con force_upcast. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (pipeline image-to-image) con VAE de 16 canales compatible con FLUX; pesos en formato NHWC para MLX |
| Parametros totales | no disponible (checkpoint de 10,43 GB: transformer bf16 ~10,2 GB + VAE ~0,17 GB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica contexto textual) |
| Tipos de cuantizacion | bf16 (variante ficha); 8 bits g64 y 4 bits g64 en repos hermanos |
| Idiomas soportados | no disponible (no aplica; entrada y salida son imagenes) |
| Licencia | MIT (el VAE de 16 canales compatible con FLUX sigue la licencia Apache-2.0 de black-forest-labs/FLUX.1-schnell) |
| Formato de pesos | safetensors MLX nativo (transformer preconvertido y VAE NHWC); precision bf16, con AdaLN en fp32 y force_upcast en el VAE |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion para superresolucion de imagen (pipeline image-to-image), derivado de kandinskylab/Kandinsky-ImageSR-2.0. El autor de la conversion indica que el repositorio esta formado por un transformer en bfloat16 de aproximadamente 10,2 GB y un VAE de 16 canales compatible con FLUX de unos 0,17 GB. Los pesos se distribuyen en safetensors MLX nativos, con pesos del VAE en disposicion NHWC y el transformer preconvertido, de modo que la inferencia no requiere ni PyTorch ni Diffusers.

En cuanto a la precision, el autor especifica bf16 para el modelo, modulacion AdaLN en fp32, tablas de condicionamiento ya calculadas y calculo VAE con force_upcast. No se recoge informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO. Tampoco consta detalle de innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). La conversion reproduce fielmente la referencia en PyTorch: en x4 de 256 a 1024 se reporta coseno 0,9999981, PSNR 59,28 dB y SSIM 0,999740.

## Capacidades

- Superresolucion de imagen (image-to-image) con factores configurables, con x2 y x4 presentes en los ejemplos y benchmarks publicados.
- Control de creatividad mediante el parametro creativity (valor 4 en los ejemplos de la model card).
- Inferencia por tiles (tiling) para imagenes grandes: la model card reporta rejillas 3x3 y 5x5 con tile_batch_size=1.
- Ejecucion nativa en Apple Silicon mediante MLX, sin PyTorch ni Diffusers en tiempo de ejecucion.
- API de Python (KandinskyImageSRPipeline.from_pretrained) y CLI (mlx-kandinsky-sr).
- No se documentan capacidades de texto, codigo, razonamiento, tool calling, agentes, audio, vision multimodal, thinking mode ni multilingue, al tratarse de un modelo especificamente de superresolucion de imagen.

## Casos de uso

- Ampliacion de fotografias de retrato en local: con entrada de 256x256 y factor x4 se obtiene 1024x1024 manteniendo coseno 0,9999981 y SSIM 0,999740 frente a la referencia PyTorch; util para archivos personales que no deben salir del Mac.
- Reconstruccion de material grafico antiguo o de baja resolucion: los parametros x2 y x4 del pipeline permiten reescalar assets digitalizados y ajustar la creatividad para controlar la fidelidad al original.
- Postprocesado de imagenes generadas por modelos de difusion en flujos creativos: por ejemplo, pasar de 512x512 a 2048x2048 (x4) en 133,65 s y 19,06 GB de pico de RAM Metal en un M3 Max de 128 GB.
- Impresion de gran formato: la configuracion documentada de 1024x1024 a 4096x4096 (x4) con rejilla 5x5 produce salida de 4096 px de lado, adecuada para laminas o murales, con 408,54 s de tiempo y 19,91 GB de pico.
- Preparacion de datasets de vision por computador: superresolver muestras de baja resolucion en local antes de entrenar o evaluar modelos de deteccion o segmentacion, evitando subir imagenes a servicios externos.
- Automatizacion editorial en macOS: el CLI mlx-kandinsky-sr se puede encadenar en scripts de procesado por lotes sobre carpetas de imagenes con salida controlada por -o.
- Prototipado y evaluacion de pipelines image-to-image: al eliminar PyTorch y Diffusers en runtime, el entorno MLX reduce dependencias y acelera los ciclos de prueba en portatiles y equipos Apple Silicon.
- Despliegue en equipos con poca memoria unificada: las variantes 8 bits (g64, ~6,7 GB) y 4 bits (g64, ~4,6 GB) cubren Macs de 24 GB y 16 GB respectivamente con el mismo pipeline.

## Benchmarks y rendimiento

El autor publica tiempos en Apple M3 Max (128 GB) con MLX 0.32.5, vae_dtype=float32 y tile_batch_size=1:

| Resolucion | Factor | Rejilla de tiles | Tiempo (M3 Max) | Por tile | Pico de RAM Metal |
|---|---|---|---|---|---|
| 512x512 a 2048x2048 | x4 | 3x3 (9) | 133,65 s | 14,85 s | 19,06 GB |
| 1024x1024 a 2048x2048 | x2 | 3x3 (9) | 121,19 s | 13,46 s | 19,12 GB |
| 1024x1024 a 4096x4096 | x4 | 5x5 (25) | 408,54 s | 16,34 s | 19,91 GB |

Paridad contra la referencia en PyTorch (x4, 256 a 1024):

| Metrica | Valor |
|---|---|
| Coseno | 0,9999981 |
| PSNR | 59,28 dB |
| SSIM | 0,999740 |

No se han publicado resultados de benchmarks estandar de calidad de imagen (LPIPS, DISTS, FID) ni comparativas con otros upscalers en la informacion disponible.

## Requisitos de hardware

- Memoria recomendada: el autor indica 32 GB o mas de memoria unificada para la variante bf16 (10,4 GB de checkpoint), 24 GB o mas para 8 bits (~6,7 GB) y 16 GB o mas para 4 bits (~4,6 GB).
- Pico medido en inferencia: 19,06 a 19,91 GB de RAM Metal con bf16, VAE en float32 y tile_batch_size=1 en un M3 Max de 128 GB.
- GPU: plataforma Apple Silicon (series M, con M3 Max como referencia medida); no se documentan requisitos ni tiempo de ejecucion para GPUs NVIDIA o AMD, y el peso en MLX no es directamente ejecutable en cuDNN/CUDA.
- Compatibilidad con GPU de consumo: si cabe en equipos Apple Silicon de 16 GB o mas segun la variante; no disponible para tarjetas como RTX 4090 con esta conversion.
- Despliegue: libreria MLX con el paquete mlx-kandinsky-imagesr-2 (pip install -e) y CLI mlx-kandinsky-sr; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 14,85 s por tile en x4 (512x512 a 2048x2048), 13,46 s por tile en x2 (1024x1024 a 2048x2048) y 16,34 s por tile en x4 de 1024 a 4096, todos en M3 Max; no hay mediciones publicadas en otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vanch007/Kandinsky-ImageSR-2.0-mlx-bf16 | no disponible (checkpoint 10,43 GB) | no aplica (imagen) | Paridad coseno 0,9999981, PSNR 59,28 dB, SSIM 0,999740; 133,65 s para 512 a 2048 en M3 Max | MIT | Hugging Face (esta ficha), variantes 8 y 4 bits |
| kandinskylab/Kandinsky-ImageSR-2.0 | no disponible en la informacion | no aplica (imagen) | Referencia PyTorch del autor | MIT | Hugging Face (modelo base) |
| vanch007/Kandinsky-ImageSR-2.0-mlx-8bit | no disponible (~6,7 GB) | no aplica (imagen) | No publicado | MIT | Hugging Face |
| vanch007/Kandinsky-ImageSR-2.0-mlx-4bit | no disponible (~4,6 GB) | no aplica (imagen) | No publicado | MIT | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con otros upscalers de la misma categoria (por ejemplo, modelos de superresolucion basados en difusion de otros proveedores), por lo que no se pueden ofrecer cifras de rendimiento frente a ellos.

## Limitaciones y advertencias

- Modelo especifico de superresolucion de imagen: no genera texto ni codigo, no soporta tool calling, agentes, razonamiento multi-paso, audio ni thinking mode.
- No hay informacion sobre sesgos, sesgo de genero o etnico en la reconstruccion de rostros, ni sobre alucinacion visual en texturas o detalles ausentes con factores altos de ampliacion.
- El parametro creativity y factores x4 pueden introducir detalle inventado no presente en la imagen original; conviene validar salidas en usos forenses o documentales.
- La conversion esta optimizada para Apple Silicon (MLX); en otras plataformas habria que usar el modelo base kandinskylab/Kandinsky-ImageSR-2.0 en su formato original, no esta comprobado que la conversion MLX ejecute en GPUs NVIDIA o AMD.
- La memoria pico medida supera los 19 GB con bf16, por lo que las recomendaciones del autor (32 GB, 24 GB y 16 GB segun variante) son orientativas y dependen del tamano de imagen y de la rejilla de tiles.
- Licencia MIT para el modelo, pero el VAE de 16 canales incluido hereda Apache-2.0 de black-forest-labs/FLUX.1-schnell: conviene revisar condiciones de atribucion al redistribuir.
- No se documentan idiomas ni mantenimiento futuro del repo; el propio autor indica que la conversion es obra de una cuenta individual, sin garantia de soporte.
- No consta que se hayan publicado evaluaciones de calidad perceptual (LPIPS, FID) ni pruebas con resoluciones distintas de las tres medidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vanch007/Kandinsky-ImageSR-2.0-mlx-bf16
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Variante 8 bits: https://huggingface.co/vanch007/Kandinsky-ImageSR-2.0-mlx-8bit
- Variante 4 bits: https://huggingface.co/vanch007/Kandinsky-ImageSR-2.0-mlx-4bit
- Repositorio del codigo (MLX): https://github.com/vanch007/mlx-kandinsky-imagesr-2
- Perfil del autor: https://huggingface.co/vanch007
- X (Twitter) del autor: https://x.com/vanchYe
