# Tonykip/parakeet-tdt-0.6b-kalenjin

## Resumen

parakeet-tdt-0.6b-kalenjin es un ajuste fino (fine-tune) del modelo de reconocimiento automático del habla nvidia/parakeet-tdt-0.6b-v3, adaptado al kalenjin, una lengua nilótica de las tierras altas de Kenia con aproximadamente 2 millones de hablantes y escasísimos recursos digitales. Lo desarrolla Tony Kipkemboi (Tonykip) como experimento de investigación sobre ASR en lenguas africanas de bajos recursos, cubriendo los dialectos kipsigis y nandi. El modelo parte de una arquitectura FastConformer con decodificador Token-and-Duration Transducer (TDT) y 619 millones de parámetros, y reconstruye el tokenizador SentencePiece para la ortografía kalenjin.

La relevancia del modelo es doble: por un lado, demuestra que es posible adaptar un modelo ASR grande a una lengua de bajos recursos manteniendo el codificador acústico "caliente" y reinicializando solo el embedding del decodificador y la cabeza conjunta; por otro, el autor publica una comparación honesta frente a un baseline cerrado (Whisper-large-v3-turbo con LoRA) reconociendo que este último obtiene mejor CER global. El modelo se posiciona como el mejor ASR abierto para kalenjin y equilibrado entre dialectos, aunque el propio autor lo marca como experimental y no recomendado para uso en producción.

El contexto es de 16 kHz de audio de entrada, licencia CC-BY-4.0 y formato safetensors. El modelo no está entrenado desde cero: es una adaptación del checkpoint de NVIDIA, y su valor principal es servir de baseline reproducible para el benchmark KaleBench-ASR y para investigación en ASR de lenguas africanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + Token-and-Duration Transducer (TDT, decoder) |
| Parametros totales | 619.189.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz; clips de entrenamiento ≤32 s) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; repo de 2,5 GB) |
| Idiomas soportados | kalenjin (código `kln`), dialectos kipsigis y nandi |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura FastConformer como codificador acústico, acoplada a un decodificador Token-and-Duration Transducer (TDT). La cabeza conjunta del TDT emite simultáneamente logits de token y logits de duración, lo que permite decodificación no autorregresiva con saltos de duración variables. El ajuste fino parte de nvidia/parakeet-tdt-0.6b-v3 (0.6B parámetros, CC-BY-4.0) y reconstruye el tokenizador SentencePiece con BPE y vocabulario de 2048 para la ortografía kalenjin, preservando el apóstrofo velar-nasal en `ng'` como pieza real del alfabeto. El embedding del decodificador y la cabeza conjunta se reinicializan a la nueva vocabulario, mientras que el codificador acústico se mantiene "caliente" (warm) durante el entrenamiento.

Los datos de entrenamiento provienen del corpus Anv-ke/Kalenjin (AfriVoices-KE, Wanzare et al., arXiv:2604.08448), con 82.378 clips en streaming, equivalentes a unas 3,4 pasadas sobre clips de hasta 32 segundos. La receta usó una GPU L40S en Modal, precisión bf16, gradient checkpointing, batch por dispositivo de 8 con acumulación de gradiente de 4, learning rate 1e-4 y `max_steps=7723`. Se aplicó una corrección de la pérdida TDT con `sigma=0.05` (el valor por defecto de 0.0 en Transformers colapsa el entrenamiento a salida vacía) y se usaron índices de gather en int64. No se menciona RLHF ni DPO; es un ajuste supervisado sobre transcripciones.

## Capacidades

- Reconocimiento automático del habla (transcripción) de audio en kalenjin, dialectos kipsigis y nandi.
- Decodificación TDT codiciosa (greedy) con enmascaramiento de las columnas de duración para que el argmax no seleccione un slot de duración como token.
- Entrada de audio mono a 16 kHz (con remuestreo si es necesario).
- Tokenizador específico para la ortografía kalenjin con vocabulario de 2048 y preservación de `ng'`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta visión ni audio más allá de la transcripción ASR.
- No soporta beam search en Transformers para TDT (solo greedy).
- No cubre otros dialectos kalenjin (marakwet, sabaot, tugen, pokot) ni evaluación de cambio de código (code-switching).

## Casos de uso

- Transcripción de audio en kipsigis y nandi para investigación lingüística: el modelo permite generar transcripciones automáticas de corpus orales y comparar variación dialectal, gracias a su equilibrio entre ambos dialectos (CER 0.260 en kipsigis frente a 0.267 en nandi).
- Baseline para el benchmark KaleBench-ASR: sirve como referencia abierta y reproducible (CER 0.2604, WER 0.7563) para futuros trabajos en ASR de lenguas africanas de bajos recursos.
- Reproducibilidad de experimentos de adaptación ASR: el repositorio conserva la receta completa (tokenizador reconstruido, corrección de pérdida TDT, hiperparámetros) para que otros investigadores repliquen la adaptación a nuevas lenguas.
- Generación de subtítulos experimentales para contenido en kalenjin: útil en archivos de audio comunitarios o emisiones locales, siempre con revisión humana dada la tasa de error.
- Estudio de ortografía y normalización: el tokenizador con `ng'` preservado permite analizar cómo un modelo ASR maneja convenciones ortográficas no consensuadas en kalenjin.
- Punto de partida para ajustes posteriores: al mantener el codificador caliente, puede servir como inicialización para fine-tunes con más datos o con beam search en otros frameworks.
- Evaluación comparativa de decodificación: permite estudiar la brecha entre greedy y beam-5 en lenguas de bajos recursos, ya que el baseline cerrado reporta 0.211 con beam-5 frente a 0.483 con greedy.

