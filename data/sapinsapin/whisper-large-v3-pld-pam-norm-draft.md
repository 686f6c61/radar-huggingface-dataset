# sapinsapin/whisper-large-v3-pld-pam-norm-draft

## Resumen

El modelo `sapinsapin/whisper-large-v3-pld-pam-norm-draft` es un modelo borrador (draft o assistant model) disenado especificamente para decodificacion especulativa sobre el modelo objetivo `sapinsapin/whisper-large-v3-pld-pam-norm`, una adaptacion de Whisper large-v3 al kapampangan (codigo ISO `pam`). Lo desarrolla el usuario sapinsapin y se publica bajo licencia MIT. Su proposito no es ser un ASR de proposito general, sino acelerar la inferencia del modelo grande reutilizando su mismo encoder congelado y un decodificador mucho mas pequeno.

La innovacion clave es que el borrador copia el encoder de 32 capas del modelo objetivo sin modificarlo y lo congela en bf16, de modo que el decodificador del borrador puede leer directamente la salida del encoder del objetivo sin necesidad de una segunda pasada de encoder. El decodificador se reduce a 2 capas (119 M de pesos entrenables) partiendo del decodificador de `distil-whisper/distil-large-v3` y ajustandolo al kapampangan. El conjunto completo ocupa 756.405.760 parametros y 1,8 GB en el repositorio.

