# Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit

## Resumen

`Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit` es una version cuantizada a 8 bits del modelo multimodal de embeddings `ibm-granite/granite-embedding-748m-vision-r2` de IBM, convertida y publicada por Xylolabs para su uso con la libreria `mlx-vlm` en hardware Apple Silicon. El modelo resuelve tareas de recuperacion de informacion multimodal (document retrieval): genera representaciones vectoriales densas tanto de texto como de imagenes de documentos, permitiendo busquedas combinadas sobre paginas escaneadas y consultas textuales.

La arquitectura combina un codificador de texto `modernvbertr2_granite_naflex` con un codificador visual SigLIP2 y un conector Q-Former, con 748 millones de parametros en el modelo base. En esta variante se mantienen en BF16 el codificador visual, las posiciones y las normalizaciones, mientras que el codificador de texto, el Q-Former y las matrices de proyeccion se cuantizan a 8 bits con cuantizacion afin de grupo 64. El repositorio ocupa 1,2 GB.

Su relevancia actual estriba en que ofrece recuperacion documental multimodal de grado empresarial (evaluada sobre ViDoRe en el modelo original) ejecutable localmente en Apple Silicon con una perdida de fidelidad numerica minima: la similitud coseno respecto a BF16 es de 0,999876 en texto y 0,999849 en imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `modernvbertr2_granite_naflex` (encoder de texto) + SigLIP2 (encoder visual) + Q-Former (conector) |
| Parametros totales | 748M (denominacion del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine con grupo 64 (encoder de texto, Q-Former y proyecciones); BF16 en encoder visual, posiciones y normas |
| Idiomas soportados | no disponible (la evaluacion de precision usa 18 consultas multilingues) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria `mlx-vlm`) |

## Arquitectura y entrenamiento

El modelo base combina un backbone textual `modernvbertr2_granite_naflex` con un encoder visual SigLIP2 y un conector Q-Former que alinea las representaciones visuales con el espacio textual. Emite dos tipos de representacion por entrada: un embedding CLS de 768 dimensiones de vectores unicos y token embeddings de 128 dimensiones compatibles con la puntuacion ColBERT MaxSim. La variante aqui descrita es una conversion cuantizada a 8 bits realizada por Xylolabs: se aplica cuantizacion afin de grupo 64 conservando en BF16 el encoder visual, las posiciones y las normas.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO, evaluacion ViDoRe) estan documentados en la model card del modelo original de IBM y no se reproducen en esta conversion. La conversion parte del commit `7998c8b63ecc` del modelo `ibm-granite/granite-embedding-748m-vision-r2`. Xylolabs publica tambien variantes de 6, 5 y 4 bits con su propia tabla de precision frente a BF16.

## Capacidades

- Generacion de embeddings de texto para consultas y documentos.
- Generacion de embeddings de imagen para paginas renderizadas de documentos.
- Recuperacion multimodal documento-a-consulta (document retrieval), con puntuacion por producto escalar de embedding CLS.
- Puntuacion multi-vector con ColBERT MaxSim a partir de los token embeddings de 128 dimensiones.
- Soporte de procesamiento por lotes de consultas y de imagenes mediante el procesador de `mlx-vlm`.
- Servicio como endpoint compatible con OpenAI `/v1/embeddings` mediante `python -m mlx_vlm.server --embedding-model ...`.
- Sin generacion de texto: es un modelo de extraccion de características (pipeline `feature-extraction`).

## Casos de uso

- Busqueda semantica en corpus de documentos escaneados: indexar las paginas como imagenes y consultar con texto en lenguaje natural, usando un embedding CLS de 768 dimensions por pagina y el producto escalar frente a la consulta.
- Recuperacion de informacion regulatoria o financiera: el ejemplo de la model card puntua la pregunta "How much did revenue grow in Q3?" contra paginas de documento, escenario tipico de analisis de informes.
- Re-ranking de resultados con ColBERT MaxSim: la puntuacion multi-vector sobre token embeddings de 128 dimensions mejora el orden de los documentos candidatos frente a la similitud simple.
- Asistente de conocimiento interno sobre Apple Silicon: al ejecutarse en MLX, la recuperacion se puede llevar a portatiles y estaciones Mac sin GPU NVIDIA, con el endpoint `/v1/embeddings` integrado en un backend RAG.
- Busqueda multimodal de paginas de manuales o catalogos: consulta textual contra imagenes de paginas y viceversa, cubriendo tablas y figuras que un pipeline solo textual no indexaria.
- Prototipado de sistemas RAG sobre documentos PDF con evaluacion local: la comparacion con BF16 en `mlx-vlm` 0.8.5 en Apple M4 permite validar que la perdida frente a la version sin cuantizar es despreciable (coseno > 0,9998).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si publica una evaluacion de fidelidad numerica frente a BF16, medida en Apple M4 con `mlx-vlm` 0.8.5 sobre 18 consultas multilingues, 18 documentos de texto y 12 paginas renderizadas:

