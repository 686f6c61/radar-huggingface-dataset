# WariHima/WavMemBERT-10m-ja-phone-ctc

## Resumen

WavMemBERT-10m-ja-phone-ctc es un modelo de reconocimiento fonetico del japones (CTC) desarrollado por WariHima, disenado para transcribir audio a secuencias de fonemas japoneses. Con aproximadamente 10 millones de parametros y un repo de apenas 0,1 GB, se posiciona como una alternativa extremadamente ligera frente a los encoders tipo HuBERT de cientos de millones de parametros, con un objetivo claro: permitir inferencia y entrenamiento en GPU de gama baja (el autor menciona una RTX 3060) y en entornos con recursos muy limitados.

El modelo se construye sobre una arquitectura propia denominada Chimera, que combina conexiones hiper (mHC), atencion lineal por chunks (CyFA, con el kernel `chunk_cyfa` de `flash-linear-attention`), memoria de estado delta-rule (MemT), un bloque FFN enriquecido con memoria multi-cabeza (FFN-M) y un FFN de contexto extendido (FFN-C), todo ello sobre audio preprocesado con el codec congelado `l3ac` a 1 kbps / 1,5 kbps. Fue entrenado desde cero (no es un fine-tuning de un encoder preexistente) con unas 100.000 muestras de audio del dataset `litagin/reazon-speech-v2-denoised`, y en su validacion reporta un PER (phone error rate) aproximado de 0,26.

Es relevante ahora porque propone una receta de arquitectura "leana" (inspirada en ModernBERT) con memoria y atencion lineal, orientada a un caso de uso muy concreto: CTC fonetico en japones con huella minimo. El autor advierte explicitamente de que es un prototipo con limitaciones conocidas de tamano y volumen de datos, por lo que debe tratarse como una prueba de concepto mas que como un sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Chimera: encoder hibrido con atencion lineal por chunks (CyFA), conexiones mHC, memoria de estado MemT, FFN-C y FFN-M, sobre codec de audio congelado l3ac |
| Parametros totales | ~10 millones (10m) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesamiento bidireccional por chunks, sin cifra publicada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (fonemas: a/i/u/e/o, consonantes y `pau`; sin listado formal de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,1 GB; compatibilidad con `transformers` declarada) |

## Arquitectura y entrenamiento

WavMemBERT-10m utiliza la arquitectura Chimera descrita en la model card. Segun las referencias que el propio autor cita, integra mHC (Manifold-Constrained Hyper-Connections, arXiv:2512.24880) con routers en FP32 y normalizacion Sinkhorn del mezclado de streams; atencion lineal chunked denominada CyFA, implementada mediante el kernel `chunk_cyfa` y RMSNorm truncado de `flash-linear-attention`; memoria de estado delta-rule heredada de MemT y de la semantica de doble stream de SenseNova-Loop; y dos bloques de feed-forward propios: FFN-M (combinacion de memoria multi-cabeza de FlashMHF, arXiv:2512.06989, y MemoryLLM, arXiv:2602.00398, con entrenamiento sin contexto sobre embeddings crudos, normalizacion por bloque y activaciones ReLU al cuadrado) y FFN-C con hashing de n-gramas multi-cabeza adaptado de `qwen4_exp`. El layout del encoder sigue la linea de ModernBERT (RMSNorm, lineales sin sesgo, proceso bidireccional por chunks) y soporta streaming por chunks y TBPTT.

El audio de entrada se preprocesa con el codec congelado `l3ac` a 1 kbps / 1,5 kbps. El entrenamiento se hizo desde cero ("full scratch", no SFT) con aproximadamente 100.000 muestras de audio de los shards `000` a `009.tar` de `litagin/reazon-speech-v2-denoised`; las transcripciones se generaron con `efwkjn/whisper-ja-22M` y se fonemizaron con `pyopenjtalk-plus`. El autor señala que el volumen de datos es escaso y que el modelo puede estar infradimensionado en computo y datos, sin que se documenten fases de RLHF o DPO (no disponible).

## Capacidades

- Reconocimiento fonetico del japones con CTC: salida de secuencias de fonemas (vocales, consonantes, consonantes palatalizadas como `cl`, consonante `p`, `pau` para pausas internas).
- Preprocesado de audio con codec `l3ac` a 1 kbps / 1,5 kbps (el modelo opera sobre tokens de audio, no sobre forma de onda directa).
- Procesamiento bidireccional por chunks con soporte de streaming y TBPTT.
- Etiquetas `pau` para pausas internas (el analisis del autor indica que practicamente nunca las emite en inferencia).
- No dispone de generacion de texto libre, vision, audio como entrada/salida de voz, tool calling, function calling, agentes ni capacidades multilingues distintas del japones: no disponibles.

## Casos de uso

