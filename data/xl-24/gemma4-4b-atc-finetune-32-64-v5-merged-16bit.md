# xl-24/gemma4-4b-atc-finetune-32-64-v5-merged-16bit

## Resumen

`xl-24/gemma4-4b-atc-finetune-32-64-v5-merged-16bit` es un ajuste fino (finetune) del modelo Gemma 4 E4B instructivo publicado por el usuario xl-24. Se trata de un modelo multimodal de tipo image-text-to-text derivado de `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`, es decir, una version cuantizada a 4 bits del Gemma 4 E4B original que ha sido reentrenada y posteriormente fusionada y exportada en precision de 16 bits (de ahi el sufijo "merged-16bit"). El resultado es un checkpoint de aproximadamente 8.000 millones de parametros en formato safetensors, listo para cargarse con la libreria transformers.

El modelo hereda la arquitectura Gemma 4 de Google, orientada a tareas multimodales (procesamiento conjunto de imagen y texto) y a generacion de texto conversacional. El ajuste fino se ha realizado con la libreria Unsloth y TRL de Hugging Face, tecnicas que aceleran el entrenamiento y reducen el consumo de memoria. El nombre del repositorio sugiere un entrenamiento orientado a un dominio concreto (posiblemente "atc", aunque el autor no lo documenta) con ventanas de contexto de 32 a 64, si bien esta informacion no se detalla en la model card.

La relevancia de este modelo es limitada y de nicho: se trata de un finetune comunitario con cero descargas y cero likes en el momento de la consulta, sin documentacion tecnica publicada sobre datos de entrenamiento, evaluacion o rendimiento. Es util como ejemplo de pipeline de ajuste fino con Unsloth sobre un modelo Gemma 4 multimodal, pero no debe considerarse un modelo de referencia ni un artefacto validado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Gemma 4 (image-text-to-text), derivada de Gemma 4 E4B |
| Parametros totales | 7.996.156.490 (~8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el nombre del repo sugiere 32-64, sin confirmar) |
| Tipos de cuantizacion | El checkpoint publicado esta en 16 bits (merged-16bit); el modelo base era bnb-4bit; no se publican otras variantes |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 16,0 GB |
| Libreria | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`, una version del Gemma 4 E4B instructivo cuantizada a 4 bits con bitsandbytes y distribuida por Unsloth. Sobre esa base se ha realizado un ajuste fino supervisado con Unsloth y la libreria TRL, segun indica la model card. Posteriormente, el autor ha fusionado los adaptadores (merged) y ha exportado el resultado en 16 bits, lo que explica el tamano de 16 GB del repositorio para un modelo de ~8B parametros.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplicaron tecnicas de RLHF o DPO, ni sobre innovaciones tecnicas especificas del finetune. La model card es generica y se limita a declarar el modelo base, la licencia y el uso de Unsloth. El sufijo "32-64" y "atc" del nombre no se explican en la documentacion, por lo que no es posible confirmar si hacen referencia a longitudes de contexto, a un dominio (por ejemplo, control de trafico aereo, "air traffic control") o a otra convencion interna del autor.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo Gemma 4 E4B instructivo.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text): el modelo puede recibir imagenes junto con instrucciones textuales.
- Razonamiento y respuesta a instrucciones propias de un modelo instructivo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language` de la model card.
- Capacidades especiales (thinking mode, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado de asistentes multimodales: el modelo puede recibir una imagen y una pregunta en ingles y generar una descripcion o respuesta, lo que permite construir demos de vision-lenguaje con transformers sin salir del ecosistema Hugging Face.
- Experimentacion academica con finetuning: sirve como ejemplo reproducible de un pipeline Unsloth + TRL sobre un Gemma 4 cuantizado, util para investigadores que quieran replicar el flujo de ajuste y fusion de adaptadores.
- Clasificacion y extraccion de informacion de imagenes en ingles: tareas como lectura de documentos escaneados o descripcion de capturas, siempre que el dominio coincida con el del finetune (no documentado).
- Base para nuevos ajustes finos: al estar en 16 bits y en safetensors, puede recargarse como punto de partida para otros finetunes con menor riesgo de degradacion que partiendo de la version 4 bits.
- Evaluacion comparativa de finetunes comunitarios: util para medir el impacto de un ajuste fino sobre el modelo base en tareas concretas, dado que el checkpoint base es publico.
- Generacion de texto asistida por imagen en entornos de investigacion: por ejemplo, generacion de pies de foto o respuestas a preguntas visuales (VQA) en ingles, con la advertencia de que no hay evaluacion publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 16 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 20-24 GB para contexto moderado.
- VRAM estimada en cuantizacion 4 bits (si se recuantiza): en torno a 5-6 GB para los pesos, con margen adicional para activaciones.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 6000 Ada para inferencia en 16 bits sin recortes; RTX 4090 (24 GB) puede alojar el modelo en 16 bits con contexto limitado.
- GPU de consumo: cabe en RTX 4090 y, recuantizado a 4-8 bits, en GPUs de 8-12 GB como RTX 3060/4060 Ti o RTX 3080.
- Opciones de despliegue: transformers (soporte nativo), TGI (el tag `text-generation-inference` esta presente), vLLM (compatibilidad no confirmada para esta arquitectura), llama.cpp/Ollama (requiere conversion a GGUF, no publicada).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xl-24/gemma4-4b-atc-finetune-32-64-v5-merged-16bit | ~8B | no disponible | imagen-texto | apache-2.0 | Hugging Face (0 descargas) |
| unsloth/gemma-4-E4B-it-unsloth-bnb-4bit (base) | ~8B | no disponible | imagen-texto | apache-2.0 | Hugging Face |
| Gemma 4 E4B-it (original de Google) | ~8B | no disponible | imagen-texto | Gemma terms (no apache-2.0) | Hugging Face / Kaggle |
| Finetunes comunitarios de Gemma de ~8B | ~8B | variable | texto o multimodal | variable | Hugging Face |

La comparativa se limita al modelo base y al Gemma 4 original; no se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas. Notese que la licencia apache-2.0 declarada por el autor difiere de los terminos de uso de Gemma de Google, lo que conviene verificar.

## Limitaciones y advertencias

- Modelo practicamente sin validacion: cero descargas y cero likes en el momento de la consulta, sin benchmarks ni evaluacion publicada.
- Documentacion minima: la model card no detalla datos de entrenamiento, dominio, hiperparametros ni intencion del finetune; el significado de "atc" y "32-64" es desconocido.
- Riesgo de alucinacion: al ser un finetune sin evaluacion, no hay garantias sobre la fidelidad de las respuestas, especialmente en tareas multimodales.
- Sesgos: no documentados; hereda los sesgos del modelo base Gemma 4 y los del dataset de ajuste, que se desconoce.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Licencia: el autor declara apache-2.0, pero el modelo base Gemma de Google se distribuye bajo los terminos de uso de Gemma, que imponen restricciones adicionales; conviene revisar la compatibilidad antes de un uso comercial.
- Contexto: la longitud real de contexto no esta confirmada; el sufijo "32-64" del nombre no debe interpretarse como especificacion oficial.
- Produccion: no recomendado como modelo de produccion sin una evaluacion propia y sin confirmar la procedencia y calidad del dataset de ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xl-24/gemma4-4b-atc-finetune-32-64-v5-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
- Documentacion de Gemma: https://ai.google.dev/gemma
