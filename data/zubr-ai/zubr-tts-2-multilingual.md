# Zubr-AI/zubr-tts-2-multilingual

## Resumen
Zubr TTS 2 Multilingual es un sistema de síntesis de voz neuronal (text-to-speech) desarrollado por Zubr-AI, diseñado especialmente para bielorruso y otros diez idiomas principales (ingles, ruso, ucraniano, polaco, aleman, frances, espanol, italiano, portugues y turco). Se distribuye como una cascada de tres etapas: un predictor de acento lexico a nivel de caracter, un predictor neuronal de pausas prosodicas y un modelo acustico de 0,6B parametros afinado a partir de k2-fsa/OmniVoice.

La relevancia del modelo radica en su enfoque multilingue con soporte de clonacion de voz zero-shot y control de estilo mediante instrucciones en lenguaje natural ("male, very low pitch, elderly", "female, low pitch, young adult", etc.). Frente a sintetizadores que usan pausas fijas por puntuacion, ZubrPauseNet estima duraciones de pausa entre 0,05 s y 0,85 s adaptadas al ritmo del texto en los 11 idiomas soportados.

El repositorio ocupa 7,4 GB, con pesos en formato safetensors (612.577.288 parametros en el modelo acustico) mas dos checkpoints auxiliares pequenos (`stress_model.pt` y `pause_model.pt`). La licencia es Apache 2.0, lo que facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada de tres etapas: MiniStressNet (CNN a nivel de caracter, ~32K parametros) + ZubrPauseNet (CNN 1D con pooling dual, ~45K parametros) + modelo acustico generador de voz de 0,6B afinado desde k2-fsa/OmniVoice |
| Parametros totales | 612.577.288 (modelo acustico principal, segun metadatos del Hub); los dos modelos auxiliares suman ~77K |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; el predictor de pausas usa `max_len = 64` caracteres por grupo de respiracion |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF, int8 ni int4) |
| Idiomas soportados | be, en, ru, uk, pl, de, fr, es, it, pt, tr (11 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), mas `stress_model.pt` y `pause_model.pt` en PyTorch |

## Arquitectura y entrenamiento
La cascada `ZubrCascadeTTS` segmenta primero el texto por signos de puntuacion y conectores discursivos propios de cada idioma (por ejemplo, «а як», «але», «however», «mais», «aber»). Cada segmento pasa por `ZubrPauseNet`, una red convolucional 1D de dos capas (`kernel_size = 5`, `hidden_dim = 64`, activacion GELU) con pooling por self-attention global combinada con el estado oculto del ultimo token, y una cabeza densa `128 -> 32 -> 1` con sigmoide escalada al rango 0,05 s - 0,85 s. Corre en menos de 1 ms en CPU.

El modelo acustico principal es un generador de voz de 0,6B afinado desde `k2-fsa/OmniVoice`, con soporte zero-shot de clonacion de timbre y ritmo a partir de una muestra de referencia de 3-10 s (`ref_audio` y `ref_text`). El componente `MiniStressNet` predice el acento lexico en palabras bielorrusas a nivel de caracter. La model card detalla el proceso de fine-tuning de ZubrPauseNet (Huber/SmoothL1Loss, Adam con lr 0,002-0,003, batch 32, 20-40 epocas), pero no se especifican volumen total de tokens de entrenamiento, composicion exacta del dataset ni uso de RLHF o DPO.

## Capacidades
- Sintesis de voz multilingue en 11 idiomas con un mismo modelo y control de language por peticion.
- Control de estilo mediante instrucciones en lenguaje natural (`instruct`): genero, rango tonal y edad aparente (por ejemplo, "male, very low pitch, elderly" o "female, low pitch, young adult").
- Clonacion zero-shot de voz e entonacion a partir de un clip de referencia de 3-10 s.
- Prediccion automatica de acento lexico en bielorruso (MiniStressNet).
- Prediccion de pausas prosodicas adaptadas al idioma y al ritmo del texto (ZubrPauseNet), sin retardos fijos por puntuacion.
- Salida en WAV a 24 kHz (float, via soundfile/numpy).
- Fine-tuning propio de ZubrPauseNet documentado para adaptar el ritmo a un narrador concreto.
- No se documenta soporte de tool calling, agentes, vision ni otras modalidades.

