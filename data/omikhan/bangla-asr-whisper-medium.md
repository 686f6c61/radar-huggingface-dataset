# OmiKhan/bangla-asr-whisper-medium

## Resumen

Bangla ASR Whisper-medium es un modelo de reconocimiento automático del habla (ASR) especializado en bengalí, desarrollado por OmiKhan como trabajo de fin de grado (CSE499) en la North South University. Se trata de un ajuste fino completo del checkpoint Whisper-medium de tugstugi (bengaliAI), un transformer encoder-decoder de 764 millones de parámetros, sobre aproximadamente 300 horas de audio público en bengalí que combina grabaciones de medios (drama, narración, noticias) y habla leída.

El modelo resuelve el problema de la transcripción precisa de bengalí, un idioma con recursos ASR comparativamente escasos frente a lenguas europeas. Frente al modelo base en modo zero-shot, reduce la tasa de error de palabras (WER) media del 18,46% al 11,80% en cuatro conjuntos de evaluación estándar, y mantiene la ventaja en dos conjuntos de prueba bangladeshíes añadidos posteriormente (SUBAK.KO y BanSpeech). La licencia Apache 2.0 y su formato estándar de transformers facilitan su integración en pipelines existentes.

El modelo se distribuye junto a tres variantes optimizadas (CTranslate2, destilada y para subtitulado en vivo) que reducen el tiempo de inferencia en una RTX 3060 de 14,9 s a 5,3 s, 3,2 s y 1,7 s respectivamente por minuto de audio, con incrementos moderados de WER. Es relevante ahora porque cubre un hueco práctico: ASR de calidad para bengalí con licencia permisiva, métricas reproducibles y código de evaluación abierto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-medium) |
| Parámetros totales | 763.857.920 (764M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (entrenado y evaluado en clips de 1-25 s) |
| Tipos de cuantización | no disponible en la información proporcionada |
| Idiomas soportados | Bengalí (bn) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Whisper-medium de tugstugi (bengaliAI), un transformer encoder-decoder con 24 capas de decoder y 764M de parámetros, y aplica un ajuste fino completo durante 2 épocas con tasa de aprendizaje 1e-5. Los pesos publicados son una media ponderada de dos ejecuciones con la misma receta: 0,25 × M1 (entrenado solo con DL Sprint, 60 h) + 0,75 × M5-300 (entrenado con todos los datos, ~300 h). La regla de selección se fijó antes de conocer los resultados en test, eligiendo la menor media de WER sobre tres conjuntos de desarrollo.

Los datos de entrenamiento combinan cinco corpus: DL Sprint 4.0 long-form ASR (Bengali-Loop, ~60 h, alineadas forzadamente, sin licencia declarada), Common Voice 27.0 (~34 h, CC0), Kathbath (~34 h, CC BY 4.0), Shrutilipi (~28 h, CC BY 4.0) y OpenSLR 53 Large Bengali ASR (~144 h, CC BY-SA 4.0). Antes del entrenamiento se eliminaron las frases de OpenSLR 53 que aparecían en algún conjunto de test. No se menciona RLHF ni DPO; el entrenamiento es supervisado con transcripciones alineadas. La innovación destacable es metodológica: normalizador de texto unificado, WER con conciencia ortográfica y evaluación con intervalos de confianza al 95%, todo reproducible con el código del repositorio.

## Capacidades

- Transcripción de voz a texto en bengalí (tarea `transcribe`) con detección de idioma forzada a `bn`.
- Traducción de voz a texto al inglés mediante la tarea `translate` heredada de Whisper (no evaluada en la model card).
- Procesamiento de clips de 1 a 25 s; para grabaciones largas admite `chunk_length_s=30` o corte previo por detección de actividad de voz (Silero VAD).
- Salida de números en dígitos (no en palabras), con precisión limitada en la conversión (ver limitaciones).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo thinking, visión ni audio más allá de la transcripción.
- Capacidad multilingüe limitada al bengalí; no se ha validado su comportamiento en otros idiomas tras el ajuste fino.
- Variantes complementarias del mismo autor: CTranslate2 (faster-whisper), destilada de 4 capas de decoder y versión para subtitulado en vivo.

## Casos de uso

- Subtitulado de contenido audiovisual bengalí: el modelo transcribe drama, narración y noticias con un WER del 11,18% en DL Sprint eval, adecuado para generar subtítulos automáticos que después se revisan manualmente. Para emisión en vivo conviene la variante `live-ct2` (1,7 s por minuto de audio en RTX 3060).
- Archivado y búsqueda de emisiones de radio y televisión: con 20,4 h de grabaciones completas procesadas a 14,2% WER, permite indexar y buscar por texto en archivos de audio históricos, usando VAD para segmentar pausas.
- Transcripción de entrevistas y grupos focales en investigación social: clips de 1-25 s alineados con habla leída y espontánea, con WER del 10,13% en Common Voice, útil para análisis cualitativo asistido.
- Atención al cliente por voz en bengalí: integrado como primer paso de un pipeline ASR + NLU, transcribe consultas telefónicas; requiere segmentación por VAD y tolerancia a errores en números (ver limitaciones).
- Generación de datasets de habla bengalí: la salida del modelo, revisada por anotadores, puede servir para preetiquetar corpus de entrenamiento, dado su WER del 10,28% en Kathbath validation.
- Accesibilidad para personas con discapacidad auditiva: transcripción en tiempo casi real con la variante `live-ct2` (WER 13,02% en DL Sprint eval), desplegable en una GPU de consumo como la RTX 3060.
- Investigación en ASR de bajos recursos: el repositorio con código de evaluación, normalizador y métricas con intervalos de confianza sirve como línea base reproducible para nuevos ajustes en bengalí.

## Benchmarks y rendimiento

WER (%) con decodificación greedy y normalizador único; entre paréntesis, WER con conciencia ortográfica.

| Conjunto de prueba | Este modelo | Modelo base zero-shot |
|---|---:|---:|
| DL Sprint 4.0 eval (4.234 clips) | 11,18 (8,82) | 22,70 (15,82) |
| FLEURS test | 15,60 (10,89) | 21,54 (14,56) |
| Common Voice test | 10,13 (6,61) | 14,80 (10,15) |
| Kathbath validation | 10,28 (5,87) | 14,81 (9,02) |
| Media (4 conjuntos) | 11,80 (8,04) | 18,46 (12,39) |
| SUBAK.KO test (6.533 clips, 20,3 h) | 20,25 | 24,49 |
| BanSpeech (8.082 clips, 6,5 h) | 21,14 | 26,96 |

Datos adicionales: grabaciones completas (22 archivos, 20,4 h) con 14,2% WER; SUBAK.KO sin dígitos, 16,33% WER; RegSpeech12 (dialectos regionales), 62,45% en Comilla y Noakhali frente a 56,50% del modelo base. En FLEURS, el conformer no comercial Hishab obtiene 14,24, por delante de este modelo. Tiempos de inferencia por minuto de audio en RTX 3060 (12 GB): 14,9 s este modelo, 5,3 s la variante CTranslate2, 3,2 s la destilada y 1,7 s la de vivo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,1 GB de pesos más activaciones; en fp16, alrededor de 1,6 GB, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: RTX 3060 (12 GB) validada por el autor; A100 y T4 usadas para las evaluaciones (WER 11,17 en A100, 11,18 en T4). Cualquier GPU con 4 GB o más de VRAM es suficiente en fp16.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060 y superiores; también en CPU con llama.cpp/whisper.cpp, aunque con mayor latencia.
- Opciones de despliegue: pipeline de transformers, CTranslate2/faster-whisper (variante `ct2`), y por compatibilidad con Whisper, whisper.cpp, vLLM y TGI (no validados explícitamente en la model card).
- Latencia y throughput: 14,9 s por minuto de audio en RTX 3060 con decodificación greedy; la variante CTranslate2 baja a 5,3 s y la de vivo a 1,7 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER medio (4 conjuntos) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| OmiKhan/bangla-asr-whisper-medium | 764M | 30 s de audio | 11,80 | Apache 2.0 | Hugging Face |
| bengaliAI/tugstugi_whisper-medium (base) | 764M | 30 s de audio | 18,46 | no disponible | Hugging Face |
| Hishab conformer | no disponible | no disponible | 14,24 en FLEURS | no comercial | no disponible |
| OmiKhan/bangla-asr-whisper-medium-ct2 | 764M | 30 s de audio | 11,33 en DL Sprint | Apache 2.0 | Hugging Face |

El modelo supera al base en los cuatro conjuntos principales y en los dos bangladeshíes; solo el conformer de Hishab le aventaja en FLEURS, a costa de una licencia no comercial.

## Limitaciones y advertencias

- Entrenado y evaluado sobre clips alineados de 1-25 s; en grabaciones completas el WER sube al 14,2%, por lo que conviene segmentar con VAD.
- La ortografía sigue las convenciones de los corpus de entrenamiento, que difieren entre sí; entre el 15% y el 50% de los errores restantes son solo ortográficos (ছিল / ছিলো).
- Los números se escriben en dígitos y el valor es correcto solo en el 55,6% de los casos en FLEURS y el 69,7% en DL Sprint eval; los años en habla informal suelen fallar (1994 → 1900). Un reentrenamiento para corregir números empeoró otras palabras y no se publicó.
- En dialectos regionales el WER supera el 60% (62,45% en Comilla y Noakhali), peor que el modelo base (56,50%).
- En subtitulado en vivo con fragmentos cortos, Whisper repite palabras en silencios; se recomienda la variante `live-ct2`.
- Riesgo de alucinación inherente a Whisper en audio ruidoso o silencioso; no se han publicado tasas específicas.
- Sesgos no documentados en la model card; la composición del corpus (medios y habla leída) puede infrarepresentar registros coloquiales y dialectales.
- El corpus DL Sprint 4.0 procede de canales de YouTube públicos sin licencia de datos declarada; el repositorio no incluye audio, pero el autor ofrece un canal de retirada mediante issues. La licencia Apache 2.0 cubre los pesos, no el audio de entrenamiento.
- Para uso comercial: la licencia Apache 2.0 lo permite, pero conviene revisar la procedencia de los datos de DL Sprint antes de un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmiKhan/bangla-asr-whisper-medium
- Variante CTranslate2: https://huggingface.co/OmiKhan/bangla-asr-whisper-medium-ct2
- Variante destilada: https://huggingface.co/OmiKhan/bangla-asr-whisper-medium-distil
- Variante para vivo: https://huggingface.co/OmiKhan/bangla-asr-whisper-medium-live-ct2
- Modelo base: https://huggingface.co/bengaliAI/tugstugi_bengaliai-regional-asr_whisper-medium
- Repositorio con método y código de evaluación: https://github.com/omikhan4901/asr
