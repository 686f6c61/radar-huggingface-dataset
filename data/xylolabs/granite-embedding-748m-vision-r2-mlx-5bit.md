# Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit

## Resumen

`Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit` es una cuantizacion a 5 bits en formato MLX del modelo multimodal de embeddings `ibm-granite/granite-embedding-748m-vision-r2` de IBM. Se trata de un modelo de extraccion de caracteristicas (feature-extraction) disenado para recuperacion documental multimodal: genera embeddings de texto y de imagenes de documentos en un espacio vectorial comun, lo que permite busqueda semantica sobre paginas escaneadas, PDF e imagenes combinadas con consultas textuales.

La relevancia de esta variante concreta es practica: reduce el peso del modelo a 1,063 GB (frente a 1,187 GB en 8 bits y 1,022 GB en 4 bits) manteniendo el codificador visual SigLIP2, las normas y los embeddings posicionales en BF16, mientras que el codificador de texto, el conector Q-Former y las matrices de proyeccion se cuantizan a 5 bits con cuantizacion afin de grupo 64. El objetivo es ejecutar inferencia en Apple Silicon (MLX) con una perdida de fidelidad minima respecto al modelo BF16 original.

El modelo base emplea la arquitectura `modernvbertr2_granite_naflex_qformer`, un codificador de texto tipo ModernBERT (con atencion no causal y soporte de longitud variable) acoplado a un codificador visual SigLIP2 mediante un Q-Former. El pipeline declarado es feature-extraction y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `modernvbertr2_granite_naflex_qformer` (codificador de texto ModernBERT + codificador visual SigLIP2 + conector Q-Former) |
| Parametros totales | 748M (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5-bit affine, group size 64 (variantes 4, 6 y 8 bits publicadas por el mismo autor) |
| Idiomas soportados | no disponible (la evaluacion del autor usa 18 consultas multilingues) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx-vlm` |
| Tamano del repo | 1.1 GB (pesos 5-bit: 1.063 GB) |
| Dimension de embedding | 768-dim single-vector CLS y 128-dim ColBERT MaxSim (multi-vector) |
| Pipeline | feature-extraction |
| Modelo base | `ibm-granite/granite-embedding-748m-vision-r2` (commit `7998c8b63ecc`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento nuevo. El autor (Xylolabs) convierte los pesos del modelo base de IBM a MLX con cuantizacion afin de 5 bits y grupo 64. La decision de diseno clave es selectiva: el codificador visual SigLIP2, los embeddings posicionales y adicionales, y las capas de normalizacion permanecen en BF16, mientras que el codificador de texto, el conector Q-Former y las matrices de proyeccion se cuantizan. Esto preserva la calidad de la representacion visual, que es la parte mas sensible para la recuperacion de documentos.

El modelo base combina un codificador de texto ModernBERT (variante `granite_naflex`, con atencion no causal y manejo de secuencias de longitud variable) con un codificador visual SigLIP2 y un Q-Former que alinea ambos espacios. Produce dos tipos de representacion: un embedding CLS unico de 768 dimensiones para recuperacion densa clasica, y embeddings por token de 128 dimensiones para puntuacion MaxSim estilo ColBERT (recuperacion multi-vector). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo etapas de RLHF o DPO; la model card remite a la ficha del modelo base de IBM para esos detalles.

## Capacidades

- Generacion de embeddings multimodales: texto, imagenes de documentos y consultas textuales en un espacio vectorial compartido.
- Recuperacion documental multimodal (document-retrieval): busqueda de paginas escaneadas o PDF a partir de consultas en lenguaje natural.
- Representacion single-vector (768-dim CLS) para indexacion densa y busqueda por similitud coseno.
- Representacion multi-vector (128-dim por token) para puntuacion MaxSim tipo ColBERT, con mayor precision en coincidencia fina.
- Soporte multilingue en la evaluacion del autor (18 consultas multilingues), aunque la lista oficial de idiomas no esta disponible.
- Servidor compatible con OpenAI para el endpoint `/v1/embeddings` mediante `python -m mlx_vlm.server --embedding-model`.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso. Es exclusivamente un extractor de caracteristicas.

## Casos de uso

- Busqueda semantica sobre archivos PDF escaneados: indexar cada pagina como embedding visual y recuperar las mas relevantes para una consulta textual, sin necesidad de OCR previo, gracias al codificador SigLIP2.
- Recuperacion aumentada (RAG) sobre documentacion corporativa mixta: combinar texto extraido y paginas renderizadas en un unico indice vectorial para que las consultas recuperen tanto fragmentos de texto como tablas o figuras.
- Busqueda de evidencia en informes financieros: la evaluacion del autor usa consultas como "How much did revenue grow in Q3?", un escenario tipico de localizacion de cifras en tablas y graficos.
- Clasificacion y deduplicacion de documentos: comparar embeddings CLS de 768 dimensiones para agrupar paginas similares o detectar duplicados en grandes volumenes.
- Reranking de resultados de busqueda: usar la puntuacion MaxSim multi-vector (128-dim) para reordenar candidatos recuperados por un buscador lexical o denso.
- Despliegue local en Apple Silicon: ejecutar el endpoint `/v1/embeddings` en un Mac con MLX para prototipos, demos o pipelines privados sin enviar documentos a la nube.
- Moderacion o filtrado de imagenes de documentos por similitud con patrones conocidos (formularios, identificaciones, facturas).

## Benchmarks y rendimiento

El autor publica una evaluacion de fidelidad frente al modelo BF16 en Apple M4 con `mlx-vlm` 0.8.5, sobre 18 consultas multilingues, 18 documentos de texto y 12 paginas renderizadas. No se publican benchmarks estandar (MMLU, HumanEval, ViDoRe) en la informacion disponible; la model card remite a la ficha del modelo base para la evaluacion ViDoRe.

| Cuantizacion | Tamano | Cos texto | Cos imagen | Top-1 texto | Top-1 MaxSim | MAE MaxSim |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1.187 GB | 0.999876 | 0.999849 | 100.0% | 100.0% | 0.0085 |
| MLX 6-bit | 1.104 GB | 0.999223 | 0.998960 | 100.0% | 100.0% | 0.0271 |
| **MLX 5-bit** | 1.063 GB | 0.997098 | 0.996270 | 100.0% | 100.0% | 0.0504 |
| MLX 4-bit | 1.022 GB | 0.989382 | 0.982670 | 100.0% | 100.0% | 0.1061 |

La variante de 5 bits mantiene un 100% de top-1 tanto en recuperacion de texto como en MaxSim, con una similitud coseno de 0.997 respecto a BF16 y un error absoluto medio de 0.0504 en MaxSim. Es el punto de equilibrio entre tamano (1.063 GB) y fidelidad: la caida de coseno frente a 6 bits es de aproximadamente 0.002, mientras que 4 bits ya baja a 0.989.

## Requisitos de hardware

- VRAM/unified memory estimada: alrededor de 1.1 GB para los pesos en 5 bits; con overhead de activaciones y procesador de imagenes, entre 1.5 y 2.5 GB en inferencia.
- Dispositivo objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). La evaluacion del autor se realizo en un Apple M4.
- No esta pensado para GPU NVIDIA/AMD: el formato es MLX, no GGUF ni safetensors estandar de PyTorch. Para CUDA habria que usar el modelo base de IBM.
- Cabe holgadamente en cualquier Mac con 8 GB de memoria unificada o mas.
- Despliegue: `mlx-vlm` (libreria Python), servidor integrado `python -m mlx_vlm.server --embedding-model` con API compatible OpenAI, y el Model Zoo de Xylolabs.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit` | 748M | no disponible | MLX safetensors, 5-bit | Apache 2.0 | 1.063 GB, cos 0.997 vs BF16 |
| `Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit` | 748M | no disponible | MLX safetensors, 8-bit | Apache 2.0 | 1.187 GB, cos 0.9999 vs BF16 |
| `Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit` | 748M | no disponible | MLX safetensors, 4-bit | Apache 2.0 | 1.022 GB, cos 0.989 vs BF16 |
| `ibm-granite/granite-embedding-748m-vision-r2` | 748M | no disponible | safetensors BF16 | Apache 2.0 | Modelo base original, referencia de calidad |

No se dispone de datos de otros modelos de embeddings multimodales comparables (por ejemplo, variantes de ColPali o ColQwen) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no responde preguntas ni genera texto; solo produce vectores.
- La evaluacion de fidelidad del autor es pequena (18 consultas, 18 documentos, 12 paginas) y no sustituye una validacion en el dominio de produccion.
- La cuantizacion a 5 bits introduce una deriva medible (cos 0.997, MAE MaxSim 0.0504); en tareas sensibles a ranking fino conviene comparar con 6 u 8 bits.
- Exclusivo de Apple Silicon via MLX: no se puede desplegar en GPU NVIDIA con vLLM, TGI o llama.cpp sin reconvertir al modelo base.
- La lista de idiomas soportados no esta declarada; la evidencia multilingue es limitada a las 18 consultas de la evaluacion.
- La longitud de contexto no esta documentada en la informacion disponible; el modelo base usa atencion no causal con longitud variable, pero el limite exacto debe consultarse en la ficha de IBM.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE de atribucion y la ficha del modelo base para condiciones de datos de entrenamiento.
- Riesgo de sesgo y alucinacion: al ser un extractor de caracteristicas, el riesgo se traslada a la recuperacion (falsos positivos por similitud superficial en documentos visualmente parecidos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Variante 8-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit
- Guia en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/granite-embedding-748m-vision-r2-mlx-5bit/
- Repositorio mlx-vlm (fork de Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de conversion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
