# Xylolabs/WeMM-Embedding-Omni-9B-MLX-8bit

## Resumen

WeMM-Embedding-Omni-9B-MLX-8bit es una cuantización en 8 bits del modelo de embeddings tencent/WeMM-Embedding-Omni-9B, publicada por Xylolabs en formato MLX (Apple Silicon) para tareas de extracción de características. Se trata de un modelo de 9B parámetros que genera representaciones vectoriales con soporte de Matryoshka Representation Learning (MRL), lo que permite truncar el embedding a dimensiones de entre 64 y 4096 sin reentrenar. Resuelve el problema de servir un modelo de embeddings de alta calidad en hardware con memoria limitada: el repositorio ocupa 8,43 GB frente al peso del modelo base en BF16.

La versión es una cuantización afín de 8 bits con group_size=64, orientada exclusivamente a entradas de texto; para entradas de imagen el autor remite a la variante GGUF. El pipeline declarado es feature-extraction y la librería MLX, con tokenizer incluido en el repositorio. Su relevancia actual radica en la combinación de MRL, 8 bits y ejecución local en Apple Silicon, así como en las métricas de fidelidad frente al BF16 publicadas por el autor.

No se dispone en la información proporcionada de datos sobre arquitectura interna, número de tokens de entrenamiento, idiomas soportados ni benchmarks académicos del modelo base; a continuación se indica explícitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en la familia qwen3_5 (según tag del repositorio); detalles internos no disponibles |
| Parametros totales | 9B (según nombre del modelo base; recuento no verificado en la model card) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 8-bit afín (affine, group_size=64); existe variante hermana MLX 6-bit y una build GGUF |
| Idiomas soportados | No disponible (el campo languages no está informado) |
| Licencia | Apache-2.0 (coincide con el modelo base) |
| Formato de pesos | safetensors en formato MLX (librería mlx); tokenizer.json incluido |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base tencent/WeMM-Embedding-Omni-9B, ni su proceso de entrenamiento, conjunto de datos, número de tokens o técnicas de alineación (RLHF/DPO). La única referencia arquitectónica disponible es el tag `qwen3_5` asociado al repositorio, lo que sugiere una arquitectura de tipo Qwen 3.5, pero no se confirma en el texto.

La innovación relevante de esta build es el proceso de cuantización: pesos afines de 8 bits con group_size=64, más una función de inferencia `wemm_mlx.encode` que aplica pooling sobre el token final `` (ID 248077), recorta la dimensión (rango 64–4096), convierte a BF16 y normaliza L2 en BF16. Esta combinación permite servir el modelo con una huella de memoria de ~8,43 GB. El autor reporta mediciones de fidelidad de este build frente al BF16 sobre 2.170 textos y las 300 consultas de SciFact, con similitud coseno de 0.99971 en dimensión 4096, 0.99980 en 256 y 0.99988 en 64.

## Capacidades

- Generación de embeddings de texto con extracción del token `` y pooling final.
- Representaciones Matryoshka (MRL): truncado a cualquier dimensión entre 64 y 4096 sin reentrenar, normalizado L2 en BF16.
- Extracción de características (`feature-extraction`) con salida de similitud coseno directamente utilizable.
- Ejecución en MLX (Apple Silicon) y en MLX CUDA (según indica el autor en las mediciones sobre H200).
- No se documenta soporte de tool calling, agentes, vision ni audio en esta build MLX; el autor indica explícitamente que para entradas de imagen se use la variante GGUF.
- Capacidades multilingües: no disponible (no se informa el conjunto de idiomas).

## Casos de uso

- Búsqueda semántica y recuperación aumentada (RAG): generar embeddings de documentos y consultas, almacenar el vector de 4096 o truncarlo a 256/64 según el presupuesto de memoria, y recuperar por similitud coseno; el soporte MRL permite escalar la dimensión sin reindexar parcialmente si se fija la dimensión de producción.
- Similitud de textos y deduplicación en pipelines de datos: con `wemm_mlx.encode` se obtienen embeddings L2-normalizados, por lo que la detección de duplicados se reduce a un producto escalar rápido; la variante 8-bit ocupa 8,43 GB y cabe en estaciones de trabajo con Apple Silicon de memoria unificada amplia.
- Clasificación zero-shot y clustering: agrupar documentos o titulares en categorías usando centroides sobre los embeddings truncados a 256 o 64 dimensiones, reduciendo el coste de almacenamiento y los tiempos de cálculo por vecino.
- Indexación en producción con SciFact u otros corpus de evidencia científica: los datos del autor sobre SciFact (nDCG@10 de 0.8005 y Recall@10 de 0.9277) indican un rendimiento adecuado para búsqueda de evidencia en documentación científica y técnica.
- Recomendación de contenidos: representar usuarios e ítems con embeddings de 256/64 dimensiones para recuperación aproximada en servidores con vocabulario limitado y latencia baja, donde la cuantización 8-bit reduce el tráfico de índice.
- Análisis de feedback de clientes a escala: agrupar miles de comentarios o tickets por proximidad semántica y detectar duplicados/fusiones; la build de 8,43 GB permite un despliegue local en un único nodo MLX sin servidores GPU dedicados.
- Evaluación de fidelidad en entornos de I+D: la model card publica métricas de coseno y SciFact frente a BF16, lo que permite a los investigadores validar en su corpus que la pérdida por cuantización 8-bit es despreciable antes de adoptarla.

