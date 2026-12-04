# sapinsapin/whisper-large-v3-pld-ceb-norm-draft

## Resumen

El modelo `sapinsapin/whisper-large-v3-pld-ceb-norm-draft` es un modelo borrador (draft o assistant model) disenado para decodificacion especulativa sobre el modelo objetivo `sapinsapin/whisper-large-v3-pld-ceb-norm`, un sistema de reconocimiento automatico del habla (ASR) especializado en cebuano. Lo desarrolla el usuario sapinsapin y se publica bajo licencia MIT. Su proposito es acelerar la inferencia del modelo grande sin cambiar sustancialmente la salida, reutilizando el encoder del propio modelo objetivo y anadiendo un decoder mucho mas pequeno.

Tecnicamente, el modelo conserva el encoder de 32 capas del large-v3 (copiado y congelado en bf16) e incorpora un decoder de solo 2 capas, inicializado desde `distil-whisper/distil-large-v3` y afinado en cebuano con entrenamiento supervisado y destilacion del decoder del modelo objetivo. Al compartir el encoder con el objetivo, el borrador puede leer directamente su salida y evitar una segunda pasada por el encoder. El conjunto objetivo mas borrador ocupa unos 3,43 GiB en fp16.

El modelo es relevante para quienes despliegan ASR en cebuano con requisitos de latencia ajustados: permite aceleraciones de hasta 2,17x en decodificacion greedy directa manteniendo una salida casi identica a la del modelo objetivo. Ademas, al ser un `WhisperForConditionalGeneration` completo, puede usarse de forma autonoma como modelo ASR pequeno, con una precision inferior pero funcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), encoder large-v3 de 32 capas congelado y decoder de 2 capas |
| Parametros totales | 756.405.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper; no se especifica en la model card) |
| Tipos de cuantizacion | fp16 y bf16 documentados; fp32 recomendado para salida identica bit a bit |
| Idiomas soportados | cebuano (ceb) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repo | 1,8 GB |
| Modelo base | sapinsapin/whisper-large-v3-pld-ceb-norm, distil-whisper/distil-large-v3 |
| Dataset de entrenamiento | sapinsapin/pld (split de entrenamiento en cebuano) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper de tipo encoder-decoder. El encoder es exactamente el del modelo objetivo `whisper-large-v3-pld-ceb-norm` (32 capas, almacenado en bf16), copiado sin cambios y congelado. El decoder consta de solo 2 capas (119 M pesos entrenables) y se inicializa desde el decoder de `distil-whisper/distil-large-v3`. Esta eleccion permite que el decoder del borrador consuma directamente la salida del encoder del objetivo, eliminando la necesidad de una segunda pasada por el encoder y reduciendo el coste computacional de la decodificacion especulativa.

El entrenamiento se realizo sobre 34.038 clips (32,0 horas) del split de entrenamiento en cebuano del dataset PLD, durante 2.070 pasos de 16 clips (aproximadamente 47 minutos en una sola GPU). Se uso AdamW de 8 bits, tasa de aprendizaje de 1e-4 con decaimiento lineal y SpecAugment ligero. Solo se entreno el decoder, combinando entropia cruzada y destilacion desde el decoder del modelo objetivo con pesos 0,5/0,5 y temperatura 2. El checkpoint se selecciono por WER de desarrollo entre esta ejecucion y un barrido de 4 ejecuciones.

## Capacidades

- Reconocimiento automatico del habla (ASR) en cebuano, con decodificacion greedy de clips de hasta 30 segundos sin timestamps.
- Funciona como modelo borrador (assistant) para decodificacion especulativa junto al modelo objetivo, acelerando la inferencia.
- Funciona de forma autonoma como modelo ASR pequeno, con la precision indicada en la tabla de resultados.
- Soporta el flujo `generate(assistant_model=...)` de transformers mediante la variante decoder-only `WhisperForCausalLM`.
- Soporta un bucle greedy especulativo directo con 8 tokens por ronda.
- No dispone de soporte documentado de tool calling, agentes, vision, audio adicional ni modo thinking.

## Casos de uso

- Transcripcion de audio en cebuano con baja latencia: usar el modelo como borrador junto al objetivo en `generate(assistant_model=...)` permite reducir el tiempo de decodificacion en clips de desarrollo (aceleracion de 1,50x) manteniendo la salida identica en 398 de 400 clips.
- Servicio de ASR en produccion con presupuesto de memoria ajustado: el par objetivo mas borrador ocupa 3,43 GiB en fp16, lo que permite desplegarlo en GPUs de gama media sin renunciar a la precision del modelo grande.
- Procesamiento por lotes de audios cortos en cebuano: el modelo autonomo puede transcribir clips de unos 3,4 segundos con un WER de 24,28 en test, adecuado para tareas donde la precision estricta no es critica.
- Aceleracion de pipelines de subtitulado: el bucle especulativo directo con 8 tokens por ronda ofrece 2,17x en desarrollo y 1,55x en test, util para reducir costes en volumen alto de clips.
- Investigacion en decodificacion especulativa: el modelo sirve como caso de estudio reproducible de borradores con encoder compartido y destilacion de decoder, con codigo de uso documentado.
- Evaluacion comparativa de modelos ASR en cebuano: permite medir el impacto de la decodificacion especulativa sobre la precision (diferencias de hasta 0,1 puntos de WER en fp16) frente a la decodificacion estandar del objetivo.
- Prototipado rapido en entornos con una sola GPU: el modelo autonomo requiere menos memoria que el objetivo y permite validar flujos ASR antes de escalar al modelo grande.

