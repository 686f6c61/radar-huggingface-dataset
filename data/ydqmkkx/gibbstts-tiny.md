# ydqmkkx/GibbsTTS-Tiny

## Resumen

GibbsTTS-Tiny es un modelo de síntesis de voz (text-to-speech) zero-shot en inglés desarrollado por el usuario ydqmkkx, con 58,5 millones de parámetros y una arquitectura basada en discrete flow matching con planificación kinetic-optimal y corrección de momentos (moment correction). Se presenta como una versión reducida del proyecto GibbsTTS, pensada para experimentar con dicha técnica de muestreo sin necesidad de hardware de gran escala.

El modelo se entrenó durante 40 épocas sobre una única GPU NVIDIA GeForce RTX 4060 Laptop con 8 GB de VRAM, lo que demuestra que el flujo de entrenamiento cabe en hardware de consumo. La síntesis se realiza a 24 kHz con 64 pasos de muestreo y utiliza el códec MaskGCT (encoder y decoder) como componente externo preentrenado.

Su relevancia actual es experimental: no es un modelo de producción, sino una referencia reproducible para investigar flow matching discreto y clonación de voz zero-shot con un presupuesto de cómputo mínimo. El repositorio ocupa 1,0 GB e incluye el checkpoint completo con pesos EMA, estado del optimizador y contadores de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Discrete flow matching para text-to-speech con codec neural MaskGCT; red TTS de 58M parametros |
| Parametros totales | 58.486.784 (red TTS, excluyendo el codec preentrenado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch completo en punto flotante; sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | ingles (solo habla leida en ingles) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pt); fichero checkpoint_39_0.pt de 1.036.789.703 bytes |

## Arquitectura y entrenamiento

GibbsTTS-Tiny es una red de síntesis de voz de 58.486.784 parámetros que genera audio a 24 kHz mediante un esquema de discrete flow matching. El flujo de inferencia emplea 64 pasos de muestreo y recurre al codec MaskGCT (encoder y decoder preentrenados, descargados aparte) para convertir entre representaciones discretas y forma de onda. La contribución técnica reclama el uso de planificación kinetic-optimal y corrección de momentos en el muestreo, descritas en el paper arXiv:2605.09386.

El entrenamiento se realizó durante 40 épocas en una sola NVIDIA GeForce RTX 4060 Laptop GPU con 8 GB de VRAM, sin indicación de que hubiera etapas de RLHF o DPO. Los datos proceden exclusivamente de los subconjuntos train-clean-100 y train-clean-360 de LibriTTS, es decir, lectura de voz en inglés; las características preprocesadas se publican en el dataset ydqmkkx/GibbsTTS-LibriTTS-clean. El checkpoint incluye pesos del modelo, pesos EMA, estado del optimizador y contadores de entrenamiento; la inferencia del cuaderno usa ema_model.

## Capacidades

- Sintesis de voz zero-shot en ingles a partir de texto y una muestra de voz de referencia con su transcripcion.
- Clonacion de voz a partir de audio de prompt (uso de voces autorizadas).
- Generacion de audio a 24 kHz con 64 pasos de muestreo configurables en el cuaderno de inferencia.
- No dispone de soporte documentado de tool calling, function calling ni uso como agente.
- Capacidades multilingues: solo ingles.
- No se documentan modos especiales adicionales (vision, audio de entrada fuera del prompt de voz, thinking mode, etc.).

## Casos de uso

