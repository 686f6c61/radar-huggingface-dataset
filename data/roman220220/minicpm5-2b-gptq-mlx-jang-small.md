# roman220220/MiniCPM5-2B-gptq-mlx-jang-small

## Resumen

MiniCPM5-2B-gptq-mlx-jang-small es una version cuantizada del modelo base openbmb/MiniCPM5-2B de OpenBMB, publicada por los usuarios roman220220 e IPSupport LLC. Se trata de un modelo de generacion de texto de 2.000 millones de parametros con soporte opcional de modo de pensamiento (thinking), llamadas a herramientas (tool calls) y una ventana de contexto de 128.000 tokens, disenado para ejecutarse en local en equipos Apple con el framework MLX.

La relevancia de esta publicacion radica en la compresion: los pesos originales en BF16 ocupan 5,0 GB, mientras que esta variante aplicada con GPTQ (6 bits en atencion y 5 bits en MLP, grupo de 64) y cuantizacion de 4 bits en el embedding se reduce a un repositorio de 1,8 GB. Segun las mediciones del autor contra el modelo BF16, la cuantizacion apenas degrada la perplejidad entre un 0,8 % y un 1,1 % en wikitext-2, codigo Python y seis idiomas naturales.

El modelo hereda la licencia Apache 2.0 del original y esta pensado para casos de generacion de texto, uso de herramientas y despliegue conversacional en entornos locales de macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tipo transformer con soporte de thinking y tool use (arquitectura interna no detallada) |
| Parametros totales | 2.000 millones (segun nombre del modelo base) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | GPTQ 6 bits en atencion, GPTQ 5 bits en MLP (group size 64), embedding 4 bits, matriz de salida 6 bits |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo base en la informacion disponible mas alla de que soporta modo de pensamiento opcional y llamadas a herramientas, y de su ventana de contexto de 128.000 tokens. La conversion a MLX fue realizada por el autor del repositorio mediante el pipeline quant-ternary (https://github.com/rromenskyi/quant-ternary), aplicando GPTQ a 6 bits en atencion y 5 bits en el MLP con group size 64, y redondeo simple a 4 bits en el embedding y 6 bits en la matriz de salida; las escalas y sesgos se redondearon a BF16 antes de elegir los codigos para que GPTQ corrigiese tambien ese redondeo.

El conjunto de calibracion cubre 384 secuencias de 512 tokens (un cuarto de wikitext-2, un cuarto de codigo Python y la mitad de prompts y respuestas humanas del dataset Aya de CohereLabs en ingles, ruso, chino, japones y cinco idiomas europeos, formateado como chat). El autor verifico mlx-lm contra Transformers en los pesos BF16 (4096 tokens en fp32) obteniendo una KL de 1,4e-6. No constan datos sobre el corpus de entrenamiento original ni sobre tecnicas como RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional con ventana de 128.000 tokens.
- Modo de pensamiento opcional (desactivable con `enable_thinking: false`).
- Llamadas a herramientas (tool use / function calling), probadas con mlx-lm 0.32.2.
- Razonamiento aritmetico, generacion de codigo Python, SQL y JSON.
- Resumen de textos y diagnostico de logs en pruebas del autor.
- Soporte de dos idiomas declarados: ingles y chino; rendimiento debil en ruso y en reescritura polite de mensajes.

## Casos de uso

- Asistentes conversacionales locales en macOS: el modelo se sirve con `mlx_lm.server` exponiendo una API compatible con OpenAI, lo que permite integrarlo en clientes de chat sin salida a la nube.
- Automatizacion de agentes con tool use: la libreria mlx-lm gestiona llamadas a funciones, de modo que el modelo puede encadenar varias herramientas en una tarea (p. ej. consultar datos y redactar la respuesta).
- Generacion de codigo Python y SQL en entornos de desarrollo: probado en codigo de la biblioteca estandar y consultas SQL con un deterioro de perplejidad del 1,0 % respecto a BF16.
- Procesamiento de documentos largos: la ventana de 128K permite resumir informes o analizar logs extensos sin trocear en exceso.
- Generacion de JSON estructurado para pipelines de ingestao: util por su tamano reducido (1,8 GB) para ejecutarse en maquinas Apple con memoria unificada modesta.
- Prototipado de razonamiento con thinking: ideal para pruebas offline donde se necesita latencia baja y no se depende de una GPU Nvidia.
- Despliegue en portatiles Apple sin GPU dedicada: el formato MLX aprovecha los chips M1/M2/M3/M4.

## Benchmarks y rendimiento

Datos de perplejidad contra el modelo BF16 (20 x 512 tokens cada uno):

| Texto | PPL, BF16 | PPL, esta version | KL | Mismo token top |
|---|---|---|---|---|
| wikitext | 12,643 | 12,739 (+0,8 %) | 0,0157 | 92,7 % |
| codigo | 3,843 | 3,881 (+1,0 %) | 0,0268 | 94,5 % |
| seis idiomas | 23,438 | 23,691 (+1,1 %) | 0,0154 | 92,4 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica que la respuesta a 18 prompts coincidio mayoritariamente con BF16, con un fallo en una prueba de hechos, y que la velocidad en Mac no habia sido medida al publicar el repositorio.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,8-2 GB en carga cuantizada (tamano del repositorio 1,8 GB).
- Compatibilidad: formato MLX, pensado para Apple Silicon (M1, M2, M3, M4 con memoria unificada). No esta indicado en la informacion disponible para GPU Nvidia.
- Cabe en consumer hardware tipo MacBook con 8 GB de memoria unificada, aunque el autor no publica medidas de latencia.
- Despliegue: `mlx_lm.server` de mlx-lm (probado con 0.32.2), con parametros recomendados `--temp 1.0 --top-p 0.95 --top-k 40 --min-p 0.05`; no consta soporte directo de Ollama, vLLM ni TGI para este formato MLX.
- Existe una version GGUF alternativa del mismo autor: [MiniCPM5-2B-GGUF-jang-imatrix](https://huggingface.co/roman220220/MiniCPM5-2B-GGUF-jang-imatrix) para llama.cpp.
- Latencia y throughput: no medidos segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Tamano |
|---|---|---|---|---|---|
| MiniCPM5-2B-gptq-mlx-jang-small (este) | 2B | 128K | MLX safetensors | Apache 2.0 | 1,8 GB |
| MiniCPM5-2B-gptq-mlx-jang | 2B | 128K | MLX safetensors | Apache 2.0 | 2,3 GB |
| openbmb/MiniCPM5-2B (BF16) | 2B | 128K | safetensors | Apache 2.0 | 5,0 GB |
| MiniCPM5-2B-GGUF-jang-imatrix | 2B | 128K | GGUF | Apache 2.0 | no disponible |

Este build es la variante mas comprimida del trio MLX publicado por el mismo autor: sacrifica 0,5 GB frente a la version jang y 3,2 GB frente a BF16 con una perdida de perplejidad inferior al 1,2 %. La comparativa con modelos de otras familias de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma limitado: solo ingles y chino declarados; el autor senala debilidades en ruso y en reescritura polite de mensajes.
- Alucinacion: en la prueba rapida de 18 prompts cometio un error en una lista de cinco hechos; no se han publicado evaluaciones estandarizadas.
- La cuantizacion introduce una degradacion medible (hasta 1,1 % de perplejidad y 7,6 % de discrepancia en el top token en wikitext).
- Se recomienda usar top-k y min-p (40 y 0.05) porque sin ellos pueden aparecer palabras y simbolos sueltos, especialmente en idiomas debiles.
- Licencia Apache 2.0: uso comercial permitido, pero el autor declara el modelo "as is", sin garantias, y exime de responsabilidad por daños derivados de su uso.
- El repositorio no ha sido validado en benchmarks publicos; las mediciones son del autor y no han sido replicadas por terceros.
- Es un modelo de 2B parametros: no se debe esperar rendimiento de modelos frontier en razonamiento complejo o matematicas avanzadas.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/roman220220/MiniCPM5-2B-gptq-mlx-jang-small
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Variante MLX de mayor tamano: https://huggingface.co/roman220220/MiniCPM5-2B-gptq-mlx-jang
- Variante GGUF: https://huggingface.co/roman220220/MiniCPM5-2B-GGUF-jang-imatrix
- Pipeline de cuantizacion: https://github.com/rromenskyi/quant-ternary
- Dataset de calibracion Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Stack local del autor: https://www.ipsupport.us/llmtray/ y https://ipsupport-llc.github.io/ipsupport-code/
