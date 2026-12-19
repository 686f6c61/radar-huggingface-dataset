# nyatori/mel-band-roformer-vocals-onnx

## Resumen

Mel-Band RoFormer Vocals (ONNX FP16 + Fused Attention) es una conversión optimizada a formato ONNX del modelo de separación de voces Mel-Band RoFormer (Kim Vocal 2), desarrollado originalmente por KimberleyJSN. El modelo resuelve la tarea de separación de fuentes de audio, aislando la pista vocal de la música de acompañamiento en pistas estéreo de 44,1 kHz. La conversión, publicada por el usuario nyatori, aplica dos optimizaciones técnicas sobre la exportación FP32 de referencia: atención escalada de producto punto fusionada mediante el operador `Attention` del opset 23 de ONNX, y precisión mixta FP16 en las capas de la red neuronal manteniendo el pipeline STFT/iSTFT en FP32.

El resultado es un artefacto de aproximadamente 495 MB (frente a los 953 MB de la exportación FP32 original) que reduce el consumo de VRAM de ~10,5 GB a ~3,1 GB en ONNX Runtime con `enable_mem_pattern=False`, y que procesa fragmentos de 8 segundos en ~0,165 s sobre una RTX 4080. La fidelidad de la forma de onda respecto al modelo FP32 es de 63,06 dB SDR, con correlación 1,000000 y error máximo de 5,6e-4. El modelo se distribuye bajo licencia MIT y está pensado para su uso con ONNX Runtime >= 1.22 tanto en CUDA como en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mel-Band RoFormer (Transformer axial de 12 bloques con atención de banda mel) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; entrada fija de 352800 muestras = 8,0 s a 44100 Hz) |
| Tipos de cuantizacion | FP16 (capas de red neuronal) + FP32 (pipeline STFT/iSTFT); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo independiente del idioma; opera sobre señal de audio) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 23, con operador `Attention` fusionado) |

## Arquitectura y entrenamiento

El modelo es un Mel-Band RoFormer, una arquitectura Transformer axial que opera sobre representaciones tiempo-frecuencia en bandas mel. Consta de 12 bloques Transformer axiales, capas de `band_split` y estimadores de máscara (`mask_estimators`). La conversión a ONNX reemplaza los 12 bloques no fusionados de `Einsum -> Mul -> Softmax -> Einsum` por el operador `Attention` estándar del opset 23 con `scale=0.125`, lo que elimina la materialización por capa de matrices de puntuación de atención de `[60, 8, 801, 801]` (1,23 GB por capa). Además, las capas de la red neuronal se convierten a FP16 mientras que todo el pipeline de STFT, aplicación de máscara compleja, `ScatterElements` e iSTFT permanece en FP32, con poda de conversiones redundantes FP32 -> FP16 -> FP32 para evitar subdesbordamiento de fase y valores `NaN`.

No se dispone de información sobre el conjunto de datos de entrenamiento original, el número de tokens o muestras, ni sobre si se aplicaron técnicas de RLHF o DPO. El modelo original (Kim Vocal 2) fue entrenado por KimberleyJSN y su entrenamiento no está documentado en la información proporcionada. La innovación técnica destacable de esta versión es la combinación de atención fusionada y precisión mixta selectiva, que reduce el tamaño del artefacto a la mitad y el consumo de VRAM en más de un 70 % sin degradar la fidelidad de la forma de onda (63,06 dB SDR respecto al FP32).

## Capacidades