## Benchmarks y rendimiento

Resultados declarados por el autor en KaleBench-ASR (held-out no guionizado, n=198). CER es la métrica primaria; los intervalos de confianza al 95% son bootstrap pareado (B=2000, semilla=1234).

| Sistema | CER | IC 95% | WER | CER kipsigis / nandi |
|---|---|---|---|---|
| parakeet-tdt-0.6b-v3 (base, 0 kalenjin) | 0.534 | [0.514, 0.558] | 1.00 | 0.524 / 0.661 |
| Whisper-large-v3-turbo+LoRA (incumbente cerrado, beam-5) | 0.211 | [0.199, 0.224] | 0.656 | 0.212 / 0.196 |
| parakeet-tdt-0.6b-kalenjin (este modelo, greedy) | 0.260 | [0.251, 0.270] | 0.756 | 0.260 / 0.267 |

Lectura honesta según el autor: este es el mejor modelo ASR abierto para kalenjin y está equilibrado entre dialectos (0.260 kipsigis ≈ 0.267 nandi), mientras que el incumbente cerrado tiene sesgo hacia nandi. Con decodificación greedy emparejada, este modelo supera claramente al incumbente (cuyo CER greedy es 0.483); el 0.211 del incumbente usa beam-5, y Transformers solo soporta greedy para TDT, por lo que la comparación es asimétrica en presupuesto de decodificación. Los 198 clips tienen `needs_native_validation=true`, por lo que las cifras son reproducibles pero aún no formalmente citables como puntuación KaleBench.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en bfloat16 ocupa aproximadamente 1,24 GB de pesos (619M parámetros × 2 bytes), por lo que la inferencia cabe holgadamente en GPUs de 8 GB o menos; el repo completo pesa 2,5 GB.
- GPU recomendadas: L40S (usada en entrenamiento), A100, H100 para mayor throughput; RTX 4090 y RTX 3090 son suficientes para inferencia.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y similares con al menos 4-6 GB de VRAM libre.
- Opciones de despliegue: transformers (con `ParakeetForTDT`, `ParakeetProcessor` y `ParakeetTokenizer`), y potencialmente vLLM o TGI si soportan la arquitectura TDT (no confirmado en la información disponible); llama.cpp y Ollama no están confirmados para esta arquitectura.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER kaleBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parakeet-tdt-0.6b-kalenjin | 619M | audio 16 kHz, clips ≤32 s | 0.260 (greedy) | CC-BY-4.0 | Hugging Face, abierto |
| nvidia/parakeet-tdt-0.6b-v3 (base) | 0.6B | audio 16 kHz | 0.534 (greedy) | CC-BY-4.0 | Hugging Face, abierto |
| Whisper-large-v3-turbo+LoRA (incumbente cerrado) | no disponible | audio 16 kHz | 0.211 (beam-5) / 0.483 (greedy) | no disponible (cerrado) | no disponible |
| Tonykip/whisper-kalenjin-v3-turbo (recomendado por el autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

El autor recomienda explícitamente usar Tonykip/whisper-kalenjin-v3-turbo en lugar de este modelo para audio real de kalenjin, por ser más fiable. Este repositorio se conserva por reproducibilidad y transparencia investigadora.

## Limitaciones y advertencias

- Modelo marcado como experimental y no recomendado para uso: el propio autor indica que en audio real de kalenjin es menos fiable que Tonykip/whisper-kalenjin-v3-turbo.
- No supera al mejor baseline cerrado en términos globales: CER 0.260 frente a 0.211 del incumbente con beam-5.
- Solo cubre los dialectos kipsigis y nandi; no hay evaluación para marakwet, sabaot, tugen ni pokot.
- Solo decodificación greedy en Transformers para TDT; no hay beam search disponible, lo que limita la comparación justa con otros sistemas.
- El tokenizador y la métrica WER están inflados por la falta de ortografía consensuada en kalenjin; el CER es más fiable.
- Los 198 clips de evaluación tienen `needs_native_validation=true`, por lo que las cifras no son aún formalmente citables como puntuación KaleBench.
- Riesgo de alucinación y errores en audio ruidoso o con cambio de código (code-switching), no evaluado en la información disponible.
- Sesgos conocidos: no se documentan sesgos específicos más allá del desequilibrio dialectal del baseline; este modelo corrige parcialmente el sesgo hacia nandi.
- Licencia CC-BY-4.0 permite uso comercial con atribución, pero el estado experimental desaconseja producción sin validación adicional.
- Requiere enmascarar las columnas de duración en la decodificación greedy; omitir este paso produce salidas incorrectas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonykip/parakeet-tdt-0.6b-kalenjin
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Modelo recomendado por el autor: https://huggingface.co/Tonykip/whisper-kalenjin-v3-turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/Anv-ke/Kalenjin
- Paper AfriVoices-KE (Wanzare et al.): arXiv:2604.08448
- Perfil del autor: https://huggingface.co/Tonykip
