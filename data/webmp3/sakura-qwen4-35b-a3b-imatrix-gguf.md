# webmp3/Sakura-Qwen4-35B-A3B-imatrix-GGUF

## Resumen

Sakura-Qwen4-35B-A3B-imatrix-GGUF es una cuantizacion comunitaria en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario webmp3 bajo licencia Apache 2.0. No se trata de un modelo original, sino de una conversion a precisiones reducidas (Q2_K, Q3_K_M, Q4_K_M y Q5_K_M) generada con una matriz de importancia (imatrix) para preservar la calidad en las capas mas sensibles. El modelo base es un transformer de tipo MoE con 35B parametros totales y 3B activos por token, al que se anaden una tabla de embeddings n-gram por capa de 20B parametros y un modulo MTP (multi-token prediction) de 2B, ademas de soporte de entrada visual.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 35B con solo 3B parametros activos en hardware de consumo, gracias a una estrategia poco habitual: la tabla n-gram `per_layer_token_embd` (11,5-15,4 GB segun cuantizacion) no se carga en VRAM ni en RAM, sino que llama.cpp la lee bajo demanda desde disco mediante mapeo de memoria. Esto reduce el peso que debe residir en la GPU a 13,3-25,3 GB, haciendo viable el modelo en tarjetas de 16, 24 o 32 GB.

