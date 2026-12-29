# Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit

## Resumen
`Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit` es una distribucion cuantizada a 6 bits en formato MLX de `ibm-granite/granite-embedding-748m-vision-r2`, un modelo de embeddings multimodales de IBM Research orientado a recuperacion de documentos que combina texto e imagenes de paginas en un mismo espacio vectorial. El modelo base sigue la familia Granite Embedding Vision R2, construida sobre una arquitectura `modernvbertr2_granite_naflex_qformer` con encoder de texto y encoder de vision SigLIP2, un conector Q-Former y proyecciones para generar embeddings tanto de query como de documento.

La relevancia de esta variante radica en que permite ejecutar en Apple Silicon un modelo de ~748M de parametros (etiqueta del autor, no verificada) para recuperacion multimodal de documentos con la libreria `mlx-vlm`, sin depender de GPU NVIDIA ni de APIs remotas. La cuantizacion 6-bit afina (grupo 64) se aplica al encoder de texto, al conector Q-Former y a las matrices de proyeccion, mientras que el encoder de vision SigLIP2, los embeddings posicionales y las normalizaciones permanecen en BF16, lo que conserva muy alta fidelidad numerica respecto al original.

Con 1,1 GB de repo y 156 descargas en ocho dias, el modelo esta pensado para desarrolladores que quieren montar un indice de busqueda visual sobre documentos (PDFs, informes, facturas) en portatiles Mac o servidores Apple, con embeddings de vector unico de 768 dimensiones y matrices multi-vector estilo ColBERT de 128 dimensiones por token.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | `modernvbertr2_granite_naflex_qformer` (encoder de texto transformer + encoder de vision SigLIP2 + conector Q-Former) |
| Parametros totales | ~748M segun el nombre y la etiqueta del modelo base (no verificado por el autor de la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 6-bit afin (grupo 64) en encoder de texto, Q-Former y proyecciones; SigLIP2, embeddings posicionales y normas en BF16 |
| Idiomas soportados | no disponible (la evaluacion del autor usa 18 queries multilingues, pero no se enumeran idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo deriva del `ibm-granite/granite-embedding-748m-vision-r2` de IBM Granite, con arquitectura `modernvbertr2_granite_naflex_qformer`. Consta de un encoder de texto tipo ModernBERT y un encoder visual SigLIP2, unidos por un conector Q-Former que proyecta representaciones visuales al espacio del encoder de texto; las proyecciones finales generan embeddings de query y de documento. El modelo soporta dos modos de representacion: un vector unico de 768 dimensiones (CLS) y una representacion multi-vector de 128 dimensiones por token para reranking tipo ColBERT con puntuacion MaxSim.

La conversion a MLX ha mantenido en BF16 el encoder visual SigLIP2, los embeddings posicionales y adicionales, y las normalizaciones; solo el encoder de texto, el Q-Former y las matrices de proyeccion se cuantizan a 6 bits con grupo 64. El autor no detalla en esta model card los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF/DPO; indica que esa informacion esta en la model card del modelo original de IBM. Tampoco hay descripcion de innovaciones adicionales de decodificacion especulativa o attention linear en la informacion disponible.

## Capacidades
- Generacion de embeddings de texto y de documentos renderizados como imagen en un espacio vectorial compartido.
- Busqueda y recuperacion multimodal: indexacion de paginas de PDF y consulta con lenguaje natural.
- Representaciones de vector unico (768 dimensiones) para recuperacion inicial.
- Representaciones multi-vector (128 dimensiones por token) para reranking con MaxSim tipo ColBERT.
- Soporte de consultas en varios idiomas segun la evaluacion del autor (18 queries multilingues); la lista concreta de idiomas no esta disponible.
- Compatibilidad con `mlx-vlm` 0.8.5 y exposicion como endpoint OpenAI-compatible `/v1/embeddings` mediante `mlx_vlm.server`.
- No es un modelo generativo: no soporta chat, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso
- Busqueda de documentos en macOS con espacio vectorial unico: indexar informes corporativos en PDF y usar queries en lenguaje natural; el modelo cabe en un portatil Apple Silicon y evita envio de documentos a la nube.
- Reranking de resultados de un buscador BM25: usar la representacion ColBERT de 128 dimensiones por token con MaxSim para reordenar las top-K paginas recuperadas por un primer etapa lexica.
- Sistemas de preguntas y respuestas sobre manuales tecnicos con figuras: al codificar paginas renderizadas como imagen, el modelo recupera la pagina relevante cuando la informacion esta en tablas, diagramas o graficos sin texto extraible.
- Archivado inteligente de facturas y formularios escaneados: indexar imagenes de documentos escaneados y recuperarlas por descripcion textual del contenido, sin OCR previo.
- Buscador interno de base de conocimiento empresarial en servidor Apple: exponer el modelo via `mlx_vlm.server --embedding-model` como endpoint `/v1/embeddings` y conectar un frontend de busqueda sobre el indice.
- Prototipado local para evaluacion de proveedores de recuperacion multimodal: comparar la calidad de embeddings frente a APIs comerciales usando el mismo conjunto de 18 queries y 12 paginas del autor antes de decidir un despliegue a mayor escala.
- Construccion de indices de portafolios de creditos y presentaciones de inversores: recuperacion de slides por contenido visual y texto con consultas mixtas.

## Benchmarks y rendimiento
El autor reporta una evaluacion de fidelidad numerica frente al modelo BF16, medida en Apple M4 con `mlx-vlm` 0.8.5, sobre 18 queries multilingues, 18 documentos de texto y 12 paginas renderizadas:

| Variante | Tamano | Text cos | Image cos | Text top-1 | MaxSim top-1 | MaxSim MAE |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1.187 GB | 0,999876 | 0,999849 | 100,0% | 100,0% | 0,0085 |
| Xylolabs MLX 6-bit (esta ficha) | 1.104 GB | 0,999223 | 0,998960 | 100,0% | 100,0% | 0,0271 |
| Xylolabs MLX 5-bit | 1.063 GB | 0,997098 | 0,996270 | 100,0% | 100,0% | 0,0504 |
| Xylolabs MLX 4-bit | 1.022 GB | 0,989382 | 0,982670 | 100,0% | 100,0% | 0,1061 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K o ViDoRe en esta model card) en la informacion disponible; el autor remite a la model card de IBM para la evaluacion ViDoRe.

## Requisitos de hardware
- Repo de pesos: 1,1 GB en safetensors MLX; el modelo cabe en Mac con 8 GB de memoria unificada o mas, aunque para el encoder visual y lotes grandes se recomienda 16 GB.
- Inferencia unicamente en Apple Silicon (`mlx` y `mlx-vlm`); no hay soporte oficial para CUDA ni ROCm en esta variedad.
- Probado por el autor en Apple M4; no consta compatibilidad declarada con M1, M2, M3 ni M Ultra en la informacion disponible.
- Despliegue: `mlx_vlm` via `load(...)` en Python, o `python -m mlx_vlm.server --embedding-model ...` para endpoint OpenAI-compatible. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- La cuantizacion 6-bit reduce el tamano en ~83 MB frente a 8-bit (1.187 GB) con una perdida de fidelidad muy baja (Text cos 0,9992 frente a 0,9999).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit | ~748M (etiqueta) | no disponible | Apache 2.0 | Hugging Face, MLX | Cuantizado 6-bit, solo Apple Silicon |
| ibm-granite/granite-embedding-748m-vision-r2 (BF16) | ~748M (etiqueta) | no disponible | Apache 2.0 | Hugging Face | Modelo original, requiere GPU o CPU con PyTorch |
| Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit | ~748M (etiqueta) | no disponible | Apache 2.0 | Hugging Face, MLX | 1.187 GB, mayor fidelidad |
| Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit | ~748M (etiqueta) | no disponible | Apache 2.0 | Hugging Face, MLX | 1.022 GB, menor fidelidad |

## Limitaciones y advertencias
- El recuento de parametros (748M) proviene del nombre y de la etiqueta del modelo base; no esta verificado por quien publica la cuantizacion.
- No se han identificado sesgos especificos en la informacion disponible; al derivar de IBM Granite se heredan los sesgos del modelo original.
- Riesgo de alucinacion no aplica en el mismo sentido que en un modelo generativo, pero si existe el riesgo de recuperacion erronea si el indice contiene documentos muy parecidos visualmente.
- La evaluacion del autor se limita a 18 queries, 18 documentos de texto y 12 paginas; la muestra es demasiado pequena para conclusiones en produccion.
- La cuantizacion 6-bit introduce un MAE MaxSim de 0,0271 frente a BF16, pequeno pero no nulo; en reranking de alta precision puede ser relevante.
- Solo se ejecuta en Apple Silicon; no cabe en GPU NVIDIA con el stack MLX.
- La model card no documenta idiomas concretos soportados ni longitud de contexto, lo que limita el dimensionado de chunks en produccion.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, siempre que se respeten los avisos de NOTICE y la atribucion a IBM y a Xylolabs.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Variante 8-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit
- Variante 5-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit
- Variante 4-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit
- Run guide del autor: https://modelzoo.xylolabs.com/m/granite-embedding-748m-vision-r2-mlx-6bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
