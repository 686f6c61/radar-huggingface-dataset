# Xylolabs/Ora-BF16-MLX-6bit

## Resumen
Ora-BF16-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo Amazon-FAR/Ora-BF16, un modelo vision-language-action (VLA) de 9B parametros construido sobre Qwen3.5-9B que razona en lenguaje natural y controla dos brazos roboticos a 30 Hz. El modelo original lo desarrolla el equipo FAR de Amazon; esta variante la publica Xylolabs para ejecucion en Apple Silicon mediante la libreria MLX.

La cuantizacion es afin de 6 bits con group_size=64 y deja intactos los 333 tensores del codificador de vision y los ficheros del tokenizador de acciones, por lo que conserva la semantica visual y el espacio discreto de acciones del modelo base. El repositorio ocupa 8,3 GB en disco y el checkpoint pesa 8,214 GB segun la tabla de precisiones del autor.

Su relevancia radica en que permite ejecutar localmente en un Mac con Apple Silicon un modelo VLA normalmente pensado para GPU, con una perdida de fidelidad medida frente a la referencia BF16: KL medio de 0,003243 y 97,06% de acuerdo Top-1 en las ventanas de evaluacion. La licencia Apache 2.0 cubre tanto el modelo base como esta derivada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5-9B, con codificador de vision y tokenizador de acciones (vision-language-action) |
| Parametros totales | 9B (segun la model card del modelo base Ora-BF16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine MLX, group_size=64; el repositorio de cuantizacion ofrece tambien 8-bit, 4-bit, 3-bit, GGUF y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 2 shards); existen variantes GGUF y NVFP4 en otros repositorios |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Ora-BF16, que segun la model card del base es una exportacion en BF16 sin cuantizar de una politica basada en Qwen3.5-9B. La politica integra un codificador de vision, procesamiento de imagenes de camara, un tokenizador de texto y un tokenizador de acciones discretas que el modelo emite a 30 Hz para controlar dos brazos roboticos. No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO; la model card del base indica que el paper, el codigo de entrenamiento y la infraestructura de RL llegaran proximamente.

La modificacion especifica de este repositorio es la cuantizacion affine de 6 bits aplicada con MLX y group_size=64 sobre los pesos lineales, manteniendo sin cambios los 333 tensores del codificador de vision y los ficheros del tokenizador de acciones. El autor evalua la degradacion frente a una referencia BF16 usando KL sobre ventanas de 512 tokens en WikiText-2 (80 ventanas), chat (39 ventanas) y un conjunto held-out (40 ventanas); las corridas de 6, 4 y 3 bits usaron BF16 en la evaluacion y la de 8 bits uso FP16 para preservar suas escalas.

## Capacidades
- Razonamiento en lenguaje natural y generacion de texto (heredado de Qwen3.5-9B).
- Comprension de imagenes de camara y descripcion de escenas, con pipeline image-text-to-text.
- Generacion de acciones roboticas discretas mediante el tokenizador de acciones del modelo, con salida a 30 Hz para dos brazos.
- Conversacion multimodal (etiqueta conversational en el repositorio).
- Ejecucion en Apple Silicon a traves de MLX / mlx-vlm.
- Tool calling, function calling y comportamiento de agente: no disponibles en la informacion proporcionada.
- Capacidades multilingues y modo de razonamiento explicito (etiquetas think): no disponibles en la informacion proporcionada.

## Casos de uso
- Control local de robots de dos brazos en laboratorio: el modelo emite acciones a 30 Hz y puede ejecutarse en un Mac con Apple Silicon, lo que permite prototipar politicas VLA sin GPU dedicada.
- Investigacion en VLA y evaluación de cuantizacion: el repositorio incluye metricas KL y Top-1 por precision (8/6/4/3 bits), util para medir el impacto de la cuantizacion antes de desplegar politicas en robot.
- Prototipado de interfaces imagen-texto-accion: con `mlx_vlm.generate` se puede pasar una imagen y pedir "Describe the scene and next robot action", sirviendo como base para demos interactivas.
- Telemetria y supervision de celulas roboticas: a partir de imagenes de camara, el modelo genera descripciones textuales de la escena junto con la accion propuesta, util para registro y revision humana.
- Despliegue en estaciones de trabajo sin CUDA: la variante MLX evita depender de infraestructura NVIDIA; el resto de cuantizaciones (GGUF, NVFP4, 8/4/3 bits) cubren otros motores y GPUs.
- Educacion y divulgacion: el modelo se puede cargar y ejecutar en un portatil Apple Silicon para explicar como funciona un VLA con tokenizador de acciones.
- Integracion en pipelines de agentes de investigacion: la model card incluye una instruccion lista para que un agente de codigo ejecute la carga y el ejemplo de arranque.

