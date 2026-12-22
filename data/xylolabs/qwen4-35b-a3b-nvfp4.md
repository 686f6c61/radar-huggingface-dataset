# Xylolabs/Qwen4-35B-A3B-NVFP4

## Resumen

Xylolabs/Qwen4-35B-A3B-NVFP4 es una cuantizacion en formato NVFP4 (FP4 E2M1 con escalas de grupo de 16, esquema ModelOpt MIXED_PRECISION) del modelo Qwen/Qwen4-35B-A3B, publicada por Xylolabs. El modelo base es un transformer causal con encoder de vision y arquitectura MoE hibrida que combina Gated DeltaNet (atencion lineal) con Qwen Sparse Attention, disenada para inferencia eficiente en secuencias largas y con una ventana de contexto nativa de 1.000.000 de tokens.

El modelo base declara 35.000 millones de parametros totales con 3.000 millones activos, mas 20.000 millones de parametros de embedding n-gram y 2.000 millones de MTP (multi-token prediction). La cuantizacion NVFP4 reduce el peso del repositorio a 46,9 GB y esta pensada para inferencia en GPU Hopper y Blackwell. La model card advierte explicitamente de que esta build puede perder bastante precision en vLLM porque algunas capas se guardaron con escalas separadas que vLLM fusiona, y recomienda usar el modelo original o los ficheros GGUF de Xylolabs hasta que se publique una build corregida.

Es relevante ahora porque Qwen4 es la generacion mas reciente de la familia abierta de Qwen, orientada a tareas agenticas de largo horizonte y a eficiencia de tokens, y porque las cuantizaciones FP4 permiten desplegar un MoE de 35B en hardware de centro de datos con menor huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE hibrida: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention, con encoder de vision |
| Parametros totales | 35B (mas 20B de embedding n-gram y 2B de MTP) |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 de tokens (nativa, segun la model card del modelo base) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, grupo de 16, ModelOpt MIXED_PRECISION, OBS/GPTQ); W4A16 y W4A4 con activaciones FP4 dinamicas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

Datos adicionales de arquitectura del modelo base: dimension oculta 2048, 40 capas, layout 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)), embedding de tokens de 248.320 (con padding), embedding n-gram de 10.000.000 (bigramas/trigramas en la capa 2). Gated DeltaNet con 32 cabezas lineales para V y 16 para QK, dimension de cabeza 128. Qwen Sparse Attention con 16 cabezas para Q y 2 para KV, dimension de cabeza 256, dimension de RoPE 64 e indexador MQA con 4 cabezas.

## Arquitectura y entrenamiento

El modelo base es un transformer causal con encoder de vision, entrenado en dos fases (pre-entrenamiento y post-entrenamiento). La innovacion principal es la hibridacion de atencion: Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente, se alterna con Qwen Sparse Attention en un patron de 3 bloques lineales por cada bloque de atencion dispersa. Esto reduce drasticamente la huella de cache KV y acelera la inferencia en secuencias largas, lo que permite sostener la ventana nativa de 1.000.000 de tokens. Ademas, el modelo incorpora embeddings n-gram (bigramas y trigramas en la capa 2) que mejoran la calidad sin coste adicional de computo ni de memoria de acelerador.

