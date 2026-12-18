# staccs/gemma-3-27b-it-lecore-mlx

## Resumen

`staccs/gemma-3-27b-it-lecore-mlx` es una cuantizacion de 3 bits en formato MLX del modelo `google/gemma-3-27b-it`, publicada por el usuario staccs. Se trata de un "open bake": un experimento de cuantizacion mixta por capas (mezcla de 2, 3 y 4 bits segun la sensibilidad medida de cada tensor lineal) que reduce los pesos a unos 11,79 GB para ejecutarse en Apple Silicon mediante `mlx-lm`. No es un modelo nuevo: hereda arquitectura, tokenizador y capacidades del Gemma 3 27B instruct de Google, y solo modifica la representacion numerica de los pesos.

El interes practico esta en la metodologia de asignacion de bits: en lugar de aplicar una cuantizacion uniforme, el autor mide el dano (divergencia KL sobre distribuciones de siguiente token) de bajar cada tensor a 2, 3 o 4 bits y reparte el presupuesto de bits de forma codiciosa. El resultado es una perplexity en WikiText-2 de 12,5122 frente a 13,1617 de una cuantizacion MLX 3-bit estandar, con un tamano practicamente identico (11,79 GB frente a 11,82 GB).

La ficha se centra en los datos verificables de la model card. Conviene advertir de entrada que el repositorio es experimental, con un estado de "gate" en `pending`, afirmaciones previas retiradas por el autor y una documentacion que mezcla resultados medidos con referencias a circuitos y manifiestos no presentes en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de `google/gemma-3-27b-it`; detalles concretos de capas no disponibles en la model card) |
| Parametros totales | No disponible (el autor indica explicitamente que el recuento de parametros del Hub no esta verificado; el modelo base se denomina 27B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso emplea `--max-kv-size 8192` |
| Tipos de cuantizacion | MLX 3-bit affine "lecore", con mezcla por capa: histograma de tensores lineales {2 bits: 57, 3 bits: 271, 4 bits: 106, 8 bits: 0}; embeddings a 4 bits, `lm_head` a 6 bits, group size 64 |
| Idiomas soportados | Ingles (etiqueta `language: en` en el repositorio); capacidades multilingues del modelo base no documentadas aqui |
| Licencia | Gemma (terminos de licencia de Google) |
| Formato de pesos | safetensors (MLX), 3 ficheros de 5,36 GB, 5,36 GB y 1,06 GB; pesos totales ~10,98 GiB (11,79 GB), repo 14,9 GB |
| Libreria de ejecucion | mlx-lm (Apple Silicon) |
| Tasa de bits efectiva | 3,491 bpw (bits enteros + 0,5 por escala/bias bf16 cada grupo de 64) |
| Modelo base | `google/gemma-3-27b-it` |

## Arquitectura y entrenamiento

Este repositorio no entrena ningun modelo: parte de los pesos de `google/gemma-3-27b-it` y aplica un proceso de cuantizacion post-entrenamiento. La arquitectura subyacente es la del Gemma 3 27B instruct de Google (transformer decoder-only con atencion por ventanas deslizantes segun la documentacion publica del modelo base); la model card de esta cuantizacion no detalla numero de capas, dimensiones ni cabezas de atencion.

El procedimiento de cuantizacion se describe con precision. Primero, cada tensor lineal del decoder se cuantiza de forma aislada con MLX affine (group size 64 durante la medicion) a 2, 3 y 4 bits, y se mide el dano como KL(fp16 || cuantizado) sobre las distribuciones de siguiente token en una mezcla de calibracion: 3066 tokens de entrenamiento de WikiText-2, 1022 tokens de codigo Python y una sonda estructurada propia (prosa, codigo, SQL, markdown). Despues, la asignacion de bits es codiciosa: se parte de 4 bits en todos los tensores y se aplica repetidamente la degradacion con menor dano medido por byte ahorrado hasta encajar en el presupuesto de tamano. La conversion final se hace con `mlx_lm.convert` y un `quant_predicate` por capa. No hay datos de RLHF, DPO ni entrenamiento adicional en esta publicacion; el ajuste instruct viene integrado en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat (`chat_template.jinja` incluida en el repositorio).
- Razonamiento y matematicas: el modelo base es instruct y la cuantizacion conserva un rendimiento medido de 89,0% en GSM8K strict en el subconjunto evaluado.
- Conocimiento general: 75,1% en MMLU 5-shot sobre el subconjunto de 10 preguntas por asignatura.
- Generacion de codigo: evaluada indirectamente mediante perplexity en un slice de codigo Python (5,4731 frente a 4,9757 del bf16 de referencia).
- Capacidades del modelo base Gemma 3 27B (multimodalidad, tool calling, contexto largo) no estan documentadas ni verificadas en esta cuantizacion; el repositorio se etiqueta como `gemma3_text` y `text-generation`.
- No se documenta soporte de agentes, function calling ni modo de razonamiento explicito en la model card de esta cuantizacion.

## Casos de uso

- Inferencia local en Mac con memoria unificada de 24 GB o mas: los pesos ocupan 10,98 GiB y el autor indica que caben en 24 GB, 36 GB y 128 GB (Strix Halo), lo que permite ejecutar un modelo de clase 27B en un portatil Apple Silicon sin GPU dedicada.
- Prototipado de asistentes conversacionales en ingles: el repositorio incluye plantilla de chat y `generation_config.json`, de modo que se puede levantar un chat multi-turno con `mlx-lm` y una ventana KV configurable (el ejemplo usa 8192).
- Evaluacion de tecnicas de cuantizacion mixta: el repositorio publica el histograma de bits por tensor y las metricas de perplexity, por lo que sirve como referencia reproducible para comparar estrategias de asignacion de bits (lecore frente a 3-bit uniforme).
- Generacion asistida de codigo en entornos con restricciones de memoria: la perplexity en codigo Python (5,4731) se mantiene cerca de la referencia bf16 (4,9757), lo que lo hace util para autocompletado o generacion de scripts en local.
- Tareas de razonamiento matematico de dificultad media en local: el 89,0% en GSM8K strict del subconjunto evaluado sugiere que la cuantizacion no destruye la capacidad aritmetica del modelo base.
- Servicio de generacion de texto en un Mac Studio o mini como backend interno: `mlx-lm` expone generacion por linea de comandos y servidor, adecuado para entornos de desarrollo o demos con pocos usuarios concurrentes.
- Banco de pruebas para pipelines de cuantizacion: el script de medicion KL y el `quant_predicate` descritos permiten replicar el metodo sobre otros modelos de la familia Gemma.

## Benchmarks y rendimiento

Perplexity sobre pesos exactamente publicados (tensores MLX dequantizados con `mx.dequantize` y ejecutados en bf16 sobre GPU; secuencia 512):

| Modelo | Tamano (GB, pesos) | bpw | WikiText-2 ppl (32704 tok) | Python-code ppl (8176 tok) |
|---|---|---|---|---|
| bf16 de referencia | no disponible | 16 | 10,7867 | 4,9757 |
| Este repo (leCore Unicron mix) | 11,79 | 3,491 | 12,5122 | 5,4731 |
| MLX 3-bit estandar, group 64 | 11,82 | 3,500 | 13,1617 | 5,5558 |

Benchmarks con lm-eval-harness 0.4.9 sobre los pesos publicados dequantizados a bf16 en GPU. MMLU 5-shot sobre las 10 primeras preguntas de cada una de las 57 asignaturas; GSM8K 5-shot sobre los 100 primeros problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). El autor advierte de que son subconjuntos y que cabe esperar ±2-4 puntos de ruido de muestreo:

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 75,1% | 89,0% | 89,0% |
| MLX 3-bit affine estandar, group 64 (simulado) | 75,3% | 68,0% | 74,0% |

