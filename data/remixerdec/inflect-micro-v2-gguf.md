# remixerdec/Inflect-Micro-v2-GGUF

## Resumen

Inflect-Micro-v2-GGUF es la version cuantizada en formato GGUF del modelo de sintesis de voz Inflect-Micro-v2, un sistema text-to-speech (TTS) en ingles desarrollado originalmente por Owen Song y convertido a GGUF por el usuario remixerdec para su uso con el runtime C++/GGML NanoVoice.cpp. El modelo sintetiza audio directamente desde texto hasta forma de onda a 24 kHz mono, con un presupuesto de parametros de 9.344.753 (algo menos de 10 millones), lo que lo situa en la categoria de modelos extremadamente pequenos para sintesis de voz.

Su relevancia radica en que permite inferencia TTS completamente local en CPU, sin GPU ni servicios en la nube, con un peso de entre 5,46 MB (Q4_0) y 18,71 MB (FP16). Esto lo hace adecuado para edge AI, sistemas embebidos, aplicaciones de escritorio y escenarios donde la privacidad o la ausencia de conectividad son requisitos. La arquitectura subyacente es de tipo VITS, con salida de audio a 24 kHz y soporte de semillas deterministas para reproducibilidad.

La licencia es Apache-2.0, heredada del modelo original, y el unico idioma soportado es el ingles. El repositorio incluye tres cuantizaciones (FP16, Q8_0 y Q4_0) junto con un lexico (`lexicon.bin`) generado a partir de la lista de palabras de cmudict.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-waveform, sintesis end-to-end) |
| Parametros totales | 9.344.753 (9.356.513 parametros desplegables segun la model card original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS; soporta manejo de texto largo segun la model card) |
| Tipos de cuantizacion | FP16, Q8_0, Q4_0 (con predictor de duracion en Q8_0) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria ggml) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura VITS, un esquema de sintesis neuronal end-to-end que mapea texto a forma de onda de audio en una sola etapa, sin necesidad de un vocoder separado. La salida es audio mono a 24 kHz. El modelo original (Inflect-Micro-v2) fue desarrollado por Owen Song como parte de la familia Inflect v2, que comparte una API publica entre dos tamanos: Micro (calidad prioritaria por debajo de 10M de parametros) y Nano (huella prioritaria por debajo de 4M).

La model card original menciona un frontend eSpeak para el procesamiento del texto de entrada y un lexico de pronunciacion generado a partir de cmudict. El modelo soporta semillas deterministas, lo que permite reproducir exactamente la misma salida de audio. No se dispone de informacion detallada sobre el numero de tokens o horas de audio utilizadas en el entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que estos datos se consideran no disponibles.

## Capacidades

- Sintesis de voz en ingles a partir de texto, con salida de audio mono a 24 kHz.
- Generacion determinista mediante semillas (`--seed`), lo que permite reproducibilidad exacta.
- Control de velocidad (`--speed`) y de variacion (`--variation`) en la inferencia.
- Manejo de texto largo segun la model card original.
- Inferencia en CPU o CUDA (el runtime NanoVoice.cpp soporta ambos).
- Ejecucion completamente local sin dependencias de red.
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente text-to-speech.
- Capacidades multilingues: no disponibles (solo ingles).

## Casos de uso

- **Asistentes de voz en dispositivos edge**: el modelo cabe en 5,46 MB en Q4_0 y se ejecuta en CPU, por lo que puede integrarse en dispositivos embebidos, Raspberry Pi o sistemas IoT para leer notificaciones o responder en voz alta sin conexion a internet.
- **Lectura de texto en aplicaciones de escritorio**: integracion en lectores de pantalla, editores o clientes de correo para convertir texto en audio localmente, con la ventaja de que no se envia contenido sensible a servidores externos.
- **Sistemas de accesibilidad**: generacion de audio para personas con discapacidad visual en entornos sin GPU, aprovechando la inferencia en CPU y el bajo consumo de memoria.
- **Prototipado de interfaces conversacionales**: generacion rapida de locuciones para pruebas de UX o demos de producto, con control de velocidad y variacion para ajustar el ritmo del habla.
- **Automatizacion de avisos y alertas**: sintesis de mensajes de estado en pipelines de monitorizacion o sistemas de domotica, donde el determinismo de las semillas permite generar siempre el mismo audio para el mismo aviso.
- **Generacion de contenido de audio offline**: produccion de narraciones o locuciones para videos, podcasts o audiolibros en entornos sin acceso a servicios TTS en la nube, siempre que el contenido sea en ingles.

