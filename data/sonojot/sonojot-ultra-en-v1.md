# SonoJot/sonojot-ultra-en-v1

## Resumen

SonoJot Ultra EN v1 es una versión cuantizada y optimizada para inferencia local del modelo de reconocimiento automático del habla Qwen3-ASR-1.7B, desarrollada por SonoJot. El modelo parte del checkpoint original de Qwen (1.274 millones de parámetros reales según los pesos en safetensors) y lo comprime mediante una receta propietaria de cuantización Gram-GPTQ en 4 bits combinada con un recorte de vocabulario específico para inglés, reduciendo el paquete de aproximadamente 3,8 GB en BF16 a 1.370,6 MB. El objetivo es ofrecer una precisión cercana a BF16 en un formato desplegable en hardware de consumo.

La relevancia del modelo reside en su equilibrio entre tamaño, latencia y calidad: el autor declara 40,3 veces de velocidad en tiempo real sobre GPU con un pico de 3,54 GiB de VRAM, manteniendo un WER de 12,66 % en EDACC frente al 12,63 % del modelo base en BF16, y un 4,73 % en FLEURS frente al 4,70 %. Incluye además una receta de rescoring CTC sin entrenamiento adicional que combina este modelo con SonoJot Desktop EN v1 para mejorar las métricas agregadas.

El modelo está orientado exclusivamente a inglés, con licencia Apache-2.0 heredada del modelo base, y se distribuye en formato safetensors compatible con la librería transformers. Es una opción pensada para transcripción local de alta calidad, subtitulado y pipelines de voz donde el coste de infraestructura y la privacidad de los datos son críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Speech-LLM basada en Qwen3-ASR (encoder de audio AuT + LLM decoder), cuantizada con Gram-GPTQ |
| Parametros totales | 1.274.487.562 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (Gram-GPTQ, bloque 32), embeddings INT8 de 80.010 filas, encoder de audio AuT en INT8, proyector y normas en BF16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), etiquetado tambien como gptq e int4 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen3-ASR-1.7B, que combina un encoder de audio (AuT) con un decoder de lenguaje de tipo transformer. La receta de SonoJot aplica Gram-GPTQ de 4 bits con bloques de 32 sobre el LLM, convierte los embeddings a INT8 con un vocabulario recortado a 80.010 filas específico para inglés, mantiene el encoder de audio en INT8 y conserva el proyector y las normas en BF16. El resultado es un paquete de 1.370,6 MB con una delta de cuantizacion casi nula respecto al BF16 original.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset original de Qwen3-ASR. La calibracion de la cuantizacion se realizo con 128 clips estrictamente publicos y permisivos (Apache-2.0, CC-BY o CC0), sin fuga de datos de los benchmarks de evaluacion y sin audio privado de usuarios. El autor declara ademas una receta de rescoring CTC sin entrenamiento (CTC-Rescore-Ultra) que combina las hipotesis Beam-4 de este modelo con la puntuacion forward CTC de SonoJot Desktop Live, y soporte de decodificacion especulativa exacta con un draft de SonoJot Desktop Live que alcanza una aceleracion de verificacion en GPU de 3,06 veces con una paridad de tokens del 98-99 %.

## Capacidades

- Reconocimiento automatico del habla en ingles con puntuacion, uso de mayusculas y normalizacion de texto inversa (ITN) nativas; el autor declara un 85,3 % de ITN bruto en FLEURS.
- Transcripcion de audio de dominio general, con buen rendimiento declarado en conjuntos como LibriSpeech, AMI, GigaSpeech y SPGI.
- Manejo de acentos: metrica EDACC-500 declarada en 12,66 % en modo standalone y 12,14 % con rescoring CTC.
- Rescoring CTC opcional sin entrenamiento adicional mediante la receta CTC-Rescore-Ultra, que combina este modelo con SonoJot Desktop EN v1.
- Decodificacion especulativa exacta compatible con un modelo draft de SonoJot Desktop Live.
- Salida con formato invariante para evaluacion en VoiceCodeBench (WER invariante de formato y verificacion CTEM).
- No se declaran capacidades de vision, audio generativo, tool calling, agentes ni razonamiento multi-paso; es un modelo especializado en ASR.

## Casos de uso

- Transcripcion local de reuniones y entrevistas: el modelo procesa audio en ingles con un pico de 3,54 GiB de VRAM y 40,3 veces de velocidad en tiempo real, lo que permite transcribir horas de audio en minutos en una sola GPU de consumo y sin enviar datos a la nube.
- Subtitulado automatico de video: la puntuacion y el uso de mayusculas nativos reducen el postprocesado necesario para generar subtitulos listos para publicacion, y el WER declarado de 1,67 % en LibriSpeech-Clean lo hace adecuado para contenido con locucion clara.
- Generacion de actas y notas de voz en aplicaciones de productividad: al caber en 1,37 GB, puede integrarse en aplicaciones de escritorio o moviles con backend GPU local, manteniendo la privacidad del audio del usuario.
- Pipelines de voz para atencion al cliente: la transcripcion de llamadas en ingles con un WER declarado de 6,08 % en OpenASR-7 permite alimentar sistemas de analitica de conversaciones y control de calidad sin depender de APIs externas.
- Investigacion en ASR y evaluacion de cuantizacion: el modelo sirve como referencia reproducible de cuantizacion 4 bits con delta casi nula respecto a BF16, util para estudiar el impacto de Gram-GPTQ en modelos speech-LLM.
- Despliegue en entornos con requisitos de soberania de datos: al ser Apache-2.0 y ejecutarse en local, encaja en organizaciones que no pueden usar servicios cloud de transcripcion por cumplimiento normativo.
- Prototipado rapido de asistentes de voz: la compatibilidad con transformers y la decodificacion especulativa exacta permiten iterar sobre pipelines de voz con latencia baja en una unica GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). WER en porcentaje, menor es mejor.

