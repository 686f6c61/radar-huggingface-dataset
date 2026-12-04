# vanch007/LivePortrait-MLX

## Resumen

LivePortrait-MLX es una conversión de los pesos oficiales de KlingTeam/LivePortrait al framework MLX de Apple, pensada para ejecutar animación de retratos y transferencia de expresión facial sin depender de PyTorch ni de ONNXRuntime. Lo desarrolla vanch007 como parte del paquete `mlx-liveportrait`, y su función es habilitar la inferencia nativa en Apple Silicon (GPU unificada vía Metal) de un pipeline clásico de image-to-image compuesto por cuatro subredes: extractor de características, extractor de movimiento, módulo de warping y generador SPADE.

El modelo no es un transformer generativo de lenguaje, sino un conjunto de redes convolucionales especializadas en animar una imagen de retrato estática a partir de un vídeo o imagen "driving" que aporta la expresión. La relevancia actual está en que elimina la capa de PyTorch/ONNX y reempaqueta los pesos en `safetensors` con BatchNorm y SpectralNorm plegadas en `float64` antes de convertir a `float16`/`bfloat16`, con layout `NDHWC`/`NHWC` nativo de MLX. El resultado son checkpoints de 249,90 MiB frente a los 495,90 MiB originales y una aceleración de hasta 23× frente a ONNXRuntime CPU en un Apple M3 Max.

La licencia es MIT, heredada del modelo base, y el repositorio ocupa 0,3 GB. No hay información sobre idiomas porque no es un modelo lingüístico: procesa imágenes y vídeo, no texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline convolucional de cuatro subredes (feature extractor, motion extractor, warping module, SPADE generator) |
| Parámetros totales | no disponible (no se publica el recuento; el tamaño de checkpoints es 249,90 MiB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | `float32`, `float16`, `bfloat16` (según componente; no se documentan GGUF ni int8/int4) |
| Idiomas soportados | no aplica (procesa imagen/vídeo; no hay idiomas) |
| Licencia | MIT |
| Formato de pesos | `safetensors` con layout `NDHWC`/`NHWC`, más `config.json` |

## Arquitectura y entrenamiento

El pipeline replica la arquitectura de LivePortrait: un `feature_extractor` (fp32, 3,19 MiB) que extrae apariencia de la imagen fuente; un `motion_extractor` (fp16 con LayerNorm/GRN/cabezas en fp32, 54,26 MiB) que estima pose de cabeza (pitch/yaw/roll), expresión y parámetros de identidad; un `warping_module` (fp16 con BatchNorm pre-plegada en float64, 86,83 MiB) que deforma las features según el movimiento; y un `spade_generator` (bfloat16 con SpectralNorm pre-horneada en float64, 105,61 MiB) que sintetiza el fotograma animado. No hay transformer, ni atención, ni componentes de lenguaje.

No se documenta en la información disponible el proceso de entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) porque no procede: es un modelo de visión entrenado por el equipo de KwaiVGI. La innovación técnica de esta conversión es el plegado numérico de BatchNorm y SpectralNorm en `float64` antes de bajar a `float16`/`bfloat16`, y el reordenamiento de tensores a `NDHWC`/`NHWC` para ejecución directa en MLX sin capas de compatibilidad. La paridad numérica reportada frente a ONNXRuntime CPU es alta: MAE de 2,6e-6 en el feature extractor, desviación angular de 0,045°/0,020°/0,005° en pitch/yaw/roll, y MAE uint8 de 0,144/255 en el generador.

## Capacidades

- Animación de retratos: genera un vídeo o imagen animada a partir de una imagen fuente y un "driving" (vídeo o imagen) que aporta la expresión.
- Transferencia de expresión facial: modo `expression_only=True` que transfiere solo la expresión sin copiar la pose de cabeza.
- Transferencia de movimiento de cabeza: estima y aplica pitch, yaw y roll del driving sobre el retrato fuente.
- Reenactment imagen a imagen e imagen a vídeo mediante el comando `mlx-liveportrait reenact`.
- Ejecución nativa en Apple Silicon con MLX y Metal, sin PyTorch ni ONNXRuntime.
- Carga en frío con warmup del grafo Metal en 0,311 s y pico de 1.785,7 MiB de memoria unificada.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Animación de retratos para avatares: usar una foto del usuario como fuente y un vídeo corto como driving para generar un avatar animado; el pipeline está optimizado para ejecutarse en local en un Mac con GPU unificada.
- Transferencia de expresión en postproducción: aplicar la expresión de un actor a un retrato fijo con `expression_only=True`, útil para doblaje o sustitución de caras en vídeo.
- Prototipado de efectos en apps de macOS/iOS: integrar `mlx-liveportrait` como dependencia Python en una app de escritorio para generar animaciones sin enviar datos a la nube.
- Investigación en animación facial: usar los checkpoints como referencia reproducible con paridad numérica documentada frente a ONNXRuntime, para comparar pipelines.
- Generación de contenido para redes sociales: animar retratos estáticos a partir de clips cortos de referencia en un flujo local con latencia de ~100 ms por par warping+SPADE a 512×512.
- Docencia y demos de MLX: ejemplo práctico de conversión de pesos PyTorch a MLX con plegado de normalizaciones y layout NHWC, útil para enseñar portabilidad de modelos.
- Automatización de vídeo por lotes: procesar varios retratos con un mismo driving en un Mac Studio o MacBook Pro, aprovechando la memoria unificada para mantener los tres modelos cargados (1,78 GiB).

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en un Apple M3 Max con 128 GiB y `mlx==0.31.0`:

