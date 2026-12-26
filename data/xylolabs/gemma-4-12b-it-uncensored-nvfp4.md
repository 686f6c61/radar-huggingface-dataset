# Xylolabs/gemma-4-12B-it-Uncensored-NVFP4

## Resumen
`Xylolabs/gemma-4-12B-it-Uncensored-NVFP4` es una cuantizacion en NVFP4 (W4A16) del modelo multimodal `google/gemma-4-12B-it`, en su variante "uncensored" derivada de `hletrd/gemma-4-12B-it-Uncensored`. Xylolabs publica los pesos cuantizados a 4 bits para el motor de inferencia vLLM (etiqueta `modelopt_fp4`), manteniendo en BF16 las capas de vision, audio y los embeddings del tokenizador. El repositorio ocupa 8,3 GB frente a los 23,92 GB del modelo BF16 original, lo que reduce el requisito de memoria en un factor aproximado de 2,9x.

El interes practico de esta publicacion es servir como alternativa mas ligera a los pesos BF16 sin renunciar de forma apreciable a la calidad de generacion. La model card reporta una divergencia KL media de 0,765 sobre 159 ventanas de prueba (WikiText-2, chat y conjunto reservado) y una tasa de coincidencia top-1 del 69,18%; en la evaluacion de respuestas de chat, la perplejidad sube un 13,5% respecto al modelo BF16. El modelo conserva las capacidades multimodales (texto, imagen y audio) del Gemma 4 base y se distribuye bajo licencia Apache 2.0 con enlace a la licencia de Gemma 4.

Se publica el 23 de diciembre de 2026 y cuenta con 67 descargas en el momento de redactar esta ficha. Es relevante para desarrolladores que quieran desplegar un modelo de 12 B multimodal en una sola GPU con soporte nativo de FP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (family `gemma4_unified`, pipeline `any-to-any`) |
| Parametros totales | 12 B (por el identificador del modelo; recuento no disponible en la ficha) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (segun el comando de despliegue de la model card) |
| Tipos de cuantizacion | NVFP4 (pesos a 4 bits, activaciones en BF16, esquema W4A16); embeddings, vision y audio en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors (repo de 8,3 GB) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Gemma 4 de Google (familia `gemma4_unified`) con 12.000 millones de parametros, con soporte nativo para entrada de texto, imagen y audio, y salida de texto (pipeline `any-to-any`). Xylolabs aplica una cuantizacion post-entrenamiento mediante NVIDIA ModelOpt (`modelopt_fp4`): las matrices del modelo de lenguaje se redondean a NVFP4, mientras que las activaciones, los embeddings y las torres de vision y audio se mantienen en BF16 para preservar la calidad multimodal.

La variante "Uncensored" se obtiene a partir de `hletrd/gemma-4-12B-it-Uncensored`, una version abliterada del Gemma 4 instruct que elimina las direcciones de rechazo en el espacio de activaciones. Segun la model card del autor, la abliteracion reduce las respuestas de rechazo en HarmBench de 189/200 a 0/200 y mantiene 3/200 en Alpaca, con una divergencia KL de 0,0798 frente al modelo original. No se detalla el conjunto de datos de entrenamiento ni si la abliteracion empleo RLHF o DPO adicional; esa informacion no esta disponible. La cuantizacion se_valido con una prueba de precision sobre 80 ventanas de WikiText-2, 39 de chat y 40 reservadas, todas de 512 tokens.

## Capacidades
- Generacion de texto instructivo (modelo -it) con razonamiento de varios pasos.
- Entrada multimodal: texto, imagen y audio; salida textual.
- Capacidad "any-to-any" segun el pipeline declarado.
- Soporte de los mismos casos de uso que el Gemma 4 instruct base (codigo, matematicas, dialogo).
- Comportamiento "uncensored": respuestas sin rechazo en el 100% de HarmBench (0/200) tras la abliteracion.
- Cuantizacion NVFP4 orientada a vLLM con atencion compatible con FP4 en H200.
- No se documenta soporte explicito de function calling ni tool calling en la model card.

## Casos de uso
- Atencion al cliente multimodal: el modelo puede recibir capturas de imagen o transcripciones de audio junto con texto y responder con contexto de hasta 32.768 tokens.
- Despliegue en una sola GPU H200 o DGX Spark: los pesos de 8,25 GB caben holgadamente en la memoria disponible, permitiendo servir varios usuarios concurrentes en la misma instancia.
- Pipelines de moderacion inversos / investigacion de contenido sin sesgo de rechazo: la variante Uncensored se orienta a evaluaciones de seguridad, red teaming y analisis que el modelo base rehusaria responder.
- Pruebas de investigacion en interpretabilidad: el borrado de direcciones de rechazo permite estudiar el comportamiento de seguridad del modelo y sus limites.
- Relleno y resumen de documentos con apoyo visual: usado como motor multimodal en vLLM para procesar capturas, fotogramas o formulas en el contexto del documento.
- Generacion de codigo asistida: integrable en vLLM como backend de agentes, con la ventaja de memoria reducida frente al BF16.
- Prototipado en placas de consumo no triviales: 8,25 GB de pesos permiten cargar el modelo en GPUs con >=12 GB si se usa una via de despliegue compatible con NVFP4.