## Benchmarks y rendimiento

La model card menciona una metrica WER (word error rate) en los metadatos, pero no se han publicado resultados numericos de benchmarks en la informacion disponible. La model card original enlaza a un documento de evaluacion (`docs/EVALUATION.md`) que no se ha incluido en los datos proporcionados.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no aplica en modo CPU; en GPU, el modelo ocupa entre 5,46 MB (Q4_0) y 18,71 MB (FP16) de pesos, por lo que la VRAM necesaria es minima (del orden de decenas de MB incluyendo buffers de inferencia).
- **GPU recomendadas**: cualquier GPU con soporte CUDA, incluidas RTX 4090, A100 o H100, aunque el modelo esta disenado para CPU; no se requiere hardware de gama alta.
- **Consumer GPU**: cabe en cualquier GPU consumer, incluso en iGPU, y funciona sin GPU en CPU.
- **Opciones de despliegue**: runtime NanoVoice.cpp (C++/GGML) con compilacion mediante `./tools/build.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inflect-Micro-v2-GGUF | 9,34M | no disponible | WER declarado sin cifras | Apache-2.0 | GGUF (NanoVoice.cpp) |
| Inflect-Nano-v2 | 3,96M | no disponible | no disponible | Apache-2.0 | Hugging Face (owensong) |
| Inflect-Micro-v2 (original) | 9,36M | no disponible | no disponible | Apache-2.0 | Hugging Face (owensong) |

La comparativa se limita a la propia familia Inflect, ya que no se dispone de datos de otros modelos TTS comparables en la informacion proporcionada. Inflect-Nano-v2 prioriza un tamano inferior a 4M de parametros, mientras que Inflect-Micro-v2 prioriza calidad por debajo de 10M. La version GGUF anade la ventaja de ejecucion en CPU mediante NanoVoice.cpp.

## Limitaciones y advertencias

- **Idioma**: solo soporta ingles; no hay capacidades multilingues.
- **Voz fija**: la model card original indica "fixed-voice", por lo que no se dispone de seleccion de voces multiples.
- **Riesgo de alucinacion**: en TTS, el riesgo se manifiesta como errores de pronunciacion o prosodia; no se dispone de datos de WER numericos para cuantificar este riesgo.
- **Licencia**: Apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base y del runtime NanoVoice.cpp.
- **Dependencia del runtime**: los pesos GGUF requieren el runtime NanoVoice.cpp; no son directamente compatibles con llama.cpp ni con otros motores GGML genericos.
- **Lexico necesario**: la inferencia requiere el archivo `lexicon.bin` generado a partir de cmudict; sin el, el modelo no puede procesar texto correctamente.
- **Datos de entrenamiento no disponibles**: no se conoce la composicion del dataset ni el numero de horas de audio, lo que dificulta evaluar sesgos.
- **Caveat de produccion**: la model card original indica `inference: false` en los metadatos de Hugging Face, por lo que no se ejecuta mediante la API de inferencia del Hub.

## Enlaces

- Repositorio GGUF: https://huggingface.co/remixerdec/Inflect-Micro-v2-GGUF
- Modelo base original: https://huggingface.co/owensong/Inflect-Micro-v2
- Runtime NanoVoice.cpp: https://github.com/remixer-dec/NanoVoice.cpp
- Repositorio GitHub de Inflect: https://github.com/owenawsong/Inflect
- Playground en Hugging Face Spaces: https://huggingface.co/spaces/owensong/Inflect-v2
- Modelo Inflect-Nano-v2: https://huggingface.co/owensong/Inflect-Nano-v2
- Documento de evaluacion: https://huggingface.co/owensong/Inflect-Micro-v2/blob/main/docs/EVALUATION.md
- Documento de exportacion y cuantizacion: https://huggingface.co/owensong/Inflect-Micro-v2/blob/main/docs/EXPORTS.md
- Documento de despliegue: https://huggingface.co/owensong/Inflect-Micro-v2/blob/main/docs/DEPLOYMENT.md
- Script de compilacion de lexico: https://github.com/remixer-dec/NanoVoice.cpp/blob/master/tools/compile-v2-lexicon.py
- Lista de palabras cmudict (v1): https://huggingface.co/remixerdec/Inflect-Nano-v1-GGUF/blob/main/cmudict.bin
- Comunidad en Telegram: https://t.me/genaimon
- Discord de Inflect: https://discord.gg/CVJYedvzvp
