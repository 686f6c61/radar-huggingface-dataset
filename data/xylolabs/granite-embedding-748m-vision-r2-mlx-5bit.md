# Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit

## Resumen

`Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit` es una cuantizacion en 5 bits del modelo multimodal de embeddings `ibm-granite/granite-embedding-748m-vision-r2` de IBM, preparada por Xylolabs para su uso en Apple Silicon mediante la libreria `mlx-vlm`. El modelo original resuelve recuperacion de documentos multimodales (texto e imagen) generando embeddings densos de 768 dimensiones y representaciones multi-vector de 128 dimensiones (estilo ColBERT) para reranking fino.

La cuantizacion aplica un esquema affine de 5 bits con grupo de 64 sobre el codificador de texto, el conector Q-Former y las matrices de proyeccion, mientras que el codificador de vision SigLIP2, los embeddings posicionales y las capas de normalizacion permanecen en BF16. Segun la propia model card, esta version reduce el tamano a 1,063 GB y mantiene una similitud coseno de 0,997098 en texto y 0,996270 en imagen frente al modelo BF16 de referencia, con un 100 % de acierto top-1 en las pruebas realizadas.

Es relevante ahora porque permite ejecutar un modelo de retrieval multimodal de 748 millones de parametros en portatiles y equipos de sobremesa con chip Apple, habilitando busquedas sobre documentos escaneados o paginas renderizadas sin depender de GPU dedicadas. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `modernvbertr2_granite_naflex_qformer` (ModernBERT text encoder + SigLIP2 vision encoder + conector Q-Former) |
| Parametros totales | 748 millones (denominacion del modelo base); dato de parametros del checkpoint cuantizado no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 5 bits affine con grupo de 64 (MLX); codificador de vision, embeddings posicionales y normas en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria `mlx-vlm`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `modernvbertr2_granite_naflex_qformer`: un codificador de texto basado en ModernBERT, un codificador de vision SigLIP2 y un conector Q-Former que alinea las representaciones visuales con las textuales para producir embeddings conjuntos. El modelo produce embeddings CLS densos de 768 dimensiones para retrieval rapido y embeddings multi-vector de 128 dimensiones compatibles con similitud ColBERT MaxSim para reranking. Los datos de entrenamiento, la composicion del dataset y el proceso de ajuste (RLHF, DPO u otros) no estan disponibles en la informacion proporcionada; la model card remite a la del modelo base de IBM para esos detalles.

La conversion de Xylolabs es una cuantizacion post-entrenamiento (pesos cuantizados, no reentrenados) ejecutada con su pipeline `tensix-bfp-gptq` sobre la revision `7998c8b63ecc` del modelo original. Se aplica cuantizacion a 5 bits al codificador de texto, al conector Q-Former y a las matrices de proyeccion, manteniendo en BF16 el codificador de vision, los embeddings posicionales y adicionales, y las capas de normalizacion. Esta decision preserva la calidad de extraccion visual al tiempo que reduce el tamano del checkpoint en aproximadamente un 10 % respecto a la version de 8 bits (1,187 GB).

## Capacidades

- Generacion de embeddings de texto con vectores CLS de 768 dimensiones.
- Generacion de embeddings de imagen (paginas de documento renderizadas) en el mismo espacio vectorial que el texto.
- Retrieval multimodal texto-a-documento e imagen-a-texto compatible con simulitud coseno.
- Embeddings multi-vector de 128 dimensiones con puntuacion ColBERT MaxSim para reranking de candidatos.
- Tarea principal: extraccion de caracteristicas (`feature-extraction`) de tipo query y de documento.
- Soporte de servidor OpenAI-compatible para endpoint `/v1/embeddings` mediante `python -m mlx_vlm.server`.
- Ejecucion local en Apple Silicon mediante la libreria `mlx-vlm`.
- Soporte multilingue: la model card indica 18 consultas multilingues en las pruebas de precision, pero no especifica el listado de idiomas.
- No se ha documentado capacidad de generacion de texto, razonamiento, tool calling ni agentes; el modelo es exclusivamente un modelo de embeddings.

## Casos de uso

- Recuperacion de documentos escaneados: el modelo indexa paginas renderizadas como imagen y permite buscar en ellas con consultas en lenguaje natural, gracias a que su codificador SigLIP2 y el conector Q-Former comparten espacio de representacion con el codificador de texto.
- RAG multimodal sobre PDFs de empresa: integrado en pipelines de generacion aumentada, los vectores CLS de 768 dimensiones sirven para la primera fase de retrieval y el MaxSim de 128 dimensiones para un reranking barato en local.
- Busqueda semantica en portatiles Apple Silicon: al ocupar 1,063 GB en formato MLX y ejecutarse con `mlx-vlm`, permite construir indices de documentos y consultarlos en un MacBook sin GPU externa.
- Preguntas y respuestas sobre informes financieros: la model card incluye como ejemplo consultas como "How much did revenue grow in Q3?" frente a paginas de informe, un caso de uso realista si se combina con un generador de respuestas posteriores.
- Clasificacion y deduplicacion documental: los embeddings CLS permiten agrupar paginas similares o identificar duplicados comparando similitud coseno.
- Serving de embeddings como microservicio: el servidor `mlx_vlm.server` expone un endpoint `/v1/embeddings` compatible con OpenAI, lo que permite sustituir llamadas a APIs externas en aplicaciones ya desarrolladas contra ese esquema.
- Evaluacion de cuantizacion: los scripts y tablas de `BENCHMARKS.md` permiten reproducir la comparativa entre 4, 5, 6 y 8 bits frente a BF16 en Apple M4 para validar el impacto de la cuantizacion en las metricas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de evaluacion general (MMLU, HumanEval, ViDoRe, etc.) en la informacion disponible. La model card solo reporta una comparativa de fidelidad de la cuantizacion frente a BF16 en Apple M4 con `mlx-vlm` 0.8.5, sobre 18 consultas multilingues, 18 documentos de texto y 12 paginas renderizadas (embeddings CLS de 768 dimensiones y ColBERT MaxSim de 128 dimensiones):

