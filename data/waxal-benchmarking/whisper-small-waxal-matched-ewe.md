# waxal-benchmarking/whisper-small-waxal-matched-ewe

## Resumen

whisper-small-waxal-matched-ewe es un modelo de reconocimiento automatico del habla (ASR) para ewe, una lengua del grupo gbe hablada principalmente en Ghana y Togo. Lo desarrolla el equipo waxal-benchmarking como parte del WAXAL ASR Benchmark, un estudio que evalua el ajuste fino de modelos Whisper sobre 19 lenguas africanas. El modelo parte de openai/whisper-small (244 millones de parametros) y se ha entrenado exclusivamente con las locuciones en ewe del split de entrenamiento del dataset google/WaxalNLP.

La particularidad de esta variante es que es un ablation de investigacion, no el modelo recomendado para produccion. Se ha entrenado con exactamente la misma receta que el modelo leave-one-out whisper-small-waxal-loo-ewe, de forma que la unica variable que cambia es la composicion del conjunto de entrenamiento: ewe unicamente frente a las otras 18 lenguas. Esto permite comparar de forma controlada el efecto de entrenar en la lengua objetivo frente a excluirla.

Es relevante ahora porque cuantifica el coste de la exclusion de una lengua en un pipeline multilingue: con la misma receta, entrenar solo en ewe baja el WER de 101,4 a 78,7 en el split de test, aunque sigue lejos del 32,3 del modelo por lengua publicado con la receta del benchmark. La ficha tecnica completa se detalla a continuacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-Small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento; limite de 448 tokens en la secuencia de etiquetas |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | ewe |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un Whisper-Small estandar: un transformer encoder-decoder con 244 millones de parametros, preprocesamiento log-Mel a 16 kHz y decodificacion autoregresiva. No incorpora modificaciones arquitectonicas respecto al modelo base; el trabajo se concentra en el ajuste fino supervisado sobre datos de una unica lengua.

El entrenamiento usa todas las locuciones en ewe del split de entrenamiento de google/WaxalNLP, en audio mono a 16 kHz. Las transcripciones se normalizan en NFC, se pasan a minusculas, se elimina la puntuacion y se conservan los diacriticos; las etiquetas de mas de 448 tokens se truncan. La receta es de 4.000 pasos con AdamW, learning rate 1e-5, 200 pasos de warmup, batch size de 16 y precision fp16 sobre una NVIDIA H200. No se usa token de idioma, igual que en el modelo leave-one-out con el que se compara. No se documenta RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Transcripcion de voz a texto en ewe con audio de entrada mono a 16 kHz.
- Manejo de diacriticos en la salida, al conservarlos en la normalizacion del texto.
- Reconocimiento de locuciones de hasta 30 segundos por segmento, con truncamiento de etiquetas por encima de 448 tokens.
- Decodificacion greedy como modo de evaluacion documentado.
- No soporta vision, audio multimodal, tool calling ni razonamiento multi-paso: es un modelo ASR puro.
- Capacidad multilingue limitada a ewe; no se ha entrenado con token de idioma ni con otras lenguas.

## Casos de uso

- Investigacion comparativa de ablaciones: sirve para medir el efecto de entrenar en una sola lengua frente a excluirla de un conjunto multilingue bajo una receta identica, como hace el propio benchmark.
- Desarrollo de ASR para comunidades de habla ewe: permite prototipar transcripcion en una lengua de bajos recursos con un modelo de 244 millones de parametros.
- Analisis de datos linguisticos: transcripcion de corpus orales en ewe para estudios foneticos o lexicograficos, con revision humana posterior dado el WER elevado.
- Evaluacion de pipelines de normalizacion de texto: al conservar diacriticos y aplicar NFC, es util para probar cadenas de preprocesamiento antes de desplegar modelos mayores.
- Baseline en experimentos de ajuste fino: punto de partida controlado para comparar nuevas recetas, tasas de aprendizaje o tamanos de dataset sobre la misma lengua.
- Docencia y formacion: ejemplo reproducible de ajuste fino de Whisper sobre un dataset publico con hiperparametros documentados.

## Benchmarks y rendimiento

Resultados sobre el split de test de ewe de WAXAL (1.891 locuciones), decodificacion greedy, WER y CER calculados con jiwer sobre texto normalizado en NFC, minusculas y diacriticos conservados.

| Configuracion | WER | CER |
|---|---|---|
| Leave-ewe-out (18 otras lenguas, misma receta) | 101,4 | 56,8 |
| Este modelo (solo ewe, misma receta) | 78,7 | 53,1 |
| Whisper-Small por lengua publicado (receta del benchmark) | 32,3 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 0,5 GB de pesos mas memoria de activaciones y buffers de audio; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en fp16; el entrenamiento documentado se hizo en una NVIDIA H200, pero el ajuste fino es viable en GPU consumer con batch reducido.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers (documentado en la model card), y por compatibilidad con Whisper-Small, tambien vLLM, TGI, llama.cpp u Ollama si se convierten los pesos a los formatos correspondientes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER en ewe | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-waxal-matched-ewe (este) | 241,7 M | 30 s | 78,7 | cc-by-4.0 | Hugging Face |
| whisper-small-waxal-loo-ewe | 241,7 M | 30 s | 101,4 | no disponible | Hugging Face |
| whisper-small-waxal-ewe (recomendado) | 241,7 M | 30 s | 32,3 | no disponible | Hugging Face |
| openai/whisper-small (base) | 244 M | 30 s | no disponible | MIT (modelo base) | Hugging Face |

## Limitaciones y advertencias

- Es un ablation de investigacion, no el modelo recomendado para ewe; para uso real debe preferirse whisper-small-waxal-ewe, con un WER muy inferior (32,3 frente a 78,7).
- El WER de 78,7 es demasiado alto para usos de alto riesgo como salud, ambito legal o emergencias sin validacion adicional en el dominio objetivo.
- Riesgo de alucinacion en la transcripcion, habitual en modelos Whisper con audio ruidoso o fuera de dominio; no se documenta mitigacion especifica.
- Sesgos derivados del dataset google/WaxalNLP: la composicion de hablantes, acentos y dominios del corpus condiciona el rendimiento real.
- Cobertura limitada a ewe; no se ha entrenado con token de idioma ni con otras lenguas, por lo que no debe usarse como modelo multilingue.
- Licencia cc-by-4.0: permite uso comercial con atribucion, pero debe respetarse la clausula de usos prohibidos del autor (vigilancia, grabacion encubierta, clonacion de voz e impersonacion).
- El truncamiento de etiquetas a 448 tokens puede afectar a segmentos con transcripciones muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/waxal-benchmarking/whisper-small-waxal-matched-ewe
- Modelo leave-one-out de referencia: https://huggingface.co/waxal-benchmarking/whisper-small-waxal-loo-ewe
- Modelo recomendado para ewe: https://huggingface.co/waxal-benchmarking/whisper-small-waxal-ewe
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset: https://huggingface.co/datasets/google/WaxalNLP
- Paper del benchmark: https://arxiv.org/abs/2606.02375
- Lynguallabs: https://lynguallabs.org/
- Open Token: https://opentoken.global/
- CMU Africa: https://www.africa.engineering.cmu.edu/
