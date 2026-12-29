# Suarify/kuih-tts-yiklun-rojak-2mb-v0.1

## Resumen

kuih-tts-yiklun-rojak-2mb-v0.1 es un modelo de síntesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify, orientado a una voz masculina malaya capaz de sintetizar singlish, bahasa melayu, mandarín y cambio de código (code-switching) entre estos idiomas. El model card lo presenta como la variante compacta ("C") de una familia que también incluye una versión completa de 9 millones de parámetros ("A · kuih-tts-9m-yiklun-1.0"), con la que mantiene una arquitectura y flujo de síntesis compartidos.

La relevancia del modelo radica en su tamaño reducido y su focalización en un nicho concreto y poco cubierto: la síntesis de habla multilingüe para el Sudeste Asiático, donde las mezclas de inglés, malayo y mandarín (fenómeno conocido como "rojak" o singlish) son habituales en la conversación cotidiana. Ambos variantes generan audio mono a 24 kHz ejecutándose en CPU, lo que lo hace apto para despliegue local sin acelerador.

El modelo se distribuye en Hugging Face con licencia Apache-2.0, sin necesidad de token ni acceso restringido, y el repositorio incluye muestras de audio, un script de síntesis (`synth.py`), cuantizaciones ONNX y datos de validación comparativa entre las variantes A y C. El tamaño de pesos de la variante compacta es de 1.998.759 bytes (unos 2 MB nominales), frente a los 9.271.074 bytes de la versión completa, una reducción del 78,4 % en los pesos de la voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle; el card describe un pipeline de síntesis con frontend de pronunciación compartido, predictor de duración, tono y energía, bloques de decoder y una rama de excitación aleatoria voiced (tipo vocoder neuronal o parametric synthesis) |
| Parametros totales | Variante C (2m): tamaño de pesos ~2 MB (1.998.759 bytes), número de parámetros no declarado explícitamente; variante A (9m) referida como "9m" (9 millones, número no confirmado en el card) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No aplica (modelo de síntesis de voz; entradas `input_ids` int64 de forma [1,T] tras frontend de pronunciación) |
| Tipos de cuantizacion | ONNX con pesos int8 (el fichero de la variante A se llama `yeelun_v1_int8.onnx`); la variante C usa "calibrated low-bit weights" sin especificar el número exacto de bits |
| Idiomas soportados | Inglés (en, vía singlish), bahasa melayu (ms), mandarín (zh); soporte de code-switching entre ellos. Tags del repo: en, ms, zh |
| Licencia | Apache-2.0 (libre para uso comercial y no comercial), con salvedades declaradas para fuentes upstream (Wiktionary CC BY-SA 4.0, Hokkien lexicons, fuentes cantonesas CC BY 4.0) |
| Formato de pesos | ONNX (int8); script de síntesis en Python; entrada/salida de audio mono a 24 kHz; salida `waveform` de forma [1,N] |

## Arquitectura y entrenamiento

El model card describe el modelo como un sistema de text-to-speech que comparte un frontend de pronunciación con el que convierte el texto en `input_ids` (int64, forma [1,T]); a partir de ahí, un predictor de duración, tono (pitch) y energía, seguido de bloques de decoder, en el que se integra una rama de excitación aleatoria voiced, produce la señal de audio final. El texto no especifica el número de capas, dimensiones ni si el backbone es transformer, CNN o una combinación, por lo que esos datos están no disponibles en la información proporcionada.

La variante C (la de este repo) aplica "calibrated low-bit weights" y reduce el predictor de duración, tono y energía; además, disminuye la amplitud de la rama de excitación aleatoria voiced un 24 % y añade un realce suave en presencia entre 1,15 y 4,1 kHz. La validación frente a la variante A se realizó sobre 60 prompts reservados: ambas variantes generaron audio finito sin clipping, con una diferencia media de duración del 1,80 % y máxima del 5,31 %. Para el predictor se reportan (C respecto a A): pérdida de destilación de 0,39004, error absoluto medio de pitch voiced de 8,83 Hz y error absoluto medio de la característica de energía de 0,497, evaluados sobre 4.012 tokens con cuatro posiciones por token antes del suavizado y de los controles de tono. No se detalla información de entrenamiento: número de horas de audio, composición del dataset y si hubo RLHF, DPO o similar (no disponible).

