# stfotso/omniasr-ctc-3b-v2_fine_tuned_ghomala

## Resumen

Omniasr-ctc-3b-v2_fine_tuned_ghomala es un ajuste fino del checkpoint `hf-audio/omniasr-ctc-3b-v2` para reconocimiento automatico del habla (ASR) en ghomala (ISO 639-3 `bbj`), una lengua bantú de Camerún, en su dialecto Bandjoun. Lo desarrolla el usuario stfotso y resuelve un problema concreto: los modelos multilingues de gran escala tienen un rendimiento muy pobre en lenguas de bajos recursos, con un CER en cero disparo del 33,20 % que este ajuste reduce al 6,00 %.

El modelo parte de la familia Omnilingual ASR de Meta (hf-audio), con 3.081.398.832 parametros y una cabeza CTC sobre un encoder convolucional congelado. Se ha entrenado sobre 15,4 horas de audio de la Biblia en ghomala (6.766 enunciados segmentados y alineados), un corpus pequeño que demuestra que un ajuste fino dirigido puede llevar un modelo de 3B a una calidad utilizable en una lengua con practicamente cero recursos ASR publicos.

Es relevante porque documenta de forma reproducible el salto de calidad que se obtiene al especializar un modelo multilingue grande en una lengua africana de bajos recursos, y porque publica metricas desglosadas con y sin diacriticos de tono, un aspecto critico en lenguas tonales como el ghomala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder convolucional + transformer con cabeza CTC (Omnilingual ASR, `omniasr_ctc`) |
| Parametros totales | 3.081.398.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana dependiente del front-end convolucional, no especificada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; entrenado en bfloat16) |
| Idiomas soportados | ghomala (`bbj`, dialecto Bandjoun) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 12,3 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `hf-audio/omniasr-ctc-3b-v2`, que combina un front-end convolucional de audio con un cuerpo transformer y una cabeza de clasificacion CTC. Durante el ajuste fino el front-end convolucional se mantiene congelado, de modo que el entrenamiento se concentra en las capas superiores y en la proyeccion al vocabulario objetivo. La entrada es audio mono a 16 kHz.

El entrenamiento se realizo con perdida CTC durante 5.000 pasos, con warmup lineal de 300 pasos y decaimiento lineal, optimizador AdamW (learning rate 1e-5, betas 0,9/0,98, weight decay 0,0), precision bfloat16 y gradient checkpointing. El corpus es el split `train` del dataset `flagship-ai/ghomala-spoken-bible`: 15,4 horas, 6.766 enunciados segmentados y alineados. El vocabulario objetivo es ortografia ghomala normalizada en NFC, incluyendo diacriticos de tono. No se documenta uso de RLHF ni DPO, algo esperable en un ajuste CTC supervisado.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en ghomala, dialecto Bandjoun, a partir de audio mono a 16 kHz.
- Salida con diacriticos de tono en ortografia NFC, con una precision de tono del 32,49 % en el split de test.
- Transcripcion funcional incluso ignorando los tonos (CER del 2,80 % sin marcas de tono), lo que permite usar la salida en busquedas o indexacion aunque los tonos no sean perfectos.
- Inferencia via `transformers` con `AutoModelForCTC` y `AutoProcessor`, incluyendo `model.generate()` y decodificacion con `skip_special_tokens`.
- Ejecucion en CPU, CUDA o MPS (Apple Silicon) segun el codigo de ejemplo del autor.
- No soporta tool calling, function calling, agentes, vision ni audio multimodal: es un modelo puramente ASR con cabeza CTC.
- Capacidad multilingue limitada al idioma de ajuste; el modelo base era multilingue, pero este checkpoint esta especializado en `bbj`.

## Casos de uso

- Transcripcion de sermoness y material religioso en ghomala: el modelo se entreno sobre la Biblia hablada, por lo que es directamente aplicable a la digitalizacion y subtitulado de grabaciones de iglesia con una calidad medida de CER del 6,00 %.
- Documentacion linguistica: investigadores que recopilan corpus orales en lenguas bantúes pueden transcribir grabaciones de campo y revisar manualmente, reduciendo el coste de transcripcion manual con un CER sin tonos del 2,80 %.
- Preservacion digital de lenguas de bajos recursos: permite generar transcripciones de archivos de audio historicos en ghomala para su indexacion y busqueda, un caso donde los modelos multilingues genericos fallan (CER del 33,20 % en cero disparo).
- Subtitulado automatico de video en ghomala: integrable en pipelines de postproduccion que necesiten pistas de subtitulos en `bbj`, con la advertencia de que la precision de tonos es limitada y requiere revision.
- Asistentes de voz o dictado para hablantes de ghomala: el modelo puede servir como componente ASR en una aplicacion de dictado o en un asistente conversacional local, ejecutable en GPU consumer o CPU por su tamano de 3B.
- Investigacion comparativa en ASR de bajos recursos: sirve como referencia reproducible de ajuste fino CTC sobre 15 horas de audio, util para estudiar el efecto de la cantidad de datos y del tratamiento de tonos en lenguas tonales.
- Evaluacion de modelos fundacionales: permite comparar el rendimiento de la familia Omnilingual ASR frente a alternativas en una lengua concreta, usando el split de test publico de 426 clips (0,95 h).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test retenido de `flagship-ai/ghomala-spoken-bible` (426 clips, 0,95 h):

