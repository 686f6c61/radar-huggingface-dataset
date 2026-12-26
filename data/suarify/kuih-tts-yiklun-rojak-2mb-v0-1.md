# Suarify/kuih-tts-yiklun-rojak-2mb-v0.1

## Resumen

`kuih-tts-yiklun-rojak-2mb-v0.1` es un modelo de texto a voz (TTS) en formato ONNX desarrollado por Suarify, orientado a una voz masculina malasia capaz de sintetizar singlish, bahasa malasia, mandarín y mezclas de idiomas dentro de una misma frase (code-switching o "rojak"). El modelo es la variante compacta C de la familia kuih-tts: pesa 1 998 759 bytes (aproximadamente 2 MB) y reduce el tamano de los pesos de voz un 78,4 % respecto a la variante completa A de 9 MB (`kuih-tts-9m-yiklun-1.0`).

La relevancia principal radica en que consigue esa reducción manteniendo los bloques del decodificador y añadiendo un predictor más pequeño de duración, tono y energía, todo ello ejecutándose en CPU y generando audio mono a 24 kHz. Esto lo hace adecuado para despliegues con restricciones de memoria o de huella en disco, como aplicaciones de escritorio, dispositivos embebidos o servicios de bajo coste que necesitan atender consultas multilingües del sudeste asiático.

El repositorio se publica bajo licencia Apache-2.0, sin necesidad de token ni inicio de sesión, e incluye muestras de audio comparativas entre las variantes A y C, así como un script de síntesis (`synth.py`) y métricas de validación frente a la variante completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico neuronal de texto a voz en ONNX; comparte frontend de pronunciación con la variante A, incluye predictor de duración, tono y energía y bloques de decodificador |
| Parametros totales | No disponible de forma explícita; la variante compacta C ocupa 1 998 759 bytes de pesos de voz (la variante completa A se denomina 9m y pesa 9 271 074 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (texto a voz); no se indica límite de caracteres o tokens de entrada |
| Tipos de cuantizacion | ONNX con pesos de baja precisión calibrados en la variante C; la variante A es INT8 |
| Idiomas soportados | Inglés (singlish), bahasa malasia y mandarín, con soporte de code-switching entre ellos |
| Licencia | Apache-2.0 (con salvedades para fuentes upstream con licencias CC BY-SA 4.0 o CC BY 4.0) |
| Formato de pesos | ONNX (entrada `input_ids` int64 de forma [1,T] y tres entradas float32 escalares; salida `waveform` de forma [1,N]) |

## Arquitectura y entrenamiento

Se trata de un sistema TTS con un frontend de pronunciación compartido entre variantes del que no se detallan capas ni dimensiones en la model card. La variante C conserva los bloques del decodificador y sustituye el predictor de duración, tono y energía por uno más pequeño obtenido mediante destilación desde la variante A de 9 MB. Como ajustes acústicos, reduce en un 24 % la amplitud de la rama de excitación aleatoria sonora y aplica un realce de presencia entre 1,15 kHz y 4,1 kHz.

La validación frente a A se hizo sobre 60 prompts retenidos: ambas variantes generaron audio finito sin clipping, con una diferencia absoluta media de duración del 1,80 % y máxima del 5,31 %. La pérdida de destilación del predictor fue 0,39004, con un error absoluto medio de tono sonoro de 8,83 Hz y de energía de 0,497, medidos sobre 4 012 tokens con cuatro posiciones muestreadas por token. La pérdida de destilación combina error cuadrático de log-duración (divisor 0,57, peso 1,7), error smooth L1 de tono sonoro (divisor 27 Hz, peso 1,15), error cuadrático de energía (divisor 4) y entropía cruzada binaria de sonoridad (peso 1,4). No se especifican en la información disponible el volumen de datos de entrenamiento, su composición ni si hubo etapas de RLHF o DPO.

## Capacidades

- Síntesis de voz masculina malasia a 24 kHz en mono, con ejecución en CPU.
- Cobertura de inglés (variante singlish), bahasa malasia y mandarín, incluida la mezcla dentro de una misma frase (por ejemplo, «我帮你check一下，kalau boleh, I call you back later lah.»).
- Control de velocidad (`--speed`, por defecto 1), tono (`--pitch`, por defecto 0 semitonos) y rango de variación de tono (`--range`, por defecto 1) por invocación.
- Soporte de despliegue mediante ONNX Runtime, con entrada `int64` y salida de forma `[1,N]`.
- No se documentan en la información disponible soporte de tool calling, de agentes, visión, audio de entrada u otras modalidades distintas del texto a voz.
- No se documenta una etiqueta o modo de razonamiento en la model card.

## Casos de uso

- Atención al cliente en Malasia y Singapur: el modelo permite responder con una voz coherente en consultas que mezclan inglés, malayo y mandarín, un patrón habitual en operadores de telecomunicaciones y banca de la zona; la ejecución en CPU facilita desplegarlo detrás de un backend de bajo coste.
- Sistemas de lectura de texto para aplicaciones móviles o de escritorio: con 2 MB de pesos de voz, es viable integrarlo en instaladores con restricciones fuertes de tamano y ejecutarlo sin GPU mediante ONNX Runtime.
- Anuncios y avisos de voz en comercio local: la model card incluye ejemplos de frases para avisos en malayo y mandarín («明天早上十点，我们在楼下见，可以吗？»), adecuados para generar mensajes grabados en tiendas con clientela multilingüe.
- Aplicaciones educativas de idiomas: el control de velocidad, tono y rango permite generar variantes de pronunciación de una misma frase para ejercicios de escucha en malayo, mandarín o singlish.
- Contenido en dispositivos embebidos o sin conexión: el modelo funciona en CPU y no requiere acceso a red ni credenciales, por lo que puede embeberse en kioscos, terminales de autoservicio o sistemas de megafonía con presupuesto de cómputo reducido.
- Evaluación comparativa de calidad de voz: los scripts y el archivo `validation.json` permiten reproducir la comparación entre la variante compacta C y la completa A antes de decidir cual desplegar en producción.
- Prototipado de asistentes de voz con mezcla de idiomas: la capacidad de code-switching permite experimentar con diálogos realistas sin segmentar manualmente el texto por idioma.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros), al no tratarse de un modelo de lenguaje. La evaluación disponible consiste en una validación acústica contra la variante A y en comprobaciones de reconocimiento con `faster-whisper small` en CPU (INT8, 16 kHz, beam 5):

