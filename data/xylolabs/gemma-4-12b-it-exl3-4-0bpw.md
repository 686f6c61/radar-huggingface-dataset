# Xylolabs/gemma-4-12B-it-EXL3-4.0bpw

## Resumen

`Xylolabs/gemma-4-12B-it-EXL3-4.0bpw` es una cuantizacion EXL3 de 4 bits por peso (4.0 bpw) del modelo `google/gemma-4-12B-it`, publicada por Xylolabs. El artefacto esta pensado para ejecutarse con ExLlamaV3 (libreria `exllamav3`, formato `exl3`), y ofrece un checkpoint de 8,28 GB que reduce de forma sustancial la huella de memoria del modelo original de 12B parametros.

La cuantizacion no es uniforme: las capas de vision elegibles se mantienen a 6 bpw, mientras que el resto del modelo se comprime a 4.0 bpw. La evaluacion publicada cubre unicamente texto y reporta la divergencia KL y la coincidencia top-1 frente a la referencia BF16.

Es relevante para desarrolladores que quieran desplegar un modelo conversacional con capacidades de vision en GPUs de gama alta de consumo o en un unico acelerador profesional, sacrificando una parte medida de fidelidad numerica a cambio de menos de 8,3 GB de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de `gemma4_unified` (modelo base `google/gemma-4-12B-it`); detalles internos no disponibles |
| Parametros totales | 4.140.834.608 parametros segun metadatos del Hub (etiqueta nominal 12B del modelo base; discrepancia no explicada en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3, 4.0 bits por peso; capas de vision elegibles a 6 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, libreria `exllamav3`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo instructivo `google/gemma-4-12B-it`, identificado en la model card por el commit `43c9d014b2`. La arquitectura de origen corresponde a la familia `gemma4_unified`, con componentes multimodales (la model card menciona capas de vision que se conservan a 6 bpw). No se documentan en la informacion disponible el numero de capas, la dimension del modelo, el mecanismo de atencion ni la ventana de contexto.

No se aportan datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) ni sobre el proceso de cuantizacion mas alla del esquema de bits por peso. La evaluacion se realizo con ExLlamaV3 1.7.5 sobre 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas held-out, midiendo divergencia KL y coincidencia top-1 frente a BF16.

## Capacidades

- Generacion de texto conversacional en modo instructivo (`pipeline_tag: text-generation`, tag `conversational`).
- Capacidades multimodales de vision en el modelo base, parcialmente preservadas mediante capas de vision a 6 bpw; la evaluacion publicada cubre solo texto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Idiomas soportados no disponibles.
- No se documentan modos especiales (thinking, audio, decodificacion especulativa).

## Casos de uso

- Asistente conversacional local en una estacion de trabajo con GPU de gama alta de consumo: el checkpoint ocupa 8,28 GB, por lo que cabe en GPUs con 12-16 GB de VRAM junto con la cache KV.
- Servicio de chat de baja latencia con TabbyAPI: la model card proporciona el flujo de descarga y arranque (`hf download` y `./start.sh --model-name`), adecuado para exponer una API compatible con OpenAI.
- Analisis de imagenes en local: las capas de vision se mantienen a 6 bpw, lo que permite tareas de descripcion o extraccion de informacion de imagenes sin depender de servicios externos, siempre que el backend soporte el componente de vision.
- Evaluacion de calidad de cuantizacion: util como referencia para comparar el impacto de EXL3 4.0 bpw frente a BF16 (KL media de 0,551 y top-1 del 73,39% sobre las ventanas evaluadas).
- Prototipado de aplicaciones de IA generativa en entornos con presupuesto de memoria limitado, evitando la huella del modelo BF16 completo.
- Integracion en pipelines de generacion de texto por lotes con ExLlamaV3, donde la reduccion de pesos de 8,28 GB permite mayor concurrencia en un mismo acelerador.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de fidelidad de la cuantizacion frente a BF16, medidos con ExLlamaV3 1.7.5 sobre NVIDIA H200:

| Metrica | Valor |
|---|---|
| Tamano del archivo `model.safetensors` | 8,281879 GB |
| WikiText-2 KL (80 ventanas) | 0,543898 |
| Chat KL (40 ventanas) | 0,539123 |
| Held-out KL (40 ventanas) | 0,570440 |
| Media KL | 0,551154 |
| Coincidencia top-1 media | 73,3903% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,3 GB solo para pesos; hay que sumar cache KV, overhead del runtime y memoria para el procesador de vision (capas a 6 bpw). Con contexto corto cabe en 12 GB; con contextos largos se recomienda 16 GB o mas.
- GPU recomendadas: NVIDIA H200 (usada en la evaluacion), A100, H100. Para consumo, RTX 4090 (24 GB) o GPUs con 16 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM para contextos moderados.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI (soporte documentado). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. No se han publicado mediciones de velocidad, solo de divergencia KL y top-1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-EXL3-4.0bpw | 4,14 mil millones segun metadatos; etiqueta 12B | no disponible | KL media 0,551 vs BF16; top-1 73,39% | apache-2.0 | EXL3 / ExLlamaV3 / TabbyAPI |
| google/gemma-4-12B-it (BF16) | etiqueta 12B | no disponible | referencia BF16 | no disponible en esta informacion | Hugging Face |
| Otras cuantizaciones de gemma-4-12B-it | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida medible: coincidencia top-1 media del 73,39% frente a BF16, aproximadamente 1 de cada 4 tokens predice distinto el siguiente token.
- La evaluacion publicada solo cubre texto; el comportamiento de las capas de vision a 6 bpw no esta evaluado.
- No se documentan idiomas soportados; el rendimiento en castellano no esta verificado.
- La longitud de contexto es desconocida; no debe asumirse la del modelo base sin consultarla.
- Existe una discrepancia entre la etiqueta 12B del nombre y los 4.140.834.608 parametros de los metadatos del Hub, no explicada por el autor; conviene verificarla antes de planificar memoria.
- Riesgo de alucinacion comun a los modelos generativos; no se publican tasas de alucinacion.
- La licencia declarada es apache-2.0, pero la model card remite a `LICENSE` y `NOTICE`; deben revisarse antes de uso comercial, especialmente por la licencia original de Google del modelo base.
- Dependencia fuerte del runtime: el formato EXL3 requiere ExLlamaV3; no hay evidencia en la informacion de conversion a GGUF u otros formatos.
- La evaluacion se hizo en H200; el comportamiento en GPU de consumo con menor numerador de calculo y sin verificacion de exactitud numerica identica no esta documentado.
- El modelo es nuevo (publicado el 2027-01-01) y una cuantizacion de un tercero; no ha pasado validacion de la comunidad (0 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-EXL3-4.0bpw
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Commit del modelo base: https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b231474fa7212dbb48a762566c2b255d
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio de Xylolabs (usado en los enlaces de la model card): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Detalles de benchmark (referenciados en la model card, no incluidos): BENCHMARKS.md, accuracy-by-size.csv (rutas relativas al repositorio del modelo)
