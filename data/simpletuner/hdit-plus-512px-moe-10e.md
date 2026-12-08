# SimpleTuner/hdit-plus-512px-moe-10e

## Resumen

HDiT+ 512px MoE 10e es un ajuste fino completo (full-rank finetune) del modelo base SimpleTuner/hdit-plus-512px, un modelo de difusion para generacion de imagenes texto-a-imagen e imagen-a-imagen con una arquitectura denominada HDiT+ (variante de Diffusion Transformer con mezcla de expertos, segun el sufijo "moe" del identificador). Lo desarrolla SimpleTuner, el mismo proyecto de herramientas de entrenamiento, y se distribuye a traves de Hugging Face con la libreria diffusers.

El modelo resuelve la generacion de imagenes de 512x512 píxeles condicionada por texto, con soporte de prompt negativo y muestreo basado en flow matching. Con 1.407.859.209 parametros totales y un repositorio de 22,5 GB, es un modelo de escala media que prioriza la generacion a resolucion fija frente a la versatilidad de resoluciones. Su relevancia es principalmente experimental: es el resultado de 275.815 pasos de entrenamiento sobre un dataset mixto de estetica y contenido diverso, y sirve como referencia para quienes estudian el ajuste fino de DiT con MoE.

La informacion publicada es escasa: no hay benchmarks, no se declaran idiomas soportados y la licencia figura como "other" sin detalle de terminos. Esto limita su uso en produccion sin una revision legal previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HDiT+ (Diffusion Transformer con mezcla de expertos, segun identificador "moe"); pipeline de flow matching |
| Parametros totales | 1.407.859.209 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusion; condicionado por prompt de texto, sin contexto de tokens declarado) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 y variante EMA en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no especificados en la model card) |
| Formato de pesos | safetensors (variante EMA en safetensors para inferencia y .pt para continuar el entrenamiento) |

## Arquitectura y entrenamiento

El modelo se basa en HDiT+, una arquitectura de Diffusion Transformer (DiT) con componentes de mezcla de expertos, entrenada con prediccion de tipo flow matching. El ajuste fino es de rango completo (full rank) sobre SimpleTuner/hdit-plus-512px, con el codificador de texto congelado: la model card indica explicitamente que el text encoder no se entreno y que puede reutilizarse el del modelo base para inferencia.

Los detalles de entrenamiento publicados incluyen 275.815 pasos, learning rate de 0,0002 con schedule constant_with_warmup y 100 pasos de calentamiento, max grad value de 2,0, batch efectivo de 1024 (micro-batch de 32, acumulacion de gradiente de 1 paso, 32 GPUs), gradient checkpointing activado, optimizador adamw_bf16 con muP activado y eps de 1e-8, precision pura BF16 en parametros entrenables y dropout de caption del 10 %. El dataset de entrenamiento combina seis fuentes a 512 px: monet-512, midjourney-v6-512, dalle3-512, e621-2024, photo-aesthetics y photo-anatomy, todas con numero de muestras aceptadas desconocido. El prompt de validacion usado fue "A red cube to the left of a blue sphere on a pale wooden table", con CFG 4.0, 30 pasos, sampler FlowMatchEulerDiscreteScheduler y resolucion 512x512.

## Capacidades

- Generacion de imagenes texto-a-imagen a resolucion fija de 512x512.
- Generacion imagen-a-imagen (pipeline declarado en los tags del modelo).
- Soporte de prompt negativo para guiar el muestreo (ejemplo: "blurry, cropped, ugly").
- Muestreo por flow matching con FlowMatchEulerDiscreteScheduler y guidance scale configurable (valor de validacion: 4.0).
- Entrenamiento con muP, lo que facilita la transferencia de hiperparametros entre escalas.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo de pensamiento; es un modelo puramente generativo de imagenes.
- Capacidades multilingues: no disponibles; el condicionamiento de texto depende del codificador del modelo base, no entrenado en este ajuste.

## Casos de uso