| Metrica | Variante A | Variante C compacta |
|---|---:|---:|
| Diferencia media absoluta de duración (60 prompts retenidos) | referencia | 1,80 % (max. 5,31 %) |
| Pérdida de destilación del predictor | — | 0,39004 |
| Error absoluto medio de tono sonoro | — | 8,83 Hz |
| Error absoluto medio de energía | — | 0,497 |
| Rojak (MER) | 6/14 (42,9 %) | 6/14 (42,9 %) |
| Singlish (WER) | 2/6 (33,3 %) | 3/6 (50,0 %) |
| Mandarín (CER) | 2/15 (13,3 %) | 0/15 (0,0 %) |
| Bahasa malasia (WER) | 1/8 (12,5 %) | 3/8 (37,5 %) |

El propio autor advierte de que estas cifras dependen tanto del reconocedor como de la voz y de que cuatro clips resultan insuficientes para ordenar la inteligibilidad global; recomienda revisar números, negaciones y cambios de idioma de oído antes de desplegar.

## Requisitos de hardware

- Inferencia en CPU documentada por el autor, con salida de audio mono de 24 kHz.
- Huella de pesos de voz de aproximadamente 2 MB en la variante C; la model card aclara que esa cifra excluye la segunda voz, las dependencias de Python, los diccionarios y la memoria del runtime.
- No se indica VRAM necesaria ni tamaño de memoria en tiempo de ejecución; no hay datos publicados de latencia ni de throughput (caracteres por segundo o factor de tiempo real).
- Al ejecutarse en CPU, cabe en cualquier equipo de consumo con Python y ONNX Runtime, incluidos portátiles sin GPU dedicada; no hay recomendación de GPUs concretas en la documentación disponible.
- Despliegue mediante ONNX Runtime en local con `synth.py`, requiriendo `requirements.txt` y `python -m spacy download en_core_web_sm` como dependencias del frontend.
- No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo TTS ONNX).