| Configuracion | Tamano activo | OA-7 | Pooled-8 | Macro-8 | Fast-5 | LS-C | LS-O | AMI-IHM | AMI-SDM | VP | E22 | Giga | SPGI | EDACC | FLEURS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SonoJot Ultra g2 (standalone 4 bits) | 1.370,6 MB | 6,08 | 7,09 | 8,98 | 6,30 | 1,67 | 3,45 | 10,07 | 29,28 | 6,35 | 9,98 | 8,41 | 2,61 | 12,66 | 4,73 |
| Ultra + CTC-Rescore (Beam-4, lambda=3, mu=4) | 1.630,0 MB | 5,65 | 6,50 | 8,28 | 5,70 | 1,44 | 2,95 | 9,05 | 26,65 | 5,98 | 9,07 | 8,42 | 2,64 | 12,14 | 4,99 |
| Qwen3-ASR-1.7B (BF16 original) | ~3.800 MB | 5,76 | no disponible | no disponible | 6,26 | 1,61 | 3,34 | 10,01 | 29,40 | 6,23 | 10,12 | 8,38 | 2,64 | 12,63 | 4,70 |

Resultados en VoiceCodeBench (300 clips, 1.482 entidades tecnicas):

| Sistema | Huella | WER invariante de formato | CTEM % (Det / Off) | TSR % (Det / Off) |
| :--- | :--- | ---: | ---: | ---: |
| ElevenLabs Scribe v2 (oficial) | API cloud | 6,87 % | 89,88 / 91,57 | 62,67 / 67,67 |
| Deepgram Nova-3 (oficial) | API cloud | 8,16 % | 90,15 / 90,89 | 65,67 / 68,67 |
| SonoJot Ultra + CTC-Rescore (Beam-4) | 1,63 GB local | 7,32 % | 82,19 | 43,33 |
| SonoJot Ultra g2 (standalone) | 1,37 GB local | 7,61 % | 80,57 | 40,00 |
| Cohere Transcribe 03-2026 (2B BF16) | 4,13 GB local | 7,12 % | 79,22 | 35,33 |
| Parakeet-TDT-0.6B-v3 (oficial) | 0,6B | 9,32 % | 77,19 / 78,61 | 36,00 / 37,33 |

## Requisitos de hardware

- VRAM estimada para inferencia: 3,54 GiB de pico en GPU segun el autor para el paquete de 1.370,6 MB.
- GPU recomendadas: cualquier GPU con al menos 4 GiB de VRAM libre; el autor reporta 40,3 veces de velocidad en tiempo real en GPU.
- Cabe en GPU de consumo: si, incluidas tarjetas de gama media con 4-8 GiB de VRAM (por ejemplo, RTX 3060, RTX 4060 o superiores).
- Opciones de despliegue: transformers (libreria declarada); el etiquetado gptq e int4 sugiere compatibilidad con backends de cuantizacion GPTQ. No se confirma soporte explicito de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 40,3 veces de velocidad en tiempo real en GPU; aceleracion de verificacion de 3,06 veces con decodificacion especulativa exacta (3,78 tokens por paso) usando SonoJot Desktop Live como draft.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER declarado | Licencia | Disponibilidad |
| :--- | ---: | :--- | :--- | :--- | :--- |
| SonoJot Ultra EN v1 | 1.274 millones | no disponible | 6,08 % OA-7; 4,73 % FLEURS; 12,66 % EDACC | Apache-2.0 | Hugging Face, 1,37 GB |
| Qwen3-ASR-1.7B (BF16) | 1.700 millones aprox. | no disponible | 5,76 % OA-7; 4,70 % FLEURS; 12,63 % EDACC | Apache-2.0 | Hugging Face, ~3,8 GB |
| Cohere Transcribe 03-2026 | 2.000 millones | no disponible | 7,12 % VoiceCodeBench | no disponible | local, 4,13 GB |
| Parakeet-TDT-0.6B-v3 | 600 millones | no disponible | 9,32 % VoiceCodeBench | no disponible | local, 0,6B |

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false en el model-index).
- El rendimiento en AMI-SDM es notablemente peor que en otros conjuntos (29,28 % de WER standalone), lo que sugiere dificultades con audio de reuniones con solapamiento de hablantes.
- La mejora con CTC-Rescore requiere un segundo modelo (SonoJot Desktop EN v1) y aumenta la huella a 1,630 GB, ademas de empeorar FLEURS de 4,73 % a 4,99 %.
- El TSR en VoiceCodeBench es bajo (40,00 % standalone, 43,33 % con rescoring) frente a sistemas cloud como ElevenLabs o Deepgram, lo que limita su uso en tareas que exijan transcripcion exacta de entidades tecnicas.
- Riesgo de alucinacion y de errores en audio con ruido, acentos marcados o terminologia especializada, comun en modelos ASR.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3-ASR-1.7B; conviene revisar la model card original.
- No se detalla la longitud de contexto ni el soporte de audio de larga duracion; el uso en produccion deberia validarse con segmentacion adecuada.
- El modelo tiene un numero muy bajo de descargas (36) y cero likes en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SonoJot/sonojot-ultra-en-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Modelo complementario para rescoring CTC: https://huggingface.co/SonoJot/sonojot-desktop-en-v1
- Portal de investigacion y benchmarks: https://cody-stevens.github.io/sonojot-research/
- Repositorio de investigacion publico: https://github.com/Cody-Stevens/sonojot-research
- Aplicacion SonoJot: https://sonojot.com
