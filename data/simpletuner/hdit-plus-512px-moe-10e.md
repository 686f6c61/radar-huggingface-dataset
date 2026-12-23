# SimpleTuner/hdit-plus-512px-moe-10e

## Resumen

SimpleTuner/hdit-plus-512px-moe-10e es un ajuste fino completo (full rank finetune) del modelo de difusion HDiT+ de SimpleTuner, orientado a generacion de imagenes texto-a-imagen e imagen-a-imagen. Se trata de una variante MoE del modelo base SimpleTuner/hdit-plus-512px, entrenada durante 461.012 pasos con un batch efectivo de 2.048 sobre 64 GPU y un objetivo de flow matching. El resultado es un modelo de difusion de alta resolucion (hasta 1024x1024) que conserva el text encoder original del modelo base, que no fue entrenado en este ajuste.

El modelo es relevante porque representa un ejemplo de ajuste fino a gran escala de una arquitectura de difusion hibrida con mezcla de expertos, entrenada sobre un dataset mixto que combina datos sinteticos de Midjourney v6 y DALL-E 3, imagenes artisticas de Monet, fotografias con filtros de estetica y anatomia, y CC12M. Su licencia "other" y la etiqueta "not-for-all-audiences" advierten de que no es un modelo de proposito general sin restricciones, sino un artefacto de investigacion con condiciones de uso particulares.

Con 22,7 GB de pesos en formato safetensors y 4.096 descargas registradas, el modelo esta pensado para investigadores y desarrolladores que trabajan con pipelines de difusion personalizados mediante la libreria simpletuner y diffusers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HDiT+ (diffusion transformer hibrido con mezcla de expertos, segun el sufijo "moe" del identificador) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card muestra inferencia en bfloat16) |
| Idiomas soportados | no disponible (el prompt de validacion esta en ingles) |
| Licencia | other (con etiqueta not-for-all-audiences) |
| Formato de pesos | safetensors (tambien se genera una variante EMA en safetensors y un archivo .pt para continuar el ajuste fino) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de rango completo del modelo base SimpleTuner/hdit-plus-512px, una arquitectura de difusion denominada HDiT+ que emplea un objetivo de prediccion de flow matching (prediction type: flow_matching). El sufijo "moe" del identificador indica que la variante incorpora mezcla de expertos, aunque la model card no detalla el numero de expertos, la topologia de enrutamiento ni el reparto de parametros activos. El text encoder no fue entrenado y puede reutilizarse el del modelo base para inferencia.

El entrenamiento se realizo durante 461.012 pasos con un learning rate de 0,0002, schedule constant_with_warmup con 100 pasos de calentamiento, max grad value de 2.0, batch efectivo de 2.048 (micro-batch de 32, 1 paso de acumulacion, 64 GPU), gradient checkpointing activado, optimizador adamw_bf16 con muP activado y eps 1e-8, precision BF16 pura para parametros entrenables y precision del modelo base sin cambios. Se aplico un 10% de caption dropout. El dataset combina monet-512, midjourney-v6-512, dalle3-512, photo-aesthetics, photo-anatomy y cc12m-json-512, todos con resolucion 512, aunque el numero de muestras aceptadas por subconjunto figura como desconocido.

## Capacidades

- Generacion de imagenes texto-a-imagen (pipeline text-to-image) en resoluciones de 256x256, 512x512 y 1024x1024.
- Edicion imagen-a-imagen (pipeline image-to-image).
- Condicionamiento por prompt de texto en ingles con soporte de negative prompt.
- Control de guidance scale (CFG recomendado de 4.0, con CFG rescale de 0.0).
- Muestreo con FlowMatchEulerDiscreteScheduler en 30 pasos recomendados.
- Generacion determinista mediante semilla manual (seed).
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente: es un modelo de difusion, no un modelo de lenguaje.
- No se documentan capacidades multilingues; el prompt de validacion y la documentacion estan en ingles.

## Casos de uso

