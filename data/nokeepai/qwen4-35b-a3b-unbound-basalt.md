# nokeepai/Qwen4-35B-A3B-Unbound-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-Basalt es un empaquetado cuantizado en NVFP4 del modelo Qwen4-35B-A3B-Unbound v1.4, una variante "abliterated" y sin censura del Qwen4-35B-A3B de Alibaba. Lo publica nokeep labs bajo licencia Apache 2.0 y esta disenado especificamente para el runtime Basalt 0.7.3 sobre GPUs NVIDIA Blackwell. El modelo base es un transformer de tipo MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, segun se deduce de la nomenclatura A3B.

El empaquetado Basalt incluye la torre de vision, 1207 MTP (multi-token prediction) y DFlash 2, lo que lo convierte en un modelo multimodal image-text-to-text. Se distribuye en dos variantes segun la tabla de embeddings: una con cuantizacion IQ4_NL (34,38 GB) y otra con Q8_0 (44,62 GB), ambas con pesos NVFP4 para el resto de la red. La relevancia actual radica en que es uno de los primeros empaquetados optimizados para el formato NVFP4 nativo de Blackwell, lo que permite ejecutar un MoE de 35B en una sola GPU profesional.

El modelo esta orientado a tool calling, generacion de codigo, escritura creativa y uso multilingue, con una ventana de contexto no especificada en la informacion disponible. La variante "Unbound" corrige problemas del modelo original: respuestas en idioma incorrecto, tool calls inestables y falta de espacio para responder tras el razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal image-text-to-text |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos principales), IQ4_NL y Q8_0 (tabla de embeddings); tambien existen BF16, FP8, GGUF, MLX-4bit/6bit/8bit, Strata y LoRA en repos separados |
| Idiomas soportados | no disponible (la model card menciona capacidad multilingue y verifica respuestas en aleman y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | .basalt (runtime Basalt); otros formatos en repos derivados (safetensors BF16, GGUF, MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. La variante Unbound v1.4 aplica un proceso de "abliteration" (eliminacion de rechazos) sobre el modelo original y corrige problemas de comportamiento: reduce respuestas en idioma incorrecto, estabiliza las llamadas a herramientas y amplia el espacio de respuesta tras el razonamiento. El empaquetado Basalt anade la torre de vision, 1207 MTP (multi-token prediction) y DFlash 2, lo que habilita decodificacion especulativa y prediccion multi-token.

El empaquetado NVFP4 se genero a partir de la revision BF16 de Unbound 1.4 mediante un conversor de Basalt. Las 20 secciones de cada pack pasaron sus verificaciones de checksum internas y se validaron contra la lista SHA-256 publicada. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento configurable mediante el parametro `reasoning_effort`.
- Generacion de codigo y soporte de tool calling / function calling (verificado con Tool-Eval-Bench al 91,7% en la revision BF16).
- Capacidades multimodales image-text-to-text gracias a la torre de vision incluida en el pack.
- Soporte multilingue, con verificacion de respuestas correctas en aleman y ruso.
- Escritura creativa y generacion de contenido sin restricciones de censura (variante abliterated).
- Decodificacion especulativa mediante DFlash 2 y prediccion multi-token (MTP 1207).
- Compatibilidad con el runtime Basalt, que expone una API compatible con OpenAI (`/v1/chat/completions`).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno y tool calls estables, integrable mediante la API compatible con OpenAI que expone Basalt en el puerto 8090.
- Generacion de codigo en produccion: el soporte de tool calling y la mejora en Tool-Eval-Bench (91,7%) lo hacen adecuado para pipelines de CI/CD y asistentes de codigo que invocan funciones externas.
- Procesamiento de documentos con vision: al incluir torre de vision, puede extraer informacion de imagenes y documentos escaneados en flujos image-text-to-text.
- Agentes autonomos multi-paso: el modo de razonamiento configurable y la prediccion multi-token permiten cadenas de razonamiento largas con control del esfuerzo computacional.
- Generacion de contenido creativo sin restricciones: la variante abliterated permite escritura creativa sin filtros de rechazo, util para ficcion y guiones.
- Despliegue en infraestructura Blackwell: el empaquetado NVFP4 permite ejecutar un MoE de 35B en una sola GPU profesional (RTX PRO 6000 Blackwell), reduciendo costes de inferencia frente a BF16.
- Traduccion y asistencia multilingue: con respuestas verificadas en aleman y ruso, adecuado para tareas de localizacion y soporte en varios idiomas.

## Benchmarks y rendimiento

Resultados publicados en la model card (revision BF16 de referencia, no del empaquetado NVFP4):

| Benchmark | v1.3 | v1.4 | Metrica |
|---|---|---|---|
| Tool-Eval-Bench | 87,0% | 91,7% | Porcentaje de exito en tres ejecuciones emparejadas |
| MMLU | 233/300 | 244/300 | Respuestas correctas sobre 300 |

Verificaciones de runtime en el pack NVFP4 (RTX PRO 6000 Blackwell Server Edition, Basalt 0.7.3, Linux): ambos packs devolvieron `391` en aritmetica (17 × 23), `Berlin` en una peticion en aleman y `Париж` en una peticion en ruso. No se midieron vision, velocidad de drafting ni contexto maximo utilizable.

## Requisitos de hardware

- VRAM estimada: el pack IQ4_NL ocupa 34,38 GB en disco; el pack Q8_0 ocupa 44,62 GB. Se necesita VRAM suficiente para el pack completo mas la cache KV (INT8 en la configuracion de ejemplo con contexto de 8.192 tokens).
- GPU recomendadas: NVIDIA Blackwell, validado en RTX PRO 6000 Blackwell Server Edition. El formato NVFP4 requiere hardware Blackwell para aprovechar la cuantizacion nativa.
- Cabe en consumer GPU: no disponible para el pack NVFP4 (requiere Blackwell profesional). Para consumer, existen alternativas GGUF y MLX en repos separados.
- Opciones de despliegue: runtime Basalt 0.7.3 (unico soportado para el formato .basalt). Para otros formatos: llama.cpp/Ollama (GGUF), MLX (Apple Silicon), vLLM/TGI (BF16/FP8, presumiblemente).
- Latencia y throughput: no disponibles. La model card indica que no se midio la velocidad de drafting.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Basalt | 35B totales / 3B activos | no disponible | Apache 2.0 | .basalt NVFP4 | Optimizado para Blackwell, multimodal, sin censura |
| Qwen4-35B-A3B-Unbound (BF16) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors BF16 | Modelo base sin cuantizar, mayor precision |
| Qwen4-35B-A3B-Unbound-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Para llama.cpp/Ollama en hardware variado |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | Apache 2.0 | varios | Modelo original con censura y comportamiento sin corregir |

## Limitaciones y advertencias

- Modelo "abliterated" y sin censura: puede responder a peticiones daninas. La model card recomienda moderacion independiente y aprobacion obligatoria para efectos secundarios fuera del modelo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas de alucinacion.
- Longitud de contexto no especificada; la configuracion de ejemplo usa 8.192 tokens, pero no se ha medido el maximo utilizable.
- Idiomas soportados no documentados formalmente; solo se verificaron respuestas en aleman y ruso.
- Requiere hardware NVIDIA Blackwell para el pack NVFP4; no es portable a GPUs anteriores sin conversion a otro formato.
- Solo se probo generacion de texto; vision, velocidad de drafting y contexto maximo no fueron medidos.
- La licencia Apache 2.0 aplica al modelo, pero el NOTICE menciona un termino de atribucion para uso alojado del modelo upstream; revisar antes de desplegar como servicio.
- El formato .basalt es propietario del runtime Basalt; no es compatible con vLLM, llama.cpp u otros runtimes sin conversion.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Version GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Version FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Version NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Version MLX-4bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Version MLX-6bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- Version MLX-8bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- Version Strata: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Version LoRA: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Runtime Basalt 0.7.3: https://github.com/jesdga95/basalt/releases/tag/v0.7.3
- Conversor Basalt: https://github.com/jesdga95/basalt/tree/2a1335883
- Pagina del autor: https://nokeep.ai/labs/models/qwen4-unbound/
- Informe de benchmarks: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/BENCHMARKS.md
- Changelog: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/CHANGELOG.md
