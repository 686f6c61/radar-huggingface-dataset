# shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-8bit-uncensored-nsfw

## Resumen

ShoeMoney Qwen4-35B-A3B · MLX 8-bit es una version modificada del modelo Qwen4-35B-A3B de Qwen, publicada por Jeremy "ShoeMoney" Schoemaker. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con aproximadamente 35B parametros en el backbone del lenguaje, unos 3B parametros activos por token, 256 expertos enrutados en cada una de las 40 capas, una tabla n-gram de unos 20B parametros y una cabeza nativa de prediccion multi-token (MTP). El modelo base ha sido editado mediante ablacion direccional con la herramienta Heretic para eliminar el comportamiento de rechazo (refusal), dando lugar a una variante "abliterated" y "uncensored" orientada a contenido sin filtros.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de edicion de pesos (ablacion direccional) que se ha popularizado en el ecosistema open source para eliminar los mecanismos de rechazo de modelos alineados; por otro, es una cuantizacion MLX de 8 bits pensada especificamente para Apple Silicon, lo que la hace desplegable en hardware de consumo de gama alta. El repositorio ocupa 62,1 GB y esta publicado bajo licencia Apache 2.0.

El modelo esta etiquetado como "not-for-all-anatages" y "nsfw", y su model card advierte explicitamente de que no conserva ninguna red de seguridad. Los parametros reales reportados en safetensors son 56.823.261.843, superiores a los "35B" nominales del backbone debido a la tabla n-gram y otros componentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE) con 40 capas, 256 expertos enrutados por capa, cabeza nativa de prediccion multi-token (MTP) y tabla n-gram de ~20B parametros |
| Parametros totales | 56.823.261.843 (segun safetensors); ~35B en el backbone del lenguaje |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit (oMLX v0.8.5 oQ8e, imatrix-calibrated); tambien existen variantes 3-bit, 4-bit, 6-bit, 4-bit con tabla n-gram 8-bit, GGUF y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); tambien disponible en GGUF y BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos: 40 capas con 256 expertos enrutados por capa y aproximadamente 3B parametros activos por token sobre un backbone de ~35B. Incluye una cabeza de prediccion multi-token (MTP) nativa, que permite decodificacion especulativa interna y acelera la generacion, y una tabla n-gram de unos 20B parametros que eleva el total real a ~56,8B. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

La modificacion principal respecto al modelo original es la ablacion direccional aplicada con un fork de Heretic. Segun la model card, se identifico la direccion interna que gobierna el rechazo y se elimino de todas las capas directamente en los pesos, con un ajuste posterior para preservar el resto del comportamiento. La cuantizacion MLX 8-bit se realizo con oMLX v0.8.5 en formato oQ8e (enhanced, calibrado con imatrix) y conserva la cabeza MTP. El autor publica hashes SHA-256 para verificar la integridad de las copias.

## Capacidades

