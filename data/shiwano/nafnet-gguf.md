# shiwano/nafnet-gguf

## Resumen

NAFNet es una arquitectura de restauración de imágenes propuesta por Megvii Research en el artículo "Simple Baselines for Image Restoration" (ECCV 2022). Este repositorio, `shiwano/nafnet-gguf`, ofrece conversiones a formato GGUF de los checkpoints originales de NAFNet para su uso con el motor de inferencia `imaging.cpp`, cubriendo dos tareas: eliminación de ruido (entrenado sobre SIDD) y eliminación de desenfoque de movimiento (entrenado sobre GoPro). El modelo base procede de `nyanko7/nafnet-models`.

La relevancia de esta conversión es práctica: permite ejecutar modelos de restauración de imagen en C++ sin dependencias de PyTorch, con pesos cuantizados a F16 y tamaños que van desde 32,9 MiB hasta 221,8 MiB, lo que facilita el despliegue en entornos con recursos limitados. El repositorio incluye cuatro variantes (width32 y width64 para cada tarea) con hashes SHA-256 verificables y scripts de conversión reproducibles.

El modelo no es un modelo de lenguaje ni un modelo multimodal generativo: es una red convolucional pura de image-to-image, sin capacidades de texto, razonamiento ni tool calling.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NAFNet (red convolucional con bloques NAFBlock; NAFNetLocal en la variante GoPro) |
| Parametros totales | 17.111.907 (metadatos del Hub; varía según variante) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | F16 para pesos convolucionales; F32 para biases, normalización y escalas residuales |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | GGUF (generado para imaging.cpp) |

Variantes incluidas en el repositorio:

| Fichero | Tamano | Arquitectura | Tarea |
|---|---:|---|---|
| nafnet-sidd-width32-f16.gguf | 55,9 MiB | nafnet-sidd-width32 | image.denoise |
| nafnet-sidd-width64-f16.gguf | 221,8 MiB | nafnet-sidd-width64 | image.denoise |
| nafnet-gopro-width32-f16.gguf | 32,9 MiB | nafnet-gopro-width32 | image.deblur |
| nafnet-gopro-width64-f16.gguf | 130,0 MiB | nafnet-gopro-width64 | image.deblur |

## Arquitectura y entrenamiento

NAFNet (Nonlinear Activation Free Network) es una red convolucional de restauración de imágenes que elimina las funciones de activación no lineales tradicionales (ReLU, GELU) en favor de operaciones más simples: gating elemento a elemento, atención por canales simplificada y normalización. El artículo original demuestra que esta simplificación mantiene o mejora el rendimiento en tareas de denoising y deblurring con menor coste computacional. La variante GoPro emplea NAFNetLocal, que añade conexiones locales para el desenfoque de movimiento.

Los checkpoints originales fueron entrenados sobre los datasets SIDD (denoising de imágenes reales) y GoPro (deblurring de movimiento). No se dispone en la información proporcionada de detalles sobre el número de tokens, composición del dataset de entrenamiento ni si se empleó RLHF/DPO (no aplica a este tipo de modelo). La conversión a GGUF mantiene los pesos convolucionales en F16 y el resto de parámetros (biases, normalización, escalas residuales) en F32, según indica la model card.

## Capacidades

- Eliminación de ruido en imágenes (denoising) con las variantes SIDD, en dos anchos de red (width32 y width64).
- Eliminación de desenfoque de movimiento (motion deblurring) con las variantes GoPro (NAFNetLocal), en width32 y width64.
- Procesamiento image-to-image: cada ejecución produce una imagen RGB8 `image.png` a la resolución de entrada.
- Ejecución mediante `imaging-cli` con comandos de una línea, sin dependencias de Python en inferencia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales.

## Casos de uso

- Limpieza de fotografías con ruido de sensor: usar `nafnet-sidd-width64-f16.gguf` para reducir ruido en imágenes capturadas con ISOs altos, aprovechando que el modelo está entrenado sobre SIDD (ruido real de cámara) y produce salida a la resolución original.
- Corrección de desenfoque de movimiento en fotografía: aplicar `nafnet-gopro-width64-f16.gguf` sobre imágenes con blur por movimiento de cámara u objeto, usando NAFNetLocal para preservar detalles locales.
- Preprocesado en pipelines de visión por computador: integrar el denoising como paso previo a detección de objetos o segmentación, reduciendo falsos positivos causados por ruido de sensor.
- Restauración en dispositivos con recursos limitados: la variante `nafnet-gopro-width32-f16.gguf` (32,9 MiB) cabe en memoria de sistemas embebidos o móviles y permite deblurring en tiempo casi real sin GPU dedicada.
- Procesamiento por lotes en servidores sin Python: usar `imaging-cli` en scripts de shell o contenedores C++ para limpiar grandes volúmenes de imágenes sin levantar un stack de PyTorch.
- Verificación de integridad en producción: los hashes SHA-256 publicados para cada GGUF permiten validar que los pesos desplegados no han sido alterados, útil en pipelines regulados.
- Reproducibilidad de investigación: los scripts de conversión incluidos permiten regenerar los GGUF desde los checkpoints originales de `nyanko7/nafnet-models` en el commit `08e8c70`, facilitando auditorías.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas PSNR/SSIM ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; los tamaños de fichero (32,9–221,8 MiB) sugieren huellas de memoria muy reducidas, pero no se especifica el consumo real en ejecución.
- GPU recomendadas: no disponible. Al ser modelos convolucionales pequeños, es razonable esperar que funcionen en GPUs consumer, pero la información no lo confirma.
- Cabe en consumer GPU: no confirmado explícitamente; por tamaño de pesos (máximo 221,8 MiB) es plausible en cualquier GPU con al menos 1 GB de VRAM, pero no hay dato oficial.
- Opciones de despliegue: `imaging.cpp` (motor C++ con `imaging-cli`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos de denoising o deblurring (como Restormer, SwinIR o MPRNet).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada. Al entrenarse sobre SIDD y GoPro, el rendimiento puede degradarse fuera de las distribuciones de esos datasets (ruido sintético, blur gaussiano, etc.).
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero la restauración puede introducir artefactos o reconstrucciones plausibles pero incorrectas en zonas muy degradadas.
- Limitaciones de contexto o idioma: no aplica (modelo de imagen). No se especifica resolución máxima de entrada.
- Restricciones de licencia: MIT, permite uso comercial con atribución. El fichero LICENSE incluye además el aviso Apache 2.0 de BasicSR, por lo que conviene revisar ambas licencias en despliegues comerciales.
- Caveats para producción: la inferencia requiere compilar `imaging.cpp`; no hay soporte oficial en frameworks Python estándar. Los pesos están en F16/F32, sin cuantizaciones más agresivas (Q4, Q8) publicadas. El repositorio tiene 0 likes y 466 descargas, lo que indica poca adopción y validación comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shiwano/nafnet-gguf
- Modelo base: https://huggingface.co/nyanko7/nafnet-models (commit 08e8c70)
- Motor de inferencia imaging.cpp: https://github.com/shiwano/imaging.cpp
- Repositorio original NAFNet: https://github.com/megvii-research/NAFNet
- Artículo: https://arxiv.org/abs/2204.04676 (Chen, Chu, Zhang, Sun. "Simple Baselines for Image Restoration", ECCV 2022)