La cuantizacion NVFP4 de Xylolabs se aplico con OBS/GPTQ sobre el checkpoint `e45bb9529f` del modelo base, con precision mixta y escalas por grupo de 16. El repositorio ocupa 46,9 GB. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO en el post-entrenamiento del modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo causal.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, encoder de vision incluido).
- Razonamiento multi-paso y modo de pensamiento con niveles de esfuerzo diferenciados (la model card menciona etiquetas think y niveles de esfuerzo mas concisos y mejor separados).
- Capacidades agenticas de largo horizonte: la model card del modelo base destaca tareas sostenidas de entrega a largo plazo.
- Generacion de codigo, incluido codigo para entregables visuales y creativos (desarrollo frontend, modelado 3D, desarrollo de juegos con herramientas profesionales).
- Inferencia compatible con Transformers, vLLM, SGLang, TokenSpeed y TensorRT-LLM (segun los tags del repositorio).
- Capacidades multilingues: no disponible (no se detallan idiomas soportados).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso gracias a la ventana nativa de 1.000.000 de tokens y al bajo coste de cache KV de la atencion lineal, lo que permite mantener contextos de sesion muy largos sin agotar memoria.
- Agentes autonomos de largo horizonte: tareas que requieren decenas de pasos (investigacion, extraccion de datos, edicion de ficheros) se benefician de la eficiencia de tokens y de los niveles de esfuerzo de pensamiento ajustables para controlar coste y latencia.
- Generacion de codigo en produccion: integracion en pipelines de CI/CD o asistentes de IDE mediante los backends soportados (vLLM, SGLang, TensorRT-LLM), con cuantizacion FP4 para reducir el coste por token en GPU Hopper/Blackwell.
- Analisis de documentos e imagenes: el encoder de vision y el pipeline image-text-to-text permiten procesar capturas, diagramas y documentos escaneados junto con texto largo en una sola ventana.
- Desarrollo frontend y creativo asistido: generacion de codigo de interfaz, escenas 3D o logica de juego con herramientas profesionales, tarea que la model card del modelo base destaca explicitamente.
- Procesamiento de corpus masivos: resumen, extraccion de entidades o clasificacion sobre documentos de cientos de miles de tokens aprovechando la ventana de 1M y la reduccion de cache KV.
- Despliegue self-hosted en centro de datos: sustitucion de APIs gestionadas por inferencia local en GPU Hopper o Blackwell, con pesos NVFP4 de 46,9 GB y licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

La model card de la cuantizacion publica metricas de fidelidad frente al modelo BF16, medidas en NVIDIA H200 con PyTorch:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 46,88 GB | 0,065372 | 90,19% | 0,027413 | 0,074712 | 90,84% | 7/7 |
| Xylolabs NVFP4 (W4A4) | 46,88 GB | 0,108185 | 87,09% | 0,052129 | 0,123247 | 87,70% | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para la cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos NVFP4 ocupan 46,9 GB, por lo que se necesita al menos ~48 GB de VRAM solo para pesos, mas cache KV y activaciones. Con la cache KV reducida por la atencion lineal, el margen adicional es menor que en un transformer denso equivalente, pero no se proporcionan cifras exactas de VRAM total.
- GPU recomendadas: NVIDIA Hopper (H100, H200) y Blackwell (B200 y familia), que son las arquitecturas con soporte nativo de FP4 indicadas por el autor. La medicion de precision se realizo en H200.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090) por el tamano de pesos; no disponible si existe una variante que quepa en consumer de 48 GB o superior.
- Opciones de despliegue: vLLM, SGLang, TensorRT-LLM y Transformers (segun los tags del repositorio). La model card advierte de perdida de precision en vLLM con esta build concreta y recomienda el modelo original o los GGUF de Xylolabs.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | 1.000.000 tokens | NVFP4 (W4A16 / W4A4) | Apache 2.0 | Hugging Face, 46,9 GB |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1.000.000 tokens | BF16 (original) | Apache 2.0 | Hugging Face y Qwen Cloud |
| Xylolabs/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | 1.000.000 tokens | GGUF (cuantizacion no especificada) | Apache 2.0 | Hugging Face |

La comparativa con modelos de otras familias (por ejemplo, MoE de tamano similar de otros proveedores) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision en vLLM: la model card advierte de que esta build puede perder bastante precision en vLLM por escalas separadas que vLLM fusiona; hasta la publicacion de una build corregida, recomienda usar el modelo original o los GGUF.
- Requiere hardware Hopper o Blackwell para aprovechar FP4; en arquitecturas anteriores el beneficio de la cuantizacion es limitado o inexistente.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad o tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el aviso de atribucion y las condiciones del modelo base.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo base es un checkpoint post-entrenado de una generacion reciente (Qwen4); no hay datos publicados de estabilidad en produccion ni de evaluaciones independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ficheros GGUF de Xylolabs: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
