# was98105/olmo2-13b-lora

## Resumen

`was98105/olmo2-13b-lora` es una coleccion de adaptadores LoRA publicados sobre el modelo base `allenai/OLMo-2-1124-13B`, el transformer denso de 13 mil millones de parametros desarrollado por el Allen Institute for AI (AI2). El repositorio lo mantiene el usuario was98105 y se presenta explicitamente como material de investigacion en curso: la model card indica que la descripcion tecnica se anadira cuando el trabajo se publique, por lo que no hay documentacion sobre el dataset de entrenamiento, los hiperparametros ni los objetivos de la investigacion.

El interes practico esta en la estructura de checkpoints publicada. El autor organiza los adaptadores en dos series: `s1/step-NNNN`, con adaptadores entrenados directamente sobre OLMo-2-1124-13B, y `s2/<run>/ckpt-NNNNN`, con adaptadores entrenados sobre una version del modelo base en la que ya se ha fusionado `s1/step-0200`. Es decir, se publican artefactos de un proceso de entrenamiento por etapas (primera fase y segunda fase sobre el modelo ya adaptado), algo poco habitual en repositorios LoRA de terceros.

La relevancia es limitada pero concreta: permite a investigadores reproducir o inspeccionar adaptadores de bajo rango sobre una familia de modelos completamente abierta (pesos, datos y receta publicados por AI2), con licencia Apache 2.0 en ambos niveles. No hay metricas, demos ni pipeline declarado, y el repositorio no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso decoder-only (OLMo-2-1124-13B) |
| Parametros totales | No disponible para los adaptadores; 13 000 millones en el modelo base |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en el repositorio; heredada del modelo base OLMo-2-1124-13B |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors, sin cuantizar) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

Los artefactos son adaptadores LoRA, es decir, matrices de bajo rango que se inyectan en las proyecciones del modelo base y se cargan con la libreria `peft`. El repositorio no especifica rango, alpha, modulo objetivo ni dropout, y el tamano del repo (1,0 GB) sugiere un conjunto de checkpoints de varias fases mas que un unico adaptador. El modelo subyacente, OLMo-2-1124-13B, es un transformer denso decoder-only de AI2 entrenado desde cero con datos y receta abiertos.

El esquema de entrenamiento se deduce de la nomenclatura de la model card: una primera serie `s1` entrenada sobre el modelo base, con checkpoints por paso (`step-NNNN`) y un punto de referencia en `s1/step-0200`; y una segunda serie `s2` entrenada sobre el modelo base con `s1/step-0200` ya fusionado, con checkpoints identificados por numero de ejemplos de entrenamiento vistos (`ckpt-NNNNN`) y un checkpoint `final`. No se documentan el numero de tokens, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales. Tampoco se indica si los adaptadores afectan a las capas de atencion, a las MLP o a ambas.

## Capacidades

- Al ser adaptadores sobre OLMo-2-1124-13B, heredan las capacidades del modelo base (generacion de texto, razonamiento y codigo), pero el repositorio no documenta ninguna capacidad especifica anadida o reforzada por el entrenamiento LoRA.
- No se declara soporte de tool calling ni function calling en la model card.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- No se especifican capacidades multilingues; el campo de idiomas del repositorio esta vacio.
- No se declara modo de razonamiento explicito (thinking mode), vision ni audio.
- Uso previsto segun el autor: investigacion en curso, sin descripcion funcional publicada.

## Casos de uso

- Investigacion sobre adaptacion de bajo rango: cargar los adaptadores con `peft` sobre OLMo-2-1124-13B para estudiar como evolucionan los pesos LoRA entre checkpoints (`step-NNNN`, `ckpt-NNNNN`) de una misma ejecucion.
- Analisis de entrenamiento por etapas: comparar `s1/step-0200` con los adaptadores `s2`, que se entrenan sobre el modelo con esa primera fase ya fusionada, para evaluar el efecto de la inicializacion secuencial.
- Reproduccion de experimentos: al estar el modelo base y los datos de OLMo-2 publicados por AI2, un equipo puede reconstruir el pipeline completo y contrastar sus propios adaptadores con estos.
- Estudio de eficiencia de PEFT: medir el coste de almacenamiento y carga de un repositorio de 1,0 GB de adaptadores frente al ajuste completo de un modelo de 13 000 millones de parametros.
- Base para ajuste posterior: partir de los checkpoints publicados como inicializacion para nuevas tareas, siempre que se valide antes su comportamiento, dado que no hay evaluacion disponible.
- Docencia y formacion: ilustrar en un curso o taller el ciclo de vida de un adaptador LoRA (entrenamiento, fusion con el modelo base, publicacion en safetensors) con un ejemplo real sobre un modelo abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: depende enteramente del modelo base. OLMo-2-1124-13B en precision completa (bf16) requiere del orden de 26 GB solo para los pesos, mas cache KV y overhead; en cuantizacion de 8 bits baja a unos 13-14 GB y en 4 bits a unos 7-8 GB, aunque estas cifras son estimaciones generales para un modelo denso de 13B y no estan verificadas para este repositorio.
- Los adaptadores LoRA anaden una sobrecarga minima de memoria en inferencia; el repositorio ocupa 1,0 GB en disco porque agrupa varios checkpoints.
- GPU recomendadas: A100 40/80 GB o H100 para bf16 sin cuantizar; RTX 4090 (24 GB) para bf16 con cuidado de la cache KV o para 8 bits; GPUs consumer de 12-16 GB solo con cuantizacion de 4 bits del modelo base.
- Despliegue: los adaptadores se cargan con `peft` sobre el modelo base; para servir en produccion habria que fusionarlos (`merge_and_unload`) y exportar a un runtime como vLLM o TGI. No hay conversion a GGUF publicada, por lo que llama.cpp u Ollama requeririan convertir previamente el modelo fusionado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Documentacion |
|---|---|---|---|---|---|
| was98105/olmo2-13b-lora | Adaptadores sobre 13B | No disponible | safetensors (LoRA) | Apache 2.0 | Minima (investigacion en curso) |
| allenai/OLMo-2-1124-13B | 13B densos | No disponible en esta ficha | safetensors | Apache 2.0 | Completa (model card, paper, datos) |
| Adaptadores LoRA de terceros sobre Llama o Mistral | Variable | Heredado del base | safetensors (LoRA) | Segun modelo base | Variable |

La comparacion relevante es con el propio modelo base: este repositorio no anade informacion sobre el contexto, los idiomas ni el rendimiento, y su unico valor diferencial es la publicacion de los checkpoints de las dos fases de entrenamiento.

## Limitaciones y advertencias

- Ausencia total de evaluacion: no hay benchmarks, ni ejemplos de uso, ni descripcion de la tarea para la que se entrenaron los adaptadores.
- La model card advierte de que se trata de investigacion en curso; el comportamiento de los checkpoints puede ser inestable o intermedio.
- Riesgo de alucinacion y sesgos: no evaluados en este repositorio; los hereda del modelo base y del dataset de ajuste, que no se documenta.
- Idiomas: el campo de idiomas esta vacio, por lo que no hay garantia de calidad en castellano ni en ningun otro idioma.
- La licencia Apache 2.0 se declara tanto para los adaptadores como para el modelo base, lo que permite uso comercial, pero sin ninguna garantia por parte del autor.
- El repositorio no declara pipeline ni libreria de inferencia mas alla de `peft`; integrarlo en produccion exige trabajo adicional de fusion, exportacion y validacion.
- Sin descargas ni interacciones registradas: no hay evidencia de uso por parte de la comunidad que permita inferir su calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/was98105/olmo2-13b-lora
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-13B
