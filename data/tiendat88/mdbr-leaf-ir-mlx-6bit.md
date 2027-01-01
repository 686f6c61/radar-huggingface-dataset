# Tiendat88/mdbr-leaf-ir-mlx-6bit

## Resumen

`Tiendat88/mdbr-leaf-ir-mlx-6bit` es una cuantizacion de 6 bits en formato MLX del modelo de embeddings `MongoDB/mdbr-leaf-ir`, una variante de la familia LEAF (Lightweight Embeddings and Fine-tuners) de MongoDB orientada a recuperacion de informacion y similitud semantica de frases. El objetivo del modelo es producir representaciones densas de 512 tokens de contexto maximo para busqueda semantica y recuperacion de pasajes, en lugar de generacion de texto.

La conversion la realiza un tercero de la comunidad (Tiendat88) y no esta afiliada a los autores originales. El artefacto ocupa 19 MB en disco, frente a los 91 MB de la version original, y esta pensado para ejecutarse sobre Apple silicon mediante la libreria `mlx-embeddings`. Segun la model card, la fidelidad respecto al original es alta: correlacion coseno media de 0,9973 entre los embeddings producidos por ambas versiones.

Su relevancia practica es acotada pero concreta: permite desplegar un modelo de retrieval ligero en un portatil con chip Apple sin depender de GPU dedicada ni de servicios en la nube, con una perdida de calidad muy baja en las dos tareas medidas (XQuAD en y SciFact). Es un artefacto de nicho, con 0 descargas y 0 likes en el momento de la consulta, y sin publicacion de pesos verificada en cuanto a numero de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (familia LEAF de MongoDB, encoder de embeddings) |
| Parametros totales | no disponible (el autor advierte que el recuento de parametros no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en la evaluacion y en el ejemplo de uso) |
| Tipos de cuantizacion | 6 bits en formato MLX (existe tambien una variante de 8 bits del mismo autor) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con fichero adicional `dense.safetensors` para la capa de proyeccion |
| Libreria de ejecucion | MLX (`mlx-embeddings`), orientado a Apple silicon |
| Tamano del repositorio | 19 MB segun la model card (0,0 GB reportado por la plataforma) |
| Pipeline | sentence-similarity |
| Pooling | mean pooling sobre los tokens |
| Prefijo de consulta | `"Represent this sentence for searching relevant passages: "` |

## Arquitectura y entrenamiento

El modelo base es `MongoDB/mdbr-leaf-ir`, un encoder de la familia BERT ajustado para recuperacion de informacion. La conversion a MLX cuantiza los pesos a 6 bits y mantiene la capa de proyeccion densa (`dense.safetensors`) en el flujo de inferencia: el ejemplo de la model card calcula la media de los estados ocultos ponderada por la mascara de atencion, aplica la proyeccion `v @ weight.T + bias` y normaliza L2 el resultado. Esa normalizacion es la que permite puntuar con producto escalar o similitud coseno.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el ajuste del modelo base incluyo RLHF o DPO; esos detalles remiten a la model card de `MongoDB/mdbr-leaf-ir`, que no forma parte de la informacion disponible. La unica innovacion tecnica documentada en esta ficha es la propia cuantizacion: 6 bits por peso con degradacion medida de 0,1 puntos de nDCG@10 en XQuAD en y 0,2 puntos en SciFact respecto al original, y una correlacion coseno de 0,9973 con los embeddings del modelo sin cuantizar. La variante de 8 bits del mismo autor alcanza 0,9998 de correlacion y 25 MB.

## Capacidades

- Generacion de embeddings densos para similitud semantica entre frases y pasajes (tarea `sentence-similarity`).
- Recuperacion de pasajes relevantes para una consulta, con instruccion de prefijo especifica para consultas.
- Mean pooling sobre la secuencia, con soporte de `attention_mask` y `padding_side="right"`.
- Truncado y procesado de textos de hasta 512 tokens.
- Ejecucion nativa en Apple silicon via MLX, con carga mediante `mlx_embeddings.load`.
- Capacidad de proyeccion final a traves de la capa densa incluida en el repositorio.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni agentes: es un encoder puro.
- No dispone de capacidades de vision ni audio.
- Soporte multilingue: solo ingles.

## Casos de uso