El modelo es relevante porque demuestra una tecnica de aceleracion muy concreta para lenguas de bajos recursos: en lugar de entrenar un ASR ligero desde cero, se reutiliza el encoder del modelo grande y se entrena solo un decodificador pequeno que propone tokens que el modelo objetivo verifica. Segun la model card, esto produce aceleraciones de 1,23x a 1,98x con una tasa de aceptacion de tokens del 69-85 % en el bucle especulativo directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper); encoder de 32 capas del objetivo congelado + decodificador de 2 capas |
| Parametros totales | 756.405.760 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada de hasta 30 s, sin timestamps en las pruebas) |
| Tipos de cuantizacion | bf16 (encoder), fp16 y fp32 mencionados en las pruebas; no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | kapampangan (`pam`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un `WhisperForConditionalGeneration` completo. El encoder es exactamente el del modelo objetivo `sapinsapin/whisper-large-v3-pld-pam-norm` (revision `adbd714`), con 32 capas, copiado sin cambios y congelado en bf16. El decodificador consta de 2 capas y se inicializa desde el decodificador de `distil-whisper/distil-large-v3`. Solo se entrena el decodificador (119 M de pesos). Al compartir el encoder con el objetivo, el decodificador del borrador puede consumir directamente la salida del encoder del objetivo, eliminando una pasada de encoder completa en el flujo especulativo.

El entrenamiento uso 34.220 clips del split de entrenamiento de PLD en kapampangan, durante 2.039 pasos de 16 clips (aproximadamente 47 minutos en una GPU). Se empleo AdamW de 8 bits, tasa de aprendizaje 1e-4 con decaimiento lineal y SpecAugment ligero. La funcion de perdida combina entropia cruzada y destilacion desde el decodificador del modelo objetivo a partes iguales (0,5/0,5) con temperatura 2. El checkpoint final se selecciono por WER de dev entre esta ejecucion y un barrido de 4 ejecuciones.

## Capacidades

- Reconocimiento automatico de voz (ASR) en kapampangan, tanto como modelo independiente como en modo borrador.
- Decodificacion especulativa como modelo asistente del objetivo `sapinsapin/whisper-large-v3-pld-pam-norm`, reutilizando la salida de su encoder.
- Funciona como `WhisperForConditionalGeneration` autonomo, con la precision documentada en la model card.
- Uso como asistente en forma decoder-only mediante `WhisperForCausalLM`, que es la forma recomendada por el autor (la forma encoder-decoder completa resulto mas lenta e inexacta en sus pruebas).
- Decodificacion greedy de clips individuales de hasta 30 segundos, sin timestamps.
- No se documentan capacidades de tool calling, agentes, vision, audio mas alla de ASR ni modo thinking.

## Casos de uso

- Aceleracion de transcripcion en kapampangan: desplegar el objetivo con este borrador como `assistant_model` en `transformers.generate` para reducir latencia en produccion, con la ventaja de que no requiere una segunda pasada de encoder.
- Transcripcion por lotes de audio corto: procesar clips de hasta 30 s en pipelines de batch 1 donde la decodificacion especulativa directa con 8 tokens por ronda ofrece aceleraciones de hasta 1,98x en dev y 1,69x en test.
- Servicio de subtitulado o dictado en kapampangan: usar el borrador como ASR ligero autonomo cuando la precision del 24,13 % de WER en test sea aceptable y se priorice el coste computacional.
- Investigacion en decodificacion especulativa para ASR: sirve como caso de estudio reproducible de borradores que comparten encoder con el objetivo y de destilacion de decodificador en lenguas de bajos recursos.
- Evaluacion de modelos ASR en lenguas minoritarias: permite comparar el comportamiento de un sistema objetivo + borrador frente a alternativas en kapampangan con un coste de GPU reducido (3,43 GiB en fp16 para objetivo + borrador).
- Prototipado en una sola GPU consumer o workstation: al ocupar objetivo y borrador juntos unos 3,43 GiB en fp16, es viable en entornos con VRAM limitada para experimentar con la tecnica antes de escalar.
- Generacion de transcripciones en entornos con requisitos de reproducibilidad: en fp32 se puede obtener salida bit a bit identica a la del objetivo solo, segun las notas del autor.

## Benchmarks y rendimiento

Resultados de WER / CER tras la normalizacion de texto del proyecto, decodificacion greedy. Dev son 400 clips no vistos en entrenamiento; test son 2.793 clips leidos una vez.

| Split | Este borrador (WER / CER) | Objetivo (WER / CER) |
|---|---|---|
| dev | 20,74 / 5,07 | 17,64 / 4,13 |
| test | 24,13 / 6,48 | 19,81 / 4,96 |

Rendimiento como asistente del objetivo (NVIDIA GB10, fp16, batch 1, 395 clips cronometrados):

| Metodo | Clips | Salida identica al objetivo solo | Aceleracion extremo a extremo |
|---|---|---|---|
| `generate(assistant_model=...)`, ajustes por defecto | dev | 398 / 400 | 1,42x |
| mismo | 400 clips de test | 400 / 400 | 1,23x |
| bucle especulativo greedy directo, 8 tokens por ronda | dev | ver nota | 1,98x |
| mismo | 400 clips de test | ver nota | 1,69x |

Notas de la model card: los tokens del borrador se aceptaron entre el 69 % y el 85 % del tiempo en el bucle directo. En fp16 se produce un desempate cercano en 0-3 clips de cada 400, con WER sin cambios en 0,1 puntos; para salida bit a bit identica hay que usar fp32. Son mediciones de una sola GPU, batch 1, en transformers 5.0, y no dicen nada sobre otros stacks de serving. Los clips de test en kapampangan son cortos (unos 4,9 s y 13 tokens), por lo que la ganancia con los ajustes por defecto de `generate` es menor.

## Requisitos de hardware

- VRAM estimada: objetivo + borrador juntos ocupan 3,43 GiB en fp16, segun la model card; el borrador solo pesa 1,8 GB en el repositorio.
- GPU recomendadas: el autor midio en una NVIDIA GB10. Por el bajo consumo de memoria, cabe en GPUs consumer con al menos 4-6 GiB de VRAM libre para el conjunto completo en fp16.
- Cabe en GPU consumer: si, dado el reducido consumo conjunto (3,43 GiB en fp16).
- Opciones de despliegue: `transformers` (version 5.0 en las pruebas) con `WhisperForConditionalGeneration` y `WhisperForCausalLM`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: aceleracion de 1,23x a 1,98x segun metodo y split, en batch 1 y una sola GPU; no se publican latencias absolutas ni throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | WER test (kapampangan) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este borrador (`whisper-large-v3-pld-pam-norm-draft`) | 756 M | audio hasta 30 s | 24,13 | MIT | Hugging Face |
| Objetivo `sapinsapin/whisper-large-v3-pld-pam-norm` | no disponible en la informacion | audio hasta 30 s | 19,81 | no disponible en la informacion | Hugging Face |
| `distil-whisper/distil-large-v3` (base del decodificador) | no disponible en la informacion | audio hasta 30 s | no disponible (no es kapampangan) | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks de otros modelos ASR en kapampangan en la informacion proporcionada, por lo que la comparativa se limita a los modelos directamente relacionados con este proyecto.

## Limitaciones y advertencias

- Solo se probo decodificacion greedy de clips individuales de hasta 30 segundos y sin timestamps.
- Entrenado con habla leida de un unico dataset (PLD); la precision sobre otro tipo de audio no esta medida.
- El borrador solo encaja con la revision exacta del objetivo indicada (`adbd714`), porque su encoder es el de ese modelo; cambios en el objetivo invalidan el borrador.
- En fp16 puede haber diferencias de salida en 0-3 clips de cada 400 frente al objetivo solo; para reproducibilidad bit a bit hay que usar fp32.
- La forma recomendada es decoder-only (`WhisperForCausalLM`); usar el borrador como asistente encoder-decoder completo resulto mas lento e inexacto en las pruebas del autor.
- El WER del borrador como ASR autonomo (24,13 en test) es notablemente peor que el del objetivo (19,81), por lo que no sustituye al modelo grande cuando la precision es prioritaria.
- No se documentan sesgos especificos, riesgos de alucinacion medidos ni evaluaciones fuera del dominio de habla leida.
- Las mediciones de velocidad corresponden a una sola GPU, batch 1 y transformers 5.0; no son extrapolables a otros stacks de serving.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base `distil-whisper/distil-large-v3` y del objetivo, cuyas licencias no se detallan en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sapinsapin/whisper-large-v3-pld-pam-norm-draft
- Modelo objetivo: https://huggingface.co/sapinsapin/whisper-large-v3-pld-pam-norm
- Modelo base del decodificador: https://huggingface.co/distil-whisper/distil-large-v3
- Dataset: https://huggingface.co/datasets/sapinsapin/pld
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
