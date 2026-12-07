# SolsticeAI/Qwen4-35B-A3B-oQ3.5e-MLX

## Resumen

Qwen4-35B-A3B-oQ3.5e-MLX es una cuantizacion mixta de precision del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen y cuantizado por SolsticeAI mediante la herramienta oMLX (formato oQ). El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con capacidades de vision y texto, disenado para tareas image-text-to-text, con un total de 56.823.261.843 parametros almacenados en safetensors (el nombre comercial "35B-A3B" sugiere 35 mil millones de parametros totales y 3 mil millones activos por token, aunque el dato exacto de parametros activos no figura en la informacion disponible).

La relevancia de esta ficha radica en que se trata de una cuantizacion de 3 bits (oQ3.5e) que reduce el peso de los pesos a 31,83 GB, manteniendo la cabeza MTP (multi-token prediction) intacta. Esto permite ejecutar un modelo MoE multimodal de gran tamano en hardware con memoria limitada, especialmente en el ecosistema Apple Silicon a traves de MLX, aunque la cuantizacion se genero en Linux con GPU NVIDIA y backend CUDA de MLX.

El modelo conserva la licencia Apache-2.0 del modelo base y soporta los idiomas ingles y chino. Su pipeline es image-text-to-text, lo que lo hace adecuado para tareas que combinan imagenes y texto. La cuantizacion se distribuye como un repo independiente con los pesos en la raiz, facilitando su carga directa desde herramientas compatibles con MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal (texto + vision) |
| Parametros totales | 56.823.261.843 (safetensors) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3.5e (mixed-precision, 3-bit efectivo, MTP preservado) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 3260 tensores |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con capacidades multimodales (image-text-to-text), desarrollado por el equipo Qwen. La cuantizacion oQ3.5e aplicada por SolsticeAI utiliza la herramienta oMLX (oQ) con un esquema de precision mixta: los bits se asignan segun la sensibilidad medida por capa, con redondeo ponderado por imatrix, reajuste de escalas por minimos cuadrados ponderados y refinamiento de codigo tipo Hessiano. La tabla n-gram se cuantiza con su propia politica (minimo 4 bits) y la cabeza MTP se conserva intacta mediante la opcion `preserve_mtp`.

El proceso de cuantizacion se realizo en Linux con GPU NVIDIA, no en un Mac: el paso de refinamiento de oQe solo se distribuye como kernel Metal de Apple, por lo que se porto 1:1 a `mx.fast.cuda_kernel` y se verifico byte a byte contra una implementacion de referencia. Se uso oMLX main (commit `4fb81c92`, con los arreglos para Qwen4 #5930/#5938/#6000 posteriores a v0.8.5), con calibracion imatrix de 128 muestras x 512 tokens (adaptativo hasta 1024) sobre los pesos BF16 reales. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Capacidades multimodales de vision: entrada de imagenes junto con texto (pipeline image-text-to-text).
- Procesamiento de conversaciones multi-turno (uso previsto por el pipeline y el tokenizer incluido).
- Prediccion multi-token (MTP) preservada en la cuantizacion, lo que puede habilitar decodificacion especulativa o generacion acelerada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a en y zh segun la model card.
- Capacidad especial de vision confirmada por los tags `multimodal` y `vision`.

## Casos de uso

- Descripcion y analisis de imagenes en ingles o chino: el modelo puede recibir una imagen y generar texto descriptivo o responder preguntas sobre ella, gracias a su pipeline image-text-to-text.
- Asistente multimodal en local para Apple Silicon: al estar cuantizado en MLX (31,83 GB), puede desplegarse en equipos con memoria unificada suficiente para tareas de vision y texto sin conexion a la nube.
- Procesamiento de documentos con imagenes: extraccion de informacion de capturas, diagramas o formularios combinando entrada visual y texto, adecuado por su naturaleza multimodal.
- Generacion de texto bilingue (en/zh): redaccion y traduccion entre ingles y chino en flujos de trabajo que requieran ambos idiomas.
- Prototipado de aplicaciones MoE multimodales: util para investigadores que quieran evaluar el comportamiento de un MoE de gran tamano cuantizado a 3 bits sin disponer de GPUs de gran memoria.
- Experimentacion con decodificacion acelerada por MTP: la cabeza MTP preservada permite probar tecnicas de prediccion multi-token en entornos MLX.
- Evaluacion de cuantizaciones mixtas: sirve como referencia para comparar el impacto de oQ3.5e frente a otras cuantizaciones del mismo modelo base (GGUF, otras MLX).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de calidad de generacion para esta cuantizacion; solo se reporta una comprobacion de completitud (CHECK_OK) y un smoke test cualitativo (France → Paris, otras capitales, y un fragmento de Fibonacci correcto).

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: los pesos ocupan 31,83 GB; se necesita memoria adicional para el contexto y el runtime (estimacion no disponible en la informacion proporcionada).
- GPU recomendadas: no disponible en la informacion proporcionada; la cuantizacion se genero en GPU NVIDIA con backend CUDA de MLX, pero el formato MLX esta orientado principalmente a Apple Silicon.
- Cabe en GPU de consumo: no confirmado; 31,83 GB de pesos superan la VRAM de la mayoria de GPUs de consumo (RTX 4090 con 24 GB no seria suficiente solo para los pesos). En Apple Silicon, equipos con memoria unificada de 48 GB o superior podrian albergarlo, aunque este dato no se confirma en la model card.
- Opciones de despliegue: oMLX (runtime con soporte Qwen4), `mlx_vlm.load`, cargadores estilo LM Studio que lean desde la raiz del repo. Requiere `trust remote code` por el codigo del tokenizer incluido.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3.5e-MLX (este) | 56,8B (safetensors) | no disponible | oQ3.5e MLX, 31,83 GB | Apache-2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B (base) | no disponible | no disponible | BF16 original | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-GGUF (SolsticeAI) | mismo base | no disponible | GGUF (llama.cpp) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-MLX (SolsticeAI, multi-quant) | mismo base | no disponible | varias MLX | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se soportan los idiomas ingles y chino; el rendimiento en castellano no esta documentado y podria ser deficiente.
- No hay benchmarks de calidad para esta cuantizacion; la cuantizacion a 3 bits puede degradar la calidad respecto al modelo BF16 original, especialmente en tareas de razonamiento o vision complejas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fidelidad para esta variante.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide garantizar ventanas largas en produccion.
- Requiere `trust remote code` para cargar el tokenizer incluido, lo que implica ejecutar codigo del repositorio; conviene auditar antes en entornos sensibles.
- El formato MLX esta orientado a Apple Silicon; aunque se genero en NVIDIA, el despliegue en GPU CUDA no esta validado por el autor.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion comunitaria.
- La cabeza MTP preservada puede requerir runtimes especificos (oMLX con soporte Qwen4) para aprovecharse correctamente.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-oQ3.5e-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo multi-quant MLX: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX
- Repo GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- Herramienta oMLX (oQ): https://github.com/jundot/omlx
- GitHub de Solstice-Labs: https://github.com/Solstice-Labs
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- Sitio web: https://solsticeai.ml
