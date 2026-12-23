# UmarHussain86/gemma-3-270m-it-squad-GGUF

## Resumen

`UmarHussain86/gemma-3-270m-it-squad-GGUF` es un ajuste fino (fine-tuning) del modelo Google Gemma 3 270M IT, realizado por el usuario UmarHussain86 mediante LoRA y SFT con Unsloth sobre el dataset Stanford Question Answering Dataset (SQuAD). El objetivo declarado es mejorar la respuesta extractiva a preguntas, el seguimiento de instrucciones y la generacion de respuestas concisas y ancladas al contexto.

El modelo se distribuye unicamente en formato GGUF (cuantizacion Q8_0), lo que permite ejecutarlo con llama.cpp y Ollama en hardware muy modesto. Con 268.098.176 parametros (aproximadamente 270 millones), es un modelo de texto de tipo `gemma3_text` orientado a generacion de texto conversacional en ingles.

Su relevancia practica es limitada pero concreta: sirve como ejemplo reproducible de fine-tuning ligero (2.000 ejemplos, 500 pasos, una Tesla T4) y como modelo de juguete para probar pipelines de QA extractiva en local. No se ha publicado evaluacion cuantitativa frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer, segun tag del Hub); detalles internos no disponibles |
| Parametros totales | 268.098.176 (aproximadamente 270M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | ingles (`en` en la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (`gemma-3-270m-it.Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-270m-it`, un modelo de texto de la familia Gemma 3 de Google con 268 millones de parametros. La model card no detalla la arquitectura interna (numero de capas, dimensiones, mecanismos de atencion) ni el contexto maximo, por lo que esos datos figuran como no disponibles.

El ajuste se realizo con LoRA y Supervised Fine-Tuning sobre `rajpurkar/squad`, con 2.000 ejemplos de entrenamiento, batch size 4, 500 pasos, learning rate 5e-5, 25 pasos de warmup y cuantizacion Q8_0, en una NVIDIA Tesla T4 dentro de Google Colab. El proceso se ejecuto con Unsloth y la conversion a GGUF tambien se hizo con Unsloth. La model card indica que el comportamiento del token BOS se ajusto para compatibilidad con GGUF. No se menciona RLHF, DPO ni datos adicionales fuera de SQuAD.

## Capacidades

- Generacion de texto en ingles con estilo conversacional (tag `conversational`).
- Respuesta extractiva a preguntas sobre un contexto proporcionado, orientada por el ajuste con SQuAD.
- Seguimiento de instrucciones basicas y respuestas concisas ancladas al contexto, segun el objetivo declarado del autor.
- Compatibilidad con llama.cpp y Ollama mediante el archivo GGUF y el Modelfile incluido.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento, vision ni audio.
- Capacidades multilingues no documentadas; solo se declara ingles.

## Casos de uso

- Extraccion de respuestas en documentos: dado un parrafo y una pregunta, el modelo devuelve un fragmento conciso del contexto; es el escenario para el que fue ajustado con SQuAD.
- Prototipado de sistemas de QA en local: permite validar un pipeline de pregunta-respuesta con llama.cpp u Ollama antes de escalar a un modelo mayor, con un unico archivo Q8_0 de aproximadamente 0,3 GB.
- Educacion y demos de fine-tuning: sirve como ejemplo reproducible de LoRA + SFT con Unsloth en una GPU T4, documentado paso a paso en la model card.
- Clasificacion o extraccion de campos en formularios: al estar ajustado a respuestas cortas y ancladas, puede emplearse para extraer valores concretos de texto estructurado, siempre con validacion posterior.
- Asistente de lectura de articulos cortos: integrado en una aplicacion que pase el texto como contexto, responde preguntas factuales sobre ese texto en ingles.
- Pruebas de despliegue en entornos con recursos minimos: por su tamano, cabe en CPU y en GPUs de gama baja, lo que permite testear infraestructura de inferencia (llama.cpp, Ollama) sin coste elevado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion cuantitativa frente al modelo original sobre el conjunto de validacion de SQuAD esta pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB con Q8_0 (el repositorio ocupa 0,3 GB); el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el propio autor lo entreno en una NVIDIA Tesla T4.
- Cabe en GPU consumer: si, en practicamente todas (RTX 3060, RTX 4090, incluso GPUs integradas con suficiente memoria compartida).
- Tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli -hf UmarHussain86/gemma-3-270m-it-squad-GGUF --jinja`), Ollama (Modelfile incluido) y endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UmarHussain86/gemma-3-270m-it-squad-GGUF | 268M | no disponible | LoRA/SFT sobre SQuAD | no disponible | GGUF, Hub |
| google/gemma-3-270m-it (base) | 268M | no disponible | instructivo oficial | no disponible en esta ficha | Hub (safetensors y GGUF) |
| Otros modelos de ~270M ajustados a QA | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos verificados de alternativas equivalentes en la informacion proporcionada. Frente al base, la diferencia es el ajuste con 2.000 ejemplos de SQuAD y la distribucion en GGUF Q8_0; no hay datos de rendimiento que cuantifiquen la mejora.

## Limitaciones y advertencias

- No hay evaluacion publicada: no existe evidencia cuantitativa de que el fine-tuning mejore al modelo base en SQuAD ni en otros conjuntos.
- Entrenamiento muy pequeno (2.000 ejemplos, 500 pasos): riesgo alto de sobreajuste al formato de SQuAD y de degradacion de capacidades generales del modelo base.
- Solo ingles declarado; no se garantiza comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion propio de un modelo de 270M, agravado por el ajuste a respuestas extractivas: puede inventar fragmentos que no estan en el contexto.
- Licencia no disponible: antes de uso comercial debe verificarse la licencia del modelo base `google/gemma-3-270m-it` y los terminos aplicables al ajuste.
- Unica cuantizacion publicada (Q8_0); no hay versiones Q4, Q5 u otras para reducir aun mas el consumo.
- El ajuste del token BOS para GGUF puede provocar diferencias de comportamiento respecto al modelo original en algunos entornos.
- Contexto maximo no documentado: no debe asumirse una ventana larga.
- Repositorio con 455 descargas y 0 likes: no hay senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/UmarHussain86/gemma-3-270m-it-squad-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset SQuAD: https://huggingface.co/datasets/rajpurkar/squad
- Unsloth (repositorio): https://github.com/unslothai/unsloth
