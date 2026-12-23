# Tatsuyato/ThaiVoice-Lite

## Resumen

ThaiVoice-Lite es un pipeline de síntesis de voz (text-to-speech) en tailandés con clonación de voz zero-shot, diseñado por el autor Tatsuyato para ejecutarse directamente en CPU de dispositivos móviles (Android, iOS o edge) mediante ONNX Runtime Mobile, sin dependencia de PyTorch en inferencia. El sistema se descompone en tres módulos cuantizados a INT8: un TTS base de 8,46 MB con fonología de cinco tonos tailandeses, un encoder de hablante de 2,31 MB que extrae un vector de timbre de 1 KB a partir de un clip de referencia de 3 a 10 segundos, y un conversor de timbre con preservación de tono disponible en dos variantes (Lite, de 23,57 MB con un decodificador iSTFT propio de 3,54 M de parámetros, y HQ, de 40,81 MB con HiFi-GAN).

El modelo resuelve un problema concreto: la clonación de voz en tailandés suele requerir modelos pesados (el baseline OpenVoiceV2 FP32 ocupa 139,78 MB y tiene un RTF de 0,8623 en CPU de dos núcleos), inviables en móvil. ThaiVoice-Lite reduce el paquete completo a 34,34 MB con un RTF de 0,1853 en el mismo hardware, a costa de un CER algo mayor (15,92 % frente a 8,49 % del baseline en clonación masculina). Es relevante porque demuestra que es posible un pipeline de TTS con clonación y control de tonos en un entorno puramente ONNX, con operadores estándar de opset 17 y sin operadores personalizados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline desacoplado de tres módulos: TTS base (MakHamTTS Paradee 1.1, 24 kHz) + encoder de hablante + conversor de timbre (Normalizing Flow con preservación de tono + decodificador iSTFTNet o HiFi-GAN) |
| Parámetros totales | No disponible (el decodificador LightISTFTDecoder tiene 3,54 M de parámetros; el resto no se detalla) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de TTS, no de lenguaje) |
| Tipos de cuantización | INT8 (todos los módulos ONNX); el baseline de comparación usa FP32 |
| Idiomas soportados | Tailandés (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), cuantizado a INT8; perfiles de voz en `.npy` float32 de 1 KB con forma `[1, 256, 1]` |

## Arquitectura y entrenamiento

El pipeline es deliberadamente desacoplado en tres piezas. El TTS base (`base_tts_int8.onnx`, 8,46 MB) convierte texto tailandés en audio a 24 kHz usando `FastThaiG2P` para la fonología de cinco tonos y MakHamTTS Paradee 1.1, con control directo de velocidad y prosodia mediante el parámetro `speed`. El encoder de hablante (`speaker_encoder_int8.onnx`, 2,31 MB) extrae un vector de timbre de 1 KB a partir de un clip de referencia de 3 a 10 segundos, que se cachea por perfil de voz. El conversor de timbre aplica un Normalizing Flow adaptado al tailandés con preservación de tono; en la variante Lite usa un `LightISTFTDecoder` propio de 3,54 M de parámetros con iSTFT exacto mediante `ConvTranspose1d` conforme a COLA, que sustituye a un HiFi-GAN de 58 MB; en la variante HQ usa un HiFi-GAN cuantizado a INT8 seguro para audio.

El entrenamiento se realizó en Google Colab Pro con GPU sobre datasets de voz tailandesa central multi-hablante: `CMKL/Porjai-Thai-voice-dataset-central`, `doyze/thai-tts-dataset`, `pythainlp/MakHamTTS-dataset` y audio del TTS base ajustado al dominio. Las funciones de pérdida incluyen similitud coseno de hablante diferenciable, consistencia de ciclo latente de contenido (A → B → A), preservación de contorno de tono relativo y prosodia tailandesa, GAN multi-periodo y multi-resolución, y destilación del HiFi-GAN profesor hacia el `LightISTFTDecoder`. Todos los modelos ONNX emplean únicamente operadores estándar de opset 17 (`Conv`, `ConvTranspose`, `MatMul`, `GRU`, `Cos`, `Sin`, `Exp`), sin operadores STFT ni de PyTorch personalizados.

## Capacidades

- Síntesis de voz en tailandés con fonología de cinco tonos y control de velocidad y prosodia (`speed`).
- Clonación de voz zero-shot a partir de un clip de referencia de 3 a 10 segundos.
- Extracción y caché de perfiles de voz de 1 KB reutilizables entre sesiones.
- Decodificación de audio a 24 kHz mediante iSTFTNet (variante Lite) o HiFi-GAN (variante HQ).
- Inferencia puramente en CPU con ONNX Runtime Mobile, sin PyTorch.
- Ejecución en Android e iOS mediante `onnxruntime-android` u `onnxruntime-objc`.
- No dispone de tool calling, razonamiento multi-paso, visión, audio de entrada ni modo thinking: es un modelo exclusivamente de TTS.

## Casos de uso

