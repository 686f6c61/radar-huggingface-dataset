# Xylolabs/clef-2-MLX-3bit

## Resumen

clef-2-MLX-3bit es una cuantización a 3 bits en formato MLX del modelo Cloudflare/clef-2, publicada por Xylolabs. Se trata de un modelo multimodal de tipo image-text-to-text orientado a la toma de decisiones (decision-model), construido sobre la familia Qwen4 MoE y empaquetado para su ejecución en el ecosistema mlx-vlm de Apple Silicon. El problema que resuelve es permitir inferencia local con pesos de 31,5 GB en equipos con memoria unificada de Apple, manteniendo el codificador visual en BF16 para conservar calidad en las entradas de imagen.

La ficha del autor destaca que la divergencia KL media por token es un 11,5% inferior a la del archivo de 3 bits de netprojects, y reporta un KL medio de 0,1724 con una tasa de acierto top-1 del 86,1% en texto y del 100% en 114 decisiones textuales y 5 decisiones de imagen. Además del modelo de lenguaje, el repo incluye una cabeza de decisión (`joint_head.safetensors` en BF16) y, desde el 20 de diciembre de 2026, un drafter MTP en 8 bits para decodificación especulativa.

Es relevante ahora porque combina dos tendencias: la cuantización agresiva a 3 bits para llevar modelos MoE multimodales a hardware de consumo y el uso de cabezas de decisión separadas para tareas de clasificación y enrutamiento sin generar texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (familia Qwen4 MoE), con codificador visual en BF16 y cabeza de decisión separada |
| Parametros totales | No disponibles (el recuento de parametros del repo no esta verificado; no se infieren de los 31,5 GB de pesos) |
| Parametros activos | No disponibles |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits en formato MLX (pesos del modelo de lenguaje); codificador visual y `joint_head` en BF16; drafter MTP en 8 bits |
| Idiomas soportados | No disponibles (la documentacion menciona datos de evaluacion multilingues, pero no lista idiomas) |
| Licencia | Apache-2.0, con atribucion obligatoria en el archivo NOTICE |
| Formato de pesos | Safetensors en formato MLX (`model*.safetensors`, `joint_head.safetensors`, `model-mtp.safetensors`) |

## Arquitectura y entrenamiento

El modelo base, Cloudflare/clef-2, es un sistema multimodal image-text-to-text construido sobre un backbone Qwen4 MoE según las etiquetas del repo. La versión de Xylolabs no reentrena el modelo: aplica cuantización a 3 bits sobre los pesos del modelo de lenguaje manteniendo el codificador visual en BF16. El paquete incluye además una cabeza `joint_head.safetensors` que se usa con `joint_schema_model.py` para emitir decisiones sobre 119 esquemas (114 de texto y 5 de imagen), es decir, un mecanismo de salida estructurada distinta de la generación autoregresiva.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. El método de cuantización se documenta en el repositorio `XylolabsInc/tensix-bfp-gptq`, lo que sugiere una cuantización tipo GPTQ sobre punto flotante con el esquema BFP. La evaluación cuantitativa se realiza midiendo divergencia KL por token frente a los pesos BF16 de referencia sobre WikiText-2, chat multilingüe y texto y código retenidos.

## Capacidades

- Generación de texto autoregresiva con prompt de texto o imagen.
- Comprensión de imágenes (pipeline image-text-to-text) mediante codificador visual en BF16.
- Emisión de decisiones estructuradas mediante la cabeza `joint_head` y el script `joint_schema_model.py`.
- Evaluada explícitamente en 114 decisiones de texto y 5 decisiones de imagen, con 100% de acuerdo top-1 frente a la referencia BF16.
- Compatible con `mlx-vlm` y con el runtime `Neywa-Labs/mlx-vlm`.
- Disponibilidad de un drafter MTP en 8 bits (76 tensores `mtp.*`, 913 MB) para decodificación especulativa y aceleración de la generación.
- Soporte de constrained decoding mediante la dependencia `xgrammar` mencionada en el quickstart.
- Capacidades multilingües: los benchmarks incluyen chat multilingüe, pero el conjunto de idiomas no se detalla.

## Casos de uso

- Enrutamiento y clasificación de solicitudes: usar `joint_head` con `joint_schema_model.py` para asignar cada entrada (texto o imagen) a una de las categorías definidas en los esquemas, aprovechando el 100% de acuerdo top-1 reportado en las decisiones evaluadas.
- Asistentes de visión en portátiles Apple Silicon: el modelo completa visión y generación en memoria unificada gracias a pesos de 31,5 GB en 3 bits y codificador visual BF16, sin necesidad de GPUs dedicadas.
- Moderación de contenido multimodal: encadenar entrada de imagen y texto y usar la salida estructurada para emitir una decisión de aceptación o rechazo en lugar de una respuesta libre.
- Generación de texto asistida por contexto documental (RAG): el modelo base de tipo Qwen4 MoE puede integrarse en pipelines de recuperación para redacción técnica en local; la ventana de contexto exacta no está publicada, por lo que el tamaño del contexto debe validarse contra el modelo base en Cloudflare.
- Prototipado de agentes con salida estricta: la combinación de `xgrammar` y la cabeza de decisión permite forzar respuestas en JSON u otro esquema sin post-procesado heurístico.
- Evaluación comparativa de cuantizaciones: usar la misma tarea (WikiText-2, chat multilingüe, texto y código retenidos) para medir el impacto real del 3-bit frente a la versión BF16 del modelo base.
- Inferencia acelerada con especulación: cargar `model-mtp.safetensors` como drafter para reducir la latencia por token en bucles de generación largos.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente a la referencia BF16 de Cloudflare/clef-2:

| Checkpoint MLX | Tamano de descarga | KL medio por token | Top-1 por token | KL de decision | Brecha media de probabilidad entre opciones | Top-1 decisiones texto | Top-1 decisiones imagen |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 31.489 GB | 0.1724 | 86.1% | 0.0007 | 0.00244 | 100.0% | 100.0% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks de calidad absoluta en la información disponible; las cifras anteriores miden acuerdo con el modelo de referencia, no capacidad intrínseca. Los resultados de otros publicadores están en el archivo BENCHMARKS.md del repo.

## Requisitos de hardware

- Los pesos suman 31,489 GB, de modo que la inferencia requiere un equipo con memoria unificada superior a 31,5 GB más el estado KV y los buffers de ejecución; un Mac de 48 GB o 64 GB es el mínimo práctico razonable.
- Recomendado para Apple Silicon de gama alta: Mac Studio y MacBook Pro con M-series Pro, Max o Ultra. El formato MLX no está pensado para GPUs NVIDIA, A100, H100 ni RTX 4090.
- No cabe en GPUs de consumo con 16 GB o 24 GB de VRAM mientras los pesos ocupen 31,5 GB; para ese hardware habría que recurrir a formatos GGUF y cuantizaciones adicionales, que no se ofrecen en este repo.
- Opciones de despliegue: `mlx-vlm` (versión probada 0.8.6) mediante `python -m mlx_vlm.generate`, con `--trust-remote-code` para cargar `processing_qwen4.py` y `tokenization_qwen4.py`; el runtime alternativo es `Neywa-Labs/mlx-vlm`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Dependencias del quickstart: `mlx-vlm==0.8.6`, `tiktoken`, `xgrammar`, `torch` y `torchvision`.
- Latencia y throughput estimados: no disponibles. El paquete incluye un drafter MTP de 913 MB en 8 bits para acelerar la generación mediante decodificación especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/clef-2-MLX-3bit | No disponibles | No disponible | 3 bits MLX, vision y joint_head en BF16 | KL 0,1724; top-1 86,1% texto; 100% decisiones | Apache-2.0 con NOTICE | Hugging Face, 240 descargas |
| Cloudflare/clef-2 | No disponibles | No disponible | BF16 (original) | Referencia de comparacion | Apache-2.0 | Hugging Face (modelo base) |
| Checkpoint MLX 3-bit de netprojects | No disponibles | No disponible | 3 bits MLX | KL medio por token un 11,5% superior al de Xylolabs según la ficha del autor | No disponible | No disponible |

No se dispone de otros modelos comparables en la información proporcionada; la única comparativa directa disponible es frente al archivo de 3 bits de netprojects, y está narrada por el propio autor.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce divergencia respecto al BF16: un KL medio de 0,1724 y un top-1 del 86,1% implican que aproximadamente uno de cada siete tokens puede diferir del modelo de referencia.
- Las métricas de 100% en decisiones proceden de un conjunto pequeño (114 decisiones de texto y 5 de imagen); no deben extrapolarse a esquemas arbitrarios ni a dominios no evaluados.
- La cuantización se aplica al modelo de lenguaje; el codificador visual en BF16 es la parte con mayor peso en memoria después de los pesos principales.
- Licencia Apache-2.0 con atribución obligatoria en NOTICE: el uso comercial está permitido, pero hay que conservar y redistribuir el aviso de atribución.
- Ejecutar con `--trust-remote-code` implica cargar código Python de terceros (`processing_qwen4.py`, `tokenization_qwen4.py`); conviene auditar esos archivos antes de desplegar en entornos de producción.
- La longitud de contexto, los idiomas soportados y el recuento de parámetros no están publicados en esta ficha, por lo que cualquier decisión sobre tamaño máximo de sesión debe verificarse con el modelo base Cloudflare/clef-2.
- El modelo está empaquetado solo en formato MLX y solo esta versión está validada para Apple Silicon; su uso en GPUs NVIDIA requiere conversión no documentada.
- Riesgos de alucinación, sesgos y limitaciones idiomáticas concretas: no disponibles en la documentación proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/clef-2-MLX-3bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/clef-2-mlx-3bit/
- Runtime mlx-vlm alternativo: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de método de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Resultados de otros publicadores: https://huggingface.co/Xylolabs/clef-2-MLX-3bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/clef-2-MLX-3bit/blob/main/LICENSE
- Atribución: https://huggingface.co/Xylolabs/clef-2-MLX-3bit/blob/main/NOTICE
