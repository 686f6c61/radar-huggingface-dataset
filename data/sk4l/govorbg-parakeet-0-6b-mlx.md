# sk4l/GovorBG-Parakeet-0.6B-MLX

## Resumen

GovorBG-Parakeet-0.6B-MLX es un modelo de reconocimiento automatico del habla (ASR) especializado en bulgaro con cambio de codigo bulgaro-ingles, desarrollado por el usuario sk4l como ajuste fino de `nvidia/parakeet-tdt-0.6b-v3`. El modelo parte de la arquitectura FastConformer-TDT de 600 millones de parametros (627.052.166 pesos) y esta empaquetado en formato MLX (`bfloat16`, ~1,2 GB) para ejecucion nativa en Apple Silicon.

El problema que aborda es concreto: los modelos ASR abiertos para bulgaro suelen entrenarse con locucion limpia de estudio, por lo que fallan ante habla coloquial y, sobre todo, ante terminos tecnicos en ingles incrustados en frases bulgaras (por ejemplo, `deploy-на`, `developer-ски`, `data center-а`). El modelo base transcribe esos prestamos como transliteraciones cirilicas corruptas. GovorBG corrige ese comportamiento manteniendo la velocidad del modelo original: segun la model card, alcanza entre 51x y 77x tiempo real en un chip M5 Pro.

El modelo se distribuye bajo licencia CC-BY-4.0, soporta los idiomas `bg` y `en`, y tiene un repositorio de 1,3 GB. Es relevante ahora porque demuestra que un ajuste fino pequeno y local puede superar en WER a un conjunto de profesores de 90B parametros en el dominio objetivo, y porque ofrece una alternativa privada y sin GPU dedicada para transcripcion de podcast y reuniones tecnicas en bulgaro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (Transformer convolucional con decodificacion Token-and-Duration Transducer) |
| Parametros totales | 627.052.166 (~0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio por fragmento; chunking configurable con `chunk_duration` y `overlap_duration`) |
| Tipos de cuantizacion | bfloat16 (formato MLX); no se documentan otras cuantizaciones |
| Idiomas soportados | Bulgaro (`bg`) e ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (MLX) |
| Modelo base | nvidia/parakeet-tdt-0.6b-v3 |
| Libreria | parakeet-mlx |
| Tamano del repositorio | 1,3 GB |
| Hardware objetivo | Apple Silicon (MLX) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura FastConformer-TDT del checkpoint `nvidia/parakeet-tdt-0.6b-v3`. FastConformer combina bloques de atencion con convoluciones para procesar audio de forma eficiente, y la cabeza TDT (Token-and-Duration Transducer) predice simultaneamente el token y su duracion, lo que reduce el coste de decodificacion frente a un CTC o un transducer clasico. El checkpoint se distribuye en `bfloat16` para MLX, con un peso total de 627 millones de parametros.

El ajuste fino se realizo sobre 400+ horas de audio de hablantes diversos, segun indica la model card, y se evaluo contra dos conjuntos estrictamente no vistos: `gold_v0_5` (84 clips verificados por humanos, 21,8 minutos de podcast y meetups tecnicos búlgaro-ingleses) y `google/fleurs` `bg_bg/test` (658 clips, 111,4 minutos de bulgaro leido limpio). La model card menciona tambien un lexico opcional de hotwords IT/cloud/AI (`hotwords_it_bg.yaml`, mas de 500 terminos) para decodificacion con `tsbeam4`. No se detallan en la informacion disponible la composicion exacta del dataset, el uso de RLHF/DPO ni hiperparametros de entrenamiento.

## Capacidades

- Transcripcion de voz a texto en bulgaro con cambio de codigo a ingles.
- Reconocimiento de terminos tecnicos en ingles dentro de frases bulgaras, incluyendo sufijos gramaticales bulgaros (`developer-ски`, `data center-а`).
- Recuperacion de marcas y nombres propios (por ejemplo, `Claude`) en habla natural.
- Deteccion de particulas discursivas coloquiales (`нали`, `ами`, `такова`).
- Transcripcion de audio largo mediante chunking con solapamiento (`chunk_duration`, `overlap_duration`).
- Decodificacion con haz (`tsbeam4`) y refuerzo con lexico de hotwords IT/cloud/AI.
- Ejecucion local y privada en Apple Silicon sin dependencia de GPU externa.
- No se documentan capacidades de vision, audio generativo, tool calling ni agentes; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion de podcasts tecnicos búlgaro-ingleses: el modelo maneja el cambio de codigo frecuente y recupera nombres de productos que el modelo base corrompe, con velocidad de 51x-77x tiempo real en Apple Silicon.
- Actas de reuniones de ingenieria: permite transcribir reuniones donde se mezclan terminos de infraestructura en ingles (`deploy`, `data center`, `feature`) con bulgaro coloquial, usando chunking para grabaciones de mas de 5 minutos.
- Subtitulado de charlas y meetups en vivo: la latencia baja y la ejecucion local facilitan generar subtitulos sin enviar audio a servicios en la nube.
- Busqueda y indexacion de archivos de audio: al mejorar la tasa de acierto en terminos en ingles, los indices de texto resultantes son mas utiles para busqueda semantica o por palabras clave.
- Asistentes de voz para desarrolladores búlgaros: el reconocimiento de jerga tecnica permite dictar comandos o notas con nombres de servicios y herramientas sin transliteraciones erroneas.
- Evaluacion de calidad de audio y microfonos en salas de conferencia: el benchmark `gold_v0_5` se basa en grabaciones de salas reales, por lo que el modelo sirve para probar cadenas de captura en condiciones no ideales.
- Transcripcion conforme a privacidad en entornos sanitarios o legales: al ejecutarse localmente en un Mac, el audio no sale del dispositivo, lo que encaja con requisitos de confidencialidad.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados en Apple Silicon (M5 Pro, `bfloat16`) sobre conjuntos no vistos:

| Benchmark y metrica | Parakeet stock | GovorBG (greedy) | GovorBG (`tsbeam4` + hotwords) | Mejora vs. stock |
|---|---|---|---|---|
| `gold_v0_5` Clean WER | 17,47% | 10,36% | 10,04% | -7,43 pts (42,5% menos errores) |
| `gold_v0_5` Clean CER | 8,50% | 4,93% | 4,72% | -3,78 pts (44,5% menos errores de caracter) |
| `gold_v0_5` Latin F1 | 43,48% | 74,81% | 77,27% | +33,79 pts |
| Tasa de ingles cirilizado (menor es mejor) | 25,95% | 3,05% | 2,29% | -91% |
| Recuperacion de particulas discursivas | 28,12% | 46,88% | 50,00% | +21,88 pts |
| Falsos tokens latinos en bulgaro puro | 0 | 0 | 0 | sin regresiones |
| `FLEURS bg_bg/test` Strict WER | 13,73% | 10,77% | 10,66% | -3,07 pts (22,4% menos errores) |
| `FLEURS bg_bg/test` Strict CER | 3,94% | 3,05% | 3,00% | -23,9% |
| Velocidad en M5 Pro | 80,9x RTFx | 77,0x RTFx | 51,3x-73,7x RTFx | ~1 hora de audio en ~50 s |

La model card senala ademas que, en `gold_v0_5`, este estudiante de 0,6B supera al conjunto de profesores de 90B en GPU (12,28% Clean WER) por mas de 2,2 puntos de WER.

## Requisitos de hardware

- VRAM estimada: ~1,2 GB en `bfloat16` para los pesos MLX; el consumo real depende del buffer de audio y del chunking.
- GPU recomendadas: Apple Silicon (M5 Pro es el chip de referencia de los benchmarks); no se documenta soporte CUDA en este repositorio.
- Cabe en hardware de consumo: si, en cualquier Mac con Apple Silicon; el checkpoint companion `sk4l/GovorBG-Parakeet-0.6B-NeMo` cubre Linux/PyTorch/CUDA.
- Opciones de despliegue: libreria `parakeet-mlx` (`pip install -U parakeet-mlx`), con `from_pretrained` y `transcribe`; chunking integrado para audios de mas de 5 minutos.
- Latencia y throughput: 77,0x RTFx en modo greedy y 51,3x-73,7x RTFx con `tsbeam4` y hotwords en M5 Pro; el modelo stock alcanza 80,9x RTFx.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GovorBG-Parakeet-0.6B-MLX | 627M | Chunking configurable | `gold_v0_5` WER 10,36%; FLEURS WER 10,77% | CC-BY-4.0 | Hugging Face (MLX) |
| nvidia/parakeet-tdt-0.6b-v3 | ~600M | Chunking configurable | `gold_v0_5` WER 17,47%; FLEURS WER 13,73% | CC-BY-4.0 | Hugging Face (NeMo) |
| sk4l/GovorBG-Parakeet-0.6B-NeMo | 627M | Chunking configurable | No disponible en esta ficha | CC-BY-4.0 | Hugging Face (NeMo) |
| Conjunto de profesores de 90B en GPU | ~90B | No disponible | `gold_v0_5` Clean WER 12,28% | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el entrenamiento se centra en bulgaro coloquial y jerga tecnica en ingles, por lo que el rendimiento en otros dominios o acentos no esta medido.
- Riesgo de alucinacion: la model card reporta cero falsos tokens latinos en bulgaro puro, pero no se evalua la tasa de inserciones o sustituciones fuera de los conjuntos descritos.
- Limitaciones de contexto o idioma: solo soporta `bg` y `en`; no hay datos sobre otros idiomas ni sobre bulgaro dialectal fuera del corpus de entrenamiento.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion; no se indican restricciones adicionales en la informacion disponible.
- Caveats para produccion: el checkpoint esta empaquetado para MLX y Apple Silicon; para Linux/CUDA hay que usar el repositorio companion NeMo. El lexico de hotwords (`hotwords_it_bg.yaml`) es opcional y su cobertura se limita a mas de 500 terminos IT/cloud/AI. No se documentan cuantizaciones alternativas ni soporte para otros backends en este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sk4l/GovorBG-Parakeet-0.6B-MLX
- Checkpoint companion NeMo: https://huggingface.co/sk4l/GovorBG-Parakeet-0.6B-NeMo
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Libreria parakeet-mlx: https://github.com/senstella/parakeet-mlx
- Dataset de evaluacion: https://huggingface.co/datasets/google/fleurs
