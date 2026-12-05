# sadikulfahim247/whisper-tiny-finetuned-minds14-en-us

## Resumen

Whisper-tiny fine-tuned on MINDS-14 (en-US) es un ajuste fino del modelo de reconocimiento automatico del habla (ASR) openai/whisper-tiny, publicado por el usuario sadikulfahim247 en Hugging Face. El modelo parte de la arquitectura transformer encoder-decoder de Whisper (37,76 millones de parametros) y se ha especializado en transcribir grabaciones del subconjunto en ingles estadounidense del dataset PolyAI/minds14, un corpus de conversaciones de dominio bancario y de atencion al cliente.

El ajuste se realizo como ejercicio practico del curso de audio de Hugging Face (unidad 5), con 563 enunciados en ingles, divididos de forma estratificada por intencion en 450 de entrenamiento y 113 de test. Se entrenaron 10 epocas con una tasa de aprendizaje de 1e-5 y un batch efectivo de 16 sobre una GPU T4 en Google Colab, conservando el checkpoint con menor WER en test.

Es relevante como ejemplo reproducible de adaptacion de un modelo ASR pequeno a un dominio concreto con recursos minimos, no como modelo de produccion general. Su licencia Apache 2.0 y su tamano reducido (0,2 GB) lo hacen facil de desplegar en entornos con poca VRAM, pero su alcance linguistico se limita al ingles y su rendimiento fuera del dominio MINDS-14 no esta documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 37.760.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion a int8/fp16 via herramientas externas, no documentado por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openai/whisper-tiny: un transformer encoder-decoder con atencion multi-cabeza estandar, pensado para transcribir audio de hasta 30 segundos muestreado a 16 kHz. El audio de MINDS-14 se remuestreo de 8 kHz a 16 kHz para adaptarlo a la entrada esperada por Whisper.

El ajuste fino se realizo sobre el subconjunto en-US de PolyAI/minds14 (563 enunciados), con una particion estratificada 80/20 por intencion (450 de entrenamiento, 113 de test, semilla 42). Se entrenaron 10 epocas con learning rate 1e-5 y batch efectivo 16 en una T4 de Google Colab, seleccionando el mejor checkpoint segun el WER de test. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; la model card no menciona innovaciones adicionales sobre el modelo base.

## Capacidades

- Transcripcion de voz a texto en ingles, orientada a enunciados cortos de dominio bancario y de atencion al cliente.
- Reconocimiento de intenciones implicitamente ligado al dominio MINDS-14 (el dataset esta etiquetado por intencion, aunque el modelo solo se entrena para transcribir).
- Procesamiento de audio remuestreado a 16 kHz, con la ventana de 30 segundos caracteristica de Whisper.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles; el modelo base soporta mas idiomas, pero este ajuste no los conserva de forma garantizada.
- No se documentan modos especiales (thinking, vision, audio adicional) mas alla de la transcripcion.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en ingles: el modelo puede convertir grabaciones de clientes bancarios en texto para su analisis posterior, dado que se entreno especificamente sobre el subconjunto en-US de MINDS-14.
- Prototipado rapido de pipelines ASR: con 37,76 millones de parametros y 0,2 GB de pesos, sirve para validar flujos de transcripcion en entornos de desarrollo antes de escalar a modelos mayores.
- Clasificacion de intenciones en centros de contacto: la transcripcion generada puede alimentar un clasificador posterior de intenciones, aprovechando que el dataset de origen esta etiquetado por intencion.
- Educacion y demos del curso de audio de Hugging Face: reproduce el ejercicio de la unidad 5 y permite a estudiantes comparar el efecto del ajuste fino sobre whisper-tiny.
- Despliegue en dispositivos con recursos limitados: su tamano permite ejecucion en CPU o GPU de gama baja para tareas de transcripcion de baja latencia en ingles.
- Investigacion sobre adaptacion de dominio: sirve como linea base para estudiar como cambia el WER al ajustar un modelo ASR pequeno con pocos cientos de enunciados de un dominio concreto.
- Generacion de subtitulos en ingles para audios cortos de tematica financiera o de soporte, siempre que el audio se ajuste a la ventana de 30 segundos de Whisper.

## Benchmarks y rendimiento

| Benchmark | Resultado | Conjunto de evaluacion |
|---|---|---|
| WER | 0,2862 | 113 enunciados de test de MINDS-14 en-US (texto normalizado: minusculas y sin puntuacion) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 37,76 millones de parametros; en la practica, el modelo completo ocupa unos 0,2 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor lo entreno en una T4 de Google Colab, por lo que una T4 es suficiente tanto para entrenamiento como para inferencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para audios cortos.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), y en general cualquier runtime compatible con safetensors y Whisper; no se documenta soporte especifico de vLLM, llama.cpp, Ollama o TGI, y llama.cpp/Ollama no estan orientados a ASR.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny-finetuned-minds14-en-us | 37,76 M | ventana de audio de 30 s | 0,2862 (MINDS-14 en-US test) | apache-2.0 | Hugging Face |
| openai/whisper-tiny | 37,76 M | ventana de audio de 30 s | no disponible en la informacion | apache-2.0 | Hugging Face |
| openai/whisper-base | 74,4 M | ventana de audio de 30 s | no disponible en la informacion | apache-2.0 | Hugging Face |
| openai/whisper-small | 244 M | ventana de audio de 30 s | no disponible en la informacion | apache-2.0 | Hugging Face |

La comparativa se limita a la familia Whisper porque no se dispone de resultados de benchmarks de otros modelos ASR en la informacion proporcionada. El WER de 0,2862 corresponde exclusivamente al subconjunto de test de MINDS-14 en-US y no es directamente comparable con cifras de otros corpus.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse solo con el subconjunto en-US de MINDS-14, el modelo puede estar sesgado hacia el vocabulario y los patrones de habla de ese corpus bancario.
- Riesgo de alucinacion: Whisper es propenso a generar texto plausible en segmentos de silencio o ruido; este ajuste no documenta mitigaciones especificas.
- Limitaciones de contexto e idioma: solo ingles y ventana de audio de 30 segundos; no se garantiza un rendimiento adecuado fuera del dominio MINDS-14 ni con acentos o ruidos no representados en el corpus.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni documenta la procedencia completa de los datos de entrenamiento mas alla de PolyAI/minds14.
- Caveat para produccion: el WER de 0,2862 sobre solo 113 enunciados de test implica alta incertidumbre estadistica; no se recomienda su uso en produccion sin una evaluacion adicional sobre datos representativos del caso real.
- El repositorio no registra descargas ni likes y fue creado en diciembre de 2026, por lo que carece de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sadikulfahim247/whisper-tiny-finetuned-minds14-en-us
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset: https://huggingface.co/datasets/PolyAI/minds14
- Curso de audio de Hugging Face (unidad 5): https://huggingface.co/learn/audio-course