- Busqueda semantica local en un Mac: indexar documentos con `embed()` y puntuar consultas con producto escalar normalizado. El modelo cabe en 19 MB y se ejecuta sobre la Neural Engine o la GPU integrada de Apple silicon sin GPU dedicada.
- Recuperacion aumentada para un asistente personal sobre corpus propios: generar embeddings de fragmentos de hasta 512 tokens y recuperar los pasajes mas similares a la pregunta del usuario antes de pasarlos a un LLM.
- Deduplicacion de articulos y deteccion de contenido casi duplicado en un pipeline editorial: la similitud coseno entre embeddings permite fijar un umbral y agrupar documentos.
- Clasificacion por similitud zero-shot: construir prototipos textuales por clase, embeberlos y asignar la clase cuya representacion tenga mayor similitud con el documento.
- Filtrado de candidatos en un sistema de recomendacion de contenido textual: precomputar embeddings de catalogo y puntuar la afinidad con la descripcion del usuario.
- Prototipado de funciones de gestion de conocimiento interna en entornos sin conectividad: al ser un artefacto de 19 MB y ejecutarse en local, evita el envio de documentos a una API externa.
- Evaluacion e investigacion de metodos de cuantizacion: la tabla de la model card (6 bits frente a 8 bits frente al original, con nDCG@10 y correlacion coseno) sirve como referencia reproducible para estudiar el impacto de la cuantizacion en modelos de retrieval.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor de la conversion. Las metricas se midieron en ingles, con textos truncados a 512 tokens, y sobre corpus muestreados (XQuAD en: 600 consultas sobre 240 documentos; SciFact: 300 consultas sobre 2.000 documentos extraidos de un conjunto de 5.183). El propio autor advierte que los corpora muestreados dan puntuaciones mas altas que el corpus completo y que, por tanto, no son comparables con tablas de ranking publicas.

| Version | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (`MongoDB/mdbr-leaf-ir`) | 91 MB | 96,7 | 79,6 | – |
| `Tiendat88/mdbr-leaf-ir-mlx-8bit` | 25 MB | 96,7 | 79,7 | 0,9998 |
| `Tiendat88/mdbr-leaf-ir-mlx-6bit` | 19 MB | 96,6 | 79,4 | 0,9973 |

No se han publicado resultados en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas de generacion, que no aplican a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el artefacto pesa 19 MB en disco, y el recuento de parametros figure como no verificado en la informacion proporcionada, por lo que no se debe inferir el consumo de memoria a partir del tamano del repositorio.
- GPUs recomendadas: el formato es MLX, disenado para Apple silicon (series M1, M2, M3, M4). No hay soporte documentado para CUDA en esta ficha.
- Caben en GPU de consumo: se ejecuta en cualquier Mac con chip de la serie M; en GPUs NVIDIA el formato MLX no es directamente utilizable y requeriria reconvertir a safetensors estandar o GGUF, cosa no documentada en la informacion disponible.
- Opciones de despliegue: `mlx-embeddings` es la unica libreria documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto; al ser un encoder con capa densa y mean pooling, su integracion en esos servidores requeriria implementacion especifica.
- Latencia y throughput: no disponibles. No se han publicado medidas de latencia ni de documentos por segundo.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tiendat88/mdbr-leaf-ir-mlx-6bit` (este) | 19 MB | 512 tokens | XQuAD en 96,6 nDCG@10; SciFact 79,4 nDCG@10 (corpora muestreados) | Apache 2.0 | Hugging Face, 0 descargas, requiere MLX |
| `Tiendat88/mdbr-leaf-ir-mlx-8bit` | 25 MB | 512 tokens | XQuAD en 96,7; SciFact 79,7; coseno 0,9998 con el original | Apache 2.0 | Hugging Face |
| `MongoDB/mdbr-leaf-ir` (original) | 91 MB | 512 tokens | XQuAD en 96,7; SciFact 79,6 | Apache 2.0 | Hugging Face, formato safetensors estandar |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de la comunidad: no esta mantenido ni avalado por MongoDB. Los autores originales del modelo base no son responsables de esta cuantizacion.
- Solo ingles: las evaluaciones y el entrenamiento documentado se restringen a `en`. Su uso en castellano u otros idiomas no esta validado.
- Ventana de 512 tokens: los documentos y consultas se truncan, por lo que pasajes largos pierden informacion. Para documentos extensos conviene trocearlos antes de embeber.
- Los numeros de benchmark proceden de corpus muestreados, con puntuaciones mas altas que sobre el corpus completo; no son comparables con leaderboards publicos.
- La conversion a 6 bits introduce una degradacion medible (0,1 a 0,2 puntos de nDCG@10 y coseno 0,9973) que puede acumularse en pipelines con umbrales de similitud muy ajustados.
- El recuento de parametros no esta verificado por la plataforma, segun la propia advertencia de la ficha; no se deben dimensionar recursos a partir de ese dato.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones y la atribucion deben verificarse en la model card del modelo base `MongoDB/mdbr-leaf-ir`.
- Dependencia de Apple silicon: el formato MLX impide su uso directo en entornos Linux con CUDA sin una reconversion no documentada.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de recuperar pasajes erroneos si se usan umbrales de similitud mal calibrados o si el corpus de destino difiere del dominio evaluado.
- Artefacto con cero descargas y cero likes en el momento de la consulta: no hay evidencia de adopcion ni informes independientes de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/mdbr-leaf-ir-mlx-6bit
- Modelo base: https://huggingface.co/MongoDB/mdbr-leaf-ir
- Variante de 8 bits del mismo autor: https://huggingface.co/Tiendat88/mdbr-leaf-ir-mlx-8bit
- Libreria de ejecucion: https://github.com/Blaizzy/mlx-embeddings
