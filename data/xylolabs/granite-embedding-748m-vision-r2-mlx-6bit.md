# Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit

## Resumen

`Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit` es una cuantizacion en 6 bits (afina, grupo 64) del modelo multimodal de embeddings `ibm-granite/granite-embedding-748m-vision-r2` de IBM, convertida al formato MLX para su ejecucion en hardware Apple Silicon mediante la libreria `mlx-vlm`. El modelo original combina un codificador de texto con un codificador visual SigLIP2 y un conector Q-Former, lo que le permite generar representaciones vectoriales conjuntas de texto e imagenes para tareas de recuperacion documental multimodal (document retrieval).

La relevancia de esta version radica en que reduce el peso del repositorio a 1,1 GB manteniendo una fidelidad muy alta respecto al modelo BF16 original: segun la model card, la similitud coseno en texto es de 0,999223 y en imagen de 0,998960, con un top-1 del 100 % en las pruebas realizadas. Esto lo hace adecuado para desplegar sistemas RAG multimodal y busqueda semantica de documentos en equipos con memoria unificada limitada (Mac con Apple Silicon), sin depender de GPUs dedicadas.

La ficha se centra en la version cuantizada de Xylolabs; los detalles de entrenamiento y evaluacion del modelo base se remiten a la model card de IBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `modernvbertr2_granite_naflex_qformer` (encoder de texto ModernBERT2 + encoder visual SigLIP2 + conector Q-Former) |
| Parametros totales | 748 M (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine, group 64 (encoder de texto, Q-Former y matrices de proyeccion); SigLIP2, embeddings posicionales/adicionales y normas en BF16 |
| Idiomas soportados | no disponible (la model card menciona 18 consultas multilingues en la evaluacion, sin listar idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria `mlx-vlm`) |
| Tamano del repo | 1,1 GB |
| Dimension de embedding | 768-dim (vector unico CLS) y 128-dim (ColBERT MaxSim) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo base es un sistema de embeddings multimodal con arquitectura `modernvbertr2_granite_naflex_qformer`: un encoder de texto basado en ModernBERT2, un encoder visual SigLIP2 y un conector Q-Former que alinea ambos espacios. Produce dos tipos de representacion: un vector unico de 768 dimensiones (CLS) para recuperacion densa clasica y embeddings por token de 128 dimensiones para puntuacion ColBERT MaxSim (recuperacion multi-vector). La model card de esta version no detalla datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF/DPO; esos datos se remiten a la model card del modelo base de IBM.

La conversion realizada por Xylolabs aplica cuantizacion affine de 6 bits con grupo de 64 a las capas del encoder de texto, al conector Q-Former y a las matrices de proyeccion, mientras que el encoder visual SigLIP2, los embeddings de posicion y adicionales y las capas de normalizacion se mantienen en BF16. El objetivo es preservar la calidad de representacion visual (la parte mas sensible) y comprimir la parte textual. La evaluacion publicada en la model card compara las cuantizaciones de 8, 6, 5 y 4 bits frente a BF16 en Apple M4 con `mlx-vlm` 0.8.5 sobre 18 consultas multilingues, 18 documentos de texto y 12 paginas renderizadas.

## Capacidades

- Generacion de embeddings de texto para recuperacion semantica y busqueda densa.
- Generacion de embeddings de imagen y de paginas de documento renderizadas (multimodal).
- Recuperacion multimodal texto-imagen y documento-imagen (document retrieval), con puntuacion por similitud coseno de vector unico o por MaxSim multi-vector (ColBERT).
- Soporte de consultas multilingues segun la evaluacion del autor (18 consultas multilingues), aunque no se listan los idiomas concretos.
- Puntuacion de recuperacion en dos modos: single-vector (768-dim CLS) y multi-vector (128-dim por token, `score_multi_vector`).
- Servidor compatible con OpenAI `/v1/embeddings` mediante `python -m mlx_vlm.server --embedding-model`.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- RAG multimodal sobre documentos escaneados: el modelo genera embeddings de paginas renderizadas y de consultas de texto en el mismo espacio, permitiendo recuperar paginas relevantes antes de pasarlas a un LLM generador. El uso de MaxSim (ColBERT) mejora la precision cuando la respuesta esta en un fragmento concreto de la pagina.
- Busqueda semantica de PDFs e informes financieros: con 18 documentos y 12 paginas de prueba el autor reporta top-1 del 100 %; en produccion se usaria para indexar informes trimestrales y recuperar tablas o graficos por consulta textual.
- Indexacion de capturas de pantalla y documentacion visual: el encoder SigLIP2 en BF16 permite vectorizar imagenes de interfaz o diagramas tecnicos y recuperarlos por descripcion en lenguaje natural.
- Asistente de atencion al cliente sobre base de conocimiento con imagenes: se indexan manuales y fichas de producto (texto e imagen) y se recuperan los fragmentos mas relevantes para alimentar la respuesta.
- Busqueda dentro de archivos corporativos en equipos Mac: al ejecutarse con MLX sobre Apple Silicon, permite desplegar el indice de embeddings localmente sin GPU dedicada, util para entornos con requisitos de privacidad.
- Evaluacion comparativa de estrategias de recuperacion: el modelo sirve para prototipar y comparar recuperacion single-vector frente a multi-vector (ColBERT) en un pipeline RAG antes de escalar a produccion.
- Servicio de embeddings compatible con OpenAI: desplegando el servidor `mlx_vlm.server` se expone `/v1/embeddings` y se integra en aplicaciones existentes que ya consumen la API de OpenAI sin cambiar el codigo cliente.

## Benchmarks y rendimiento

La model card publica una comparativa de cuantizaciones frente a BF16 medida en Apple M4 con `mlx-vlm` 0.8.5 sobre 18 consultas multilingues, 18 documentos de texto y 12 paginas de documento renderizadas (embedding CLS de 768 dim y MaxSim ColBERT de 128 dim):

| Cuantizacion | Tamano | Text cos | Image cos | Text top-1 | MaxSim top-1 | MaxSim MAE |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1,187 GB | 0,999876 | 0,999849 | 100,0 % | 100,0 % | 0,0085 |
| **MLX 6-bit (esta ficha)** | 1,104 GB | 0,999223 | 0,998960 | 100,0 % | 100,0 % | 0,0271 |
| MLX 5-bit | 1,063 GB | 0,997098 | 0,996270 | 100,0 % | 100,0 % | 0,0504 |
| MLX 4-bit | 1,022 GB | 0,989382 | 0,982670 | 100,0 % | 100,0 % | 0,1061 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, ViDoRe) en la informacion disponible de esta version; la model card remite a la del modelo base de IBM para los detalles de evaluacion ViDoRe.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el repositorio pesa 1,1 GB en disco; en ejecucion hay que anadir activaciones y buffers, por lo que se recomienda al menos 2-3 GB de memoria unificada libre. No se dispone de una medicion oficial de pico de memoria.
- GPU recomendadas: hardware Apple Silicon (la evaluacion se hizo en Apple M4). No es ejecutable directamente con CUDA/vLLM porque los pesos estan en formato MLX.
- Cabe en consumer GPU: si, en equipos Mac con Apple Silicon; en GPUs NVIDIA no aplica sin reconvertir los pesos.
- Opciones de despliegue: `mlx-vlm` (libreria Python), servidor `mlx_vlm.server` con endpoint `/v1/embeddings` compatible con OpenAI. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit` | 748 M | no disponible | MLX safetensors 6-bit | Apache 2.0 | Version cuantizada para Apple Silicon, 1,1 GB |
| `ibm-granite/granite-embedding-748m-vision-r2` | 748 M | no disponible | safetensors BF16 | Apache 2.0 | Modelo base de IBM; mayor peso, requiere GPU o mas memoria |
| `Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit` | 748 M | no disponible | MLX safetensors 8-bit | Apache 2.0 | 1,187 GB; coseno 0,999876 en texto |
| `Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit` | 748 M | no disponible | MLX safetensors 4-bit | Apache 2.0 | 1,022 GB; coseno 0,989382 en texto |

No se dispone en la informacion proporcionada de comparativas con modelos de embeddings multimodales de otros fabricantes (por ejemplo, CLIP o SigLIP standalone); no disponible.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, codigo ni razonamiento; solo representaciones vectoriales.
- La evaluacion publicada se limita a 18 consultas, 18 documentos y 12 paginas; es una muestra pequena y no garantiza el rendimiento en dominios muy distintos (legal, medico, idiomas no probados).
- Los pesos estan en formato MLX y dependen de `mlx-vlm`; no son directamente utilizables en ecosistemas CUDA (vLLM, TGI) sin reconversion.
- La cuantizacion a 6 bits introduce una degradacion medible frente a BF16 (coseno 0,999223 en texto y MAE MaxSim de 0,0271); para aplicaciones sensibles a la precision podria ser preferible la version de 8 bits.
- No se listan los idiomas soportados oficialmente; el soporte multilingue solo esta respaldado por la evaluacion del autor.
- Riesgo de sesgo y alucinacion: no evaluado en la informacion disponible; al ser un modelo de recuperacion, los sesgos se manifiestan en el ranking de resultados, no en texto generado.
- Licencia Apache 2.0: permite uso comercial con atribucion; consultar el archivo NOTICE para la atribucion de la conversion.
- El recuento de parametros (748 M) procede del nombre del modelo base y no ha sido verificado por el autor de la ficha.

## Enlaces

- Hugging Face (esta version): https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit
- Modelo base de IBM: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Version MLX 8-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit
- Version MLX 5-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit
- Version MLX 4-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/granite-embedding-748m-vision-r2-mlx-6bit/
- Repositorio `mlx-vlm` de Neywa-Labs: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de conversion (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
