# NexaNLP/ministral3-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed42

## Resumen

Modelo de clasificacion basado en un ajuste fino completo (full fine-tuning) de `Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly`, publicado por el usuario NexaNLP. Se ha entrenado sobre el dataset `fahmidiqbal/crossre_without_instructions_news-politics`, orientado a la clasificacion de relaciones en noticias politicas (variante CrossRE sin instrucciones y sin el prefijo "Sentence:"). El identificador indica una ejecucion con semilla 42 y una cabeza de clasificacion dedicada (`classification-head`), es decir, no es un modelo generativo general sino un modelo especializado para tareas de clasificacion supervisada.

El checkpoint tiene 3.429.021.696 parametros de pesos (aproximadamente 3,43 mil millones) y se distribuye en formato `safetensors`, con un tamano de repositorio de 6,9 GB, coherente con pesos en BF16/FP16. La model card es extremadamente breve: apenas indica el modelo base, el dataset y que las diez condiciones de evaluacion se guardan en la carpeta `evaluation/` del propio repositorio.

Su interes practico es limitado pero util como referencia reproducible: documenta un ajuste fino concreto con semilla fijada sobre un tarea de extraccion/clasificacion de relaciones en ambito periodistico y politico, y conserva los artefactos de evaluacion. No hay informacion sobre licencia, idiomas ni benchmarks en la documentacion facilitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-based (derivado de Ministral 3 3B, base `Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly`); incluye cabeza de clasificacion |
| Parametros totales | 3.429.021.696 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en `safetensors`, aparentemente BF16/FP16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card indica "follow its applicable license" del modelo base) |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El checkpoint parte de `Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly`, una variante derivada de Ministral 3 3B en BF16 y orientada a texto (sin componentes de vision). Sobre esa base se ha realizado un ajuste fino completo, no un ajuste con LoRA ni adaptadores, segun declara la model card, con una cabeza de clasificacion para la tarea CrossRE (`classification-head`).

El dataset de entrenamiento es `fahmidiqbal/crossre_without_instructions_news-politics`, una version del corpus CrossRE (extraccion/clasificacion de relaciones) filtrada al dominio de noticias y politica y en la que no se incluye instruccion explicita ni el prefijo "Sentence:". Se indica semilla 42, lo que sugiere una ejecucion reproducible unica. No se detalla numero de tokens de entrenamiento, composicion completa del dataset, regimenes de RLHF/DPO ni hiperparametros. El repositorio guarda diez condiciones de evaluacion en la carpeta `evaluation/`, lo que es el principal artefacto de trazabilidad disponible.

## Capacidades

- Clasificacion de relaciones (relational classification / extraccion de relaciones) sobre texto de noticias politicas, en formato sin instrucciones y sin prefijo "Sentence:".
- Inferencia de un unico forward pass con cabeza de clasificacion; no esta pensado como modelo generativo abierto.
- Hereda la tokenizacion y el modelo linguistico subyacente de Ministral 3 3B en version solo texto.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible / no verificado para este fine-tune.
- Capacidades multilingues: no disponibles; el dataset fuente esta en ingles segun el nombre del corpus.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en este checkpoint.

## Casos de uso