## Comparativa con modelos similares

| Modelo | Tamano de pesos de voz | Idiomas | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kuih-tts-yiklun-rojak-2mb-v0.1 (variante C) | 1 998 759 bytes | Singlish, malasia, mandarín | texto libre, sin límite documentado | Apache-2.0 | Hugging Face, descarga pública sin token |
| kuih-tts-9m-yiklun-1.0 (variante A del mismo autor) | 9 271 074 bytes | Singlish, malasia, mandarín | texto libre, sin límite documentado | Apache-2.0 | Incluida en el mismo repositorio |
| Otros modelos TTS multilingües de la zona | no disponible | no disponible | no disponible | no disponible | no disponible |

Ninguna otra alternativa comparable aparece documentada en la información proporcionada.

## Limitaciones y advertencias

- El propio autor señala que la validación del predictor y las pruebas de reconocimiento no establecen la naturalidad percibida por un oyente humano.
- Las pruebas de reconocimiento usan solo cuatro clips, uno por idioma o mezcla, por lo que no son concluyentes sobre la inteligibilidad general.
- Se documentan errores concretos en la transcripción: Whisper transcribió 十点 como 4点 en la variante A y como 10点 en la C; en singlish confundió «can wait» con «can't wait» en la C; ambas mezclas presentaron errores en «check» y «kalau boleh». El autor recomienda comprobar de oído números, negaciones y cambios de idioma antes de poner el modelo en producción.
- La variante A muestra suavidad residual o zumbido palpable, especialmente en habla con mezcla de idiomas; la C mitiga esto con ajustes acústicos (reducción del 24 % en la excitación sonora y realce entre 1,15 y 4,1 kHz), pero no se cuantifica la mejora percibida.
- La inclusión de la segunda voz, las dependencias de Python, los diccionarios y la memoria del runtime queda fuera de la cifra de 2 MB.
- Riesgo de sesgo: no se documenta evaluación de sesgos de género, acento o etnia en la voz generada.
- Licencia: aunque el modelo se publica bajo Apache-2.0 (uso comercial y no comercial permitido), la propia model card indica salvedades para fuentes upstream bajo CC BY-SA 4.0 (Wiktionary, léxicos hokkien) y CC BY 4.0 (fuentes cantonés); conviene revisar la sección «Licences and sources» del repositorio GitHub antes de uso comercial.
- Repositorio recién creado (el 21 de diciembre de 2026), con 0 descargas y 0 valoraciones en el momento de la consulta, por lo que no existe validación independiente de la comunidad.
- No se documentan las características del frontend de pronunciación ni la cobertura de números, abreviaturas o signos de puntuación fuera de los ejemplos mostrados.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-2mb-v0.1
- Repositorio GitHub mencionado en la model card: https://github.com/suarif (la model card hace referencia a `suarify/kuih-tts`; la URL exacta no está disponible en la información proporcionada)
- Pesos de la variante C: `kuih-tts-2m-lengchai-0.1.onnx` en el repositorio de Hugging Face
- Pesos de la variante A: `original/yeelun_v1_int8.onnx` en el repositorio de Hugging Face
- Muestras de audio: `samples/BM_AC.wav`, `samples/Mandarin_AC.wav`, `samples/Rojak_AC.wav`, `samples/Singlish_AC.wav`
- Validación y hashes: `validation.json`
- Transcripciones y puntuaciones ASR: `asr.json`
