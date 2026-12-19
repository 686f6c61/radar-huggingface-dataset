# webmp3/Sakura-Muse-Glimmer-1.5-30B-GGUF

## Resumen

Sakura-Muse-Glimmer-1.5-30B-GGUF es una cuantizacion comunitaria e independiente del modelo Muse-Glimmer-1.5-30B en formato GGUF, publicada por el usuario webmp3. No se trata de un lanzamiento oficial del autor original: el trabajo consiste en una recuantizacion (requantization) del fichero BF16 GGUF de 55,7 GB publicado en ggml-org/Muse-Glimmer-1.5-30B-GGUF, del que se deriva una unica variante Q2_K de 10,7 GB, un 81 % mas pequena que el original.

El modelo base emplea la arquitectura `muse-glimmer`, con 27.854.794.240 parametros segun los metadatos del Hub, y esta orientado a uso conversacional en ingles y chino bajo licencia Apache 2.0. El repositorio incluye ademas el proyector de vision del repositorio original (`mmproj-Muse-Glimmer-1.5-30B-BF16.gguf`, 3,9 GB), copiado sin cambios, aunque el autor advierte de que la entrada de imagenes no ha sido probada en esta release.

Su relevancia practica es acotada pero concreta: permite ejecutar un modelo de casi 28.000 millones de parametros en equipos con recursos moderados gracias a la cuantizacion Q2_K, a costa de una perdida de calidad no medida ni documentada. No se publican benchmarks, perplexity ni puntuaciones de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse-glimmer` (transformer; detalles internos no disponibles) |
| Parametros totales | 27.854.794.240 (aproximadamente 27,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card (el ejemplo de servidor usa `-c 8192`) |
| Tipos de cuantizacion | Q2_K (unica variante publicada en esta release) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (mas proyector de vision `mmproj` en BF16) |

## Arquitectura y entrenamiento

La arquitectura declarada es `muse-glimmer`, implementada en llama.cpp y por tanto soportada por las builds recientes de esa libreria. La model card no aporta detalles sobre el diseno interno (atencion, capas, normalizacion), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica especifica del modelo base.

El proceso de esta release es una recuantizacion directa desde un GGUF BF16 ya existente, no una conversion desde el checkpoint safetensors original. El autor indica explicitamente que no se ejecuto calibracion con matriz de importancia (importance-matrix calibration). La distribucion real de tipos de tensor en el fichero Q2_K es heterogenea: 313 tensores en F32, 261 en Q2_K, 104 en Q3_K, 52 en Q4_K y 1 en Q6_K, porque llama.cpp mantiene algunos tensores (por ejemplo, pesos de normalizacion) en mayor precision. El fichero se valido cargandolo con llama.cpp (build `b13335-c873d177e`) y generando texto una vez, con verificacion de estructura GGUF correcta y de procedencia del fichero fuente.

## Capacidades

- Generacion de texto conversacional en ingles y chino, segun los idiomas declarados.
- Entrada de imagenes mediante el proyector de vision incluido (`mmproj-Muse-Glimmer-1.5-30B-BF16.gguf`), aunque el autor advierte de que no ha probado la entrada de imagenes en esta release.
- Compatibilidad con endpoints OpenAI (`/v1`) a traves de llama-server.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito o etiquetas think: no disponible en la informacion proporcionada.
- Capacidades de codigo, matematicas o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en equipos con VRAM limitada: el fichero Q2_K de 10,7 GB permite cargar un modelo de casi 28.000 millones de parametros en GPUs de 12-16 GB o incluso en CPU con RAM suficiente, algo inviable con el BF16 original de 55,7 GB. Es el caso de uso principal de esta release.
- Chat conversacional en ingles y chino mediante llama-server: el ejemplo documentado (`llama-server -hf webmp3/Sakura-Muse-Glimmer-1.5-30B-GGUF:Q2_K -c 8192 --port 8080`) expone una interfaz web y una API compatible con OpenAI, adecuada para prototipos de aplicaciones conversacionales bilingues.
- Integracion en LM Studio u Ollama para pruebas de evaluacion: el autor documenta los comandos de Ollama (`ollama run hf.co/webmp3/Sakura-Muse-Glimmer-1.5-30B-GGUF:Q2_K`) y la busqueda en LM Studio, utiles para comparar rapidamente el comportamiento del modelo frente a alternativas antes de invertir en hardware.
- Experimentos de vision en local: combinando el fichero Q2_K con `llama-mtmd-cli` y el proyector `mmproj`, se puede probar la descripcion de imagenes en un entorno sin conexion, siempre que se acepte que la entrada de imagenes no esta verificada en esta release.
- Evaluacion de cuantizaciones agresivas: investigadores interesados en el impacto de Q2_K sobre modelos de ~28.000 millones de parametros pueden usar este fichero como punto de partida, aunque no hay metricas publicadas por el autor.
- Uso como base para comparativas de licencia permisiva: al estar bajo Apache 2.0, puede emplearse en entornos corporativos con requisitos de atribucion, siempre que se respete la licencia del modelo original y se cite la procedencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no reclama ninguna puntuacion de calidad, perplexity ni benchmark de codigo, y que la unica verificacion realizada es la carga del fichero y una generacion de texto con llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q2_K ocupa 10,7 GB; con la cache KV y el contexto de 8192 tokens, se necesita aproximadamente entre 12 y 14 GB de memoria total, dependiendo de la longitud efectiva del contexto.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, encaja en GPUs de 16 GB o superiores (por ejemplo, RTX 4080/4090) y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en consumer GPU: si, en tarjetas de 12-16 GB con contexto reducido; en 8 GB no cabe el fichero completo.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli`), LM Studio y Ollama, siempre con una build que soporte la arquitectura `muse-glimmer`. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakura-Muse-Glimmer-1.5-30B-GGUF (Q2_K) | ~27,9 B | no disponible | sin benchmarks publicados | apache-2.0 | GGUF en Hugging Face |
| ggml-org/Muse-Glimmer-1.5-30B-GGUF (BF16) | ~27,9 B | no disponible | sin benchmarks publicados | apache-2.0 | GGUF BF16 de 55,7 GB |
| meta-models/Muse-Glimmer-1.5-30B | ~27,9 B | no disponible | sin benchmarks publicados | no disponible | Hugging Face (modelo base declarado) |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion Q2_K es muy agresiva: con 261 tensores en Q2_K y sin calibracion por matriz de importancia, es esperable una degradacion notable de la calidad frente al BF16 original, aunque no se ha medido ni documentado.
- No hay benchmarks, perplexity ni evaluacion de calidad publicados; no se puede afirmar nada sobre su rendimiento relativo.
- La entrada de imagenes no ha sido probada en esta release, pese a incluir el proyector de vision.
- El autor no ha probado el modelo en LM Studio ni en Ollama; solo en llama.cpp.
- Solo se publica una variante (Q2_K); Q3_K_M, Q4_K_M y Q5_K_M se mencionan como no incluidas en esta instantanea.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero se debe mantener la atribucion al modelo original y a los autores upstream.
- Es una cuantizacion comunitaria no oficial: no cuenta con el respaldo del autor del modelo base.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Muse-Glimmer-1.5-30B-GGUF
- Modelo original GGUF: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- Modelo base declarado: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base assistant declarado: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Model card del original en el commit de origen: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF/blob/4d7120d7c9272fb8b6a99856c30d1a551dcbc2aa/README.md