## Benchmarks y rendimiento
Los datos publicados son de fidelidad de cuantizacion frente a la referencia BF16 sobre ventanas de 512 tokens. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Repo | Bits | Grupo | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Ora-BF16-MLX-8bit | 8 | 64 | 10,460 GB | 0,000582 | 0,000499 | 0,000474 | 0,000518 | 98,64% |
| **Ora-BF16-MLX-6bit** | **6** | **64** | **8,214 GB** | **0,003531** | **0,003115** | **0,003082** | **0,003243** | **97,06%** |
| Ora-BF16-MLX-4bit | 4 | 64 | 5,968 GB | 0,044688 | 0,040213 | 0,035504 | 0,040135 | 89,75% |
| Ora-BF16-MLX-3bit | 3 | 64 | 4,845 GB | 0,173720 | 0,162653 | 0,151198 | 0,162524 | 80,76% |

## Requisitos de hardware
- VRAM/unified memory: el checkpoint de 6 bits pesa 8,214 GB; el repo completo ocupa 8,3 GB. Para inferencia hay que anadir activaciones y KV cache (no publicados). Orientativamente hacen falta bastante mas de 8,2 GB de memoria unificada libre.
- GPU recomendadas: no disponible; el modelo esta empaquetado para Apple Silicon (MLX) y no hay GPU NVIDIA/AMD probadas en la model card.
- Cabe en GPU consumer: no hay datos para GPUs consumer NVIDIA; para Apple Silicon, planifica al menos 16 GB de memoria unificada para cargar el modelo con margen, sin cifras verificadas del autor.
- Opciones de despliegue: MLX via `mlx-vlm` (comando `python -m mlx_vlm.generate`); para otras plataformas hay variantes GGUF (llama.cpp/Ollama potencialmente) y NVFP4 en repositorios hermanos de Xylolabs.
- Latencia y throughput: no disponibles. El modelo base controla dos brazos a 30 Hz, pero no se informa del rendimiento de esta variante cuantizada en MLX.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Fidelidad / benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ora-BF16-MLX-6bit | 9B | no disponible | Mean KL 0,003243; Top-1 97,06% vs BF16 | Apache 2.0 | Hugging Face (MLX, 87 descargas) |
| Ora-BF16 (base) | 9B | no disponible | Referencia BF16 | Apache 2.0 | Hugging Face (Amazon-FAR) |
| Ora-BF16-MLX-8bit | 9B | no disponible | Mean KL 0,000518; Top-1 98,64% | Apache 2.0 | Hugging Face (Xylolabs) |
| Ora-BF16-MLX-4bit | 9B | no disponible | Mean KL 0,040135; Top-1 89,75% | Apache 2.0 | Hugging Face (Xylolabs) |

Alternativas VLA en otros tamanos (por ejemplo, familias abiertas como OpenVLA): no disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- El recuento de parametros del repositorio no esta verificado; el dato de 9B proviene de la model card del base Ora-BF16 y no se ha inferido del tamano de pesos.
- La cuantizacion de 6 bits introduce una degradacion medible: KL medio de 0,003243 y Top-1 del 97,06%, mayor que la de 8 bits (KL 0,000518, Top-1 98,64%). Para tareas sensibles a precision, considera 8 bits.
- La model card advierte de un arreglo del 2026-12-22 en los nombres de los tensores de vision del segundo shard: las descargas anteriores a esa fecha deben repetirse.
- El modelo es un VLA destinado a robots: aplicar sus acciones en un entorno fisico conlleva riesgos de seguridad que el modelo no gestiona por si mismo.
- La model card del base indica que paper, codigo de entrenamiento e infraestructura de RL estan "proximamente", por lo que el proceso de entrenamiento no es reproducible hoy.
- Sesgos conocidos, riesgo de alucinacion, idiomas soportados y longitud de contexto no estan documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` para los terminos de atribucion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ora-BF16-MLX-6bit
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Revision del base usada: https://huggingface.co/Amazon-FAR/Ora-BF16/tree/88b958391af7f29bcbbd166727d104d45391b713
- Variantes MLX: 8-bit https://huggingface.co/Xylolabs/Ora-BF16-MLX-8bit, 4-bit https://huggingface.co/Xylolabs/Ora-BF16-MLX-4bit, 3-bit https://huggingface.co/Xylolabs/Ora-BF16-MLX-3bit
- Otros formatos: GGUF https://huggingface.co/Xylolabs/Ora-BF16-GGUF, NVFP4 https://huggingface.co/Xylolabs/Ora-BF16-NVFP4
- Repositorio de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Web del proyecto Ora: https://ora-omni.github.io
- Codigo Ora: https://github.com/amazon-far/Ora
- README de Ora: https://github.com/amazon-far/Ora#usage
- Coleccion de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Modelo Qwen3.5-9B (base arquitectonica): https://huggingface.co/Qwen/Qwen3.5-9B