El repo ocupa 132,1 GB e incluye los cuatro ficheros GGUF, el proyector visual `mmproj` en F16 y el fichero `.dat` de la matriz de importancia. La cuantizacion se realizo a partir del GGUF BF16 de unsloth, no directamente de los pesos originales de Qwen. El autor advierte de que solo se probo la generacion de texto con Q4_K_M en llama.cpp b12973 y que no se midieron perplejidad, divergencia KL ni benchmarks sobre estos ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4_moe` (identificador GGUF `qwen4exp`), transformer MoE con tabla n-gram por capa y modulo MTP |
| Parametros totales | 56.376.690.560 (56,4B, incluyendo 35B del MoE, 20B de la tabla n-gram y 2B del MTP) |
| Parametros activos | 3B (por token en el MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 8192`, pero no se especifica el maximo) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M; proyector visual en F16; tabla n-gram en formato legacy (p. ej. Q4_0 dentro de Q3_K_M) |
| Idiomas soportados | en, zh (segun los tags de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors solo como referencia del modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token. Sobre esa arquitectura, el modelo incorpora dos componentes adicionales que condicionan tanto el tamano como el despliegue: una tabla de embeddings n-gram por capa (`per_layer_token_embd`) de 20B parametros, con filas de 128 valores, y un modulo de prediccion multi-token (MTP) de 2B. La tabla n-gram no encaja en los formatos K-quant habituales porque sus filas de 128 valores no son compatibles, por lo que llama.cpp la almacena en un formato legacy (Q4_0 en el caso de Q3_K_M) y la lee bajo demanda desde disco en lugar de cargarla en memoria. Esto explica que los ficheros GGUF sean mas grandes que los de un modelo denso de 35B: la tabla sola ocupa entre 11,5 y 15,4 GB.

La cuantizacion se genero con matriz de importancia (imatrix) a partir del GGUF BF16 de `unsloth/Qwen4-35B-A3B-GGUF` (commit `3ef64303abd0e81681d257437fc35d1ab0d49519`), que a su vez deriva del modelo original en el commit `849378c8db0d4537b7c6731738147378729d8920`. El autor no documenta el proceso de calibracion de la imatrix ni el dataset usado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo base, ya que la model card de esta cuantizacion no lo detalla. La innovacion tecnica destacable es la lectura bajo demanda de la tabla n-gram desde SSD mediante `--lazy-mode auto` (por defecto para tensores de mas de 4 GiB), que permite mantener el resto de pesos en la GPU con `-ngl 99`.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational` del repo.
- Razonamiento y respuesta a instrucciones, heredados del modelo base Qwen4-35B-A3B.
- Entrada de imagenes mediante el proyector visual `mmproj-Sakura-Qwen4-35B-A3B-F16.gguf`, aunque el autor indica que la entrada de imagen no se probo en esta release.
- Soporte multilingue limitado a ingles y chino segun los metadatos de la model card.
- Prediccion multi-token (MTP) integrada en la arquitectura del modelo base, que puede aprovecharse para decodificacion especulativa si el runtime lo soporta.
- Compatibilidad con la API OpenAI de llama-server (`/v1`), lo que facilita su integracion en pipelines existentes.
- No se documentan capacidades de tool calling, function calling ni razonamiento agente multi-paso en la informacion disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 24 GB: con Q4_K_M (36,1 GB de fichero, 21,7 GB en GPU) cabe en una RTX 4090 o A10G dejando 3,8 GiB para contexto y buffers, segun la tabla del autor. Util para prototipado de asistentes conversacionales sin depender de la nube.
- Servidor de chat interno con llama-server: el comando `llama-server -hf webmp3/Sakura-Qwen4-35B-A3B-imatrix-GGUF:Q4_K_M -c 8192 --port 8080` levanta una interfaz web y una API compatible con OpenAI, adecuada para equipos que quieran un endpoint privado de generacion de texto.
- Procesamiento de documentos en ingles y chino: el modelo soporta ambos idiomas, por lo que puede emplearse en resumen y extraccion de informacion de corpus bilingues, siempre que el contexto de 8K sea suficiente.
- Analisis de imagenes en local: combinando cualquier cuantizacion con el `mmproj` F16 mediante `llama-mtmd-cli`, se puede describir o consultar imagenes, aunque el autor no haya validado esta ruta.
- Experimentacion con arquitecturas MoE en hardware de consumo: la lectura bajo demanda de la tabla n-gram desde NVMe permite estudiar el comportamiento de un MoE de 35B/3B activos en tarjetas de 16 GB (Q2_K) sin necesidad de servidores multi-GPU.
- Evaluacion comparativa de cuantizaciones: los cuatro niveles (Q2_K a Q5_K_M) permiten medir el impacto de la precision en tareas concretas antes de fijar una configuracion de produccion.
- Integracion en LM Studio u Ollama para pruebas de usuario final: el autor documenta la busqueda del repo en la pestana Discover de LM Studio y el comando `ollama run hf.co/webmp3/...`, aunque advierte de que no los ha probado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para estos ficheros cuantizados. La model card incluye una imagen con los resultados del modelo original Qwen/Qwen4-35B-A3B en precision completa, pero el autor indica explicitamente que no se midieron sobre las cuantizaciones. Tampoco se reportan perplejidad, divergencia KL ni puntuaciones de calidad. El unico dato de verificacion es que Q4_K_M genero texto coherente una vez en llama.cpp b12973.

## Requisitos de hardware

- VRAM estimada para inferencia (segun la tabla del autor, con al menos 2 GiB libres para contexto y buffers):
  - Q2_K: 13,3 GB en GPU, tarjeta minima de 16 GB, 3,6 GiB restantes.
  - Q3_K_M: 17,2 GB en GPU, tarjeta minima de 24 GB, 8,0 GiB restantes.
  - Q4_K_M: 21,7 GB en GPU, tarjeta minima de 24 GB, 3,8 GiB restantes.
  - Q5_K_M: 25,3 GB en GPU, tarjeta minima de 32 GB, 8,4 GiB restantes.
- Componentes que no van a la GPU: la tabla n-gram (11,5-15,4 GB) se lee desde SSD y el token embedding (0,2-0,3 GB) permanece en RAM.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M, A10G (24 GB) para Q3_K_M o Q4_K_M, A100 40 GB o H100 para Q5_K_M con contexto amplio, y tarjetas de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) para Q2_K.
- Cabe en GPU de consumo: si, en RTX 4090 con Q4_K_M y en GPUs de 16 GB con Q2_K. El autor advierte de que la tabla no se probo en hardware real y que el rendimiento depende de la velocidad del SSD NVMe.
- Opciones de despliegue: llama.cpp (b12973 o superior, requerido para la arquitectura `qwen4_moe`), llama-server con API OpenAI, llama-mtmd-cli para vision, LM Studio y Ollama con versiones cuyo llama.cpp soporte la arquitectura. No se mencionan vLLM ni TGI.
- Alternativa para tarjetas mas pequenas: `--n-cpu-moe N` mantiene los expertos de N capas en RAM del sistema, a costa de velocidad; el autor no lo ha probado.
- Latencia y throughput: no disponibles. No se midio la velocidad de lectura de la tabla desde SSD ni el rendimiento de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Sakura-Qwen4-35B-A3B (esta ficha) | 56,4B (35B MoE + 20B n-gram + 2B MTP) | 3B | no disponible | Apache 2.0 | GGUF (Q2_K a Q5_K_M) | Cuantizacion comunitaria con lectura de tabla n-gram desde disco |
| Qwen/Qwen4-35B-A3B | 35B MoE (+ n-gram y MTP) | 3B | no disponible | Apache 2.0 | safetensors / BF16 GGUF | Modelo original; benchmarks publicados en su model card |
| unsloth/Qwen4-35B-A3B-GGUF | 35B MoE | 3B | no disponible | Apache 2.0 | GGUF BF16 y Q8_0 | Fuente de la cuantizacion Sakura |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Cuantizacion no oficial: el autor declara que es un trabajo comunitario independiente y no una release de los autores originales de Qwen.
- Sin metricas de calidad: no se midieron perplejidad, KL divergence ni benchmarks sobre los ficheros; solo se verifico que Q4_K_M genero texto coherente una vez.
- Vision no validada: el proyector `mmproj` se copia sin cambios de unsloth y el autor indica que la entrada de imagen no se probo en esta release.
- Dependencia de version de llama.cpp: requiere b12973 o superior para soportar la arquitectura `qwen4_moe`; versiones antiguas o runtimes alternativos pueden no cargar el modelo.
- Dependencia de SSD: la tabla n-gram se lee bajo demanda desde disco, por lo que un NVMe lento degradara la latencia; el autor no midio este efecto.
- Idiomas limitados: solo ingles y chino segun los metadatos; no se garantiza un rendimiento adecuado en castellano.
- Contexto no especificado: no se documenta la longitud maxima de contexto del modelo base ni como se comporta con la tabla n-gram leida desde disco.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion para esta cuantizacion; se aplican los riesgos habituales de los modelos generativos.
- Sesgos: no disponibles; no se documenta ninguna evaluacion de sesgo en la model card.
- Licencia Apache 2.0 permite uso comercial, pero el autor recomienda mantener la atribucion a los autores originales.
- LM Studio y Ollama no probados por el autor; su funcionamiento depende de que la version incluya un llama.cpp compatible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Qwen4-35B-A3B-imatrix-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model card del modelo base en el commit de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/849378c8db0d4537b7c6731738147378729d8920/README.md
- GGUF BF16 de origen (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Commit del GGUF de origen: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3ef64303abd0e81681d257437fc35d1ab0d49519
- llama.cpp (runtime requerido, b12973 o superior): https://github.com/ggml-org/llama.cpp