| Componente | ONNXRuntime CPU (8T) | ONNXRuntime CoreML | MLX (mediana) | Aceleración vs ONNX CPU |
|---|---:|---:|---:|---:|
| FeatureExtractor (fp32) | 117,74 ms | 127,44 ms | 9,88 ms | 11,9× |
| MotionExtractor (fp16 + cabezas fp32) | 32,97 ms | 83,15 ms | 5,63 ms | 5,86× |
| Warping + SPADE 512×512 (fp16/bf16) | 2.318,27 ms | — | 100,77 ms | 23,0× |

Carga en frío más warmup del grafo Metal de los tres modelos: 0,311 s con pico de 1.785,7 MiB de memoria unificada. Paridad numérica frente a ONNXRuntime CPU: FeatureExtractor MAE = 2,6e-6; MotionExtractor desviación de pitch/yaw/roll = 0,045°/0,020°/0,005° y Δexp = 0,000142; Generator MAE float = 0,000559, MAE identidad = 0,000499, MAE uint8 = 0,144/255.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~1,78 GiB de pico para los tres modelos cargados simultáneamente (dato medido en M3 Max).
- GPU recomendadas: Apple Silicon con Metal (M1, M2, M3, M4 y variantes Pro/Max/Ultra). El benchmark oficial usa M3 Max de 128 GiB.
- Cabe en GPU consumer: sí, en cualquier Mac con Apple Silicon; no está pensado para GPUs NVIDIA/AMD porque depende de MLX.
- Opciones de despliegue: paquete `mlx-liveportrait` (instalación vía `pip install git+https://github.com/vanch007/mlx-liveportrait.git`), CLI `mlx-liveportrait reenact` y API Python `LivePortraitPipeline.from_pretrained`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: ~9,88 ms (feature extractor), ~5,63 ms (motion extractor) y ~100,77 ms (warping + SPADE a 512×512) por fotograma en M3 Max; el total por fotograma ronda los 116 ms en ese hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Framework | Licencia | Tamaño de pesos | Contexto/entrada | Disponibilidad |
|---|---|---|---|---|---|---|
| LivePortrait-MLX (este) | Animación de retratos | MLX (Apple Silicon) | MIT | 249,90 MiB | Imagen/vídeo 512×512 | Hugging Face + GitHub |
| KlingTeam/LivePortrait (upstream) | Animación de retratos | PyTorch | MIT | 495,90 MiB | Imagen/vídeo 512×512 | Hugging Face |
| ONNXRuntime CoreML (export del upstream) | Animación de retratos | ONNX Runtime | MIT | no disponible | Imagen/vídeo 512×512 | Conversión propia |

La comparativa se limita al ecosistema LivePortrait porque no se dispone de información sobre alternativas equivalentes en la búsqueda proporcionada. Frente al upstream, la diferencia clave es el framework (MLX vs PyTorch), el tamaño de pesos (aproximadamente la mitad) y la aceleración medida frente a ONNX CPU y CoreML.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con MLX; no hay soporte para CUDA, ROCm ni CPU x86 en esta conversión.
- Es un modelo de visión especializado en retratos; no genera texto, no razona y no soporta tool calling ni agentes.
- Depende de la calidad y el encuadre de la imagen fuente y del driving; no se documentan límites de resolución más allá de 512×512 en los benchmarks.
- Riesgo de artefactos en identidad y expresiones extremas; el MAE uint8 de 0,144/255 indica pequeñas diferencias frente al pipeline ONNX, no una equivalencia exacta.
- No se documentan sesgos demográficos del modelo base; al ser un modelo facial, puede heredar sesgos de representación del dataset original de KwaiVGI.
- Licencia MIT permite uso comercial, pero conviene revisar la licencia del modelo base y de los datasets de entrenamiento originales antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- No se publican resultados de benchmarks cualitativos (FID, LPIPS) en la información disponible; solo métricas de latencia y paridad numérica.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/LivePortrait-MLX
- Repositorio GitHub del paquete: https://github.com/vanch007/mlx-liveportrait
- Modelo base en Hugging Face: https://huggingface.co/KlingTeam/LivePortrait
- Repositorio oficial de LivePortrait: https://github.com/KwaiVGI/LivePortrait
