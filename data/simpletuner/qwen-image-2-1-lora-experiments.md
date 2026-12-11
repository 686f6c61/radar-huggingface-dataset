# SimpleTuner/Qwen-Image-2.1-LoRA-experiments

## Resumen

SimpleTuner/Qwen-Image-2.1-LoRA-experiments es un repositorio de experimentos de ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen-Image-2.1, un modelo de generacion de imagenes texto-a-imagen desarrollado por Alibaba Qwen. No se trata de un modelo autonomo, sino de una coleccion de adaptadores LoRA y de recetas de entrenamiento documentadas, publicadas por el equipo de SimpleTuner para explorar que hiperparametros y estrategias de datos funcionan mejor al entrenar conceptos concretos sobre Qwen Image 2.1.

El repositorio cubre ablaciones sistematicas sobre asistentes de entrenamiento (modelos auxiliares que reescriben o enriquecen los prompts), regularizacion sintetica, entrenamiento multiescala, alineacion de caracteristicas REPA, ajuste de learning rate y entrenamiento prolongado. Cada capitulo incluye comparaciones cualitativas de muestras, checkpoints intermedios y recetas reproducibles, lo que lo convierte en material de referencia practico para quien quiera entrenar sus propios LoRA sobre esta familia de modelos.

Es relevante ahora porque Qwen Image 2.1 es una de las bases texto-a-imagen abiertas mas activas del ecosistema, y la comunidad carece de guias empiricas detalladas sobre como adaptarla sin degradar el modelo base. Este repositorio aporta ese conocimiento de forma abierta, aunque con las limitaciones propias de una publicacion experimental (una semilla por variante, comparaciones cualitativas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Qwen/Qwen-Image-2.1, de arquitectura no detallada en la informacion disponible |
| Parametros totales | no disponible (el repo pesa 4,8 GB e incluye multiples checkpoints) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (etiquetada como "other" en Hugging Face) |
| Formato de pesos | no disponible (repo de 4,8 GB con checkpoints de entrenamiento) |

## Arquitectura y entrenamiento

El objeto del repositorio son adaptadores LoRA entrenados con SimpleTuner sobre Qwen Image 2.1, un modelo de difusion texto-a-imagen. La model card no detalla la arquitectura interna del modelo base (tipo de backbone, numero de parametros, mecanismo de atencion ni tokenizador de texto), por lo que esos datos deben consultarse en la ficha de Qwen/Qwen-Image-2.1.

El entrenamiento se organiza en diez capitulos de ablaciones: entrenamiento base de concepto, asistentes de entrenamiento v1 y v2, concepto con asistente congelado, regularizacion sintetica, combinacion de asistente y regularizacion, entrenamiento multiescala con REPA y flow shift, barridos de learning rate (incluyendo una degradacion observada en la ejecucion con 3e-4), entrenamiento prolongado con progresion de checkpoints, y las variantes de asistente v3 aplicadas a Domokun (2k y 10k actualizaciones) y a photo-aesthetics (50k a 512 px y 10k a 1024 px). Los datasets empleados incluyen RareConcepts/Domokun, webshart/qwen-image-2.1-generated-images, webshart/cc12m-structured-captions, webshart/e621-2024-webp-4Mpixel-webshart-indices y webshart/terminusresearch-photo-aesthetics.

Las innovaciones tecnicas documentadas son de proceso mas que de arquitectura: el uso de asistentes sinteticos para reescribir captions, la regularizacion mediante prediccion del modelo base, el entrenamiento multiescala (mezcla de 512 px y 1024 px), la alineacion de caracteristicas REPA y el ajuste automatico del shift del flujo. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de imagenes texto-a-imagen mediante el modelo base Qwen Image 2.1, modulada por los adaptadores LoRA publicados.
- Aprendizaje de conceptos y personajes concretos (por ejemplo, el concepto Domokun) sin reentrenar el modelo completo.
- Control de estilo y detalle fino: la model card indica que el modelo de 50k actualizaciones a 512 px produce mas detalle fino incluso con salida de 1 MP.
- Entrenamiento asistido por modelos auxiliares que enriquecen los prompts, con variantes v1, v2 y v3 documentadas.
- Regularizacion sintetica para preservar el comportamiento del modelo base durante el ajuste.
- Entrenamiento multiescala y alineacion REPA para mejorar la calidad en distintas resoluciones.
- No se documentan capacidades de tool calling, agentes, multilingueismo ni modalidades adicionales (audio, video) en la informacion disponible.

## Casos de uso

- Entrenamiento de LoRA de personaje o marca: usar las recetas de Domokun como plantilla para adaptar Qwen Image 2.1 a un personaje concreto con 10 000 actualizaciones y mezcla multiescala, verificando la progresion de checkpoints para elegir el punto de parada.
- Mejora de detalle en imagenes de 1 MP: partir del checkpoint de 50k actualizaciones a 512 px, que segun la model card genera mas detalle fino incluso a resolucion de salida mayor, para producir ilustraciones con textura mas rica.
- Ajuste de estetica fotografica: reutilizar las recetas de photo-aesthetics v2 y v3 para adaptar el modelo a un estilo fotografico propio, con checkpoints cada 10 000 actualizaciones para evaluar degradacion.
- Investigacion en metodos de regularizacion: comparar regularizacion sintetica frente a entrenamiento asistido usando los capitulos correspondientes como protocolo reproducible y medir la deriva del modelo base.
- Calibracion de hiperparametros: emplear el capitulo de learning rate (incluida la degradacion a 3e-4) para fijar un rango seguro antes de lanzar entrenamientos propios y evitar colapsos.
- Formacion de equipos tecnicos: usar las recetas de reproduccion y los ajustes compartidos de evaluacion como material docente para explicar el impacto de resolucion, REPA y shift en un pipeline de difusion.
- Evaluacion de asistentes de prompt: desplegar las variantes v1, v2 y v3 en un pipeline de generacion de captions para decidir que estrategia de reescritura conviene antes de entrenar un LoRA nuevo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las comparaciones del repositorio son cualitativas, con una sola semilla de entrenamiento por variante, y se presentan como rejillas de muestras acompanadas de los ajustes de prompt, guidance y evaluacion de cada una.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Qwen Image 2.1 y de su cuantizacion, dato no incluido en la informacion proporcionada.
- GPU recomendadas: no disponibles. El repositorio documenta entrenamientos a 512 px y 1024 px, pero no especifica el hardware utilizado.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se detallan en la model card; el entrenamiento se realiza con SimpleTuner, y la inferencia debe seguir las indicaciones del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpleTuner/Qwen-Image-2.1-LoRA-experiments | Coleccion de LoRA y recetas sobre Qwen Image 2.1 | no disponible | no disponible | qwen-research | Hugging Face, 0 descargas, 7 likes |
| SimpleTuner/Qwen-Image-2.1-LoRA-photo-aesthetics-50k | LoRA de estetica fotografica, 50k actualizaciones | no disponible | no disponible | qwen-research | Hugging Face, enlazado desde el repo principal |
| SimpleTuner/Qwen-Image-2.1-LoRA-photo-aesthetics-v2 | LoRA con multiescala, REPA y auto shift | no disponible | no disponible | qwen-research | Hugging Face, enlazado desde el repo principal |
| SimpleTuner/Qwen-Image-2.1-LoRA-photo-aesthetics-v3 | LoRA con asistente v3 congelado | no disponible | no disponible | qwen-research | Hugging Face, enlazado desde el repo principal |

No se dispone de datos de rendimiento cuantitativos para establecer una comparacion numerica con alternativas de la misma categoria.

## Limitaciones y advertencias

- Las comparaciones son cualitativas y usan una sola semilla de entrenamiento por variante, por lo que las conclusiones no son estadisticamente robustas.
- Las comparaciones historicas difieren en mas de una variable de entrenamiento; los hallazgos se aplican solo a las ejecuciones y muestras mostradas.
- Es un repositorio experimental, no un modelo listo para produccion: los checkpoints requieren el modelo base Qwen Image 2.1 y un pipeline de difusion configurado correctamente.
- La licencia qwen-research puede imponer restricciones al uso comercial; debe revisarse el archivo LICENSE antes de cualquier despliegue productivo.
- No se documentan sesgos conocidos, tasas de alucinacion visual ni cobertura idiomatica en la informacion disponible.
- El repositorio incluye datasets con contenido de dominios diversos (e621, cc12m), lo que puede introducir sesgos de dominio y esteticos en los adaptadores resultantes.
- El tamano del repo (4,8 GB) implica que contiene multiples checkpoints; conviene descargar solo los archivos necesarios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-LoRA-experiments
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Capitulo de entrenamiento base: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-LoRA-experiments/blob/main/experiments/baseline.md
- Capitulo de asistentes de entrenamiento: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-LoRA-experiments/blob/main/experiments/training-assistants.md
- Capitulo de asistente congelado: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-LoRA-experiments/blob/main/experiments/frozen-assistant.md
- Capitulo de regularizacion sintetica: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-LoRA-experiments/blob/main/experiments/synthetic-regularisation.md
- Capitulo de asistente con regularizacion: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-LoRA-experiments/blob/main/experiments/assistant-regularisation.md
- Capitulo de multiescala y REPA: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-LoRA-experiments/blob/main/experiments/multiscale-repa.md
- Capitulo de learning rate: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-LoRA-experiments/blob/main/experiments/learning-rate.md
- Capitulo de entrenamiento prolongado: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-LoRA-experiments/blob/main/experiments/longer-training.md
- Capitulo de asistente v3: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-LoRA-experiments/blob/main/experiments/assistant-v3.md
- Capitulo de photo-aesthetics v3: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-LoRA-experiments/blob/main/experiments/photo-aesthetics-v3.md
- Ejecucion Domokun: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-LoRA-experiments/blob/main/runs/domokun.md
- LoRA photo-aesthetics 50k: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-LoRA-photo-aesthetics-50k
- LoRA photo-aesthetics v2: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-LoRA-photo-aesthetics-v2
- LoRA photo-aesthetics v3: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-LoRA-photo-aesthetics-v3
- Ajustes compartidos de entrenamiento y evaluacion: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-LoRA-experiments/blob/main/reference/methods.md
- Reproduccion y uso de pesos: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-LoRA-experiments/blob/main/reference/reproduction.md
- Datos y licencia: https://huggingface.co/SimpleTuner/Qwen-Image-2.1-LoRA-experiments/blob/main/reference/data-and-license.md