No se publicaron benchmarks de tareas downstream adicionales.

## Requisitos de hardware

- VRAM/memoria para inferencia: pesos de 10,98 GiB (11,79 GB); el autor indica que caben en 24 GB, 36 GB y 128 GB (Strix Halo). El total del repositorio es de 14,85 GiB.
- En un Mac de 36 GB puede ser necesario elevar el limite de memoria cableada de la GPU: `sudo sysctl iogpu.wired_limit_mb=30000`.
- GPU recomendadas: Apple Silicon con memoria unificada (el autor menciona 24 GB, 36 GB y Strix Halo de 128 GB). No hay soporte documentado para CUDA ni ROCm en este commit; los loaders de TensorFold para ROCm, MLX y MPS estan en PRs abiertos y el autor afirma que todavia no se ha generado ningun token desde esos checkpoints.
- Cabe en GPU de consumo: si, en Mac con 24 GB o mas de memoria unificada; no hay datos de ejecucion en RTX 4090 u otras GPU de consumo con CUDA.
- Opciones de despliegue: `mlx-lm` (unica via documentada y probada). No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `staccs/gemma-3-27b-it-lecore-mlx` | clase 27B (recuento no verificado) | no disponible (ejemplo con KV de 8192) | MMLU 75,1%; GSM8K strict 89,0% (subconjuntos); ppl WikiText-2 12,5122 | Gemma | MLX safetensors, 138 descargas |
| `google/gemma-3-27b-it` (bf16) | clase 27B | no disponible en esta ficha | ppl WikiText-2 10,7867 (referencia del autor) | Gemma | Repositorio con acceso restringido (gated) |
| MLX 3-bit affine estandar, group 64 (simulado) | clase 27B | no disponible | MMLU 75,3%; GSM8K strict 68,0%; ppl 13,1617 | Gemma | Cuantizacion de referencia del autor |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio experimental: el estado del "gate" figura como `pending` porque el autor no pudo acceder al repositorio con acceso restringido de `google/gemma-3-27b-it` (error 403), por lo que la identidad del modelo base no esta verificada en este commit.
- El autor retira explicitamente afirmaciones de la model card anterior sobre circuitos, SHA-256, QWork/1 y Leanify/1; no deben considerarse validas.
- El repositorio incluye un fichero `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre y un modo de circuitos en `pending bake`: no hay evidencia de que esos circuitos funcionen.
- La documentacion mezcla contenido tecnico con promocion de un servicio de radio externo (`fullstacc.fun`); no aporta informacion tecnica.
- Solo se declara ingles como idioma; no hay evaluacion multilingue.
- Las evaluaciones se hicieron sobre subconjuntos pequenos (10 preguntas por asignatura en MMLU, 100 problemas en GSM8K), con ±2-4 puntos de ruido de muestreo; la perplexity de contexto corto no garantiza calidad en usos reales.
- La cuantizacion a 3 bits degrada la perplexity frente al bf16 de referencia (12,5122 frente a 10,7867 en WikiText-2); conviene validar salidas en el caso de uso concreto.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google, que incluyen obligaciones de uso aceptable y requisitos de atribucion; no es una licencia permisiva tipo Apache o MIT.
- Solo se ha probado en Apple Silicon con `mlx-lm`; no hay soporte verificado en CUDA, ROCm ni otros runtimes.
- Riesgo de alucinacion y sesgos: no documentados en la model card; heredados del modelo base Gemma 3 27B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/gemma-3-27b-it-lecore-mlx
- Modelo base: https://huggingface.co/google/gemma-3-27b-it
- PRs de TensorFold (loaders ROCm, MLX, MPS): https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Enlace promocional incluido en la model card (sin relacion tecnica): https://fullstacc.fun
- Los resultados de busqueda web sobre "staccs" corresponden a un juego de cartas homonimo y no guardan relacion con este modelo.