- Separación de fuentes de audio en dos pistas: voz (índice 0) y acompañamiento (índice 1).
- Procesamiento de audio estéreo a 44,1 kHz con ventanas de 8,0 segundos (352800 muestras).
- Inferencia en GPU (CUDAExecutionProvider) y en CPU (CPUExecutionProvider) mediante ONNX Runtime >= 1.22.
- Operación con precisión mixta FP16/FP32 con pipeline STFT/iSTFT en FP32 para preservar la fase.
- Robusteza verificada frente a silencio y amplitudes extremas (sin `NaN`/`Inf`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto; es un modelo exclusivamente de audio.

## Casos de uso

- Karaoke y eliminación de voz: el modelo aísla la pista de acompañamiento (índice 1) de una canción estéreo, permitiendo generar versiones instrumentales para karaoke con una calidad de separación adecuada y un coste computacional bajo (~0,165 s por fragmento de 8 s en RTX 4080).
- Producción musical y remezclas: separar la voz principal del acompañamiento facilita remezclas, cambios de tonalidad o sustitución de instrumentales en proyectos de producción, con fidelidad de forma de onda de 63,06 dB SDR respecto al modelo FP32 de referencia.
- Transcripción y análisis de audio: aislar la voz antes de pasar el audio a un sistema ASR mejora la precisión de la transcripción en grabaciones con música de fondo, ya que elimina la interferencia del acompañamiento.
- Limpieza de grabaciones para podcast y vídeo: el modelo puede procesar vídeos de 60 minutos en ~98 s con un hop de 6 s en RTX 4080, lo que lo hace viable para pipelines de postproducción de contenido hablado con música de fondo.
- Despliegue en entornos con recursos limitados: con ~3,1 GB de VRAM en `enable_mem_pattern=False` y fallback verificado en CPU, el modelo puede ejecutarse en estaciones de trabajo sin GPU dedicada o en GPUs de gama media, a diferencia de la exportación FP32 que requiere >16 GB con `enable_mem_pattern=True`.
- Integración en servicios de streaming o edición web: al ser un artefacto ONNX de ~495 MB compatible con ONNX Runtime, puede integrarse en backends de procesamiento de audio bajo demanda para separar voz y acompañamiento en tiempo casi real.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano del archivo | ~495 MB (vs 953 MB FP32) |
| VRAM (RTX 4080, `enable_mem_pattern=False`) | ~3,1 GB (vs ~10,5 GB FP32) |
| VRAM (RTX 4080, `enable_mem_pattern=True`) | >16 GB en FP32 (no se reporta valor FP16 con mem_pattern=True) |
| Velocidad (RTX 4080) | ~0,165 s por fragmento de 8 s |
| Procesamiento de video de 60 min (hop 6 s) | ~98 s |
| Fidelidad vs FP32 (SDR) | 63,06 dB |
| Correlacion vs FP32 | 1,000000 |
| Error maximo vs FP32 | 5,6e-4 |
| Estabilidad | Sin `NaN`/`Inf` en silencio y amplitudes extremas |
| Fallback CPU | Verificado (`finite = True`) |

No se han publicado resultados de benchmarks de calidad de separación (SDR/SIR/SAR sobre datasets estándar como MUSDB18) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,1 GB con `enable_mem_pattern=False` en RTX 4080; el uso con `enable_mem_pattern=True` en FP32 supera los 16 GB, por lo que se recomienda desactivar `enable_mem_pattern` en esta versión FP16.
- GPU recomendadas: RTX 4080 (medición de referencia); cualquier GPU con >= 4 GB de VRAM y soporte CUDA debería ser suficiente, aunque no se han publicado mediciones en otras GPU.
- Cabe en GPU de consumo: sí, con ~3,1 GB de VRAM cabe en GPUs de gama media como RTX 3060 (12 GB), RTX 4060 (8 GB) o superiores; no se han publicado mediciones específicas en estas tarjetas.
- Opciones de despliegue: ONNX Runtime >= 1.22 con `CUDAExecutionProvider` o `CPUExecutionProvider`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de audio).
- Latencia y throughput estimados: ~0,165 s por fragmento de 8 s en RTX 4080; ~98 s para un vídeo de 60 minutos con hop de 6 s; el rendimiento en CPU no está cuantificado, solo se verifica que la inferencia produce resultados finitos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mel-Band RoFormer Vocals ONNX FP16 (este) | no disponible | 8,0 s a 44,1 kHz estéreo | 63,06 dB SDR vs FP32; ~0,165 s/8 s en RTX 4080 | MIT | Hugging Face (nyatori) |
| Mel-Band RoFormer Vocals ONNX FP32 (smank) | no disponible | 8,0 s a 44,1 kHz estéreo | Referencia FP32; 953 MB; ~10,5 GB VRAM | MIT | Hugging Face (smank) |
| Mel-Band RoFormer Kim Vocal 2 (KimberleyJSN) | no disponible | 8,0 s a 44,1 kHz estéreo | Modelo original; pesos base | MIT | GitHub (KimberleyJensen) |

No se dispone de datos de benchmarks de calidad de separación para comparar con otros modelos de separación de voces (Demucs, Spleeter, UVR) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos específicos del modelo ni del conjunto de entrenamiento original.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero la separación puede introducir artefactos o residuos de voz en la pista de acompañamiento (y viceversa) en pasajes con instrumentos que comparten rango frecuencial con la voz.
- Limitaciones de contexto o idioma: la entrada está fijada a fragmentos de 8,0 s (352800 muestras) a 44,1 kHz estéreo; audios más largos requieren segmentación con hop (el benchmark usa hop de 6 s) y reconstrucción posterior, lo que puede introducir discontinuidades en las fronteras si no se aplica solapamiento adecuado.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución siempre que se incluya el aviso de copyright y la licencia; deben respetarse también las licencias de los pesos originales (MIT) y de la exportación base (MIT).
- Caveats para producción: requiere ONNX Runtime >= 1.22 con soporte del opset 23 y del operador `Attention`; en versiones anteriores la carga fallará. Se recomienda `enable_mem_pattern=False` para evitar el consumo de VRAM superior a 16 GB observado con `enable_mem_pattern=True` en FP32. El pipeline STFT/iSTFT debe permanecer en FP32 para evitar subdesbordamiento de fase y `NaN`. No se han publicado mediciones de calidad de separación sobre datasets estándar ni de rendimiento en CPU cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/nyatori/mel-band-roformer-vocals-onnx
- Exportación FP32 base: https://huggingface.co/smank/mel-band-roformer-vocals-onnx
- Repositorio original (KimberleyJSN): https://github.com/KimberleyJensen/Mel-Band-Roformer-Vocal-Model
