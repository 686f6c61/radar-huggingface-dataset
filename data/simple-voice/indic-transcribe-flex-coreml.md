# simple-voice/indic-transcribe-flex-coreml

## Resumen

Indic-Transcribe-Flex Core ML int4 es una conversión a Core ML del modelo de reconocimiento automático del habla `bodhan-ai/indic-transcribe-flex`, desarrollado por Bodhan AI / AI4Bharat como un fine-tune de NVIDIA Canary-1B-v2. El modelo base cubre 27 idiomas, con especial énfasis en lenguas de la India y en la transcripción de Hinglish (hindi hablado con mezcla de inglés), y permite elegir mediante un token de prompt si la salida debe ser en escritura nativa, en escritura mixta o romanizada.

Esta versión Core ML está empaquetada para FluidAudio (`CanaryManager`) y ejecuta la inferencia en Apple Silicon, aprovechando la Neural Engine (ANE). Incluye un decodificador con caché de clave/valor (`DecoderKV`) que reduce la latencia de decodificación frente a la versión sin caché, y un preprocesador de audio integrado que acepta ventanas de 15 segundos a 16 kHz.

Es relevante porque demuestra que un modelo ASR multilingüe de tipo encoder-decoder puede cuantizarse a int4 y ejecutarse localmente en hardware de Apple con una degradación mínima: en la validación publicada, la CER media frente a la decodificación greedy en PyTorch de NeMo es de 0,0057 sobre clips de prueba en Hinglish.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo Canary (derivado de NVIDIA Canary-1B-v2), convertido a Core ML |
| Parametros totales | no disponible (el repo ocupa 0,9 GB; el paquete FluidAudio completo son 698 MB en int4) |
| Parametros activos | no disponible |
| Longitud de contexto | 15 s de audio por ventana (240 000 muestras a 16 kHz); 256 pasos de decodificador |
| Tipos de cuantizacion | int4 por bloque de 32 simétrico (encoder y decoder), 4-bit palettized en `DecoderKV`, fp16 en proyección y cabeza, fp32 en preprocesador |
| Idiomas soportados | en, as, bn, brx, doi, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur, bho, hne, bgc, bhb (27 idiomas) |
| Licencia | Indic Open Model License v1.0 (con share-alike y tope de uso) |
| Formato de pesos | Core ML (`.mlmodelc`); vocabulario en `vocab.json` (7152 piezas SentencePiece) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura encoder-decoder de Canary-1B-v2 de NVIDIA, un modelo de reconocimiento de voz que combina un encoder de audio con un decoder autorregresivo y que permite controlar el idioma y el formato de salida mediante tokens de prompt especiales. En esta conversión Core ML, el pipeline se divide en cuatro componentes: `Preprocessor` (fp32, CPU, transforma la onda de 240 000 muestras en un espectrograma mel de 128×1501), `EncoderInt4` (mel a representación de 1024×188), `DecoderInt4` (256 pasos de decodificación sin caché) y `Projection` (fp16, proyección a 7152 logits). Además se ofrece `DecoderKV`, que incorpora una caché de clave/valor en estados de Core ML y ejecuta en la Neural Engine, reduciendo la latencia de decodificación.

El modelo base es un fine-tune de Bodhan AI / AI4Bharat sobre NVIDIA Canary-1B-v2 (CC BY 4.0). La model card no detalla el número de tokens de entrenamiento ni la composición del dataset del fine-tune. La innovación destacable de esta versión es la cuantización int4 por bloque de 32 con palettización de 4 bits en el decodificador con caché KV, junto con la integración en FluidAudio 0.17.4 (`CanaryManager`), que mantiene los mismos nombres y formas de features que el loader oficial de Canary.

## Capacidades

