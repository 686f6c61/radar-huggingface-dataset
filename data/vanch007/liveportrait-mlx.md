# vanch007/LivePortrait-MLX

## Resumen

LivePortrait-MLX es una conversión de los checkpoints de KlingTeam/LivePortrait al formato nativo de MLX para Apple Silicon, publicada por el desarrollador vanch007. El modelo original es un sistema de animación de retratos y transferencia de expresiones faciales que, a partir de una imagen fuente y una imagen o vídeo de conducción, genera una nueva imagen o vídeo donde el rostro de la fuente adopta la expresión y el movimiento de la conducción.

Esta versión MLX elimina las dependencias de PyTorch y ONNXRuntime, pre-convirtiendo los pesos a safetensors en layout NDHWC/NHWC con BatchNorm y SpectralNorm plegadas en float64 para mayor precisión numérica. El repo ocupa 0,3 GB (250 MiB de checkpoints, frente a los 496 MiB originales) y está pensado para ejecutarse íntegramente en Metal en chips Apple M-series mediante el paquete `mlx-liveportrait`.

La relevancia actual radica en que permite animación de retratos en tiempo real (100 ms para warping+SPADE a 512×512 en un M3 Max, con speedups de hasta 23× frente a ONNXRuntime CPU) sin salir del ecosistema Apple Silicon, algo útil para creadores, aplicaciones de vídeo local y prototipado de avatares.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de redes neuronales para animación facial: FeatureExtractor, MotionExtractor, WarpingModule y SPADEGenerator (arquitectura interna no detallada en la información disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a imagen, no de texto) |
| Tipos de cuantización | float32 (FeatureExtractor), float16 + float32 (MotionExtractor), float16 (WarpingModule), bfloat16 (SPADEGenerator) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (layout NDHWC/NHWC nativo MLX) |

## Arquitectura y entrenamiento

LivePortrait-MLX replica la arquitectura del LivePortrait original de KlingTeam/KwaiVGI, compuesta por cuatro módulos: `feature_extractor` (extracción de características), `motion_extractor` (estimación de parámetros de movimiento facial: pitch, yaw, roll y expresión), `warping_module` (deformación de la imagen fuente) y `spade_generator` (generación de la imagen final a 512×512). Esta versión no reentrena el modelo: es una conversión de pesos con precisión mixta y plegado de capas de normalización (BatchNorm y SpectralNorm) en float64 para preservar la paridad numérica con el original.

Los pesos provienen exclusivamente de los checkpoints MIT de KlingTeam/LivePortrait. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento original, número de tokens o técnicas de alineación (RLHF/DPO no aplican a este tipo de modelo). La innovación técnica de esta conversión es la ejecución nativa en MLX con Metal, sin PyTorch ni ONNXRuntime, y la paridad numérica verificada: MAE de 2,6e-6 en FeatureExtractor, desviaciones de ángulo de 0,045°/0,020°/0,005° en MotionExtractor y MAE uint8 de 0,144/255 en el generador.

## Capacidades

- Animación de retratos: genera una imagen o vídeo animado a partir de una imagen fuente y una señal de conducción (imagen o vídeo).
- Transferencia de expresiones faciales: replica expresiones, cabeceo, guiño y movimientos de boca del sujeto conductor sobre el rostro fuente.
- Modo `expression_only`: permite transferir solo la expresión sin copiar la pose de la cabeza.
- Procesamiento de vídeo: pipeline `reenact` que toma un vídeo de conducción y produce un vídeo animado.
- Ejecución nativa en Apple Silicon vía MLX, sin dependencias de PyTorch ni ONNXRuntime.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Avatares para videollamadas y streaming: el modelo puede animar un retrato estático con la expresión del usuario en tiempo real (100 ms por frame a 512×512 en M3 Max), adecuado para filtros de cámara locales en macOS.
- Creación de contenido para redes sociales: generar vídeos cortos animando una foto fija con una grabación de conducción, todo en local sin subir datos a la nube.
- Prototipado de aplicaciones de vídeo en Apple Silicon: integrar el pipeline `mlx-liveportrait` en apps macOS/iOS nativas aprovechando Metal y la memoria unificada.
- Edición de vídeo post-producción: transferir la expresión de un actor a un doble o a una imagen de archivo para correcciones de plano.
- Investigación en animación facial: usar los checkpoints convertidos como referencia reproducible con paridad numérica verificada frente al original ONNX.
- Demos educativas de MLX: ejemplo práctico de conversión de modelos PyTorch/ONNX a MLX con precisión mixta y plegado de normalización.
- Animación de retratos para museos o instalaciones interactivas: reaccionar a la expresión del visitante delante de una cámara con latencia baja y sin conexión.

