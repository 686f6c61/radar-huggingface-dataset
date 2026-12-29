# resoajoe/voice-clone-nano-v2

## Resumen

`voice-clone-nano-v2` es un detector de audio anti-spoofing (deteccion de deepfakes de voz) de tipo CNN espectral muy compacto, con 46.913 parametros y un fichero ONNX de 187,6 KB. Lo desarrolla el usuario `resoajoe` como sustitucion directa de su version anterior `voice-clone-nano` (v1), y su objetivo declarado es un estudio de generalizacion multi-vocoder: comprobar si entrenar con varias arquitecturas TTS distintas (VITS y SpeechT5/HiFi-GAN) mas SpecAugment rompe la memorizacion de un unico vocoder y mejora la transferencia zero-shot a un codec neuronal estrictamente no visto (`suno/bark-small`, GPT + EnCodec).

El modelo esta pensado para entornos edge y para el proyecto 4kChat del autor, donde actua como primera capa de deteccion de voz sintetica. Su relevancia practica esta en el coste: procesa un clip de 1 segundo en 0,12 ms en CPU con ONNX, lo que permite filtrar audio en tiempo real en dispositivos sin GPU. El autor es explicito sobre sus limites: no sirve como prueba criptografica de autenticidad y su rendimiento cae de forma notable frente a clonadores comerciales no representados en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN espectral sobre audio de 1 segundo (detector binario real/sintetico) |
| Parametros totales | 46.913 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de analisis de 1 segundo de audio |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; el autor no documenta cuantizaciones adicionales) |
| Idiomas soportados | no disponible (el modelo opera sobre senal de audio, no sobre texto; el entrenamiento usa voces en ingles via `facebook/mms-tts-eng` y SpeechT5) |
| Licencia | MIT |
| Formato de pesos | ONNX (187,6 KB) |

## Arquitectura y entrenamiento

El modelo es una CNN espectral de 46.913 parametros que clasifica clips de 1 segundo como reales o sinteticos. La innovacion del estudio es el regimen de entrenamiento: en lugar de entrenar con un solo vocoder, se combinan dos familias distintas de TTS, VITS (`facebook/mms-tts-eng`) y SpeechT5 con HiFi-GAN, junto con SpecAugment, para evitar que la red memorice artefactos especificos de un vocoder concreto.

Todos los clips, reales y sinteticos, pasan por el mismo pipeline de normalizacion RMS, respuestas al impulso de salas MIT no vistas y un round-trip por VoIP Opus (`ffmpeg libopus`, 16-24 kbps), de modo que el detector no puede aprovechar diferencias de sonoridad o de canal. La evaluacion usa 68 salas MIT no vistas y un 50% de audio real codificado con Opus; los splits son disjuntos en hablante y en sala. El autor reporta paridad maxima de 5,72e-06 entre la inferencia ONNX y la de referencia.

## Capacidades

- Deteccion binaria de voz real frente a voz sintetica en clips de 1 segundo.
- Inferencia en CPU a 0,12 ms por clip de 1 segundo, apta para filtrado en tiempo real.
- Generalizacion a hablantes no vistos dentro de las familias de vocoder entrenadas (VITS y SpeechT5/HiFi-GAN).
- Transferencia zero-shot parcial a un codec neuronal no visto (`suno/bark-small`, GPT + EnCodec), con rendimiento degradado.
- Politica de rechazo explicita: se abstiene cuando el SNR es inferior a 10 dB, la actividad de voz es inferior a 0,35 s o el audio esta muy transcodificado (menos de 12 kbps en telefonia de banda estrecha).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; es exclusivamente un clasificador de audio.

## Casos de uso

- Moderacion de audio en plataformas de chat de voz: el detector puede ejecutarse en el cliente o en el borde para marcar clips sospechosos antes de reenviarlos, gracias a su coste de 0,12 ms por segundo de audio en CPU.
- Filtro previo en pipelines de atencion al cliente: permite descartar o marcar llamadas potencialmente sinteticas antes de pasarlas a un sistema de reconocimiento de voz o a un agente humano, con la advertencia de que no sustituye a la firma criptografica de tramas.
- Verificacion de autenticidad en 4kChat combinada con `resoa-sframe`: el detector actua como senal heuristica y la firma criptografica de tramas como garantia real, tal y como recomienda el autor.
- Investigacion en generalizacion de detectores: el modelo y su benchmark sirven como linea base reproducible para estudiar la transferencia entre vocoders y codecs neuronales (VITS, SpeechT5, EnCodec).
- Despliegue en dispositivos edge sin GPU: al caber en 187,6 KB de ONNX, puede integrarse en moviles, Raspberry Pi o navegadores via ONNX Runtime Web para analisis local de audio.
- Auditoria de datasets de voz: permite etiquetar automaticamente porciones de un corpus como reales o sinteticas antes de usarlo en entrenamiento de modelos de habla, siempre que el audio cumpla los umbrales de SNR y actividad de voz.
- Monitorizacion de calidad de canal VoIP: al estar entrenado con round-trips Opus a 16-24 kbps, es adecuado para detectar voz sintetica en escenarios de telefonia IP con compresion agresiva.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (splits disjuntos en hablante y sala, 68 salas MIT no vistas, 50% de audio real con `ffmpeg libopus` 16-24 kbps):

