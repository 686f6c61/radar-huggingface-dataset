# Xylolabs/Nanbeige4.3-3B-MLX-3bit

## Resumen

Nanbeige4.3-3B-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo base Nanbeige4.3-3B, publicada por Xylolabs. El objetivo de esta version es reducir el peso del modelo a unos 2,36 GB para permitir su ejecucion en hardware Apple Silicon mediante la libreria `mlx-lm`, manteniendo un nivel de fidelidad medible frente al modelo original en BF16.

La cuantizacion se ha realizado con un metodo OBS (Optimal Brain Surgeon) de dos bucles conjuntos, segun indica el autor, y se distribuye en un unico fichero `model.safetensors` con pesos de 3 bits. El modelo base pertenece a la familia Nanbeige 4.3, con 3.000 millones de parametros nominales segun su identificador, orientado a generacion de texto y conversacion.

Su relevancia practica es acotada: se trata de una variante de cuantizacion agresiva (3 bits) con degradacion notable de calidad frente a las versiones de 4, 6 y 8 bits del mismo autor, pero con el menor tamano de fichero de la familia. Es util para entornos con memoria muy limitada en los que se prioriza el encaje del modelo sobre la precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, detalle no especificado en la informacion disponible) |
| Parametros totales | 3B (segun el identificador del modelo base; recuento no verificado) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (MLX, OBS de dos bucles conjuntos); el autor ofrece tambien 4, 6 y 8 bits, GGUF y NVFP4 en repositorios separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), fichero unico de 2.355.158.232 bytes |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Nanbeige4.3-3B ni su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo unico documentado es que el modelo base se distribuye bajo licencia Apache 2.0 y que esta variante es una conversion a MLX con cuantizacion a 3 bits.