- Investigacion en reconocimiento fonetico del japones de bajo recurso: el modelo sirve como base para estudiar el efecto de bloques de memoria (MemT, FFN-M) y atencion lineal en tareas CTC, con un coste de entrenamiento muy bajo.
- Experimentos en GPU de gama baja: con ~10 M de parametros y 0,1 GB de repo, cabe en una RTX 3060 y permite iterar rapidamente sobre el preprocesado `l3ac` y sobre el kernel `chunk_cyfa` sin reservar presupuesto de cluster.
- Prototipado de pipelines de fonemizacion para TTS: las secuencias de fonemas generadas pueden alimentar un sintetizador japones, siempre que se valide contra una referencia de PER y se gestione el problema de las pausas (`pau`).
- Evaluacion de codecs de audio: al operar sobre tokens `l3ac` a 1,5 kbps, el modelo permite medir la degradacion de reconocimiento fonetico a tasas de bits extremadamente bajas.
- Benchmarking de arquitecturas lemas para NLP/ASR: util como punto de comparacion para estudiar `mHC`, `CyFA` o `FFN-M` frente a encoders transformer clasicos en tareas de clasificacion/transcripcion secuencial.
- Deteccion de errores específicos en fonemas: el analisis publicado identifica `cl` y `p` como fonemas con PER alto (0,53 y 0,55) y perdida de `pau`, por lo que puede emplearse como caso de estudio de sesgos y errores en vocabularios foneticos.

## Benchmarks y rendimiento

| Modelo | PER (validacion, mismo protocolo segun el autor) | Parametros | Notas |
|---|---|---|---|
| WavMemBERT-10m-ja-phone-ctc | ~0,26 | ~10 M | Entrenamiento desde cero, ~100.000 muestras |
| prj-beatrice/japanese-hubert-base-phoneme-ctc-v4 | ~0,18 | no disponible | Basado en rinna/japanese-hubert-base, mucho mayor |

El autor advierte de que la comparacion no es equivalente, ya que el modelo de referencia parte de un encoder preentrenado mucho mayor. En el analisis detallado publicado en la model card se desglosa el PER por longitud de referencia: 0,656 para referencias de 5 fonemas o menos (553 enunciados), 0,359 para 6-10 y 0,223 para 21-50. El reparto S/D/I reportado es S=34.562, D=30.610, I=7.752, con hipotesis de 0,918x la longitud de referencia (el modelo omite mas de lo que alucina). `pau` aparece 1.292 veces en la referencia y una sola vez en las hipotesis (PER 99,9%); excluirlo solo baja el total a 0,2585. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en FP32 con ~10 M de parametros; no se publica medicion oficial.
- GPU recomendadas: el autor menciona entrenamiento e inferencia en una RTX 3060; cualquier GPU consumer reciente (GTX 1650, RTX 3060, RTX 4090) deberia bastar por tamano, aunque las dependencias `flash-linear-attention` y `transformers` pueden requerir versiones de CUDA compatibles.
- Opciones de despliegue: `pip install flash-linear-attention transformers`, con scripts de entrenamiento e inferencia en `scripts/` dentro del repo. La model card no documenta vLLM, llama.cpp, Ollama ni TGI (no disponible).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PER (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WavMemBERT-10m-ja-phone-ctc | ~10 M | no disponible | ~0,26 | Apache 2.0 | HF (WariHima) |
| prj-beatrice/japanese-hubert-base-phoneme-ctc-v4 | no disponible (HuBERT-base subyacente) | no disponible | ~0,18 | no disponible | HF (prj-beatrice) |
| japanese-hubert-base (rinna) | base HuBERT | no disponible | no aplica (encoder) | no disponible | HF (rinna) |

La comparativa se limita a estos modelos citados en la model card; no hay datos de parametros, contexto ni licencia del resto en la informacion proporcionada.

## Limitaciones y advertencias

- Prototipo: el autor califica el modelo como "trabajo en curso" y advierte de que el entrenamiento es escaso (~100.000 muestras) y desde cero, sin partir de un encoder preentrenado.
- PER de 0,26 frente a 0,18 del modelo HuBERT-base de referencia: en igualdad de protocolo el modelo es menos preciso, y el autor indica que falta evaluacion en multiples dominios de audio.
- El fonema `pau` (pausas internas) practicamente no se predice (PER 99,9%), lo que afecta a aplicaciones que dependan de la segmentacion en pausas.
- Errores concentrados en fonemas concretos: `cl` (0,534), `p` (0,551) y vocales ensordecidas I/U (0,277 frente a 0,202 de las vocales normales).
- Sesgo por longitud: PER 0,656 en enunciados de 5 fonemas o menos, frente a 0,223 en 21-50; el modelo subemite (0,918x de la longitud de referencia).
- No se dispone de informacion sobre rendimiento en idiomas distintos del japones ni sobre el impacto de la tasa de bit del codec `l3ac` en la calidad fonetica.
- Licencia Apache 2.0 permite uso comercial con las obligaciones de atribucion habituales de Apache 2.0; la model card no anade restricciones extra.
- No hay datos publicados de cuantizacion ni de despliegue estandarizado (vLLM, ONNX, llama.cpp), por lo que en produccion habria que construir el pipeline de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WariHima/WavMemBERT-10m-ja-phone-ctc
- Dataset de audio: https://huggingface.co/datasets/litagin/reazon-speech-v2-denoised
- Modelo de transcripcion previa para fonemizacion: https://huggingface.co/efwkjn/whisper-ja-22M
- Modelo comparado: https://huggingface.co/prj-beatrice/japanese-hubert-base-phoneme-ctc-v4
- Paper mHC (arXiv:2512.24880): https://arxiv.org/abs/2512.24880
- Paper FlashMHF (arXiv:2512.06989): https://arxiv.org/abs/2512.06989
- Paper MemoryLLM (arXiv:2602.00398): https://arxiv.org/abs/2602.00398