| Split de test | ROC-AUC v2 | EER v2 | AP v2 |
|---|---:|---:|---:|
| Multi-vocoder visto (VITS + SpeechT5, hablantes no vistos) | 0,9945 | 4,17% | 0,9953 |
| VITS visto (`facebook/mms-tts-eng`, hablantes no vistos) | 0,9967 | 2,92% | 0,9941 |
| SpeechT5 + HiFi-GAN visto (hablantes no vistos) | 0,9923 | 4,58% | 0,9890 |
| Estrictamente no visto `suno/bark-small` (GPT + EnCodec) | 0,7590 | 28,33% | 0,4016 |
| Baseline escalar barato (ratio de energia 4-8 kHz, multi visto) | 0,4894 | 51,67% | 0,5591 |
| Baseline escalar barato (ratio de energia 4-8 kHz, Bark no visto) | 0,4211 | 55,42% | 0,2133 |

Comparativa directa frente a `resoajoe/voice-clone-nano` (v1):

| Escenario | AUC v1 | AUC v2 |
|---|---:|---:|
| SpeechT5 + HiFi-GAN | 0,5529 | 0,9923 |
| Estrictamente no visto `suno/bark-small` (GPT + EnCodec) | 0,7136 | 0,7590 |

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU el modelo ocupa menos de 1 MB de memoria, dominada por el runtime de ONNX.
- GPU recomendadas: cualquiera compatible con ONNX Runtime (CUDA, DirectML, CoreML); no requiere GPU dedicada.
- Cabe en cualquier GPU de consumo e incluso en CPU de gama baja; el autor reporta 0,12 ms por clip de 1 segundo en CPU.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, CoreML, Web), integracion en aplicaciones Python, C++ o navegador; no se documentan despliegues via vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: 0,12 ms por clip de 1 segundo en CPU, con paridad ONNX de 5,72e-06 frente a la implementacion de referencia.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros detectores anti-spoofing en la informacion disponible. La unica comparacion documentada es con la version anterior del propio autor:

| Modelo | Parametros | Contexto / ventana | AUC multi-vocoder | AUC Bark no visto | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| `voice-clone-nano-v2` | 46.913 | 1 s de audio | 0,9945 | 0,7590 | MIT | ONNX, 187,6 KB |
| `voice-clone-nano` (v1) | no disponible | 1 s de audio | no disponible (SpeechT5: 0,5529) | 0,7136 | MIT (segun repo del autor) | Hugging Face |

## Limitaciones y advertencias

- No debe usarse como prueba criptografica de autenticidad; el autor recomienda firmas de tramas (`resoa-sframe`) para verificar llamadas reales.
- Rendimiento degradado en codecs neuronales no vistos: AUC de 0,7590 y EER de 28,33% frente a `suno/bark-small`, muy lejos de los valores superiores a 0,99 en vocoders vistos.
- Un modelo de 47.000 parametros con ventana de 1 segundo depende de priors espectrales y del vocoder, por lo que puede fallar frente a clonadores comerciales zero-shot no representados en entrenamiento (ElevenLabs, Cartesia, OpenAI Realtime, segun el autor).
- Politica de rechazo: se abstiene con SNR inferior a 10 dB, actividad de voz inferior a 0,35 s o audio transcodificado por debajo de 12 kbps.
- Sesgos conocidos: no documentados; el entrenamiento se limita a voces en ingles de `facebook/mms-tts-eng` y SpeechT5, por lo que la cobertura de otros idiomas y acentos no esta verificada.
- Riesgo de falsos positivos y negativos en audio real con ruido de fondo, reverberacion fuerte o canales telefonicos de banda estrecha.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/resoajoe/voice-clone-nano-v2
- Version anterior: https://huggingface.co/resoajoe/voice-clone-nano
- Repositorio de firma criptografica de tramas: https://github.com/resoajoe/resoa-sframe