- Generacion de texto conversacional y de formato largo.
- Razonamiento multi-paso y cadenas de pensamiento (la model card menciona etiquetas think en el modelo base).
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen4, aunque no se detallan en la informacion disponible).
- Decodificacion especulativa mediante la cabeza MTP nativa, con ganancias de velocidad en Apple Silicon.
- Comportamiento sin rechazo: el modelo no activa mecanismos de refusal ante peticiones que el modelo original rechazaria.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y edicion de pesos: el modelo sirve como caso de estudio reproducible de ablacion direccional, permitiendo comparar el comportamiento del modelo base frente a la variante abliterated en tareas de rechazo y utilidad.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa adulta donde el modelo base activaria rechazos; la variante permite explorar generacion de contenido NSFW de forma controlada en entornos de investigacion.
- Despliegue local en Apple Silicon: gracias a la cuantizacion MLX 8-bit y a la cabeza MTP, puede ejecutarse en Macs con memoria unificada alta (por ejemplo, Mac Studio con 64 GB o mas) para prototipado offline sin dependencia de la nube.
- Evaluacion de sesgos y riesgos: util para medir como cambia la tasa de rechazo y la calidad de respuesta tras eliminar el circuito de refusal, comparando con el modelo original en benchmarks de seguridad.
- Generacion de codigo en local: si se confirman las capacidades del modelo base, puede usarse como asistente de programacion en un entorno MLX con latencia reducida gracias a la decodificacion especulativa.
- Experimentacion con cuantizaciones: el ecosistema de variantes (3, 4, 6 y 8 bits, GGUF, BF16) permite estudiar el impacto de la cuantizacion en la calidad y en la tasa de rechazo residual.
- Docencia y divulgacion: ejemplo practico de arquitectura MoE, tabla n-gram y edicion de pesos para cursos de IA open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas; solo menciona recuentos de rechazo y una puntuacion KL medidas con Heretic, sin cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM/memoria estimada: el repo MLX 8-bit ocupa 62,1 GB, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM para cargar los pesos completos.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (M2 Ultra, M3 Ultra, M4 Max con 64/128 GB). En GPUs NVIDIA, la variante GGUF o BF16 seria mas adecuada; para 8-bit en CUDA se requeriria una A100 80 GB o H100 80 GB por el tamano del repo.
- Cabe en GPU de consumo: en Apple Silicon de gama alta si; en GPUs NVIDIA de consumo (RTX 4090 con 24 GB) no cabe en 8-bit, aunque las variantes 3-bit o 4-bit podrian ajustarse.
- Opciones de despliegue: MLX (libreria mlx para Apple Silicon), llama.cpp/Ollama para la variante GGUF, y potencialmente vLLM o TGI para la variante BF16 en hardware NVIDIA.
- Latencia y throughput: no disponibles; la cabeza MTP nativa deberia reducir la latencia de decodificacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ShoeMoney Qwen4-35B-A3B MLX 8-bit | 56,8B totales, ~3B activos | no disponible | Apache 2.0 | Hugging Face (MLX, GGUF, BF16) | Abliterated, sin refusal, orientado a Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | ~35B backbone, ~3B activos | no disponible | Apache 2.0 | Hugging Face | Modelo original alineado, con refusal |
| Otras variantes abliterated de Qwen | no disponible | no disponible | Apache 2.0 | Hugging Face | Depende del autor y la tecnica |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de red de seguridad: el autor advierte que se ha eliminado el circuito de rechazo en los pesos, por lo que el modelo puede generar contenido danino, ilegal o NSFW sin filtros.
- Riesgo elevado de alucinacion y de respuestas factualmente incorrectas, agravado por la edicion de pesos y la cuantizacion.
- Contenido marcado como "not-for-all-audiences" y "nsfw": no apto para entornos productivos sin moderacion externa.
- Sesgos conocidos del modelo base Qwen4 no documentados en la informacion disponible; la ablacion puede alterar el comportamiento en dominios sensibles.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin refusal conlleva responsabilidad legal y etica del desplegador; conviene revisar la normativa aplicable (por ejemplo, la AI Act en la UE).
- Contexto e idiomas no documentados: no se puede garantizar el rendimiento en ventanas largas ni en castellano.
- Verificar los hashes SHA-256 antes de ejecutar copias no descargadas del repositorio oficial.
- La cuantizacion 8-bit puede degradar ligeramente la calidad respecto a BF16; las variantes 3-bit y 4-bit degradan mas.

## Enlaces

- Repositorio Hugging Face (MLX 8-bit): https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-8bit-uncensored-nsfw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MLX 3-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-3bit-uncensored-nsfw
- Variante MLX 4-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-4bit-uncensored-nsfw
- Variante MLX 6-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-6bit-uncensored-nsfw
- Variante MLX 4-bit + n-gram 8-bit: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-mlx-4bit-ngram8-uncensored-nsfw
- Variante GGUF: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-gguf-uncensored-nsfw
- Variante BF16: https://huggingface.co/shoemoney/qwen4-35b-a3b-shoemoney-ai-bf16-uncensored-nsfw
- Heretic (herramienta de ablacion): https://github.com/p-e-w/heretic
- Fork de Heretic usado por el autor: https://github.com/shoemoney/heretic/tree/feat/qwen4-moe-official
- Web del autor: https://shoemoney.com
- GitHub del autor: https://github.com/shoemoney
- Noticia sobre el fallecimiento de p-e-w (heise): https://www.heise.de/en/news/Heretic-developer-Philipp-Emanuel-Weidmann-has-died-11547929.html
- Noticia sobre el fallecimiento de p-e-w (Indian Express): https://indianexpress.com/article/india/german-ai-researcher-philipp-emanuel-weidmann-heretic-founder-found-dead-github-post-10986683/
