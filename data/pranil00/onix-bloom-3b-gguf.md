# pranil00/ONIX-bloom-3b-GGUF

## Resumen

ONIX-bloom-3b-GGUF es una cuantizacion en formato GGUF (tipo Q5_K_M) del modelo base bigscience/bloom-3b, publicada por el usuario pranil00 bajo la etiqueta "ONIX Community". No se trata de un modelo entrenado desde cero ni de un fine-tuning con datos adicionales: es una conversion de pesos del checkpoint original de BLOOM-3B al formato GGUF para su uso con llama.cpp y Ollama, con un tamano de pesos de 2,10 GB.

El modelo subyacente, BLOOM-3B, es un transformer decoder-only de 3.000 millones de parametros desarrollado por BigScience, con contexto de 2.048 tokens y entrenado sobre el corpus ROOTS (multilingue, 46 idiomas naturales y 13 lenguajes de programacion). Esta version cuantizada reduce el peso del checkpoint original (aproximadamente 6 GB en fp16) a 2,10 GB, lo que permite ejecutarlo en hardware de consumo.

La relevancia de esta ficha es limitada: el repositorio tiene 0 descargas y 0 likes, fue creado en diciembre de 2026 y no incluye resultados de evaluacion, datos de entrenamiento propios ni documentacion tecnica mas alla de la conversion. Debe tratarse como un artefacto de cuantizacion de un modelo de 2022, no como un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (BLOOM, bigscience/bloom-3b) |
| Parametros totales | 3.000 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (modelo base BLOOM-3B) |
| Tipos de cuantizacion | Q5_K_M (unica publicada en este repositorio) |
| Idiomas soportados | no disponible en la model card (el modelo base BLOOM soporta 46 idiomas naturales y 13 lenguajes de programacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos de 2,10 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente al modelo base bigscience/bloom-3b: un transformer decoder-only con atencion causal, normalizacion LayerNorm en embeddings y capas, y positional embeddings de tipo ALiBi. BLOOM-3B fue entrenado por BigScience sobre el corpus ROOTS, un dataset multilingue de aproximadamente 350.000 millones de tokens en 46 idiomas naturales y 13 lenguajes de programacion, con un reparto que prioriza el ingles pero incluye una presencia significativa de castellano, frances, arabe y otros idiomas.

Esta publicacion concreta no aporta entrenamiento adicional ni fine-tuning: la model card indica unicamente una conversion de tensores verificada mediante llama.cpp, realizada en hardware Apple Silicon (Metal). No se documentan hiperparametros de cuantizacion, calibracion, ni pasos de RLHF o DPO. El unico dato tecnico verificable es el tamano del fichero GGUF resultante (2,10 GB) y el tipo de cuantizacion Q5_K_M.

## Capacidades

- Generacion de texto autoregresiva en 46 idiomas, incluido el castellano.
- Generacion de codigo en 13 lenguajes de programacion (herencia del corpus ROOTS).
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por el tamano de 3B parametros.
- Continuacion de texto y tareas de escritura creativa o resumen.
- No dispone de soporte nativo de tool calling ni function calling.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No dispone de capacidades de vision, audio ni multimodalidad.
- No esta optimizado para agentes ni razonamiento multi-paso.

## Casos de uso

- Prototipado local en hardware de consumo: con 2,10 GB de pesos Q5_K_M, el modelo cabe en GPUs con 4 GB de VRAM o incluso en CPU, lo que permite experimentar con generacion de texto sin infraestructura dedicada.
- Generacion de texto multilingue en entornos con recursos limitados: util para traduccion aproximada o redaccion en castellano, frances o arabe cuando no se dispone de GPUs de datacenter.
- Educacion e investigacion sobre cuantizacion: sirve como ejemplo practico de conversion de un checkpoint fp16 a GGUF Q5_K_M y de su ejecucion con llama.cpp u Ollama.
- Generacion de codigo asistida en local: puede autocompletar fragmentos en Python, Java o C para editores ligeros, aunque con calidad inferior a modelos especializados de codigo del mismo tamano.
- Filtrado y clasificacion de texto por lotes: al ser ligero, permite procesar grandes volumenes de documentos en CPU para tareas de etiquetado simple o deteccion de idioma.
- Base para fine-tuning posterior: el checkpoint GGUF no es directamente entrenable, pero el modelo base BLOOM-3B en fp16 puede servir de punto de partida para ajustes con LoRA en tareas especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con Q5_K_M (2,10 GB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060); tambien funciona en CPU con llama.cpp.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (ollama run pranil00/ONIX-bloom-3b-GGUF), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran del hardware y del backend (Metal, CUDA, CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ONIX-bloom-3b-GGUF (esta ficha) | 3B | 2.048 | Apache 2.0 | GGUF, 0 descargas |
| bigscience/bloom-3b | 3B | 2.048 | Apache 2.0 | Pesos fp16 en Hugging Face |
| bigscience/bloomz-3b | 3B | 2.048 | Apache 2.0 | Pesos fp16, ajustado para instrucciones |
| Qwen2.5-3B | 3B | 32.768 | Apache 2.0 | Multiples formatos, ampliamente usado |

La comparativa con Qwen2.5-3B es relevante porque ofrece el mismo orden de parametros con un contexto 16 veces mayor y un ecosistema de cuantizaciones mucho mas maduro. BLOOM-3B, en cambio, es un modelo de 2022 con contexto corto y sin ajuste por instrucciones en su version base.

## Limitaciones y advertencias

- El repositorio no documenta el proceso de cuantizacion mas alla de "verificado con llama.cpp"; no hay garantia de fidelidad numerica frente al checkpoint original.
- El modelo base BLOOM-3B no esta ajustado por instrucciones (no es instruct), por lo que respondera continuando texto en lugar de seguir ordenes de forma fiable.
- Riesgo elevado de alucinacion en tareas de conocimiento factual, acentuado por el tamano de 3B parametros.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Sesgos conocidos del corpus ROOTS: sobrerrepresentacion del ingles y de contenido web sin filtrar, con posibles sesgos de genero, religion y origen.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias ni soporte.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion por parte de la comunidad.
- No se recomienda su uso en produccion para tareas criticas sin una evaluacion propia previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-bloom-3b-GGUF
- Modelo base: https://huggingface.co/bigscience/bloom-3b
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