## Benchmarks y rendimiento
Resultados de la model card sobre divergencia KL y acuerdo top-1 frente al modelo BF16 Uncensored (80 ventanas WikiText-2, 39 de chat, 40 reservadas; 512 tokens por ventana):

| Quant | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 8,25 GB | 0,73101 | 0,63073 | 0,93298 | 0,76491 | 69,18 % | 7/7 |

Perplejidad en vLLM 0.35.0rc1.dev1031 sobre una DGX Spark (menor es mejor):

| Pesos | Tamano | Respuestas de chat | WikiText-2 | Texto reservado |
|---|---:|---:|---:|---:|
| Xylolabs NVFP4 | 8,25 GB | 1,222 (+13,5 %) | 12.486 (+26,3 %) | 8.045 (+5,0 %) |
| Uncensored BF16 | 23,92 GB | 1,077 | 9.883 | 7.663 |

Tasa de rechazo (medida sobre el modelo BF16 antes de cuantizar):

| Modelo | HarmBench | XSTest (prompts seguros) | Alpaca |
|---|---:|---:|---:|
| Original | 189/200 | 0/50 | 3/200 |
| Uncensored | 0/200 | 0/50 | 3/200 |

El autor indica que el archivo respondio correctamente 60 de 60 preguntas cortas, igual que el BF16. No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: ~8,3 GB solo para pesos; con KV cache, activaciones y overhead de vLLM se recomienda reservar al menos 14-16 GB para contexto 32k con lotes pequenos.
- GPU de referencia: el autor valida el despliegue en una NVIDIA H200 y en una NVIDIA DGX Spark (GPU GB10 de clase workstation).
- Compatibilidad: solo vLLM (segun la model card) con el flag `--quantization modelopt_fp4`; no se documenta soporte de llama.cpp, Ollama ni TGI para este formato NVFP4.
- Comando de arranque: `vllm serve Xylolabs/gemma-4-12B-it-Uncensored-NVFP4 --quantization modelopt_fp4 --max-model-len 32768 --max-num-batched-tokens 4096`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Cabe en tarjetas consumer de gama alta (RTX 4090, RTX 5090) si el soporte de NVFP4 en vLLM funciona sobre esas arquitecturas; no esta verificado en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tamano | Notas |
|---|---:|---:|---|---:|---|
| Xylolabs gemma-4-12B-it-Uncensored-NVFP4 | 12 B | 32.768 | Apache 2.0 | 8,25 GB | Cuantizado NVFP4 W4A16, Uncensored, multimodal |
| hletrd/gemma-4-12B-it-Uncensored | 12 B | 32.768 | Apache 2.0 | 23,92 GB | BF16, Uncensored, referencia de calidad |
| google/gemma-4-12B-it | 12 B | 32.768 | Licencia Gemma 4 | no disponible | Modelo base original, refusals altos |

La comparativa frente a otros modelos de 12 B o alternativas NVFP4 de terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- La abliteracion elimina las barreras de rechazo del modelo base (HarmBench 0/200). No debe desplegarse en aplicaciones de cara al publico sin filtros de seguridad externos.
- Los benchmarks de rechazo se midieron sobre el modelo BF16, no sobre el archivo NVFP4; el autor no ha repetido esa evaluacion tras cuantizar.
- La cuantizacion W4A16 introduce una perdida medible: top-1 del 69,18% respecto al BF16 y aumento de la perplejidad en chat del 13,5%. En tareas sensibles a respuestas exactas conviene validar el BF16.
- Contexto maximo configurado a 32.768 tokens mediante el flag de vLLM; no se especifica contexto nativo mayor en la model card.
- Solo se documenta compatibilidad con vLLM 0.35.0 en hardware de clase H200; el soporte en otras GPU o versiones no esta garantizado.
- Los idiomas soportados no estan disponibles en la informacion proporcionada; la ficha original del modelo no detalla cobertura linguistica.
- Licencia: Apache 2.0 con enlace a la licencia de Gemma 4; conviene revisar las restricciones adicionales de la licencia de Gemma antes de uso comercial.
- No hay datos publicados de sesgo, alucinacion o comportamiento toxico en la informacion proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-Uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Modelo BF16 Uncensored: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Benchmark detallado: https://huggingface.co/Xylolabs/gemma-4-12B-it-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/gemma-4-12B-it-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio asociado (dependencia del README): https://github.com/XylolabsInc/tensix-bfp-gptq
