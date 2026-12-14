# SimpleTuner/Qwen-Image-2.1-LoRA-photo-aesthetics-50k

## Resumen

Este repositorio no contiene un modelo fundacional, sino un conjunto de adaptadores LoRA para el modelo de generacion de imagenes Qwen-Image-2.1, desarrollados por SimpleTuner. Su proposito es experimental: comprobar si un entrenamiento downstream prolongado (hasta 50.000 actualizaciones del optimizador) degrada la coherencia y la calidad de las imagenes generadas. El experimento se realizo sobre el dataset de estetica fotografica webshart/terminusresearch-photo-aesthetics (29.760 imagenes aceptadas) y demuestra que el modelo mantiene la coherencia visual tras 50.000 pasos, incluso retirando el asistente de entrenamiento en inferencia.

El material publicado incluye los adaptadores de 10k, 20k, 30k, 40k y 50k pasos de una tirada a 512px, mas una tirada de referencia a 1024px con checkpoints cada 1.000 pasos desde 1k hasta 10k. Cada checkpoint se acompanan de comparativas base frente a entrenado en las dos resoluciones citadas. Los LoRA son de rango 32 con alpha 32, entrenados en BF16 con el optimizador corregido adamw_bf16 a un learning rate de 1e-4.

Es relevante para quienes trabajan con fine-tuning de modelos de difusion de gran tamano, porque aporta evidencia empirica sobre la estabilidad de la coherencia a largo plazo con un asistente congelado, y porque publica las recetas y la procedencia del entrenamiento, lo que facilita reproducir el setup con SimpleTuner.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Qwen-Image-2.1 |
| Parametros totales | no disponible (el repo pesa 2,0 GB e incluye 15 adaptadores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (license_name: qwen-research, license: other) |
| Formato de pesos | safetensors (pytorch_lora_weights.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA estandar de rango 32 y alpha 32 aplicado sobre Qwen-Image-2.1. El entrenamiento se realizo con SimpleTuner usando un asistente congelado (assistant v2, fuerza 1.0), precision BF16, semilla 42, batch 1 y acumulacion 1, gradient checkpointing con intervalo 2 y recorte de norma 1.0. El schedule es constante tras 25 pasos de warmup, con learning rate 1e-4 sobre adamw_bf16 corregido. La geometria usa resolucion por area de pixeles sin recorte y buckets de aspecto nativos. El VAE utilizado es el Details-fixed de madebyollin con tiling desactivado.

La tirada principal completo 50.000 actualizaciones a 512px sobre el dataset de estetica fotografica, con 29.760 imagenes aceptadas y sin datasets de regularizacion. La tirada de referencia a 1024px se limito a 10.000 actualizaciones y no constituye una comparacion controlada de resolucion, ya que los presupuestos de pasos difieren. El dataset no fue una fuente configurada del asistente v2: sus 1.000 batches de entrenamiento se compusieron de 338 batches sinteticos, 331 reales de CC12M y 331 reales de e621, y no se realizo deduplicacion a nivel de imagen contra esas fuentes, por lo que no puede afirmarse una superposicion cero verificada.

## Capacidades

- Generacion de imagenes fotorrealistas en dominios de retrato, paisaje, escena urbana, interiores y vida salvaje, segun las evaluaciones publicadas.
- Aplicacion de un estilo fotografico y de composicion concretos sobre el modelo base Qwen-Image-2.1 mediante el adaptador LoRA a fuerza 1.0.
- Control del grado de especializacion seleccionando el checkpoint (10k a 50k), lo que permite ajustar el compromiso entre fidelidad al estilo y coherencia.
- Compatibilidad con el pipeline text-to-image del modelo base.
- No incluye tool calling, capacidades de agente, vision, audio ni modo de razonamiento: es un adaptador puramente generativo de imagen.
- No se declaran capacidades multilingues propias; dependen del codificador de texto del modelo base.

## Casos de uso

- Evaluacion de estabilidad en fine-tuning prolongado: usar los checkpoints de 10k a 50k para medir como evoluciona la coherencia y el estilo a medida que aumentan los pasos, comparando cada uno con la salida del modelo base.
- Generacion de fotografia de producto con estetica consistente: cargar el adaptador de 50k a fuerza 1.0 para producir imagenes de catalogo con un look fotografico uniforme en toda la coleccion.
- Produccion de retratos para prototipos de aplicaciones: emplear el checkpoint a 1024px para obtener resolucion suficiente en caras y escenas con detalle fino.
- Creacion de fondos e ilustraciones de interiorismo: aprovechar el ajuste sobre escenas de interior y paisaje para generar material visual de ambientacion.
- Investigacion sobre LoRA y asistentes de entrenamiento: reutilizar las recetas y los ficheros de configuracion para reproducir el setup en SimpleTuner y estudiar el efecto del asistente congelado.
- Pruebas de regresion visual en pipelines de difusion: fijar prompts y semilla 42 para comparar checkpoints y detectar degradacion antes de desplegar un adaptador propio.
- Generacion de imagenes de vida salvaje y naturaleza para contenido editorial, apoyandose en la coherencia observada tras 50k actualizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, MMLU u otros) en la informacion disponible. La model card unicamente aporta evaluaciones cualitativas con seis prompts fijos, semilla 42, 40 pasos de inferencia y CFG 1, comparando el modelo base a la izquierda con cada checkpoint a la derecha. Estos prompts se reutilizaron durante el entrenamiento y no constituyen un conjunto de validacion independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen-Image-2.1, no del adaptador.
- El adaptador en si es ligero: el repositorio completo ocupa 2,0 GB e incluye 15 ficheros safetensors, por lo que cada LoRA individual es de pequeno tamano.
- GPU recomendadas: no disponibles. El entrenamiento se realizo en BF16 con gradient checkpointing, lo que sugiere el uso de GPU de datacenter, pero no se especifica el hardware.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: no se documentan en la model card; el adaptador se carga como LoRA estandar sobre el pipeline text-to-image del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpleTuner/Qwen-Image-2.1-LoRA-photo-aesthetics-50k | LoRA sobre Qwen-Image-2.1 | no disponible | no aplica | qwen-research | Hugging Face |
| SimpleTuner/Qwen-Image-2.1-LoRA-experiments | LoRA de experimentacion sobre Qwen-Image-2.1 | no disponible | no aplica | no disponible | Hugging Face |
| Qwen/Qwen-Image-2.1 | Modelo base de difusion text-to-image | no disponible | no aplica | qwen-research | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento cuantitativo con alternativas de la misma categoria.

## Limitaciones y advertencias

- Los adaptadores son experimentales y estan pensados para pruebas de degradacion, no para produccion sin validacion previa.
- La licencia qwen-research impone restricciones; es necesario revisar el fichero LICENSE antes de cualquier uso comercial.
- El dataset no se deduplico a nivel de imagen contra las fuentes del asistente (sintetico, CC12M, e621), por lo que puede existir solapamiento no verificado.
- Las evaluaciones usan prompts reutilizados en entrenamiento y no constituyen un benchmark independiente; el juicio sobre la calidad es cualitativo.
- No hay datos de sesgos, tasas de alucinacion ni comportamiento multilingue.
- El repositorio contiene multiples adaptadores: es obligatorio seleccionar explicitamente la subcarpeta del checkpoint, ya que el descubrimiento automatico de ficheros puede cargar el equivocado.
- El asistente v2 debe permanecer descargado en inferencia; cargarlo alteraria el comportamiento esperado.
- La comparacion entre 512px y 1024px no es controlada, porque los presupuestos de actualizaciones difieren (50.000 frente a 10.000).
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-LoRA-photo-aesthetics-50k
- Repositorio de experimentos LoRA relacionados: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-LoRA-experiments
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Dataset de estetica fotografica: https://huggingface.co/datasets/webshart/terminusresearch-photo-aesthetics