- Reconocimiento automático del habla multilingüe en 27 idiomas, con foco en lenguas de la India (hindi, bengalí, tamil, telugu, maratí, guyaratí, urdu, etc.) y en inglés.
- Transcripción de Hinglish con selección de escritura mediante prompt: nativa (devanagari y otras escrituras índicas), mixta (con normalización ITN) o romanizada (salida en alfabeto latino).
- Control de puntuación (pnc) y de normalización de texto (itn/noitn) mediante tokens de prompt.
- Decodificación autorregresiva con ventana de 15 segundos y hasta 256 pasos por ventana.
- Ejecución local en Apple Silicon con aceleración por Neural Engine.
- Soporte de decodificación greedy con el algoritmo de FluidAudio.
- No dispone de capacidades de visión, audio-vision, tool calling ni razonamiento multi-paso: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de notas de voz en Hinglish en aplicaciones móviles de Apple: el modelo puede convertir grabaciones de 15 segundos en texto romanizado o en escritura nativa según el prompt, ejecutándose íntegramente en el dispositivo sin enviar audio a la nube.
- Subtitulado y actas de reuniones en hindi e inglés: con ventanas de 15 s y prompts de idioma, se puede procesar audio por segmentos y concatenar resultados para generar transcripciones con puntuación.
- Dictado por voz en apps de productividad: el prompt romanizado permite que el texto generado se inserte directamente en campos de texto en alfabeto latino, útil para usuarios que dictan en Hinglish.
- Atención al cliente en centros de contacto índicos: la cobertura de 27 idiomas permite transcribir llamadas en lengua local y en inglés con un único modelo, facilitando el análisis posterior de calidad.
- Accesibilidad y documentación de contenido en lenguas minoritarias: idiomas como brx, doi, kok, mai, mni, sat o sd están incluidos, lo que permite transcribir material oral que rara vez cubren los modelos ASR comerciales.
- Pipeline de análisis offline en macOS: al ser Core ML, puede integrarse en aplicaciones nativas o scripts de automatización que procesen archivos de audio en lotes sin dependencias de Python ni de GPU externa.
- Prototipado de ASR multilingüe en investigación: el paquete de 698 MB en int4 permite evaluar el comportamiento del modelo en un portátil Apple Silicon antes de decidir un despliegue en servidor con el modelo base en PyTorch.

## Benchmarks y rendimiento

La model card publica una validación comparativa entre la decodificación greedy con Core ML int4 (CPU+ANE) y la decodificación greedy en PyTorch de NeMo, con el mismo prompt y sin caché KV, sobre clips fijos generados con `say` de macOS a 16 kHz. Umbrales de aceptación: CER ≤ 0,1 por clip y ≤ 0,05 de media; salida romanizada con al menos un 95 % de letras latinas. CER media obtenida: 0,0057.

| Clip | Prompt | NeMo (PyTorch) | Core ML int4 | CER | Latencia NeMo | Latencia Core ML |
|---|---|---|---|---|---|---|
| hinglish1 (Lekha, 4,43 s) | hi romanized | Main kal office aaunga aur meeting ke baad code review karunga theek hai | Main kal office aaunga aur meeting ke baad code review karunga theek hai | 0,000 | 29,85 s | 11,05 s |
| hinglish2 (Lekha, 4,77 s) | hi romanized | Aaj shaam ko project ki deadline hai isliye please report jaldi bhej dena | Aaj shaam ko project ki deadline hai isliye please report jaldi bhej dena | 0,000 | 31,69 s | 4,39 s |
| hinglish3 (Lekha, 4,28 s) | hi romanized | Mera phone charge nahi ho raha kya tumhare paas Type C cable hai | Mera phone charge nahi ho raha kya tumhare paas Type C cable hai | 0,000 | 31,65 s | 4,46 s |
| hinglish4 (Lekha, 4,56 s) | hi romanized | Hum log weekend par Gorba ja rahe hain tickets maine online book kar di hain | Hum log weekend par Goa ja rahe hain tickets maine online book kar di hain | 0,026 | 31,17 s | 4,39 s |

No se han publicado resultados de benchmarks adicionales (WER/CER por idioma, MMLU u otros) en la información disponible.

## Requisitos de hardware

- Inferencia en Apple Silicon con Neural Engine (ANE) y CPU; la model card indica compatibilidad con iOS 18 / macOS 15 para los componentes int4.
- Tamaño en disco: 698,0 MB para el paquete de FluidAudio `CanaryManager` (Preprocessor, EncoderInt4, DecoderInt4, Projection, vocab y metadata) y 674,8 MB para la ruta con caché KV (Preprocessor, EncoderInt4, DecoderKV, vocab, licencia y notice).
- VRAM/unified memory estimada: no disponible de forma explícita; por el tamaño de los pesos int4 (446,6 MB encoder + 232,7 MB decoder + 224,2 MB DecoderKV + 14,7 MB proyección) el modelo cabe holgadamente en la memoria unificada de cualquier Mac o dispositivo Apple Silicon moderno.
- No se proporcionan GPU recomendadas de NVIDIA ni requisitos para CUDA, ya que la conversión es exclusivamente Core ML.
- Opciones de despliegue: FluidAudio 0.17.4 (`CanaryManager`), con `CanaryModels.load(from:precision:)` y prompts en formato `[Int32]`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia observada en la validación: entre 4,39 s y 11,05 s por clip de 4,3-4,8 s en Core ML int4, frente a 29,85-31,69 s en NeMo PyTorch. El throughput no se publica de forma explícita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indic-Transcribe-Flex Core ML int4 (este) | no disponible (paquete 698 MB en int4) | 15 s de audio por ventana | CER media 0,0057 frente a NeMo en 4 clips Hinglish | Indic Open Model License v1.0 | Hugging Face, Core ML |
| bodhan-ai/indic-transcribe-flex (base) | no disponible | no disponible | Referencia de la validación (NeMo PyTorch) | Indic Open Model License v1.0 | Hugging Face |
| NVIDIA Canary-1B-v2 | 1B (según nombre del modelo) | no disponible | no disponible en la información proporcionada | CC BY 4.0 | Hugging Face |

La información disponible no incluye benchmarks de otros modelos ASR comparables, por lo que la comparativa se limita a los tres modelos mencionados en la model card.

## Limitaciones y advertencias

- Ventana de audio fija de 15 segundos (240 000 muestras a 16 kHz) y 256 pasos de decodificador; audios más largos requieren segmentación y concatenación manual.
- La validación publicada se limita a 4 clips sintéticos en Hinglish generados con `say` de macOS; no hay evaluación publicada sobre audio real, ruido de fondo, acentos diversos ni sobre los otros 26 idiomas.
- Riesgo de alucinación y errores de transcripción en audio ruidoso o con solapamiento de hablantes; no se documentan mecanismos de mitigación.
- La licencia Indic Open Model License v1.0 impone share-alike: cualquier derivado debe mantenerse bajo la misma licencia con la atribución correspondiente.
- Tope de uso de la sección 14: si el producto o servicio supera 500 millones de usuarios activos mensuales o 250 millones de dólares de ingresos anuales, se requiere una licencia separada del licenciante (no aplica a entidades de interés público elegibles).
- El modelo base Canary-1B-v2 está bajo CC BY 4.0 de NVIDIA, con obligación de atribución.
- Al ser una conversión Core ML, está restringido a Apple Silicon y a iOS 18 / macOS 15; no es desplegable en Linux ni en GPUs NVIDIA sin recurrir al modelo base en PyTorch.
- No se documentan sesgos específicos por idioma o dialecto en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/simple-voice/indic-transcribe-flex-coreml
- Modelo base: https://huggingface.co/bodhan-ai/indic-transcribe-flex
- Modelo upstream: https://huggingface.co/nvidia/canary-1b-v2
- Licencia: https://huggingface.co/simple-voice/indic-transcribe-flex-coreml/blob/main/Indic_Open_Model_License.md