## Casos de uso
- Audiolibros y narracion en bielorruso: la cascada combina acento lexico predicho y pausas prosodicas neurales, lo que reduce errores de pronunciacion y mejora el fraseo en textos literarios frente a TTS con reglas fijas.
- Locuciones multilingues con una sola voz: al usar el mismo `ref_audio` y distintos parametros `language` (be, en, ru, uk, pl, de, fr, es, it, pt, tr), se mantiene timbre consistente en catalogos, guias y avisos para audiencias internacionales.
- Clonacion de voz para doblaje o contenido de marca: con una muestra limpia de 3-10 s y `ref_text`, se replica timbre y ritmo para generar variantes de un mismo locutor en varios idiomas.
- Asistentes de voz y avisos dinamicos: la prediccion de pausas en rango 0,05-0,85 s y el control de estilo via `instruct` permiten ajustar la cadencia (por ejemplo, ritmo rapido para noticias o lento para poesia) sin reentrenar el modelo acustico.
- Accesibilidad y lectura en voz alta para lenguas minoritarias: soporte nativo de bielorruso con acento lexico automatico, util en lectores de pantalla y contenidos educativos.
- Prototipado de productos de voz en investigacion: los pesos en safetensors y la licencia Apache 2.0 permiten integrar la cascada en pipelines Python (`omnivoice`, `torch`, `soundfile`, `librosa`) y adaptar ZubrPauseNet a un corpus propio en 20-40 epocas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MOS, WER/CER de transcripcion inversa, latencias ni comparativas numericas con otros sistemas TTS.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo acustico tiene ~612M parametros (pesos de precision probable fp32/bf16 razonables en FP16/BF16 en el rango de ~1,2-2,5 GB, aunque este calculo no esta confirmado por el autor).
- GPU recomendadas: no especificadas por el autor; en la practica, el componente ZubrPauseNet corre en CPU en menos de 1 ms por segmento.
- Cabe en GPU consumer: no confirmado; con ~0,6B parametros es plausible en tarjetas de 8-12 GB, pero no hay datos oficiales.
- Opciones de despliegue: scripts Python con `omnivoice`, `soundfile`, `librosa`, `torch` y `huggingface_hub` (`inference_prosody.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles (solo se indica < 1 ms en CPU para ZubrPauseNet).

## Comparativa con modelos similares
No se dispone de datos comparativos publicados en la informacion proporcionada. Los posibles comparables de la misma categoria (TTS multilingue con clonacion zero-shot, como el propio `k2-fsa/OmniVoice`) no aparecen con metricas en la model card.

| Modelo | Parametros | Contexto/idiomas | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| Zubr TTS 2 Multilingual | 612,6M (acustico) + ~77K auxiliares | 11 idiomas, zero-shot | Apache 2.0 | no disponible |
| k2-fsa/OmniVoice (base) | no disponible | no disponible | no disponible | no disponible |
| Otras alternativas TTS multilingue | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan evaluaciones de sesgo en voz (genero, edad, acento) ni de cobertura dialectal dentro de cada idioma.
- Riesgo de alucinacion/prosodia incorrecta: la prediccion de pausas y de acento puede fallar en textos con puntuacion atipica, siglas, numeros o palabras extranjeras; la model card no reporta tasas de error.
- Limitaciones de contexto: el predictor ZubrPauseNet procesa muestras alineadas a la derecha de hasta 64 caracteres, por lo que frases muy largas requieren segmentacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial; sin embargo, la clonacion zero-shot de voces reales requiere consentimiento de la persona cuya voz se replica, y la model card no detalla las condiciones de uso de `ref_audio`.
- Caveats de produccion: el modelo se distribuye como cascada Python con dependencias (`omnivoice`, `librosa`, `soundfile`, `torch`) y no se documentan cuantizaciones, servidores de inferencia ni pruebas de latencia a escala.
- Calidad limitada de datos publicos: el repositorio registra 167 descargas y 1 like en el momento de la consulta, por lo que puede haber cambios frecuentes en API y pesos.
- No se especifican idiomas con calidad degradada ni cobertura de caracteres especiales (por ejemplo, signos invertidos `¿` se citan solo como ejemplo en el pooling del predictor de pausas).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Zubr-AI/zubr-tts-2-multilingual
- Modelo base: https://huggingface.co/k2-fsa/OmniVoice
- Descarga directa de `inference_prosody.py`: https://huggingface.co/Zubr-AI/zubr-tts-2-multilingual/blob/main/inference_prosody.py