## Capacidades

- Síntesis de voz monolingüe en bahasa melayu, mandarín y singlish (inglés no estándar de Singapur).
- Síntesis de voz con cambio de código (code-switching) entre inglés, malayo y mandarín, con ejemplos reales como "我帮你check一下，kalau boleh, I call you back later lah."
- Control de parámetros de prosodia: velocidad (`speed`, por defecto 1), tono (`pitch`, en semitonos, por defecto 0) y rango de variación de pitch (`range`, por defecto 1).
- Salida de audio mono a 24 kHz, con forma de salida `waveform` [1,N].
- Ejecución en CPU sin acelerador, según el model card.
- Posibilidad de elegir variante C (compacta, ~2 MB) o A (completa, ~9 MB) según el compromiso tamaño/fidelidad.
- Capacidades de tool calling, agentes, visión, audio de entrada y razonamiento multietapa: no aplicables o no disponibles en la información proporcionada (es un modelo TTS).

## Casos de uso

- Asistentes de voz para el Sudeste Asiático: el modelo sintetiza de forma nativa mezclas de inglés, malayo y mandarín, lo que permite construir asistentes que respondan en la variante lingüística que el usuario emplee, sin transiciones forzadas.
- Locuciones para dubbing o doblaje de vídeo en singlish y bahasa: al poder recibir texto con code-switching real, un flujo de postproducción puede generar narraciones en malao o rojak sin cambiar de motor de voz entre frases.
- Audiolibros y contenido educativo en mandarín malasio: la salida a 24 kHz mono y la ejecución en CPU permiten generar archivos por lotes en un servidor sin GPU, con control de velocidad y tono para ajustar la dicción.
- Atención al cliente con mensajes en audio: integrar el modelo en un sistema de respuesta de voz interactiva que pronuncie confirmaciones, instrucciones y avisos breves en la lengua del usuario, con los parámetros de prosodia ajustados al canal (IVR, notificaciones).
- Prototipado de interfaces de voz en local: al caber en aproximadamente 2 MB y ejecutarse en CPU, permite iterar en portátiles personales sobre la generación de muestras y el ajuste de parámetros (`--speed`, `--pitch`, `--range`) sin costes de infraestructura.
- Generación de audiolibros y podcast cortos en mandarín para mercados malayos: la variante C conserva bloques de decoder y se compara con A en pruebas de reconocimiento, con error de carácter (CER) de 0/15 en mandarín frente a 2/15 en A, lo que la hace interesante para contenido en mandarín donde importa la precisión de dígitos (por ejemplo, horas).
- Evaluación y benchmarking de futuros TTS multilingües en el dominio malayo/singlish: el repo aporta hashes (`validation.json`), transcripciones (`asr.json`) y métricas comparativas A/C que pueden reutilizarse como línea base de evaluación de este nicho.

## Benchmarks y rendimiento

El model card no reporta resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), pero sí una comparativa A/C en métricas de validación y de reconocimiento automático (ASR) sobre una frase por muestra:

| Muestra | Métrica | A | C |
|---|---|---:|---:|
| Rojak | MER | 6/14 (42,9 %) | 6/14 (42,9 %) |
| Singlish | WER | 2/6 (33,3 %) | 3/6 (50,0 %) |
| Mandarín | CER | 2/15 (13,3 %) | 0/15 (0,0 %) |
| BM | WER | 1/8 (12,5 %) | 3/8 (37,5 %) |

Valores de comparación del predictor (C respecto a A):

| Métrica | Resultado |
|---|---:|
| Pérdida de destilación del predictor | 0,39004 |
| Error absoluto medio de pitch voiced | 8,83 Hz |
| Error absoluto medio de la característica de energía | 0,497 |
| Diferencia media de duración en 60 prompts | 1,80 % |
| Diferencia máxima de duración en 60 prompts | 5,31 % |

El propio autor advierte que estas mediciones no establecen naturalidad percibida, que la métrica de ASR también refleja al reconocedor y que cuatro clips son insuficientes para clasificar la inteligibilidad global. La evaluación ASR se realizó con faster-ASR small en CPU, INT8, 16 kHz, beam size 5 y sin texto previo, forzando el idioma (inglés para singlish, malayo para BM y chino para mandarín y rojak).

## Requisitos de hardware

