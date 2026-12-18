# sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Q4-MXFP4-MTP-MLX

## Resumen

NemoChonk-Nano-95B-A7B-Preview-REAP-384-Q4-MXFP4-MTP-MLX es una version podada y cuantizada del modelo Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview), publicada por el usuario sh0wie en Hugging Face. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token, disenado para generacion de texto multilingue en diez idiomas. Esta variante aplica poda estructural REAP sobre los expertos (de 512 a 384 por capa) y cuantizacion de 4 bits en el tronco denso, manteniendo los expertos supervivientes en formato MXFP4 nativo sin modificar.

La relevancia de esta ficha radica en que demuestra una via practica para ejecutar un modelo MoE de gran escala en hardware Apple Silicon con 48 GB de memoria unificada. El repositorio ocupa 40,2 GB en disco (37,38 GiB de descarga) frente a los 59,8 GiB del modelo original en BF16, lo que representa una reduccion del 37,5% en almacenamiento. El modelo conserva un 87,09% de acuerdo top-1 con la version sin podar y una divergencia KL de 0,1188, con una tasa de acierto de 3/4 en sondas de codigo.

El modelo esta orientado a inferencia local en Macs con chip Apple Silicon mediante la libreria MLX, y hereda la licencia Mistral 5 Ecosystem Open-Weight License del modelo base. Incluye soporte para decodificacion especulativa mediante la capa MTP (Multi-Token Prediction) nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con tronco denso, 28 capas MoE y capa MTP nativa |
| Parametros totales | 95B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | A7B (~7B activos por token, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine en tronco denso (group_size=64), MXFP4 nativo en expertos |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral con 28 capas MoE en el tronco y una capa MTP (Multi-Token Prediction) adicional que actua como cabeza de decodificacion especulativa. Cada capa MoE original contiene 512 expertos; esta version podada retiene los 384 expertos mas relevantes por capa, seleccionados mediante la metrica de saliencia REAP definida como S[l, e] = media(router_weight * ||expert_output||_2), calibrada sobre 105.980 tokens (aproximadamente 1 millon de activaciones de expertos enrutados por capa) con prompts de codigo y proposito general.

La poda afecta a gate.weight, router_biases y switch_mlp.w1/w2.{weight,scales} en las 28 capas del tronco y en la capa MTP, preservando los IDs de los expertos supervivientes en orden ascendente original y actualizando moe.num_experts a 384 en config.json. Los expertos que sobreviven permanecen en MXFP4 nativo byte a byte identico; solo el tronco denso se cuantiza a 4 bits con group_size=64. El autor no proporciona datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto multilingue en diez idiomas (ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso y chino).
- Razonamiento y generacion de codigo, con sondas de codigo verificadas a 3/4 en el presupuesto de 4 pruebas.
- Decodificacion especulativa nativa mediante la capa MTP, que permite acelerar la generacion al predecir multiples tokens por paso.
- Capacidad de ejecucion local en Apple Silicon mediante MLX, con integracion en el ecosistema oMLX.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia local en Mac con 48 GB de memoria unificada: el modelo cabe con aproximadamente 40,2 GB de pico de VRAM y unos 8 GB de margen, lo que permite ejecutar un MoE de 95B en un portatil o sobremesa Apple Silicon sin GPU dedicada.
- Generacion de codigo asistida en entornos de desarrollo locales: las sondas de codigo verificadas (3/4) y el acuerdo top-1 del 87,09% con el modelo original lo hacen adecuado para autocompletado y generacion de funciones en editores integrados con MLX.
- Traduccion y generacion multilingue: los diez idiomas soportados permiten tareas de traduccion, resumen y redaccion en entornos donde no se quiere depender de una API en la nube.
- Prototipado de aplicaciones de chat con contexto largo en Macs de 64 GB: el margen de memoria adicional permite ventanas de contexto amplias sin recurrir a cuantizacion mas agresiva.
- Evaluacion de tecnicas de poda de MoE en investigacion: la escalera completa de REAP (de 512 a 192 expertos) publicada por el autor sirve como referencia reproducible para estudiar el compromiso entre tamano, acuerdo top-1 y divergencia KL.
- Despliegue de bajo coste en estaciones de trabajo Apple: al no requerir GPU NVIDIA, reduce el coste de hardware para equipos de desarrollo que ya disponen de Macs con chip M-series.
- Decodificacion especulativa en produccion local: la capa MTP nativa permite acelerar la generacion en escenarios de baja latencia sin infraestructura adicional.

## Benchmarks y rendimiento

El autor publica una escalera de poda REAP evaluada sobre muestras de codigo retenidas (held-out), comparando el acuerdo top-1 y la divergencia KL frente al modelo sin podar (stock-512):

| Build | Expertos retenidos | Tamano | Acuerdo top-1 (held-out) | Divergencia KL | Sondas de codigo (4) |
| --- | ---: | ---: | ---: | ---: | --- |
| stock-512 | 512/512 | 49,0 GiB | 100,00% | 0,0000 | 4/4 |
| REAP-448 | 448/512 | 43,2 GiB | 92,24% | 0,0424 | no disponible |
| REAP-384 | 384/512 | 37,4 GiB | 87,09% | 0,1188 | 3/4 |
| REAP-320 | 320/512 | 31,6 GiB | 83,21% | 0,2170 | 2/4 |
| REAP-288 | 288/512 | 28,7 GiB | 79,45% | 0,3141 | 1/4 |
| REAP-256 | 256/512 | 25,9 GiB | 75,13% | 0,4789 | no disponible |
| REAP-192 | 192/512 | 20,1 GiB | 62,09% | 1,0264 | no disponible |
| random-288 | 288/512 | 28,7 GiB | 74,75% | 0,4184 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores corresponden a evaluaciones internas del autor sobre muestras de codigo retenidas y no son directamente comparables con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 40,2 GB de pico en el formato publicado (37,38 GiB de descarga), con unos 8 GB de margen en Macs de 48 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con 48 GB o mas de memoria unificada (Mac Studio, MacBook Pro M-series de gama alta). El formato MLX no esta pensado para GPUs NVIDIA.
- Cabe en GPU de consumo: si, en Macs con 48 GB de memoria unificada; no se documenta soporte para GPUs consumer NVIDIA en este formato.
- Opciones de despliegue: libreria MLX y ecosistema oMLX. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-REAP-384 (este) | 95B totales, ~7B activos | no disponible | 87,09% acuerdo top-1 vs stock, 3/4 sondas de codigo | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (stock-512) | 95B totales, ~7B activos | no disponible | 100% acuerdo top-1 (referencia), 4/4 sondas de codigo | mistral-5-ecosystem-open-weight-license | Hugging Face, 59,8 GiB BF16 |
| REAP-448 (misma familia) | 95B totales, ~7B activos | no disponible | 92,24% acuerdo top-1, 0,0424 KL | mistral-5-ecosystem-open-weight-license | Hugging Face, 43,2 GiB |
| REAP-288 (misma familia) | 95B totales, ~7B activos | no disponible | 79,45% acuerdo top-1, 1/4 sondas de codigo | mistral-5-ecosystem-open-weight-license | Hugging Face, 28,7 GiB |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La poda de expertos reduce la calidad: el acuerdo top-1 baja al 87,09% y la divergencia KL sube a 0,1188 frente al modelo sin podar, lo que implica degradacion medible en tareas de codigo (3/4 frente a 4/4).
- El autor advierte que Mistral 5 Nano utiliza casi todos los 512 expertos (511-512/512 activados por capa), por lo que podas mas agresivas que 384 degradan rapidamente la calidad (2/4 a 320 expertos, 1/4 a 288).
- El recuento de parametros (95B totales, ~7B activos) proviene del nombre del modelo y no ha sido verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Riesgo de alucinacion: no se documenta evaluacion especifica de alucinacion en la informacion disponible.
- Sesgos conocidos: no se documentan sesgos especificos del modelo base ni de la version podada.
- Restricciones de licencia: la licencia Mistral 5 Ecosystem Open-Weight License puede imponer condiciones para uso comercial; es necesario revisar LICENSE.md antes de desplegar en produccion.
- El formato MLX limita el despliegue a hardware Apple Silicon; no se documenta compatibilidad con GPUs NVIDIA ni con frameworks de inferencia estandar como vLLM o TGI.
- La longitud de contexto no esta documentada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de una publicacion reciente sin validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Q4-MXFP4-MTP-MLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: LICENSE.md en el repositorio de Hugging Face (https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Q4-MXFP4-MTP-MLX/blob/main/LICENSE.md)