- Generacion de ilustraciones de producto a 512x512: el modelo produce imagenes cuadradas a resolucion fija, adecuado para maquetas rapidas de catalogo o previsualizaciones de concepto con prompts descriptivos y negativo para evitar artefactos.
- Prototipado de escenas con composicion espacial: el prompt de validacion ("A red cube to the left of a blue sphere on a pale wooden table") sugiere que el modelo fue ajustado para respetar relaciones espaciales simples, util en pruebas de composicion.
- Edicion imagen-a-imagen: el pipeline declarado permite partir de una imagen existente y regenerarla con un prompt, util para variaciones de estilo o correccion de bocetos.
- Investigacion sobre ajuste fino de DiT con MoE: el modelo sirve como referencia reproducible para estudiar el efecto de 275.815 pasos, muP y dropout de caption al 10 % en un DiT de 1,4 mil millones de parametros.
- Generacion de contenido artistico y estetico: el dataset incluye monet-512, midjourney-v6-512 y dalle3-512, por lo que el modelo esta orientado a resultados de calidad estetica para moodboards o exploracion creativa.
- Pruebas de pipelines de difusion en SimpleTuner: al publicarse con la clase HDiTPlusPipeline del paquete simpletuner, es util para validar integraciones de inferencia en bf16 en CUDA, MPS o CPU.
- Evaluacion de sesgos y filtrado de contenido: el tag "not-for-all-audiences" y la inclusion de e621-2024 hacen que el modelo sea un caso de estudio para auditar contenido sensible antes de desplegarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 1,4 mil millones de parametros en bf16, los pesos ocupan aproximadamente 2,8 GB; a eso hay que sumar el codificador de texto del modelo base y las activaciones del pipeline de difusion a 512x512, por lo que una estimacion prudente ronda los 6-10 GB en bf16, aunque no esta confirmada por el autor.
- GPU recomendadas: no especificadas. Por tamano, una RTX 4090 (24 GB) o una A100 (40/80 GB) cubren con holgura el modelo en bf16; una RTX 3090 (24 GB) tambien deberia ser suficiente.
- Cabe en GPU de consumo: probablemente si, en tarjetas con 8 GB o mas en bf16, aunque el dato no esta publicado.
- Opciones de despliegue: la model card solo documenta inferencia mediante `simpletuner.helpers.hdit_plus.pipeline.HDiTPlusPipeline` con `torch_dtype=torch.bfloat16` y ejecucion en CUDA, MPS o CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de difusion de este tipo.
- Latencia y throughput: no disponibles. La configuracion de validacion usa 30 pasos de inferencia con FlowMatchEulerDiscreteScheduler.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| SimpleTuner/hdit-plus-512px-moe-10e | 1.407.859.209 | 512x512 fijo | other | Hugging Face (diffusers) |
| SimpleTuner/hdit-plus-512px (base) | no disponible | 512x512 fijo | other | Hugging Face |
| Otros DiT texto-a-imagen de escala similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- La licencia figura como "other" sin terminos explicitos: es imprescindible revisar las condiciones antes de cualquier uso comercial.
- El tag "not-for-all-audiences" y el dataset e621-2024 indican que el modelo puede generar contenido sensible o para adultos; requiere filtrado y moderacion en produccion.
- Resolucion fija de 512x512: no se declara soporte para otras resoluciones ni aspect ratios, lo que limita su uso en formatos que no sean cuadrado.
- El codificador de texto no fue entrenado; el comportamiento multilingue y la calidad del condicionamiento dependen enteramente del modelo base y no estan documentados.
- Riesgo de alucinacion visual y artefactos: al ser un ajuste fino con dropout de caption del 10 %, puede desviarse del prompt en composiciones complejas; el prompt de validacion es deliberadamente simple.
- No hay benchmarks publicados, por lo que no es posible comparar su calidad objetiva con alternativas.
- Sesgos conocidos: no documentados por el autor; los datasets de estetica (photo-aesthetics, midjourney-v6) pueden introducir sesgos de estilo y de representacion.
- El numero de muestras aceptadas de cada dataset es desconocido, lo que impide auditar la composicion real del entrenamiento.
- La variante EMA puede dar resultados mas equilibrados pero tipicamente parece menos entrenada que el modelo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SimpleTuner/hdit-plus-512px-moe-10e
- Modelo base: https://huggingface.co/SimpleTuner/hdit-plus-512px
- Proyecto SimpleTuner (herramienta de entrenamiento): no disponible en la informacion proporcionada
- Paper de HDiT+: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada
