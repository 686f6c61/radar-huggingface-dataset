# Xylolabs/gemma-4-E2B-it-MLX-4bit

## Resumen

Xylolabs/gemma-4-E2B-it-MLX-4bit es una cuantizacion de 4 bits del modelo google/gemma-4-E2B-it, empaquetada en formato MLX para su ejecucion en hardware Apple Silicon. El trabajo lo firma Xylolabs, un tercero independiente de Google, y se distribuye bajo licencia Apache 2.0. El modelo base es un modelo multimodal de tipo image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto.

Con 4.628.569.379 parametros totales y un repo de 3,2 GB, esta version comprimida esta pensada para inferencia local en Macs con memoria unificada, usando la libreria mlx-lm. La cuantizacion no es uniforme: emplea una asignacion de precision mixta con capas de 4, 6 y 8 bits, y pesos escalares en bfloat16, optimizada mediante un proceso de cuantizacion post-entrenamiento con Hessian completo y reajuste de escalas y sesgos.

La relevancia de esta ficha radica en que permite evaluar rapidamente el coste en fidelidad de una cuantizacion agresiva frente al modelo BF16 original: el autor publica divergencia KL y acuerdo top-1 en tres conjuntos de evaluacion, lo que da una medida concreta de la perdida de calidad respecto al modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos del modelo base no disponibles |
| Parametros totales | 4.628.569.379 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (grupo 64) en embeddings por capa; 4-bit affine (grupo 32) en gate_proj y up_proj del MLP; 6-bit affine (grupo 64) en down_proj del MLP; 8-bit affine (grupo 64) en token embeddings, proyecciones por capa y proyecciones de atencion; escalas y normas en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (misma que el modelo base; cambios documentados en NOTICE) |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion, no a un entrenamiento desde cero. El modelo base google/gemma-4-E2B-it es un transformer multimodal de la familia Gemma 4; la model card no detalla el numero de capas, la dimension oculta ni la composicion del dataset de preentrenamiento original, por lo que esos datos quedan como no disponibles. Lo que si se documenta es la estrategia de compresion aplicada por Xylolabs.

La cuantizacion asigna precision de forma diferenciada por modulo: las proyecciones de atencion y las proyecciones por capa se mantienen en 8 bits, las proyecciones gate y up del MLP bajan a 4 bits con grupo 32, la down_proj se queda en 6 bits con grupo 64 y los embeddings por capa usan 4 bits con grupo 64. Los pesos de escalas y las normas se conservan en bfloat16. Las capas de 4 y 6 bits se optimizaron con un metodo OBS (Optimal Brain Surgeon) de dos pasadas con Hessian completo, seguido de un reajuste de escalas y sesgos. Segun el autor, esta version reduce la divergencia KL entre un 88,5 % y un 90,3 % respecto a una compilacion anterior basada en RTN (round-to-nearest): la KL en WikiText-2 pasa de 0,661602 a 0,064472, la de Chat de 0,427339 a 0,049181 y la de held-out de 0,605774 a 0,061667.

## Capacidades

- Generacion de texto conversacional en modo chat, segun el pipeline image-text-to-text del modelo base.
- Entrada multimodal de imagen y texto, heredada de google/gemma-4-E2B-it; la model card no detalla tareas de vision concretas (OCR, VQA, captioning).
- Ejecucion local en Apple Silicon mediante mlx-lm, con comandos `mlx_lm.generate` y `mlx_lm.chat`.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta relleno.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Prototipado local en Mac: un desarrollador puede lanzar `mlx_lm.chat` con este modelo en un Mac con memoria unificada suficiente y conversar con el modelo sin depender de la nube, gracias a los 3,16 GB de pesos cuantizados.
- Evaluacion de cuantizaciones: el equipo que quiera medir el impacto de bajar de BF16 a 4 bits puede usar los datos de KL y top-1 publicados como referencia antes de adoptar el modelo en produccion.
- Descripcion de imagenes en local: al ser un modelo image-text-to-text, puede emplearse para generar texto a partir de imagenes en flujos de trabajo offline donde no se quiera enviar contenido a un servicio externo.
- Asistente conversacional de escritorio: integrado en una app nativa de macOS via mlx-lm, sirve para tareas de redaccion y resumen de documentos de longitud moderada, siempre que se valide la ventana de contexto real del modelo base.
- Docencia e investigacion: util para experimentos de cuantizacion y comparativas de fidelidad en entornos con GPU integrada, sin necesidad de hardware NVIDIA.
- Pruebas de regresion de pipelines multimodales: como version ligera del modelo base, permite iterar rapido en el desarrollo de un pipeline image-text-to-text antes de pasar a los pesos completos en BF16.

## Benchmarks y rendimiento

Los unicos datos publicados son metricas de fidelidad de la cuantizacion frente a BF16 (google/gemma-4-E2B-it@4adf1574), no benchmarks de tareas como MMLU o HumanEval.

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,92 GB | 0,007957 | 96,74 % | 0,006385 | 98,22 % | 0,006573 | 97,10 % |
| MLX 4-bit | 3,16 GB | 0,064472 | 90,20 % | 0,049181 | 94,24 % | 0,061667 | 91,91 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 3,2 GB para los pesos en 4 bits, mas overhead de activaciones y cache KV; el autor no publica una cifra de memoria total necesaria.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y posteriores) con memoria unificada suficiente; el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en equipos de consumo con 8 GB de memoria unificada o mas, aunque el margen real depende de la longitud de contexto y del procesamiento de imagenes.
- Despliegue: mlx-lm (`mlx_lm.generate`, `mlx_lm.chat`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es especifico de MLX.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-MLX-4bit | 4.628.569.379 | no disponible | MLX safetensors 4-bit | apache-2.0 | Cuantizacion mixta 4/6/8 bits, 3,16 GB |
| google/gemma-4-E2B-it | no disponible | no disponible | safetensors BF16 | misma que el base | Modelo de referencia, sin cuantizar |
| Version MLX 8-bit del mismo autor | no disponible | no disponible | MLX safetensors 8-bit | apache-2.0 | 4,92 GB, KL mas baja (0,007957 en WikiText-2) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad medible: el acuerdo top-1 frente a BF16 cae al 90,20 % en WikiText-2 y al 91,91 % en held-out, con KL de 0,064 y 0,062 respectivamente.
- El modelo base puede alucinar y arrastrar sesgos; la model card no documenta evaluaciones de sesgo ni de seguridad.
- No se especifican los idiomas soportados; el uso en castellano no esta garantizado por la documentacion.
- La longitud de contexto no esta publicada, lo que impide planificar cargas de contexto largo con seguridad.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA sin reconversion.
- Aunque la licencia es Apache 2.0, el autor remite a la licencia del modelo base y a los cambios listados en NOTICE; conviene revisar ambos antes de un uso comercial.
- El modelo tiene 34 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Libreria MLX: https://github.com/ml-explore/mlx
- CSV de precision por tamano: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit/blob/main/accuracy-by-size.csv
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