- Clasificacion de relaciones en articulos politicos: dado un texto de noticia en el que aparecen dos entidades (por ejemplo, un partido y un candidato), el modelo devuelve la etiqueta de relacion correspondiente; es el uso para el que se ha entrenado explicitamente.
- Construccion de grafos de conocimiento periodisticos: el modelo puede alimentar un pipeline que extrae relaciones persona-organizacion, partido-politica o lugar-evento de forma automatica sobre corpus de prensa politica.
- Analisis de cobertura mediatica partidista: procesar un corpus de noticias de un periodo electoral y clasificar las relaciones entre actores politicos para construir estadisticas agregadas por medio o por partido.
- Investigacion academica reproducible: el checkpoint, con semilla 42 y carpeta `evaluation/`, sirve como referencia para replicar experimentos de ajuste fino de un LLM pequeno en tareas CrossRE.
- Filtrado y anotacion asistida en redaccion: como etiquetador previo para que un periodista o analista revise rapidamente relaciones detectadas en textos largos antes de publicar.
- Benchmarking interno: usar el modelo como linea base cuando se ajustan otros LLM de ~3B sobre el mismo dataset para comparar rendimiento por tamano de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las diez condiciones de evaluacion estan en la carpeta `evaluation/` del repositorio, pero los valores no se exponen en la documentacion facilitada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 7 GB solo de pesos (3,43 mil millones de parametros × 2 bytes), que con activaciones y overhead puede situarse en la franja de 8-10 GB.
- VRAM estimada en cuantizacion 8-bit (si se convierte a bitsandbytes/GGUF): ~4 GB; en 4-bit: ~2-2,5 GB.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100, L40S o RTX A6000 para cargas en batch; una RTX 4090 (24 GB) ejecuta sin problemas el modelo en BF16.
- GPU consumer: cabe en GPU consumer con al menos 8 GB en BF16 (por ejemplo RTX 3070, RTX 4070, RTX 3090, RTX 4090) y en GPUs de 4-8 GB si se cuantiza a 4-8 bits.
- Opciones de despliegue: `transformers` (carga estandar con `safetensors`), vLLM o TGI para servir como clasificador con cabecera, llama.cpp/Ollama solo si los pesos se convierten a GGUF y la cabeza de clasificacion se preserva. No hay configuraciones oficiales publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexaNLP/ministral3-3b-crossre-news-politics-...-seed42 | 3,43 B | No disponible | Clasificacion CrossRE en prensa politica | No disponible | Hugging Face (0 descargas, 0 likes) |
| Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly (modelo base) | ~3 B | No disponible | LLM instructivo solo texto | Segun Ministral 3 | Hugging Face |
| Ministral 3 3B Instruct (modelo original) | ~3 B | No disponible | LLM instructivo general | Licencia Ministral (uso comercial segun condiciones) | Hugging Face |
| Otros fine-tunes CrossRE de ~3B | No disponible | No disponible | Clasificacion de relaciones | Variable | No disponible en la informacion |

La comparativa con modelos de la misma categoria (clasificadores finetuneados de ~3B para CrossRE) no esta disponible en los datos proporcionados.

## Limitaciones y advertencias

- Licencia no declarada en el repositorio: antes de uso comercial hay que verificar la licencia del modelo base (`Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly`) y de la familia Ministral 3.
- Modelo especializado en una tarea concreta (clasificacion CrossRE en dominio news-politics sin instrucciones); no es un modelo conversacional ni de proposito general.
- Sesgos potenciales heredados del modelo base y del corpus periodistico estadounidense/europeo de noticias politicas; se esperan sesgos de dominio y de idioma (ingles).
- Al ser un clasificador, su salida esta restringida al esquema de etiquetas de la tarea; el riesgo de alucinacion se manifiesta como etiquetas incorrectas o sobreconfiadas, no como texto inventado.
- El entrenamiento se ha hecho en una unica semilla (42) y sin barrido de hiperparametros publicado: la varianza entre ejecuciones no esta documentada.
- No se han publicado resultados numericos de evaluacion en la model card; hay que consultarlos directamente en la carpeta `evaluation/` del repositorio.
- El checkpoint no tiene descargas ni likes y la documentacion es minima: no hay guia de uso, ejemplos de inferencia ni formato esperado de entrada.
- La longitudes de contexto efectiva del fine-tune no esta documentada, por lo que textos muy largos pueden truncarse sin advertirse si no se gestiona manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/NexaNLP/ministral3-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed42
- Modelo base: https://huggingface.co/Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly
- Dataset: https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics
- Carpeta de evaluacion (referenciada en la model card, no listada en la metadata): dentro del repositorio del modelo (`evaluation/`)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