- Asistentes de voz en aplicaciones móviles tailandesas: el pipeline completo ocupa 34,34 MB y se ejecuta en CPU de dos núcleos con RTF de 0,1853, lo que permite integrarlo en apps Android o iOS sin depender de la nube.
- Lectura de notificaciones y mensajes en voz personalizada: el perfil de voz de 1 KB se extrae una vez y se cachea, de modo que la síntesis posterior no vuelve a ejecutar el encoder de hablante.
- Accesibilidad para personas con discapacidad visual: la variante Lite ofrece latencia baja en dispositivos modestos, y la variante HQ (51,59 MB, RTF 0,8916) puede usarse cuando la calidad prima sobre el tiempo de respuesta.
- Sistemas de navegación y avisos en vehículo: el control de `speed` permite ajustar la velocidad del habla, y la preservación de contorno de tono mantiene la inteligibilidad de los cinco tonos tailandeses.
- Contenido educativo de pronunciación: los pares mínimos de tono (`มา/ม่า/ม้า/หมา`, `คา/ข่า/ค่า/ค้า/ขา`) se sintetizan con distinción tonal, útil para entrenar o evaluar pronunciación.
- Prototipado de locuciones con voz de marca: la clonación zero-shot permite generar un perfil de voz a partir de una grabación de 3 a 10 segundos sin entrenamiento adicional.
- Integración en edge computing sin conectividad: al no requerir PyTorch ni operadores personalizados, el paquete ONNX se despliega en dispositivos con ONNX Runtime Mobile en entornos aislados.

## Benchmarks y rendimiento

Evaluación sobre 26 frases tailandesas de `typhoon-ai/thai-tts-intelligiblity-eval` (niveles easy, medium y hard), pares mínimos de cinco tonos y enunciados tipo asistente, medida en CPU Xeon de dos núcleos de Colab con ASR Thai Whisper y ECAPA-TDNN.

| Sistema | Tamaño total (MB) | RTF CPU (2 núcleos) | CER tailandés (clon masculino) ↓ | CER tailandés (clon Porjai) ↓ | SECS (masculino) ↑ | SECS (Porjai) ↑ | Correlación de tono F0 (masculino) ↑ |
|---|---|---|---|---|---|---|---|
| TTS base solo (MakHamTTS INT8) | 8,46 | 0,0471 | 10,06 % | — | 0,1351 (sin clonar) | — | 1,0000 |
| Baseline (OpenVoiceV2 FP32) | 139,78 | 0,8623 | 8,49 % | 10,64 % | 0,4995 | 0,6003 | 0,9309 |
| ThaiVoice-Lite (ONNX INT8, iSTFTNet móvil) | 34,34 | 0,1853 | 15,92 % | 14,35 % | 0,3559 | 0,5296 | 0,4932 |
| ThaiVoice-HQ (ONNX INT8, HiFi-GAN ajustado) | 51,59 | 0,8916 | 13,82 % | 12,37 % | 0,5105 | 0,5919 | 0,8089 |

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU con ONNX Runtime. El paquete Lite ocupa 34,34 MB en disco y el HQ 51,59 MB.
- GPU recomendadas: no se requiere GPU; el entrenamiento se realizó en Google Colab Pro con GPU, pero la inferencia está pensada para CPU.
- Cabe en cualquier dispositivo con CPU moderna, incluidos móviles Android e iOS, mediante ONNX Runtime Mobile.
- Opciones de despliegue: ONNX Runtime Mobile (`com.microsoft.onnxruntime:onnxruntime-android`, `onnxruntime-objc`), ONNX Runtime en escritorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,1853 en CPU de dos núcleos para la variante Lite y de 0,8916 para la variante HQ; el TTS base solo alcanza 0,0471.

## Comparativa con modelos similares

| Modelo | Tamaño (MB) | RTF CPU (2 núcleos) | CER clon masculino | SECS masculino | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ThaiVoice-Lite (ONNX INT8, iSTFTNet) | 34,34 | 0,1853 | 15,92 % | 0,3559 | Apache 2.0 | Hugging Face |
| ThaiVoice-HQ (ONNX INT8, HiFi-GAN) | 51,59 | 0,8916 | 13,82 % | 0,5105 | Apache 2.0 | Hugging Face |
| OpenVoiceV2 FP32 (baseline) | 139,78 | 0,8623 | 8,49 % | 0,4995 | No disponible en la información | No disponible en la información |
| MakHamTTS INT8 (TTS base) | 8,46 | 0,0471 | 10,06 % | 0,1351 (sin clonar) | No disponible en la información | No disponible en la información |

## Limitaciones y advertencias

- El CER de clonación es notablemente superior al del baseline OpenVoiceV2 FP32 (15,92 % frente a 8,49 % en voz masculina), por lo que en aplicaciones donde la inteligibilidad sea crítica conviene evaluar la variante HQ.
- La correlación de tono F0 de la variante Lite cae a 0,4932 frente a 0,9309 del baseline, lo que indica una preservación tonal inferior; la variante HQ recupera hasta 0,8089.
- El modelo solo soporta tailandés; no hay capacidades multilingües documentadas.
- No se documentan sesgos específicos ni tasas de alucinación, pero al ser un modelo de TTS la principal fuente de error es la pronunciación incorrecta de tonos o la distorsión del timbre clonado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no detalla restricciones sobre el uso de voces clonadas de terceros; la responsabilidad sobre el consentimiento de la voz de referencia recae en el usuario.
- El modelo no incluye mecanismos de seguridad para evitar la clonación no consentida de voces.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación es 2026-12-23; no hay evidencia de adopción comunitaria ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/Tatsuyato/ThaiVoice-Lite
- FastThaiG2P (dependencia de G2P): https://github.com/awslabs/FastThaiG2P
- Dataset de evaluación de inteligibilidad: `typhoon-ai/thai-tts-intelligiblity-eval`
- Datasets de entrenamiento mencionados: `CMKL/Porjai-Thai-voice-dataset-central`, `doyze/thai-tts-dataset`, `pythainlp/MakHamTTS-dataset`
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