- Generacion de imagenes de producto controlada: el modelo permite fijar prompt, negative prompt, semilla y guidance scale para producir variaciones consistentes de un objeto sobre fondo neutro, como demuestra el prompt de validacion ("A red cube to the left of a blue sphere on a pale wooden table") a 256, 512 y 1024 px.
- Edicion iterativa imagen-a-imagen: partiendo de una imagen existente, se puede aplicar el pipeline image-to-image para refinar estetica o composicion manteniendo la estructura, util en flujos de diseno grafico.
- Investigacion en arquitecturas MoE para difusion: el modelo sirve como punto de partida para estudiar el comportamiento de mezcla de expertos en transformers de difusion y comparar contra variantes densas del mismo modelo base.
- Ajuste fino continuado: al incluir un archivo .pt de EMA y pesos completos, es adecuado como checkpoint intermedio para seguir entrenando con simpletuner sobre datasets propios.
- Generacion de imagenes artisticas y estilizadas: el dataset incluye monet-512 y midjourney-v6-512, por lo que el modelo esta sesgado hacia esteticas pictoricas y sinteticas, util para prototipado creativo.
- Benchmarking de pipelines de difusion: con configuracion de validacion fija (CFG 4.0, 30 pasos, sampler FlowMatchEulerDiscreteScheduler) se puede usar como referencia reproducible para medir latencia y calidad en distintas GPU.
- Generacion de datos sinteticos para entrenamiento: al estar entrenado sobre datos de DALL-E 3 y Midjourney v6, puede emplearse para aumentar datasets de vision por computador, siempre respetando la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio pesa 22,7 GB en safetensors, por lo que una carga completa en bfloat16 requiere al menos ese orden de magnitud de memoria; la model card no confirma el tamano real de pesos ni la VRAM necesaria.
- GPU recomendadas: no disponibles en la documentacion. El entrenamiento se realizo con 64 GPU, lo que sugiere infraestructura de centro de datos (A100/H100 o similar), pero no se especifica el modelo exacto.
- Cabe en GPU de consumo: no confirmado. La model card muestra inferencia en CUDA, MPS o CPU, pero no indica si cabe en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: pipeline HDiTPlusPipeline de simpletuner (importado como DiffusionPipeline), compatible con la libreria diffusers; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpleTuner/hdit-plus-512px-moe-10e | no disponible | no aplica (difusion) | sin benchmarks publicados | other | Hugging Face, 4.096 descargas |
| SimpleTuner/hdit-plus-512px (base) | no disponible | no aplica (difusion) | sin benchmarks publicados | other | Hugging Face |
| Otros modelos de difusion comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La licencia es "other" y la model card incluye la etiqueta "not-for-all-audiences": es imprescindible revisar los terminos exactos antes de cualquier uso comercial o publico.
- El modelo esta entrenado sobre datos que incluyen salidas de Midjourney v6 y DALL-E 3, lo que puede arrastrar sesgos esteticos y de contenido de esos generadores.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar artefactos anatomicos o composiciones incoherentes; el dataset photo-anatomy sugiere que el autor intento mitigarlo, pero no hay metricas que lo confirmen.
- No se documentan idiomas soportados; el condicionamiento textual esta en ingles.
- El text encoder no fue entrenado en este ajuste, por lo que la calidad final depende del text encoder del modelo base.
- La model card advierte de que los pesos EMA pueden dar resultados mas redondeados pero tipicamente parecen menos entrenados que el modelo completo.
- El numero de muestras aceptadas por subconjunto del dataset figura como desconocido, lo que impide auditar la composicion real del entrenamiento.
- No hay benchmarks publicados, por lo que no se puede validar el rendimiento frente a alternativas.
- El tamano de parametros no esta verificado y no debe inferirse del tamano del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/SimpleTuner/hdit-plus-512px-moe-10e
- Modelo base: https://huggingface.co/SimpleTuner/hdit-plus-512px
- Repositorio SimpleTuner: no disponible en la informacion proporcionada
- Paper de HDiT+: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
