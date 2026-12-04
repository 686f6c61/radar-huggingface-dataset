# sensenova/SenseNova-U1.5-8B-MoT-TailSteer

## Resumen

SenseNova-U1.5-8B-MoT-TailSteer es un checkpoint afinado del modelo base SenseNova-U1.5-8B-MoT, desarrollado por SenseNova (OpenSenseNova), especializado en edicion de imagenes multiturno. Su proposito es mitigar el fenomeno de deriva (drift) acumulativa que aparece cuando un modelo de edicion de imagenes procesa secuencias de ediciones sucesivas: en cada turno, pequenos errores se acumulan y degradan la imagen original, afectando a zonas que el usuario no habia pedido modificar. TailSteer actua como un drop-in que reduce esa degradacion sin sacrificar las capacidades de generacion text-to-image ni de edicion de un solo turno.

El modelo mantiene la arquitectura del backbone SenseNova-U1.5-8B-MoT, un transformer multimodal con pipeline any-to-any (acepta texto e imagen y produce imagen), orientado a tareas de generacion y edicion visual. El checkpoint se distribuye con pesos en formato safetensors y licencia Apache 2.0. Aunque el nombre comercial indica 8B, el recuento real de parametros en safetensors asciende a 17.532.854.464 (aproximadamente 17,5 mil millones), lo que sugiere que la denominacion 8B se refiere a una parte del modelo (posiblemente el componente de lenguaje o el denoising backbone) y no al total agregado.

La relevancia de este checkpoint radica en que aborda un problema practico poco tratado en la literatura: la preservacion de la fidelidad visual a lo largo de flujos de trabajo creativos con multiples ediciones encadenadas. Segun la model card, en el benchmark Add & Preserve, tras diez turnos de edicion, TailSteer eleva el PSNR de 11,22 dB a 18,20 dB respecto al modelo base, y en edicion local enmascarada de un solo turno mejora el PSNR de 30,36 dB a 35,73 dB. El trabajo esta respaldado por el paper arXiv:2611.06741.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (backbone SenseNova-U1.5-8B-MoT); detalles internos no disponibles |
| Parametros totales | 17.532.854.464 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/otros no indicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de modelo | Finetune del base SenseNova-U1.5-8B-MoT (relacion: finetune) |
| Pipeline | any-to-any |
| Tamano del repositorio | 35,1 GB |
| Descargas / likes | 629 / 9 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del backbone SenseNova-U1.5-8B-MoT, un sistema multimodal de tipo any-to-any disenado para generacion de imagenes a partir de texto y edicion de imagenes guiada por instrucciones. La model card no detalla la composicion interna del backbone (si es un transformer denso, un Mixture-of-Transformers o un hibrido con modulos de difusion), por lo que esos detalles se consideran no disponibles. El checkpoint TailSteer se presenta como un finetune que modifica el comportamiento del modelo en secuencias de edicion multiturno, manteniendo intactas las capacidades de generacion y edicion de un solo turno.

El entrenamiento de TailSteer se orienta especificamente a la reduccion de deriva acumulativa. Segun la documentacion del proyecto, la motivacion es que en cada turno de edicion los errores del modelo se propagan y amplifican, de modo que tras varias iteraciones se degradan regiones de la imagen que no deberian haberse tocado. La tecnica TailSteer se aplica sobre el backbone y se evalua con el benchmark Add & Preserve, que consiste en anadir un objeto dentro de una caja fija en cada turno y medir la preservacion fuera de esa caja a lo largo de 97 secuencias emparejadas de diez turnos. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con calidad comparable al modelo base, segun la model card.
- Edicion de imagenes de un solo turno, tanto global como local (con mascara de region), evaluada en GEdit-Bench.
- Edicion de imagenes multiturno con multiples entradas, manteniendo la coherencia y reduciendo la deriva acumulativa a lo largo de secuencias de hasta diez turnos.
- Preservacion de regiones no editadas: mejora significativa de PSNR, SSIM y LPIPS fuera de la zona de edicion respecto al modelo base.
- Procesamiento any-to-any: acepta texto e imagen como entrada y produce imagen como salida.
- Compatibilidad con flujos de trabajo creativos iterativos (por ejemplo, restilizado progresivo de objetos, anadicion y retirada de elementos).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision comprensiva (image-to-text) ni audio.

## Casos de uso

- Edicion fotografica iterativa en produccion: un disenador puede aplicar diez o mas cambios sucesivos sobre una misma imagen (cambiar colores, anadir objetos, reestilizar) sin que las zonas no editadas se degraden, gracias a la mejora de PSNR de 11,22 a 18,20 dB en el turno diez del benchmark Add & Preserve.
- Flujos de trabajo creativos multiturno con multiples entradas: la model card documenta casos como un taller de ceramica o una camara telemétrica en los que se combinan varias imagenes de referencia y se aplican diez ediciones encadenadas; TailSteer mantiene claras las caras y los objetos del fondo donde el modelo base los cubre de ruido.
- Edicion local con mascara: para retoques que afectan solo a una region concreta (por ejemplo, cambiar la carcasa de un portatil a fibra de bambu), TailSteer eleva el PSNR enmascarado de 30,36 a 35,73 dB, lo que lo hace adecuado para pipelines de retoque semiautomatico.
- Generacion de imagenes en catalogo o e-commerce: el modelo conserva la capacidad text-to-image del base (misma composicion, color y estilo con prompt, semilla y schedule identicos), por lo que puede emplearse para generar variantes de producto sin cambiar de modelo.
- Prototipado rapido en estudios de diseno: al ser un drop-in del backbone, se puede sustituir el checkpoint en el checkout de inferencia de SenseNova-U1 sin reescribir el pipeline, lo que facilita experimentar con edicion multiturno en fases tempranas.
- Evaluacion comparativa de modelos de edicion: el proyecto publica workflows y prompts reproducibles, de modo que un equipo de investigacion puede usar TailSteer como referencia para medir deriva en sus propios backbones o para entrenar la tecnica sobre una arquitectura nueva siguiendo la guia de entrenamiento del proyecto.

## Benchmarks y rendimiento

Los datos disponibles en la model card se limitan a las metricas del benchmark Add & Preserve y a la edicion local enmascarada. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje en la informacion disponible.

| Benchmark / metrica | Modelo base | TailSteer | Notas |
|---|---|---|---|
| Add & Preserve, PSNR en turno 10 | 11,22 dB | 18,20 dB | 97 secuencias emparejadas de diez turnos |
| Add & Preserve, SSIM en turno 10 | mejora (valor no disponible) | mejora (valor no disponible) | La model card indica mejora en las tres metricas |
| Add & Preserve, LPIPS en turno 10 | mejora (valor no disponible) | mejora (valor no disponible) | La model card indica mejora en las tres metricas |
| Edicion local enmascarada, PSNR | 30,36 dB | 35,73 dB | Edicion de un solo turno sobre GEdit-Bench |
| Text-to-image (comparacion cualitativa) | referencia | practicamente identico | 11 pares con mismo prompt, semilla y schedule |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 17,53 mil millones de parametros en safetensors (aproximadamente 35,1 GB de repositorio), la inferencia en precision completa requiere del orden de 35 GB solo para pesos, mas memoria para activaciones y el pipeline de difusion; en cuantizacion de 8 bits podria situarse en torno a 18-20 GB y en 4 bits en torno a 10-12 GB, aunque estas cifras son estimaciones y no estan confirmadas por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamano, una A100 (40/80 GB) o H100 son opciones seguras para precision completa; una RTX 4090 (24 GB) podria requerir cuantizacion.
- Cabe en GPU de consumo: probablemente solo con cuantizacion agresiva (4-8 bits) en GPUs de 24 GB o mas; no confirmado.
- Opciones de despliegue: el autor indica el checkout de inferencia de SenseNova-U1 (github.com/OpenSenseNova/SenseNova-U1) con el script examples/editing/inference.py y el flag --model_path. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card menciona otros miembros de la familia TailSteer y un modelo de referencia en las comparativas visuales. No se dispone de especificaciones tecnicas completas de esos modelos en la informacion proporcionada.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-U1.5-8B-MoT-TailSteer | 17,53 B (safetensors) | no disponible | Edicion multiturno con reduccion de deriva | Apache 2.0 | Hugging Face (629 descargas) |
| FLUX.2 [klein] Base 9B TailSteer | no disponible | no disponible | Edicion multiturno con TailSteer | no disponible | Hugging Face (Lyricccco/FLUX.2-klein-base-9B-TailSteer) |
| Qwen-Image-2.1 TailSteer | no disponible | no disponible | Edicion multiturno con TailSteer | no disponible | Hugging Face (Lyricccco/Qwen-Image-2.1-TailSteer) |
| GPT-Image-2.5 Sunburst | no disponible | no disponible | Edicion de imagenes (referencia comparativa) | propietaria | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al ser un finetune de un backbone multimodal, hereda los sesgos del modelo base, que no se detallan en la informacion disponible.
- Riesgo de alucinacion visual: como todo modelo generativo de imagenes, puede introducir elementos no solicitados o inventar detalles; TailSteer reduce la deriva acumulativa pero no elimina la posibilidad de errores en un turno concreto.
- El rendimiento se ha evaluado principalmente en edicion multiturno y en edicion local enmascarada; no hay datos publicados sobre otros dominios (por ejemplo, imagenes medicas, satelitales o con texto denso).
- No se especifican los idiomas soportados para las instrucciones de edicion; la model card esta en ingles y no aclara el soporte multilingue.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el modelo; conviene revisar la licencia del backbone base y de los datos de entrenamiento antes de desplegarlo en produccion.
- El checkpoint depende del codigo de inferencia de SenseNova-U1; no se documenta compatibilidad con ecosistemas estandar como diffusers, vLLM o llama.cpp, lo que puede limitar su integracion en pipelines existentes.
- El recuento real de parametros (17,53 B) difiere de la denominacion comercial (8B); conviene verificar el consumo de memoria real antes de planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sensenova/SenseNova-U1.5-8B-MoT-TailSteer
- Modelo base: https://huggingface.co/sensenova/SenseNova-U1.5-8B-MoT
- Pagina del proyecto TailSteer: https://lyricccco.github.io/tailsteer/
- Repositorio GitHub de TailSteer: https://github.com/Lyricccco/tailsteer
- Checkout de inferencia SenseNova-U1: https://github.com/OpenSenseNova/SenseNova-U1
- Demo comunitaria en Hugging Face Spaces: https://huggingface.co/spaces/hugging-apps/tailsteer-sensenova-u15-mot
- FLUX.2 [klein] Base 9B TailSteer: https://huggingface.co/Lyricccco/FLUX.2-klein-base-9B-TailSteer
- Qwen-Image-2.1 TailSteer: https://huggingface.co/Lyricccco/Qwen-Image-2.1-TailSteer
- Dataset GEdit-Bench: https://huggingface.co/datasets/stepfun-ai/GEdit-Bench
- Paper: arXiv:2611.06741
