# Xylolabs/WeMM-Embedding-Omni-9B-MLX-6bit

## Resumen

WeMM-Embedding-Omni-9B-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo de embeddings tencent/WeMM-Embedding-Omni-9B, publicada por Xylolabs. Su proposito es ofrecer representaciones vectoriales de texto (pipeline feature-extraction) ejecutables en la pila MLX de Apple, con el mismo contrato de uso que el modelo original: codificacion de textos en vectores de dimension configurable entre 64 y 4096 gracias a Matryoshka Representation Learning (MRL).

El modelo original pertenece a la familia Qwen3.5 (tag `qwen3_5`) y tiene 9B parametros nominales. Esta variante reduce el repositorio a 6,5 GB mediante cuantizacion afina de 6 bits con `group_size=64`, manteniendo una fidelidad muy alta frente a BF16: coseno de 0,99831 a 4096 dimensiones y 0,99930 a 64 dimensiones sobre 2.170 textos.

Su relevancia actual es practica: permite desplegar un encoder de 9B en hardware Apple con memoria unificada sin renunciar apenas a calidad de recuperacion (SciFact nDCG@10 de 0,8025 y Recall@10 de 0,9277). Es una build solo de texto; para entradas de imagen el autor remite a la variante GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (tag `qwen3_5`), uso como encoder de embeddings con pooling del token `` (ID 248077) |
| Parametros totales | 9B nominales (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afina MLX (`group_size=64`); existe variante hermana en 8 bits y una build GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors para MLX (libreria `mlx`, `mlx-lm`); tamano de repo 6,5 GB (6.449.118.001 bytes) |

## Arquitectura y entrenamiento

La build deriva de tencent/WeMM-Embedding-Omni-9B (commit `b9a50bdfe95e`) y conserva su arquitectura de transformer tipo Qwen3.5. El proceso de embedding es explicito en la model card: `wemm_mlx.encode` aplica pooling sobre el token final `` (ID 248077), recorta la representacion a la dimension solicitada (de 64 a 4096, gracias a MRL), convierte a BF16 y normaliza L2 en BF16. El prompt de entrada sigue el formato chat de Qwen (`<|im_start|>user ... <|im_end|>`).

No se documentan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF o DPO) ni innovaciones de atencion. La innovacion de esta publicacion concreta es la cuantizacion: pesos afines de 6 bits con grupo de 64, evaluados contra BF16 en MLX CUDA sobre NVIDIA H200 con 2.170 textos y 300 consultas de SciFact.

## Capacidades

- Generacion de embeddings de texto para recuperacion, similitud semantica y clustering.
- Dimension de salida configurable entre 64 y 4096 (MRL), lo que permite trade-off entre coste de almacenamiento y calidad.
- Normalizacion L2 integrada en BF16, apta para busqueda por producto escalar o coseno.
- Formato de prompt chat de Qwen con tokens especiales `<|im_start|>` y `<|im_end|>`.
- Ejecucion nativa en MLX (Apple Silicon) mediante `mlx` y `mlx-lm`.
- No incluye, en esta build, procesamiento de imagen: el autor indica que para entradas de imagen se use la variante GGUF.
- Tool calling, agentes, vision, audio y modo de razonamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda semantica en aplicaciones locales de Apple Silicon: indexar documentos con vectores de 256 o 64 dimensiones y consultar con `wemm_mlx.encode`, reduciendo el almacenamiento del indice sin perder calidad apreciable (coseno de 0,99886 a 256 dimensiones).
- RAG sobre corpus tecnicos: usar los embeddings como recuperador denso en un pipeline de generacion aumentada, con la ventaja de que el encoder cabe en memoria unificada de un Mac.
- Deduplicacion y agrupamiento de documentos: calcular similitudes coseno por lotes y aplicar clustering; la dimension 64 permite procesar volumenes grandes con coste minimo.
- Filtrado de articulos cientificos: el rendimiento medido en SciFact (nDCG@10 de 0,8025, Recall@10 de 0,9277) lo hace adecuado para recuperacion de evidencia en dominios cientificos.
- Sistemas de recomendacion por contenido: generar embeddings de descripciones y calcular vecinos mas cercanos para sugerir items similares.
- Clasificacion zero-shot por prototipos: construir un vector medio por clase y asignar etiquetas por similitud, sin entrenamiento adicional.
- Enrutamiento semantico de consultas: decidir a que agente o herramienta enviar una peticion comparando el embedding de la consulta con descripciones precalculadas.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son la fidelidad frente a BF16 y la evaluacion en SciFact de esta build de 6 bits, medidas en MLX CUDA sobre NVIDIA H200:

| Build | Tamano (bytes) | Coseno 4096 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6.449.118.001 | 0,99831 | 0,99886 | 0,99930 | 0,8025 | 0,9277 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numericas contra otros encoders.

## Requisitos de hardware

- Tamano de pesos: 6,5 GB en disco (6.449.118.001 bytes), lo que da una cota inferior de memoria para inferencia; el autor no publica medidas de VRAM ni de memoria unificada pico.
- Plataforma objetivo: MLX sobre Apple Silicon (memoria unificada); la evaluacion de precision se hizo en NVIDIA H200 con MLX CUDA.
- GPU consumer: cabe en Mac con 16 GB o mas de memoria unificada; en NVIDIA, una GPU de 16 GB o superior es una referencia razonable para un modelo de 6,5 GB, aunque no se proporcionan cifras oficiales.
- Opciones de despliegue: `mlx` y `mlx-lm` con `snapshot_download` y el modulo incluido `wemm_mlx`; el autor enlaza una guia en modelzoo.xylolabs.com y la libreria ml-explore/mlx-lm. Existe alternativa GGUF para entradas de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/WeMM-Embedding-Omni-9B-MLX-6bit | 9B nominales | no disponible | safetensors MLX 6 bits | Apache-2.0 | Solo texto; 6,5 GB |
| Xylolabs/WeMM-Embedding-Omni-9B-MLX-8bit | 9B nominales | no disponible | safetensors MLX 8 bits | Apache-2.0 | Variante hermana de mayor precision |
| tencent/WeMM-Embedding-Omni-9B | 9B nominales | no disponible | safetensors | Apache-2.0 | Modelo base, pesos sin cuantizar |
| Xylolabs/WeMM-Embedding-Omni-9B-GGUF | 9B nominales | no disponible | GGUF | Apache-2.0 | Necesaria para entradas de imagen |

No se dispone de datos de benchmarks comparativos frente a encoders de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una deriva pequena pero no nula frente a BF16 (coseno de 0,99831 a 4096 dimensiones); para aplicaciones sensibles a similitudes muy finas conviene evaluar la variante de 8 bits.
- Esta build no soporta entradas de imagen pese al sufijo "Omni" del modelo base; para vision hay que usar la variante GGUF.
- El recuento de parametros no esta verificado y no se han publicado datos de contexto maximo ni de idiomas, lo que impide confirmar el comportamiento multilingue.
- El pooling y el formato de prompt son especificos (token ``, plantilla chat de Qwen): usar otra plantilla degrada la calidad de los vectores.
- Riesgo de sesgos y alucinacion del modelo base no documentado en la informacion disponible; al ser un encoder, el riesgo de alucinacion se traslada al sistema de recuperacion que lo consume.
- Licencia Apache-2.0 con `LICENSE` y `NOTICE` incluidos, compatible con uso comercial, pero deben conservarse los avisos.
- El rodaje de inferencia es MLX: fuera de Apple Silicon o de MLX CUDA no hay soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-MLX-6bit
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Variante en 8 bits: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-MLX-8bit
- Variante GGUF: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/wemm-embedding-omni-9b-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Benchmarks completos del autor: `BENCHMARKS.md` en el repositorio del modelo
