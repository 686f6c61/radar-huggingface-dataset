# philbert440/Qwen4-35B-A3B-MLX-4bit

## Resumen

Qwen4-35B-A3B-MLX-4bit es una cuantizacion mixta en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba). La ficha corresponde al trabajo de cuantizacion de philbert440, publicado en Hugging Face, que convierte los pesos originales en safetensors optimizados para ejecucion en Apple Silicon mediante la libreria MLX y mlx-vlm. El modelo base es un transformer de tipo Mixture of Experts (MoE) con capacidades de vision y texto (pipeline image-text-to-text), disenado para tareas de razonamiento, generacion de codigo y comprension de imagenes.

La relevancia de esta variante concreta radica en que reduce el peso del modelo a 34,9 GB de payload tensorial (4,986 bits promedio por peso) manteniendo una asignacion de bits no uniforme: las proyecciones de los expertos enrutados del MoE se cuantizan a 4 y 5 bits, mientras que embeddings, lm_head, gates del router, expertos compartidos y proyecciones criticas (GDN/QSA, hyper-connections, indexer) se conservan a 8 bits. Esto permite ejecutar un modelo de casi 56.000 millones de parametros totales en hardware de consumo de Apple con memoria unificada suficiente, sin recurrir a GPUs de datacenter.

El contexto nativo declarado es de 1.048.576 tokens (1M) con rope_theta de 10.000.000 y sin escalado YaRN ni RoPE, lo que lo situa en la gama de modelos de contexto ultralargo. La licencia del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal con atencion dispersa QSA y proyecciones GDN; pesos cuantizados en MLX |
| Parametros totales | 55.964.637.075 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun la denominacion A3B del modelo base) |
| Longitud de contexto | 1.048.576 tokens (contexto nativo, rope_theta 10.000.000, sin YaRN/RoPE scaling) |
| Tipos de cuantizacion | Mixta affine con group_size=64: 4 bits (208 tensores), 5 bits (40 tensores), 8 bits (646 tensores); media 4,986 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 34,88 GB de payload tensorial; repo de 34,9 GB con 26 archivos verificados por SHA256SUMS |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con atencion dispersa QSA (Qwen Sparse Attention) y proyecciones GDN, segun se deduce de la receta de cuantizacion, que menciona explicitamente tensores `GDN/QSA projections`, `hyper-connections`, `router gates`, `shared experts` e `indexer.index_qk_proj`. La presencia de un `indexer` y de atencion dispersa sugiere un mecanismo de seleccion de tokens o bloques relevantes para sostener el contexto de 1M tokens con coste computacional sublineal. El modelo es multimodal (image-text-to-text), con bloques de vision cuantizados a 4 bits.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible: no se detallan el numero de tokens, la composicion del dataset ni si hubo RLHF, DPO u otras fases de alineamiento. Tampoco se especifica el proceso de entrenamiento de la torre de vision. La innovacion tecnica documentada en esta ficha es la propia receta de cuantizacion mixta: proteccion a 5 bits de las proyecciones `switch_mlp.down_proj` de los expertos enrutados, y a 8 bits de embeddings, lm_head, gates del router, expertos compartidos y proyecciones del indexer, lo que preserva la precision en las rutas criticas de enrutamiento y salida mientras comprime agresivamente el resto. La verificacion se realizo con `mlx_vlm.load` y una prueba de inferencia.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de contexto de hasta 1.048.576 tokens.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), con torre de vision integrada.
- Generacion de codigo y matematicas (capacidad heredada del modelo base Qwen4, no documentada con benchmarks en esta ficha).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para esta variante.
- Razonamiento agente y multi-paso: no confirmado explicitamente, aunque el contexto de 1M tokens lo hace viable.
- Capacidades multilingues: no disponibles en la documentacion de esta ficha.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.
- Inferencia local en Apple Silicon mediante MLX y mlx-vlm.

## Casos de uso