- Experimentacion academica en flow matching discreto: el modelo sirve como banco de pruebas reproducible para validar planificacion kinetic-optimal y correccion de momentos sobre un presupuesto de 8 GB de VRAM.
- Prototipos de clonacion de voz en ingles: con un prompt y su transcripcion se pueden generar frases nuevas del mismo hablante para demos internas o pruebas de concepto.
- Generacion de audiolibros o lectura sintetica en ingles: util para evaluar calidad de lectura de frases cortas en entornos de investigacion.
- Pruebas de integracion de pipelines TTS: al publicar un cuaderno Jupyter y scripts de descarga de checkpoint y codec, permite medir tiempos de carga y latencia en un portatil.
- Comparacion de decodificadores de codec: el uso de MaskGCT como codec permite aislar el efecto del muestreador sobre la calidad del audio.
- Formacion y docencia: los subconjuntos LibriTTS y la guia de entrenamiento permiten reproducir el proceso completo en hardware modesto, lo que lo hace adecuado para laboratorios de universidad.
- Pruebas de datos sinteticos en ingles: generacion de muestras controladas de habla para evaluar sistemas ASR o de diarizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El desarrollo se hizo en una NVIDIA GeForce RTX 4060 Laptop GPU con 8 GB de VRAM, por lo que la inferencia cabe en GPUs de consumo con 8 GB o mas.
- Tamano del checkpoint: 1.036.789.703 bytes (1,0 GB), compatible con modelos de 58M parametros en precision de entrenamiento; no se proporcionan cifras oficiales de VRAM minima en inferencia.
- Opciones de despliegue: inferencia via PyTorch con el cuaderno libri.ipynb y los scripts de preprocess; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Codigo compatible con CPU/GPU dependiente del sistema; el cuaderno usa torch.load con weights_only=True y mapeo a CPU.
- Latencia y throughput: no disponibles de forma oficial; la inferencia usa 64 pasos de muestreo sobre la red de 58M parametros, mas el codec MaskGCT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GibbsTTS-Tiny | 58,5M (red TTS) | no disponible | no disponible | Fichas HF y repositorio GitHub ydqmkkx/GibbsTTS-Tiny |
| GibbsTTS (completo) | no disponible en la informacion | no disponible | no disponible | Repositorio ydqmkkx/GibbsTTS y espacio HF ydqmkkx/GibbsTTS |
| Alternativas open source de TTS (p. ej. MaskGCT) | no disponible en la informacion | no disponible | no disponible | Códec MaskGCT referenciado en ydqmkkx/GibbsTTS |

No se dispone de datos suficientes para elaborar una comparativa cuantitativa con otros modelos TTS de la misma categoria: faltan parametros, contexto y licencias de los modelos de referencia. La unica comparacion directa disponible es con GibbsTTS completo, del que GibbsTTS-Tiny es una version reducida para experimentos.

## Limitaciones y advertencias

- Licencia no disponible: no debe asumirse uso comercial permitido hasta que el autor la explicite; el modelo esta pensado para experimentacion.
- Entrenado solo con habla leida en ingles (LibriTTS train-clean-100 y train-clean-360); el acento y los dominios fuera de ese entorno pueden degradar la calidad.
- Sin resultados de benchmarks publicados: la calidad subjetiva y la comparativa frente a otros TTS no estan verificadas.
- Riesgo de alucinacion o artefactos de audio propio de los modelos generativos discretos sin evaluaciones objetivas (p. ej. MOS).
- Uso etico de la clonacion de voz: el propio autor indica que se use un prompt con voz autorizada y transcripcion correcta; no hay salvaguardas documentadas.
- No ofrece soporte documentado de cuantizacion ni formatos GGUF, lo que limita el despliegue en entornos fuera de PyTorch.
- Checkpoint 1,0 GB con estado del optimizador y contadores de entrenamiento: no es un fichero de solo inferencia; para produccion habria que extraer ema_model o el state dict.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ydqmkkx/GibbsTTS-Tiny
- Checkpoint directo: https://huggingface.co/ydqmkkx/GibbsTTS-Tiny/resolve/main/checkpoint_39_0.pt
- Repositorio GitHub GibbsTTS-Tiny: https://github.com/ydqmkkx/GibbsTTS-Tiny
- Cuaderno de inferencia: https://github.com/ydqmkkx/GibbsTTS-Tiny/blob/main/libri.ipynb
- Tutorial de entrenamiento: https://github.com/ydqmkkx/GibbsTTS-Tiny/blob/main/TUTORIAL.md
- Repositorio GibbsTTS principal: https://github.com/ydqmkkx/GibbsTTS
- Dataset preprocesado: https://huggingface.co/datasets/ydqmkkx/GibbsTTS-LibriTTS-clean
- Codec MaskGCT: https://huggingface.co/ydqmkkx/GibbsTTS/tree/main
- Paper arXiv: https://arxiv.org/abs/2605.09386
- LibriTTS: https://www.openslr.org/60/
