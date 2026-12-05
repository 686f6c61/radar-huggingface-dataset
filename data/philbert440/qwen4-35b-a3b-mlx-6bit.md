# philbert440/Qwen4-35B-A3B-MLX-6bit

## Resumen

Qwen4-35B-A3B-MLX-6bit es una cuantizacion mixta de precision del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario philbert440. El modelo base es un transformer de tipo mixture-of-experts (MoE) multimodal desarrollado por el equipo Qwen (Alibaba), disenado para tareas de generacion de texto e imagen-a-texto. Esta version concreta emplea la libreria MLX de Apple para ejecutar el modelo en hardware Apple Silicon, con un esquema de cuantizacion afin (group_size=64) que combina capas en 6 y 8 bits.

El interes de esta publicacion reside en su receta de cuantizacion: 248 tensores en 6 bits (expertos enrutados del MoE y bloques de vision) y 646 tensores en 8 bits (embeddings, lm_head, proyecciones GDN/QSA, gates del router, expertos compartidos e indexer). El resultado es un payload de aproximadamente 46,71 GB distribuido en 9 shards, con un promedio de 6,677 bits por peso. El modelo conserva la ventana de contexto nativa de 1.048.576 tokens del modelo original.

La relevancia de esta ficha es doble: por un lado, documenta una via practica para ejecutar un MoE de ~56.000 millones de parametros totales en equipos con memoria unificada de Apple; por otro, sirve como referencia de las tecnicas de cuantizacion mixta aplicadas a arquitecturas MoE multimodales con atencion dispersa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con atencion dispersa QSA y proyecciones GDN; bloques de vision integrados |
| Parametros totales | 55.964.637.075 (~56 B) |
| Parametros activos | 3 B (segun la nomenclatura A3B del modelo base; no confirmado en la informacion disponible) |
| Longitud de contexto | 1.048.576 tokens (rope_type default, rope_theta 10.000.000, sin YaRN) |
| Tipos de cuantizacion | MLX affine, group_size=64; mezcla 6 bits (248 tensores) y 8 bits (646 tensores); promedio 6,677 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 9 shards, ~46,71 GB de payload; repo de 46,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con componentes multimodales. La model card de esta cuantizacion menciona explicitamente varios modulos de la arquitectura: proyecciones GDN y QSA (atencion dispersa), hyper-connections, gates de router, expertos compartidos, un modulo `indexer.index_qk_proj` y bloques de vision. La nomenclatura "A3B" del modelo base sugiere aproximadamente 3.000 millones de parametros activos por token, aunque este dato no se confirma en la informacion proporcionada. La ventana de contexto nativa es de 1.048.576 tokens sin escalado RoPE.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares en el modelo base. Tampoco se detalla el proceso de entrenamiento multimodal. La innovacion tecnica documentada en esta publicacion es la receta de cuantizacion mixta: se preservan en 8 bits las capas mas sensibles (embeddings, lm_head, gates del router, expertos compartidos y proyecciones de atencion), mientras que los expertos enrutados y los bloques de vision se cuantizan a 6 bits, equilibrando calidad y tamano.

## Capacidades

- Generacion de texto y razonamiento en lenguaje natural.
- Procesamiento multimodal imagen-a-texto (pipeline image-text-to-text), con bloques de vision cuantizados a 6 bits.
- Soporte de contexto extremadamente largo: hasta 1.048.576 tokens sin necesidad de tecnicas de escalado RoPE.
- Ejecucion en hardware Apple Silicon mediante la libreria MLX y mlx-vlm.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible, aunque son habituales en la familia Qwen.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no estan listados).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en Mac: gracias a la ventana de 1.048.576 tokens, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada sobre memoria unificada de Apple Silicon, sin fragmentacion.
- Procesamiento de imagenes y texto combinados en local: al ser un modelo image-text-to-text, permite tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados en equipos de sobremesa con chip M-series.
- Prototipado de asistentes conversacionales privados: la ejecucion local con MLX evita el envio de datos a la nube, lo que resulta adecuado para entornos con requisitos de confidencialidad.
- Investigacion sobre cuantizacion de MoE: la receta mixta 6/8 bits sirve como referencia para estudiar el impacto de la cuantizacion selectiva en calidad y rendimiento de modelos MoE multimodales.
- Evaluacion comparativa de formatos de cuantizacion: al existir variantes NVFP4A16, AWQ, GGUF y MLX 4-bit del mismo modelo base, permite comparar fidelidad y velocidad entre formatos en el mismo hardware.
- Despliegue de demos offline en portatiles Mac: el tamano de 46,7 GB cabe en equipos con 64 GB o mas de memoria unificada, habilitando demos sin conexion en ferias, entornos aislados o docencia.
- Generacion de codigo en pipelines locales: si el modelo base conserva las capacidades de codigo de la familia Qwen, podria integrarse en editores o scripts de automatizacion en local, aunque esta capacidad no se confirma en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el payload de pesos es de ~46,71 GB; se recomienda al menos 64 GB de memoria unificada para dejar margen al contexto y a las activaciones. Con contexto muy largo, el consumo de KV cache crece de forma significativa.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (M2 Max, M2 Ultra, M3 Max, M3 Ultra, M4 Max). No es compatible de forma nativa con GPU NVIDIA o AMD mediante MLX.
- Cabe en consumer GPU: si, en el sentido de equipos Apple Silicon de gama alta; no en GPUs de consumo tradicionales por el formato MLX.
- Opciones de despliegue: mlx-vlm (libreria indicada en la model card), con `mlx_vlm.load` y `generate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-6bit (este) | ~56 B totales (3 B activos, no confirmado) | 1.048.576 | MLX safetensors, 6,677 bpw | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B-MLX-4bit | ~56 B totales | 1.048.576 | MLX safetensors, 4 bits | Apache 2.0 | Hugging Face (mismo autor) |
| Qwen4-35B-A3B-GGUF | ~56 B totales | 1.048.576 | GGUF (imatrix + MTP + mmproj) | Apache 2.0 | Hugging Face (mismo autor) |
| Qwen4-35B-A3B-AWQ | ~56 B totales | 1.048.576 | AWQ W4A16 | Apache 2.0 | Hugging Face (mismo autor) |
| Qwen4-35B-A3B-NVFP4A16 | ~56 B totales | 1.048.576 | NVFP4A16 | Apache 2.0 | Hugging Face (mismo autor) |

Las alternativas listadas son variantes de cuantizacion del mismo modelo base, por lo que la comparacion se centra en formato y fidelidad mas que en capacidades. No se dispone de informacion sobre modelos de otros fabricantes con los que comparar directamente.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por parte de la comunidad.
- La cuantizacion a 6/8 bits puede degradar ligeramente la calidad respecto al modelo base en tareas sensibles, especialmente en razonamiento complejo y generacion de codigo.
- No se dispone de informacion sobre sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo base ni de esta cuantizacion.
- El idioma y la cobertura multilingue no estan documentados; no se puede garantizar un rendimiento adecuado en castellano.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen4-35B-A3B por si hubiera terminos adicionales.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a ecosistemas CUDA sin reconversion.
- El contexto de 1.048.576 tokens consume una cantidad elevada de memoria en KV cache; en la practica, la ventana util dependera de la memoria disponible del equipo.
- No se han publicado benchmarks ni pruebas de calidad de la cuantizacion en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philbert440/Qwen4-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MLX 4-bit: https://huggingface.co/philbert440/Qwen4-35B-A3B-MLX-4bit
- Variante GGUF: https://huggingface.co/philbert440/Qwen4-35B-A3B-GGUF
- Variante AWQ: https://huggingface.co/philbert440/Qwen4-35B-A3B-AWQ
- Variante NVFP4A16: https://huggingface.co/philbert440/Qwen4-35B-A3B-NVFP4A16
- Repositorio del motor V100 y recetas: https://github.com/philbert440/qwen4-v100