| Metrica | CTC 3B cero disparo | LLM 3B cero disparo (`bbj_Latn`) | CTC 3B ajustado (este modelo) |
|---|---|---|---|
| CER con diacriticos de tono | 33,20 % | 29,40 % | 6,00 % |
| CER sin marcas de tono | 27,40 % | 19,50 % | 2,80 % |
| WER | 81,20 % | 75,20 % | 19,41 % |
| WER sin marcas de tono | 72,90 % | 54,00 % | 8,01 % |
| Precision de marcas de tono | 6,40 % | 28,40 % | 32,49 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo es exclusivamente de ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16/fp16, aproximadamente 6,2 GB solo para pesos (3,08B parametros), mas overhead de activaciones y del front-end convolucional; en la practica, entre 8 y 10 GB en GPU. En cuantizacion de 8 bits, alrededor de 3,5-4 GB; en 4 bits, alrededor de 2 GB (aunque el autor no publica pesos cuantizados).
- GPU recomendadas: A100, H100 o L40S para throughput alto en produccion; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 sin problemas.
- Cabe en GPU consumer: si, en RTX 4090/3090/4080 en bf16, y en GPUs de 8 GB con cuantizacion o precision reducida.
- Opciones de despliegue: `transformers` con `AutoModelForCTC` (ruta oficial documentada); vLLM, llama.cpp, Ollama y TGI no estan documentados para este modelo en la informacion disponible, y al ser un modelo CTC de audio no son opciones directas sin adaptacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | CER test ghomala | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (CTC 3B ajustado) | 3,08B | ghomala (`bbj`) | Apache 2.0 | 6,00 % | Hugging Face |
| `hf-audio/omniasr-ctc-3b-v2` (base, cero disparo) | 3,08B | multilingue | Apache 2.0 | 33,20 % | Hugging Face |
| LLM 3B cero disparo (`bbj_Latn`) | no disponible | multilingue | no disponible | 29,40 % | no disponible |

No se dispone de datos de otros sistemas ASR especificos para ghomala en la informacion proporcionada. La comparativa mas informativa es frente al modelo base y frente al LLM multilingue en cero disparo, ambos incluidos en la model card del autor.

## Limitaciones y advertencias

- Dominio de entrenamiento restringido: 15,4 horas de audio de la Biblia en ghomala; el rendimiento fuera de ese dominio (conversacion espontanea, ruido, otros dialectos) puede degradarse notablemente.
- Precision de tonos limitada: solo el 32,49 % de las marcas de tono se predicen correctamente, por lo que la salida con diacriticos debe revisarse si los tonos son criticos.
- WER del 19,41 % en test: util para transcripcion asistida, pero no para produccion sin revision humana en contextos sensibles.
- Sesgo de dominio y de hablantes: el corpus biblico puede sobrerrepresentar un registro formal y un conjunto limitado de voces; no se documenta diversidad de hablantes ni de edades.
- Un solo dialecto: el modelo se limita al dialecto Bandjoun; otros dialectos del ghomala pueden no estar cubiertos.
- Riesgo de alucinacion: como todo modelo CTC, puede producir secuencias plausibles en audio ambiguo o con ruido, sin mecanismo de abstenccion.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la procedencia del corpus de entrenamiento antes de un uso comercial.
- Metricas no verificadas: los resultados del model-index estan marcados como `verified: false`, por lo que no han sido validados de forma independiente.
- Repositorio sin descargas ni likes en el momento de la consulta: ecosistema muy incipiente, sin comunidad que reporte incidencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stfotso/omniasr-ctc-3b-v2_fine_tuned_ghomala
- Modelo base: https://huggingface.co/hf-audio/omniasr-ctc-3b-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/flagship-ai/ghomala-spoken-bible
