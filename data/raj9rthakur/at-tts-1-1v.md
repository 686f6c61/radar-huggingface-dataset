# raj9rthakur/AT-TTS-1.1v

## Resumen

AT-TTS 1.1v (también denominado 60db-piko V1.1, Path B) es un modelo text-to-speech (TTS) de pequeño tamaño desarrollado por el usuario raj9rthakur, orientado a la síntesis de voz en hindi, inglés y hinglish. Se distribuye en formato ONNX y está diseñado para ejecutarse en CPU mediante ONNX Runtime, lo que lo hace apto para entornos sin GPU. La versión actual (actualización del 9 de diciembre de 2026) incorpora dos voces bilingües reales (`female` y `male`), cada una grabada por un mismo hablante en hindi e inglés, procedentes del corpus IndicTTS del IIT Madras.

El modelo tiene 5,2 millones de parámetros y un tamaño de 10,6 MB en FP16, con una arquitectura ConvNeXt estilo FastSpeech2 para el modelo acústico y un vocoder estilo Vocos condicionado por pitch a 24 kHz. Incluye un predictor de pitch a nivel de frame (log-F0 y sonoridad cada 10 ms) y controles de expresión ajustables (estilo, rango de pitch, pausas, énfasis, etc.). Su relevancia radica en ofrecer TTS bilingüe hindi/inglés de baja latencia y huella mínima para despliegue en CPU, aunque se trata de una vista previa de investigación con limitaciones documentadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvNeXt FastSpeech2-style (modelo acústico) + vocoder Vocos-style condicionado por pitch |
| Parámetros totales | 5,2 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantización | FP16 (pesos); frame graph con pesos FP16 y cómputo FP32 |
| Idiomas soportados | Hindi (hi), inglés (en), hinglish (mediante fonemas compartidos) |
| Licencia | CC BY 4.0 para `pathb_run10_fp16`; CC BY 4.0 + IndicTTS (IIT Madras) para `ft1_expr_fp16` |
| Formato de pesos | ONNX (FP16) |
| Frecuencia de muestreo | 24 kHz |
| Tamaño del modelo | 10,6 MB (11,5 MB con datos G2P de eSpeak-NG) |
| Voces | `female`, `male` (bilingües) |
| Runtime | ONNX Runtime (CPU) |

## Arquitectura y entrenamiento

El modelo combina un modelo acústico ConvNeXt con estructura FastSpeech2 que predice características ocultas y duraciones a partir del texto, y un vocoder estilo Vocos condicionado por pitch (log-F0, sonoridad y seno/coseno de la fase fundamental). Un predictor de pitch a nivel de frame genera log-F0 y sonoridad cada 10 ms. El pipeline se divide en dos grafos ONNX: `piko_text.onnx` (texto a características y duraciones) y `piko_frame.onnx` (frames a pitch y espectro de audio).

La primera release (`pathb_run10_fp16`) se entrenó desde cero en una Kaggle T4 gratuita: 5k pasos de aligner, 100k de acústico, 200k de GAN del vocoder y 30k pasos de entrenamiento GAN conjunto end-to-end. La versión bilingüe (`ft1_expr_fp16`) se afinó sobre 47,9 h de audio (Rasa Hindi, Hi-Fi TTS English e IndicTTS Hindi 12,4 h + English 17,0 h) con 1,5k pasos de aligner, 15k acústicos y 15k conjuntos GAN, añadiendo una pérdida de suavidad de pitch (Δlog-F0 frame a frame). Los datos de entrenamiento son Rasa (AI4Bharat) y Hi-Fi TTS (hablantes 92 y 9017), ambos CC BY 4.0, más IndicTTS del IIT Madras.

## Capacidades

- Síntesis de voz en hindi, inglés y hinglish (hinglish escribiendo palabras hindi en devanagari y palabras inglesas en alfabeto latino).
- Dos voces bilingües reales: `female` y `male`.
- Controles de expresión sin reentrenamiento: presets de estilo (`natural`, `friendly`, `storytelling`, `calm`, `excited`, `serious`, `sad`, `neutral`) y parámetros finos (`pitch_range`, `pitch_shift`, `emphasis`, `pause`, `final_lengthening`, `declination`, `question_rise`, `loudness_db`, `pace`).
- Slider único de expresión (`expression` de 0 a 2) en la versión `ft1_expr_fp16`.
- Verbalización de números y fechas.
- Ejecución en CPU con ONNX Runtime, sin necesidad de GPU.
- Interfaz web local (Windows) con estilos y sliders.
- No dispone de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Atención al cliente automatizada en hindi e inglés: el modelo puede generar respuestas habladas en ambos idiomas con una única voz bilingüe, adecuado para IVR y asistentes telefónicos en CPU.
- Sistemas embebidos y dispositivos de bajo consumo: con 10,6 MB y ejecución en CPU vía ONNX Runtime, cabe en dispositivos sin GPU para avisos de voz y accesibilidad.
- Lectura de contenido en hinglish: permite locutar textos mixtos hindi/inglés (por ejemplo, noticias o avisos) escribiendo las palabras hindi en devanagari y las inglesas en latín.
- Generación de audiolibros y narración con estilos: los presets `storytelling`, `calm` o `excited` permiten ajustar la entrega sin reentrenar el modelo.
- Prototipado rápido de TTS en investigación: su tamaño reducido y licencia CC BY 4.0 facilitan experimentos reproducibles en entornos gratuitos (Kaggle T4).
- Integración en pipelines de accesibilidad web: generación de audio bajo demanda en servidor CPU para lectores de pantalla en hindi e inglés.
- Demos interactivas: existe un Space de Hugging Face y una UI web local para probar voces y controles de expresión.