## Benchmarks y rendimiento

| Componente | ONNXRuntime CPU (8T) | ONNXRuntime CoreML | Pure MLX (mediana) | Speedup vs ONNX CPU |
|---|---:|---:|---:|---:|
| FeatureExtractor (fp32) | 117,74 ms | 127,44 ms | 9,88 ms | 11,9× |
| MotionExtractor (fp16 + fp32 heads) | 32,97 ms | 83,15 ms | 5,63 ms | 5,86× |
| Warping + SPADE 512×512 (fp16/bf16) | 2.318,27 ms | no disponible | 100,77 ms | 23,0× |

Medido en Apple M3 Max (128 GiB, mlx==0.31.0). Carga en frío + warmup del grafo Metal de los tres modelos: 0,311 s con 1.785,7 MiB de memoria unificada pico. Paridad numérica frente a ONNXRuntime CPU: FeatureExtractor MAE = 2,6e-6; MotionExtractor |Δpitch/yaw/roll| = 0,045°/0,020°/0,005°, Δexp = 0,000142; Generator float MAE = 0,000559, identity MAE = 0,000499, uint8 MAE = 0,144/255.

## Requisitos de hardware

- VRAM/unified memory estimada: 1.785,7 MiB pico en carga en frío y warmup de los tres modelos (M3 Max, 128 GiB).
- GPU recomendadas: Apple Silicon M-series (benchmarks en M3 Max). No hay datos para GPUs NVIDIA/AMD porque MLX solo corre en Apple Silicon.
- Cabe en consumer GPU: sí, en cualquier Mac con chip Apple Silicon y al menos ~2 GB de memoria unificada disponible.
- Opciones de despliegue: paquete `mlx-liveportrait` (pip install desde GitHub), CLI `mlx-liveportrait reenact` y API Python `LivePortraitPipeline`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI (no es un LLM).
- Latencia y throughput: 100,77 ms por frame 512×512 en warping+SPADE (M3 Max); 0,311 s de carga en frío de los tres modelos.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Ejecución | Disponibilidad |
|---|---|---|---|---|---|
| LivePortrait-MLX (este) | Animación facial | safetensors MLX | MIT | Apple Silicon (MLX/Metal) | HF + GitHub |
| KlingTeam/LivePortrait (upstream) | Animación facial | PyTorch/ONNX | MIT | CPU/GPU (PyTorch, ONNX) | HF + GitHub |
| Otros modelos de reenactment facial | Animación facial | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros modelos de reenactment (p. ej. FOMM, First Order Motion Model o LivePortrait original) no está documentada en la información proporcionada; solo se dispone de los datos del upstream KlingTeam/LivePortrait, que es el mismo modelo sin conversión MLX.

## Limitaciones y advertencias

- Solo ejecuta en Apple Silicon: MLX no soporta GPUs NVIDIA, AMD ni CPU genéricas, lo que limita el despliegue a Macs M-series.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, código ni tool calling.
- Licencia MIT heredada del upstream: permite uso comercial, pero conviene revisar los términos del proyecto KwaiVGI/LivePortrait por si hubiera restricciones adicionales de uso responsable.
- Riesgo de artefactos en rostros no humanos, perfiles extremos, oclusiones o iluminación muy adversa (comportamiento típico del modelo original, no documentado específicamente en esta conversión).
- La paridad numérica es muy alta pero no exacta (MAE uint8 de 0,144/255), por lo que diferencias mínimas frente al original ONNX son esperables.
- Sin datos sobre sesgos demográficos ni sobre el dataset de entrenamiento original en la información disponible.
- El repo tiene solo 222 descargas y 0 likes: es un proyecto reciente (creado en diciembre de 2026) y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanch007/LivePortrait-MLX
- Repositorio GitHub del paquete: https://github.com/vanch007/mlx-liveportrait
- Upstream en Hugging Face: https://huggingface.co/KlingTeam/LivePortrait
- Upstream en GitHub: https://github.com/KwaiVGI/LivePortrait
- Autor en Hugging Face: https://huggingface.co/vanch007
- Autor en X (Twitter): https://x.com/vanchYe