| Variante | Tamano | Coseno texto | Coseno imagen | Top-1 texto | Top-1 MaxSim | MAE MaxSim |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,187 GB | 0,999876 | 0,999849 | 100,0% | 100,0% | 0,0085 |
| Xylolabs MLX 6-bit | 1,104 GB | 0,999223 | 0,998960 | 100,0% | 100,0% | 0,0271 |
| Xylolabs MLX 5-bit | 1,063 GB | 0,997098 | 0,996270 | 100,0% | 100,0% | 0,0504 |
| Xylolabs MLX 4-bit | 1,022 GB | 0,989382 | 0,982670 | 100,0% | 100,0% | 0,1061 |

## Requisitos de hardware

- Plataforma de ejecucion: Apple Silicon con MLX; la model card reporta mediciones en Apple M4.
- Tamano de pesos: repositorio de 1,2 GB en safetensors. El dato de VRAM es aproximado y no se ha verificado de forma independiente; cabe esperar que se acerque al tamano del repositorio mas el estado de ejecucion de la libreria.
- No se ha detallado VRAM estimada ni requisitos de GPU NVIDIA (CUDA) en la informacion disponible; esta variante esta orientada a MLX y no se garantiza su carga en vLLM, llama.cpp o TGI.
- Despliegue: `mlx-vlm` en Python y servidor HTTP con `python -m mlx_vlm.server --embedding-model Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit` que expone `/v1/embeddings`.
- Latencia y throughput: no disponible; solo consta que la evaluacion se ejecuto en Apple M4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit | 748M (base) | no disponible | Apache 2.0 | Hugging Face, MLX | Cuantizado 8 bits, coseno texto 0,999876 frente a BF16 |
| ibm-granite/granite-embedding-748m-vision-r2 | 748M | no disponible | Apache 2.0 | Hugging Face | Modelo original en BF16; referencia de evaluacion ViDoRe |
| Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit | 748M (base) | no disponible | Apache 2.0 | Hugging Face, MLX | 1,022 GB; coseno texto 0,989382, MAE MaxSim 0,1061 |
| Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit | 748M (base) | no disponible | Apache 2.0 | Hugging Face, MLX | 1,104 GB; coseno texto 0,999223, MAE MaxSim 0,0271 |

## Limitaciones y advertencias

- Es un modelo de embeddings, no de generacion: no responde preguntas ni produce texto; solo vectores.
- La evaluacion de precision se limita a 18 consultas multilingues, 18 documentos de texto y 12 paginas renderizadas; el conjunto es pequeno y no cubre todos los dominios.
- El recuento de parametros viene de la denominacion del modelo base y aparece marcado como sin verificar; no se debe inferir VRAM del mismo.
- Idiomas soportados no documentados en la ficha; la model card solo indica que las consultas de evaluacion son multilingues.
- Restriccion de plataforma: la cuantizacion es affine MLX con grupo 64 y los pesos estan en formato MLX; el modelo esta pensado para `mlx-vlm` y no se documenta compatibilidad con otros runtimes (vLLM, llama.cpp, TGI).
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo original para conocer los datos de entrenamiento y sus condiciones.
- Riesgo de deriva: la fidelidad frente a BF16 cae al bajar a 4 bits (coseno imagen 0,982670); para produccion con requisitos estrictos es preferible 8 o 6 bits.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Variante 6-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit
- Variante 5-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit
- Variante 4-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/granite-embedding-748m-vision-r2-mlx-8bit/
- Repositorio `mlx-vlm`: https://github.com/Neywa-Labs/mlx-vlm