## Benchmarks y rendimiento

Resultados medidos en 120 clips retenidos (Kaggle, estilo neutral):

| Métrica | V1 | V1.1 pulido (anterior) | Este modelo |
|---|---|---|---|
| CER Whisper-small, voz sintetizada (suelo de audio real) | 10,1 % (9,9 %) | 12,8 % (7,8 %) | 22,9 % (7,8 %) |
| MCD copy-synthesis (relativo) | 10,57 | 11,43 | 10,40 |
| MCD teacher-forced (relativo) | 26,4 | 27,4 | 27,0 |
| Variación de pitch, síntesis libre (voz real: 351 cents) | n/d | n/d | 301 cents (estilo `natural`: ~364) |
| Wobble de pitch, síntesis libre (voz real: 22,1) | n/d | n/d | 24,4 |
| Tamaño del modelo | 3,9 MB | 5,2 MB | 10,6 MB |

CER Whisper-small en clips retenidos de las nuevas voces bilingües (suelo de audio real entre paréntesis): inglés femenino 3,5 % (3,8 %), inglés masculino 1,2 % (1,0 %), hindi femenino 13,9 % (14,1 %), hindi masculino 10,2 % (11,8 %). Media de los 240 clips de test: 8,2 % (suelo 13,6 %). La voz masculina muestra más wobble de pitch que el habla real (40 frente a 27 en hindi). No se ha realizado test de escucha (MOS).

## Requisitos de hardware

- VRAM: no requiere GPU; ejecución en CPU mediante ONNX Runtime.
- GPU recomendadas: no aplica; el modelo se entrenó en una Kaggle T4 gratuita, pero la inferencia está pensada para CPU.
- Cabe en cualquier equipo consumer, incluidos dispositivos de bajo consumo, dado su tamaño de 10,6 MB.
- Opciones de despliegue: ONNX Runtime (CPU), script `piko_infer.py`, UI web local en Windows (`setup.bat` / `start_ui.bat`, puerto 7861) y Space de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, el propio repositorio incluye versiones anteriores del mismo modelo (V1 de 3,9 MB y V1.1 pulido de 5,2 MB) con los resultados de la tabla de benchmarks. No se han identificado alternativas externas comparables en la información disponible.

## Limitaciones y advertencias

- Vista previa de investigación: la voz puede sonar sintética y algunas palabras son menos claras que en releases anteriores (CER de 22,9 % frente a 10,1 % en V1).
- Los estilos cambian únicamente la entrega (pitch, timing, loudness); no hay emociones entrenadas.
- No hay audio de entrenamiento en hinglish; funciona mediante fonemas compartidos, y el hindi en alfabeto latino se lee como inglés.
- La redacción hindi de números y fechas no ha sido revisada por hablantes nativos.
- La voz masculina presenta más wobble de pitch que el habla real (40 frente a 27 en hindi).
- No se ha realizado test de escucha (MOS).
- Licencia: CC BY 4.0 para `pathb_run10_fp16` (con atribución a Rasa y Hi-Fi TTS); `ft1_expr_fp16` añade IndicTTS (IIT Madras), por lo que debe verificarse el cumplimiento de ambas licencias para uso comercial.
- Riesgo de alucinación no aplica en sentido estricto (es TTS), pero sí existe riesgo de pronunciación incorrecta o inteligibilidad reducida en algunos términos.

## Enlaces

- Hugging Face: https://huggingface.co/raj9rthakur/AT-TTS-1.1v
- Demo online (Space): https://huggingface.co/spaces/raj9rthakur/AT-TTS-1.1v_demo
- Repositorio de datos Rasa (AI4Bharat): no disponible en la información proporcionada
- Repositorio de datos Hi-Fi TTS: no disponible en la información proporcionada
- Repositorio de datos IndicTTS (IIT Madras): no disponible en la información proporcionada