El proceso de cuantizacion empleado es OBS (Optimal Brain Surgeon) con dos bucles conjuntos, aplicado por Xylolabs sobre la revision `2840e39d` del modelo base. El autor publica metricas de fidelidad frente a BF16 medidas en una NVIDIA H200 con MLX CUDA (`mlx 0.32.5`, `mlx-lm`) sobre WikiText-2, conversacion y texto reservado. Para esta build de 3 bits: KL en WikiText-2 de 0,299767 con top-1 del 78,58 %, KL en chat de 0,166858 con top-1 del 83,90 %, KL en texto reservado de 0,289334 con top-1 del 78,40 %, y KL medio de 0,251986. En la bateria de respuestas acierta 24/33 + 6/7.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Plantilla de chat aplicable mediante `tokenizer.apply_chat_template`.
- Ejecucion en Apple Silicon a traves de `mlx-lm`, con carga directa del repositorio.
- Soporte de `trust_remote_code` requerido para cargar el modelo (codigo personalizado).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, vision, audio o modo de razonamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado local en Mac: cargar el modelo con `mlx-lm` en un portatil Apple Silicon para probar flujos conversacionales sin depender de la nube, aprovechando que el fichero de pesos ocupa 2,36 GB.
- Asistentes conversacionales con requisitos de memoria muy estrictos: el modelo cabe en equipos con poca memoria unificada, a costa de una fidelidad menor frente a BF16 (top-1 del 83,90 % en chat).
- Evaluacion comparativa de cuantizaciones: usar esta build junto a las versiones de 4, 6 y 8 bits del mismo autor para medir el compromiso entre tamano (2,36 GB frente a 2,49, 3,39 y 4,40 GB) y calidad (KL medio de 0,252 frente a 0,163, 0,023 y 0,006).
- Generacion de texto offline en entornos sin GPU dedicada: al ser un formato MLX, se ejecuta en el chip de Apple sin necesidad de CUDA.
- Pruebas de investigacion sobre cuantizacion OBS: el autor publica metricas detalladas por conjunto de evaluacion y checksums SHA-256, lo que facilita reproducir la comparacion.
- Integracion en aplicaciones de escritorio para macOS: el formato safetensors de MLX se integra de forma nativa con el stack de Apple, evitando conversiones adicionales.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a BF16 (no benchmarks estandar como MMLU o HumanEval) medidas en NVIDIA H200 con MLX CUDA (`mlx 0.32.5`, `mlx-lm`):

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,40 GB | 0,008645 | 97,07 % | 0,002017 | 97,74 % | 0,006929 | 97,12 % | 0,005864 | 25/33 + 6/7 |
| MLX 6-bit | 3,39 GB | 0,027166 | 94,32 % | 0,012319 | 96,18 % | 0,030699 | 93,68 % | 0,023394 | 24/33 + 5/7 |
| MLX 4-bit | 2,49 GB | 0,178019 | 84,17 % | 0,106447 | 87,32 % | 0,204412 | 82,04 % | 0,162959 | 26/33 + 6/7 |
| MLX 3-bit (esta build) | 2,36 GB | 0,299767 | 78,58 % | 0,166858 | 83,90 % | 0,289334 | 78,40 % | 0,251986 | 24/33 + 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el fichero de pesos ocupa 2,36 GB; con overhead de ejecucion y cache KV, el modelo se situa en torno a 3 GB de memoria unificada, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no se especifican; el formato MLX esta orientado a Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). Las metricas del autor se midieron en una NVIDIA H200 con MLX CUDA, lo que indica compatibilidad con CUDA a traves de MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 8 GB de memoria unificada; en GPU NVIDIA de consumo no hay datos oficiales de compatibilidad.
- Opciones de despliegue: `mlx-lm` (libreria declarada en el repositorio). El autor ofrece formatos alternativos GGUF (para llama.cpp y derivados) y NVFP4 en repositorios separados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Nanbeige4.3-3B MLX 3-bit | 3B (nominal) | no disponible | MLX safetensors | Apache 2.0 | 2,36 GB, KL medio 0,252 |
| Xylolabs Nanbeige4.3-3B MLX 4-bit | 3B (nominal) | no disponible | MLX safetensors | Apache 2.0 | 2,49 GB, KL medio 0,163 |
| Xylolabs Nanbeige4.3-3B MLX 6-bit | 3B (nominal) | no disponible | MLX safetensors | Apache 2.0 | 3,39 GB, KL medio 0,023 |
| Xylolabs Nanbeige4.3-3B MLX 8-bit | 3B (nominal) | no disponible | MLX safetensors | Apache 2.0 | 4,40 GB, KL medio 0,006 |
| Nanbeige/Nanbeige4.3-3B (base) | 3B (nominal) | no disponible | safetensors | Apache 2.0 | Referencia en BF16 |

No se dispone de datos para comparar con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la calidad de forma apreciable: top-1 de 78,58 % en WikiText-2 y 78,40 % en texto reservado, frente a 97,07 % y 97,12 % de la version de 8 bits. No es recomendable para tareas que exijan alta fidelidad.
- El KL medio de 0,252 es aproximadamente 43 veces mayor que el de la build de 8 bits, lo que indica una divergencia significativa respecto al modelo original.
- Riesgo de alucinacion: no hay evaluaciones de factualidad en la informacion disponible; la degradacion por cuantizacion agrava este riesgo.
- Idiomas soportados y longitud de contexto no documentados; no se puede garantizar un comportamiento multilingue ni de contexto largo.
- Requiere `trust_remote_code=True` por el uso de codigo personalizado, lo que implica ejecutar codigo del repositorio y debe revisarse antes de su uso en produccion.
- Licencia Apache 2.0: permite uso comercial, pero se deben respetar los ficheros LICENSE y NOTICE del repositorio, que indican modificaciones sobre el modelo base.
- El recuento de parametros no esta verificado por la plataforma; no se deben inferir requisitos de memoria a partir del identificador del modelo.
- El modelo esta orientado al ecosistema MLX; su uso fuera de Apple Silicon o CUDA con MLX requiere conversion previa (por ejemplo, a GGUF).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-3bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revision upstream: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Variante GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