- VRAM: no disponible como cifra explícita; el modelo está pensado para ejecutarse en CPU y el tamaño de pesos de la variante C es de 1.998.759 bytes (aproximadamente 2 MB), por lo que la memoria requerida por pesos es mínima; el model card advierte que la cifra de 2 MB excluye la segunda voz, dependencias de Python, diccionarios y memoria del runtime.
- GPU recomendadas: no disponibles; el card afirma explícitamente ejecución en CPU. Por el tamaño de pesos, cualquier GPU moderna (incluidas integradas) sería más que suficiente, pero no se documenta el rendimiento en GPU.
- Inferencia en GPU de consumo: el modelo cabe en cualquier GPU consumer por tamaño de pesos; no se aportan datos de latencia específicos para GPU.
- Opciones de despliegue: el paquete usa ONNX Runtime en Python (dependencias en `requirements.txt` y `en_core_web_sm` de spaCy para el frontend en inglés); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no disponibles para este modelo). El script `synth.py` permite generar WAV por línea de comandos.
- Latencia y throughput: no disponibles; el card solo confirma salida de audio a 24 kHz mono en CPU y que ambos variantes son "finite audio" sin clipping en los prompts evaluados.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño de pesos | Idiomas | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kuih-tts-yiklun-rojak-2mb-v0.1 (C) | ~2 MB (1.998.759 bytes) | en (singlish), ms, zh, code-switching | ONNX, TTS con predictor y decoder | Apache-2.0 | Hugging Face, ONNX |
| kuih-tts-9m-yiklun-1.0 (A) | ~9 MB (9.271.074 bytes) | en, ms, zh, code-switching | ONNX, TTS (variante completa) | Apache-2.0 | Hugging Face (referenciado en el repo) |
| Alternativas generalistas tipo TTS multilingüe | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

El card no cita modelos de terceros con los que comparar, por lo que la comparativa detallada con alternativas externas está no disponible. Las únicas comparaciones documentadas son internas entre las variantes A y C.

## Limitaciones y advertencias

- Las pruebas de ASR se limitan a una frase por muestra (cuatro clips) y el propio autor indica que son insuficientes para clasificar la inteligibilidad global; hay que verificar a oído números, negaciones y cambios de idioma antes de desplegar.
- En las pruebas de reconocimiento aparecen errores en "check" y "kalau boleh" en los clips mixtos y en "can wait"/"can't wait" en singlish, con impacto variable entre A y C (WER de 50 % en singlish para C).
- La medición comparativa A/C mide duración, tono y energía, pero el card subraya que no establece naturalidad percibida; el modelo A se describe con "residual softness or buzz", especialmente en habla mixta.
- La voz está entrenada para un registro masculino malayo y un conjunto concreto de lenguas (inglés, malayo, mandarín); no hay evidencia de cobertura de otros idiomas, acentos ni voces femeninas.
- Licencia Apache-2.0 para pesos y código, pero con salvedades para fuentes upstream (por ejemplo, Wiktionary CC BY-SA 4.0, Hokkien lexicons y fuentes cantonesas CC BY 4.0); es necesario revisar las condiciones completas en el repositorio GitHub antes de un uso comercial.
- El tamaño de "2 MB" excluye la segunda voz, las dependencias de Python, diccionarios y memoria del runtime; no debe interpretarse como huella total de despliegue.
- No se documentan sesgos, toxicidad ni riesgos de alucinación específicos (no disponibles) más allá de los errores de pronunciación/reconocimiento reportados.
- El frontend de pronunciación requiere `en_core_web_sm` de spaCy, lo que añade una dependencia externa no incluida en el tamaño nominal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-2mb-v0.1
- Repositorio GitHub citado: https://github.com/suarify/kuih-t (el enlace aparece truncado en la información proporcionada)
- Pesos de la variante C: `kuih-tts-2m-lengchai-0.1.onnx` (referenciado en el model card)
- Pesos de la variante A: `original/yeelun_v1_int8.onnx` (referenciado en el model card)
- Muestras de audio: `samples/BM_AC.wav`, `samples/Mandarin_AC.wav`, `samples/Rojak_AC.wav`, `samples/Singlish_AC.wav`
- Datos de validación: `validation.json` (hashes y mediciones)
- Transcripciones ASR: `asr.json`