## Benchmarks y rendimiento

Datos publicados por el autor sobre la build MLX 8-bit comparada frente a BF16 en MLX CUDA sobre NVIDIA H200, evaluando similitud coseno sobre 2.170 textos y SciFact (300 consultas):

| Build | Tamano (bytes) | Coseno 4096 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8.432.776.252 | 0.99971 | 0.99980 | 0.99988 | 0.8005 | 0.9277 |

No se han publicado en la información disponible resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para esta cuantización. Los valores precedentes son de fidelidad respecto a BF16, no de rendimiento de tarea general.

## Requisitos de hardware

- Tamaño de pesos en disco: 8,43 GB para la build MLX 8-bit, según la model card.
- VRAM/memoria: no se publica una cifra exacta; con Tensor de 8,43 GB de pesos más overhead de contexto y activaciones, la memoria necesaria se sitúa por encima de los 9–10 GB; esta estimación debe verificarse en el hardware de destino.
- Hardware objetivo: Apple Silicon con memoria unificada (librería MLX); el autor publica mediciones de fidelidad en MLX CUDA sobre NVIDIA H200.
- GPU consumer: encaja en configuraciones con ≥16 GB de memoria unificada (familias Apple M2 Pro/Max, M3 Pro/Max, M4 Pro/Max); en GPU NVIDIA consumer no está garantizado (la librería MLX es específica de Apple y de MLX CUDA) y debe comprobarse la build GGUF si se requiere llama.cpp.
- Opciones de despliegue: MLX con `mlx` y `mlx-lm`, cargando el modelo con el módulo `wemm_mlx` que acompaña al repositorio; para entradas de imagen, la build GGUF del mismo autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/WeMM-Embedding-Omni-9B-MLX-8bit | 9B | No disponible | MLX safetensors 8-bit | Apache-2.0 | Cuantización 8-bit; solo texto; MRL 64–4096 |
| Xylolabs/WeMM-Embedding-Omni-9B-MLX-6bit | 9B | No disponible | MLX safetensors 6-bit | Apache-2.0 | Variante hermana de menor huella; fidelidad no disponible en la información |
| Xylolabs/WeMM-Embedding-Omni-9B-GGUF | 9B | No disponible | GGUF | Apache-2.0 | Soportada para entradas de imagen según el autor |
| tencent/WeMM-Embedding-Omni-9B | 9B | No disponible | Presumiblemente safetensors BF16 | Apache-2.0 | Modelo base; ofrece multimodalidad (imagen) según la indicación del autor |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos de embeddings de terceros (por ejemplo, familias BGE, E5 o Qwen-Embedding); se indica como no disponible.

## Limitaciones y advertencias

- La cuantización 8-bit introduce una pérdida de fidelidad frente a BF16, aunque el autor reporta cosenos de 0.9997–0.9999 y nDCG@10 de 0.8005 en SciFact; dichas cifras corresponden a la evaluación del propio autor y no han sido verificadas de forma independiente.
- Esta build MLX está orientada a texto: el autor indica que para entradas de imagen se use la variante GGUF. No se debe asumir multimodalidad completa en esta build.
- No se documentan idiomas soportados, longitud de contexto, sesgos ni tasas de alucinación; la ausencia de esta información impide validar la idoneidad en dominios no ingleses o de contexto largo.
- Licencia Apache-2.0: permite uso comercial y modificación, pero implica obligaciones de atribución y de incluir avisos de licencia (LICENSE y NOTICE según la model card). El modelo base tencent/WeMM-Embedding-Omni-9B se distribuye bajo la misma licencia.
- El recuento de parámetros de 9B no está verificado en la model card; no se infieran tamaños de pesos o VRAM adicionales a partir de él más allá del tamaño de repositorio informado (8,43 GB).
- La librería MLX limita la portabilidad: fuera de entornos Apple o de MLX CUDA la build no es directamente utilizable; se requiere conversión o la variante GGUF.

## Enlaces

- [Xylolabs/WeMM-Embedding-Omni-9B-MLX-8bit en Hugging Face](https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-MLX-8bit)
- [Modelo base: tencent/WeMM-Embedding-Omni-9B](https://huggingface.co/tencent/WeMM-Embedding-Omni-9B)
- [Variante hermana: Xylolabs/WeMM-Embedding-Omni-9B-MLX-6bit](https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-MLX-6bit)
- [Variante GGUF (para entradas de imagen): Xylolabs/WeMM-Embedding-Omni-9B-GGUF](https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/wemm-embedding-omni-9b-mlx-8bit/)
- [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)
- [BENCHMARKS.md (comparativas y recetas completas)](https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-MLX-8bit/blob/main/BENCHMARKS.md)
- [Repositorio XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