## Benchmarks y rendimiento

Resultados de WER / CER agrupados tras la normalizacion de texto del proyecto, decodificacion greedy. Dev son 400 clips no usados en entrenamiento; test son 2.773 clips leidos una vez.

| Split | Este borrador | Objetivo |
|---|---|---|
| dev | 18,02 / 6,45 | 15,23 / 5,30 |
| test | 24,28 / 10,61 | 20,59 / 9,16 |

El objetivo se evaluo con pesos fp32.

Rendimiento como asistente del objetivo (NVIDIA GB10, fp16, batch 1, 395 clips cronometrados):

| Metodo | Clips | Salida identica al objetivo solo | Aceleracion extremo a extremo |
|---|---|---|---|
| `generate(assistant_model=...)`, ajustes por defecto | dev | 398 / 400 | 1,50x |
| mismo | 400 clips de test | 399 / 400 | 1,02x |
| bucle greedy especulativo directo, 8 tokens por ronda | dev | ver nota | 2,17x |
| mismo | 400 clips de test | ver nota | 1,55x |

Notas: los tokens del borrador se aceptaron entre el 71 % y el 85 % de las veces en el bucle directo. En fp16 se produce un empate cercano que cambia en 0 a 3 clips de cada 400, con WER sin cambios hasta 0,1 puntos; se recomienda fp32 si se necesita salida identica bit a bit. Son mediciones en una sola GPU, batch 1, en transformers 5.0, y no dicen nada sobre otras pilas de servicio. Los clips de test en cebuano son cortos (unos 3,4 s y 10 tokens), por lo que el encoder domina y `generate` con borrador no es mas rapido en ese caso.

## Requisitos de hardware

- VRAM estimada: el par objetivo mas borrador ocupa 3,43 GiB en fp16. El borrador por si solo requiere menos, aunque la model card no detalla su consumo aislado.
- GPU recomendadas: la model card reporta mediciones en NVIDIA GB10. No se especifican otras GPU.
- Cabe en GPU de consumo: si, dado el bajo consumo del par en fp16 (3,43 GiB), aunque no se documentan pruebas en modelos concretos de consumo.
- Opciones de despliegue: transformers 5.0 (flujo `generate` con `assistant_model` y bucle greedy especulativo directo). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aceleraciones de 1,50x (dev) y 1,02x (test) con `generate`; 2,17x (dev) y 1,55x (test) con el bucle directo, en batch 1 y una sola GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER test (ceb) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sapinsapin/whisper-large-v3-pld-ceb-norm-draft (este) | 756 M | no disponible | 24,28 | MIT | Hugging Face |
| sapinsapin/whisper-large-v3-pld-ceb-norm (objetivo) | no disponible | no disponible | 20,59 | no disponible | Hugging Face |
| distil-whisper/distil-large-v3 (base del decoder) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, salvo el WER del objetivo en la tabla anterior.

## Limitaciones y advertencias

- Solo se ha probado la decodificacion greedy de clips individuales de hasta 30 segundos y sin timestamps.
- El modelo se entreno con habla leida de un unico dataset; no se ha medido su precision en otro tipo de audio.
- Un borrador solo encaja con la revision exacta del objetivo indicada (revision `109c7f4`), ya que su encoder es el de ese modelo.
- En fp16 puede producirse una variacion de 0 a 3 clips de cada 400 respecto al objetivo; se recomienda fp32 para salida identica bit a bit.
- El uso como asistente encoder-decoder completo resulto mas lento y no exacto en las pruebas; debe usarse la forma decoder-only.
- No se documentan sesgos conocidos, riesgo de alucinacion especifico ni restricciones de licencia para uso comercial mas alla de la licencia MIT.
- El modelo esta limitado al cebuano y no se documentan capacidades multilingues adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/sapinsapin/whisper-large-v3-pld-ceb-norm-draft
- Modelo objetivo: https://huggingface.co/sapinsapin/whisper-large-v3-pld-ceb-norm
- Modelo base del decoder: https://huggingface.co/distil-whisper/distil-large-v3
- Dataset: https://huggingface.co/datasets/sapinsapin/pld