- Analisis de documentos largos en local: con 1M tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de codigo extensas en una sola pasada sobre un Mac con memoria unificada suficiente, sin fragmentacion ni recuperacion externa.
- Comprension de imagenes y documentos escaneados: al ser image-text-to-text, permite extraer informacion de capturas, diagramas o PDFs rasterizados y responder preguntas sobre ellos en el mismo flujo conversacional.
- Asistente de codigo en estacion de trabajo Apple: la cuantizacion MLX 4-bit y el peso de 34,9 GB permiten ejecutar el modelo en Mac Studio o MacBook Pro de gama alta, integrandolo en editores o terminales mediante mlx-vlm.
- Prototipado de agentes con contexto largo: la ventana de 1M tokens facilita mantener historiales de herramientas, trazas y resultados intermedios sin truncar, util para experimentar con razonamiento multi-paso en local.
- Investigacion sobre cuantizacion mixta: el repo sirve como referencia reproducible de una receta con asignacion de bits por tipo de tensor (4/5/8 bits) y verificacion SHA256, util para estudiar el impacto de la cuantizacion en MoE multimodales.
- Procesamiento por lotes de imagenes y texto en pipelines offline: al no requerir GPU de datacenter, se puede desplegar en flotas de Mac para tareas de etiquetado, resumen o moderacion de contenido visual.
- Evaluacion comparativa de familias de cuantizacion: al existir variantes NVFP4A16, AWQ, GGUF, MLX 4-bit y MLX 6-bit del mismo modelo base, permite medir degradacion entre formatos en un mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el payload tensorial ocupa 34,88 GB; con overhead de runtime MLX y cache KV para contexto largo, se recomienda un minimo de 48 GB de memoria unificada y 64 GB o mas para contextos de cientos de miles de tokens.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2 Ultra, M3 Ultra, M4 Max y superiores). No es compatible de forma nativa con CUDA; para NVIDIA existen las variantes NVFP4A16, AWQ y GGUF del mismo autor.
- Cabe en GPU de consumo: si, en equipos Apple con 48-64 GB o mas de memoria unificada. No cabe en GPUs consumer NVIDIA de 24 GB en este formato MLX.
- Opciones de despliegue: mlx-vlm (libreria oficial de carga indicada en la model card). Para otros runtimes, usar las variantes GGUF (llama.cpp/Ollama) o AWQ (vLLM/TGI) publicadas por el mismo autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-4bit (esta ficha) | 55,96B totales / 3B activos | 1.048.576 | MLX safetensors 4,986 bpw | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B-MLX-6bit | no disponible | 1.048.576 (heredado) | MLX safetensors 6-bit | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-GGUF | no disponible | no disponible | GGUF (imatrix + MTP + mmproj) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-AWQ | no disponible | no disponible | W4A16-AWQ | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-NVFP4A16 | no disponible | no disponible | NVFP4A16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de modelos de terceros comparables en la informacion proporcionada; la comparativa se limita a las variantes de cuantizacion del mismo modelo base publicadas por el mismo autor.

## Limitaciones y advertencias

- La cuantizacion mixta a 4/5 bits en los expertos enrutados puede introducir degradacion en tareas sensibles a la precision numerica (matematicas, codigo, razonamiento profundo) respecto al modelo base en bf16; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El formato MLX solo se ejecuta de forma nativa en Apple Silicon; no es portable a CUDA sin conversion.
- El contexto de 1M tokens exige memoria proporcional al cache KV; en la practica, contextos muy largos pueden no caber en equipos de 48-64 GB o degradar el throughput.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan tasas ni mitigaciones especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base Qwen4-35B-A3B, no documentados en esta ficha.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue sin evaluacion.
- Soporte de tool calling y modo thinking no confirmados para esta variante.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen4-35B-A3B y de los datasets de entrenamiento originales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.
- La model card no documenta el proceso de entrenamiento del modelo base, lo que limita la evaluacion de riesgos de datos.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/philbert440/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4A16: https://huggingface.co/philbert440/Qwen4-35B-A3B-NVFP4A16
- Variante W4A16-AWQ: https://huggingface.co/philbert440/Qwen4-35B-A3B-AWQ
- Variante GGUF: https://huggingface.co/philbert440/Qwen4-35B-A3B-GGUF
- Variante MLX 6-bit: https://huggingface.co/philbert440/Qwen4-35B-A3B-MLX-6bit
- Repositorio del motor V100 y recetas: https://github.com/philbert440/qwen4-v100
