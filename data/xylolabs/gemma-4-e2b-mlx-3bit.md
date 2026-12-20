# Xylolabs/gemma-4-E2B-MLX-3bit

## Resumen

`Xylolabs/gemma-4-E2B-MLX-3bit` es una cuantizacion a 3 bits en formato MLX del modelo base `google/gemma-4-E2B`, publicada por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El artefacto pesa 2,542 GB en disco y esta disenado especificamente para equipos con memoria unificada limitada, como un MacBook Air o un Mac mini de 8 GB.

La cuantizacion se ha realizado con el metodo OBS/GPTQ sobre pesos MLX de 3 bits afines (escalas en bfloat16, tamano de grupo 64, con embeddings, cabeza de salida y atencion en bits superiores). El autor reporta metricas de fidelidad frente a la referencia exacta MLX BF16 del modelo base: divergencia KL media de 0,176556 y acuerdo top-1 del 80,97% en WikiText-2, con un 7/7 en la comprobacion de respuestas.

Es relevante porque demuestra que un modelo de la familia Gemma 4 puede ejecutarse en portatiles Apple con 8 GB de memoria unificada, a costa de una perdida de fidelidad notable respecto a las variantes de 4, 6 y 8 bits del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-E2B`, familia Gemma 4; detalles de arquitectura no incluidos en la informacion proporcionada) |
| Parametros totales | no disponible (el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits afines MLX (escalas bfloat16, grupo 64, embeddings/cabeza/atencion en bits superiores); cuantizado con OBS/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base `google/gemma-4-E2B` en la documentacion proporcionada: no se especifica si es un transformer denso, un modelo MoE o una arquitectura hibrida, ni el numero de capas, dimensiones o cabezas de atencion.

Respecto al proceso de cuantizacion, el autor indica que los pesos se generaron con OBS/GPTQ sobre el modelo base en formato MLX, con cuantizacion afín de 3 bits, escalas en bfloat16 y tamano de grupo 64, manteniendo embeddings, cabeza de salida y capas de atencion en precision superior. La evaluacion de fidelidad se realizo en `mlx-lm` contra la referencia exacta MLX BF16, con `bos=2` y fragmentos de 512 tokens (40 fragmentos de WikiText-2, 20 de Chat y 20 de Held-out). No se menciona entrenamiento adicional, RLHF, DPO ni innovaciones tecnicas mas alla de la propia cuantizacion.

## Capacidades

- Generacion de texto en ingles (unico idioma verificado en las pruebas de evaluacion del autor).
- Ejecucion local en Apple Silicon mediante `mlx-lm` (version 0.32.2 indicada en la model card).
- Inferencia en memoria muy reducida: 2,542 GB de pesos, apta para equipos con 8 GB de memoria unificada.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible.

## Casos de uso

- Prototipado local en MacBook Air o Mac mini de 8 GB: el modelo permite ejecutar generacion de texto con `mlx-lm` en equipos donde las variantes de 4, 6 u 8 bits (3,160 GB, 3,886 GB y 4,918 GB respectivamente) no caben con holgura. Es adecuado para pruebas de concepto y desarrollo offline.
- Generacion de texto en aplicaciones de escritorio para macOS: al integrarse via `mlx-lm`, puede embeberse en herramientas nativas de Apple Silicon que necesiten completar texto o generar respuestas sin conexion a la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con metricas KL y top-1 frente a las variantes de 4, 6 y 8 bits, lo que lo convierte en un caso de estudio para medir el impacto de la cuantizacion a 3 bits en modelos Gemma 4.
- Procesamiento por lotes en memoria restringida: con 2,542 GB de pesos, deja margen en equipos de 8 GB para cache KV y procesamiento de secuencias, aunque la longitud de contexto no esta documentada.
- Educacion e investigacion sobre cuantizacion: sirve para reproducir el metodo OBS/GPTQ aplicado a MLX y analizar la degradacion de fidelidad (KL media de 0,176556 frente a 0,027182 en 4 bits).
- Despliegue en entornos aislados o sin GPU dedicada: al ejecutarse en CPU/GPU integrada de Apple Silicon, es util en escenarios con requisitos de privacidad donde no se quiere enviar datos a servicios externos.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia exacta MLX BF16 (no benchmarks estandar como MMLU o HumanEval). Se comparan las cuatro variantes del mismo autor:

| Cuantizacion | Tamano | KL media | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,918 GB | 0,002538 | 0,002460 | 97,44% | 0,002426 | 98,08% | 0,002728 | 97,18% | 6/7 |
| MLX 6-bit | 3,886 GB | 0,004587 | 0,004603 | 96,39% | 0,004071 | 97,02% | 0,005087 | 95,94% | 7/7 |
| MLX 4-bit | 3,160 GB | 0,027182 | 0,026901 | 92,80% | 0,026750 | 93,04% | 0,027896 | 92,06% | 6/7 |
| **MLX 3-bit (este modelo)** | **2,542 GB** | **0,176556** | **0,189982** | **80,97%** | **0,166531** | **82,80%** | **0,173156** | **79,23%** | **7/7** |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 2,542 GB solo para pesos; con cache KV y overhead de `mlx-lm`, encaja en equipos Apple Silicon con 8 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (MacBook Air, Mac mini, MacBook Pro, Mac Studio). No hay soporte documentado para GPU NVIDIA o AMD.
- Cabe en consumer GPU: si, en equipos Apple con 8 GB de memoria unificada; el autor recomienda esta variante de 3 bits para MacBook Air / Mac mini de 8 GB y la de 8 bits para MacBook Pro / Mac Studio de 16 GB o mas.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 indicada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Comparativa con las otras cuantizaciones del mismo modelo base publicadas por Xylolabs:

| Modelo | Tamano | KL media | Top-1 WikiText-2 | Licencia | Hardware objetivo |
|---|---:|---:|---:|---|---|
| `Xylolabs/gemma-4-E2B-MLX-3bit` | 2,542 GB | 0,176556 | 80,97% | Apache 2.0 | Apple Silicon 8 GB |
| `Xylolabs/gemma-4-E2B-MLX-4bit` | 3,160 GB | 0,027182 | 92,80% | Apache 2.0 | Apple Silicon 8-16 GB |
| `Xylolabs/gemma-4-E2B-MLX-6bit` | 3,886 GB | 0,004587 | 96,39% | Apache 2.0 | Apple Silicon 16 GB |
| `Xylolabs/gemma-4-E2B-MLX-8bit` | 4,918 GB | 0,002538 | 97,44% | Apache 2.0 | Apple Silicon 16 GB+ |

Comparativa con modelos de otros autores: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad significativa: la KL media (0,176556) es aproximadamente 6,5 veces mayor que la de la variante de 4 bits y 69 veces mayor que la de 8 bits; el acuerdo top-1 cae al 80,97% en WikiText-2.
- El propio autor indica que "MLX 3-bit is below 4.5 bits per weight: for memory-limited use", es decir, es una cuantizacion orientada a memoria restringida, no a maxima calidad.
- No hay datos sobre sesgos, riesgo de alucinacion, limitaciones de contexto ni idiomas soportados mas alla del ingles evaluado.
- Restricciones de licencia: Apache 2.0, con avisos de cambios en el archivo `NOTICE`; el modelo base es `google/gemma-4-E2B`, por lo que conviene revisar tambien la licencia del upstream.
- Solo ejecutable en hardware Apple Silicon mediante `mlx-lm`; no hay pesos en GGUF ni safetensors estandar para otros runtimes.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- El repositorio tiene 336 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e2b-mlx-3bit/
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