| Cuantizacion | Tamano | Sim. cos. texto | Sim. cos. imagen | Text top-1 | MaxSim top-1 | MaxSim MAE |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1,187 GB | 0,999876 | 0,999849 | 100,0 % | 100,0 % | 0,0085 |
| MLX 6-bit | 1,104 GB | 0,999223 | 0,998960 | 100,0 % | 100,0 % | 0,0271 |
| **MLX 5-bit** | 1,063 GB | 0,997098 | 0,996270 | 100,0 % | 100,0 % | 0,0504 |
| MLX 4-bit | 1,022 GB | 0,989382 | 0,982670 | 100,0 % | 100,0 % | 0,1061 |

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: el checkpoint pesa 1,063 GB; la sobrecarga en tiempo de ejecucion (procesador, buffers intermedios, imagenes renderizadas) no esta cuantificada en la model card.
- GPU recomendadas: el modelo esta preparado para ejecucion en Apple Silicon con MLX; la model card reporta mediciones en Apple M4. No se indican datos para A100, H100 ni RTX 4090, y su uso en GPU CUDA requeriria otro formato (GGUF, safetensors nativo del modelo base) no distribuido en este repositorio.
- Cabe en GPUs consumer Apple Silicon: si, por su tamano de 1,063 GB y las mediciones realizadas en M4; no hay datos de compatibilidad con GPUs NVIDIA consumer.
- Opciones de despliegue: `mlx-vlm` (carga Python) y `mlx_vlm.server` para exponer un endpoint `/v1/embeddings` compatible con OpenAI. No se ha publicado soporte de vLLM, llama.cpp, Ollama ni TGI para esta cuantizacion.
- Latencia y throughput estimados: no disponibles. La model card menciona mediciones en M4 y remite a `accuracy-by-size.csv` y `BENCHMARKS.md`, pero no incluye cifras de latencia o throughput en el texto extraido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit | 748 M (base) | No disponible | MLX safetensors, 5-bit affine | Apache 2.0 | Hugging Face (157 descargas) |
| ibm-granite/granite-embedding-748m-vision-r2 | 748 M | No disponible | safetensors BF16 | Apache 2.0 | Hugging Face (modelo base) |
| Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit | 748 M (base) | No disponible | MLX safetensors, 8-bit affine | Apache 2.0 | Hugging Face |
| Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit | 748 M (base) | No disponible | MLX safetensors, 4-bit affine | Apache 2.0 | Hugging Face |

La eleccion entre las cuatro variantes MLX (4/5/6/8 bits) responde a un compromiso entre tamano (de 1,022 a 1,187 GB) y fidelidad de la cuantizacion (similitud coseno de texto de 0,989382 a 0,999876); todas mantienen 100 % de top-1 en el conjunto de pruebas de Xylolabs. No se dispone de comparativas frente a otros modelos de embeddings multimodales en la informacion proporcionada.

## Limitaciones y advertencias

- Las pruebas de fidelidad son muy reducidas (18 consultas, 18 documentos y 12 paginas); los porcentajes de top-1 al 100 % no deben extrapolarse a cargas reales.
- La cuantizacion 5-bit introduce un error de MaxSim MAE de 0,0504 frente a BF16, mas de diez veces mayor que el de 8-bit; para reranking exigente puede ser preferible 8-bit o BF16.
- La comparativa se realizo en Apple M4 con `mlx-vlm` 0.8.5; el comportamiento en otras versiones o en CUDA no esta verificado.
- La model card no detalla idiomas soportados ni sesgos conocidos; la evaluacion multilingue se limita a 18 consultas.
- No hay datos de alucinacion porque el modelo no genera texto; los riesgos propios son errores de recuperacion (falsos positivos y negativos) en el espacio de embeddings.
- No se documenta la longitud de contexto del codificador de texto, dato importante para indexar documentos largos.
- El modelo es de extraccion de caracteristicas y no admite generacion de texto; cualquier uso de tipo chat o QA requiere un modelo generador adicional.
- La distribucion en formato MLX lo hace practicamente inutilizable en entornos CUDA sin una conversion adicional no publicada en este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit
- Modelo base de IBM: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Variante 8-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/granite-embedding-748m-vision-r2-mlx-5bit/
- Repositorio mlx-vlm (fork Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- Repositorio del framework de conversion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks del autor: BENCHMARKS.md y accuracy-by-size.csv en el propio repositorio del modelo
- Licencia: LICENSE en el repositorio del modelo (Apache 2.0)
