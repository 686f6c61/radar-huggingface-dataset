# trumpupus/Qwen3.5-21B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking-Q4_K_M-GGUF

## Resumen
`trumpupus/Qwen3.5-21B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking-Q4_K_M-GGUF` es una cuantizacion en formato GGUF (Q4_K_M) del modelo `DavidAU/Qwen3.5-21B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking`, un fine-tune de Qwen3.5-21B orientado a escritura creativa, ficcion, generacion de tramas y roleplaying. El modelo base ha sido modificado mediante tecnicas de "abliteration"/heretic para eliminar las capas de rechazo, y se presenta con soporte de etiquetas think para razonamiento explicito.

La version cuantizada reduce los pesos desde los 20.807.699.328 parametros originales (formato bfloat16) a un archivo GGUF de aproximadamente 12,9 GB, permitiendo ejecucion local con llama.cpp en hardware de consumo. El modelo proviene de una cadena de fine-tunes sobre Qwen3.5-21B, entrenado con datasets como `TeichAI/claude-4.5-opus-high-reasoning-250x` y `DavidAU/PkDick-Deckard-5-Datasets`.

Es relevante para desarrolladores e investigadores que necesitan un modelo local sin restricciones de contenido, con soporte de razonamiento y focalizado en generacion creativa en ingles y chino, publicable bajo licencia Apache 2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-21B) |
| Parametros totales | 20.807.699.328 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 2048`) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo unico, ~12,9 GB) |

## Arquitectura y entrenamiento
La arquitectura corresponde al modelo base Qwen3.5-21B (transformer denso con ~20,8 mil millones de parametros), sobre el que DavidAU aplico ajustes en multiples fases ("multi-stage tuned") combinando datasets de razonamiento estilo Claude Opus (`TeichAI/claude-4.5-opus-high-reasoning-250x`) y datos de escritura creativa/ficticia (`DavidAU/PkDick-Deckard-5-Datasets`). El resultado es un modelo "heretic"/"abliterated"/"uncensored", es decir, con las capas de rechazo mitigadas mediante intervenciones sobre los pesos.

La cuantizacion Q4_K_M fue generada automaticamente con el espacio `gguf-my-repo` de ggml.ai junto con llama.cpp, a partir de los pesos originales en bfloat16. El modelo conserva el pipeline `image-text-to-text` declarado por el autor del base, pero no se documentan detalles sobre datos de vision en la informacion disponible.

## Capacidades
- Generacion de texto generalista y razonamiento (etiquetas think).
- Generacion de codigo y tareas de programacion (tags "coder").
- Escritura creativa: ficcion, ciencia ficcion, romance, todos los generos.
- Generacion y continuacion de tramas, sub-tramas y escenas ("plot generation", "scene continue").
- Roleplaying y prosa vivida ("vivid prosing", "roleplaying").
- Capacidad multilingue limitada a ingles y chino.
- Modo de razonamiento explicito mediante etiquetas think.
- Soporte declarado de pipeline `image-text-to-text` (no documentado en detalle).
- No se documenta soporte explicito de tool calling ni uso como agente.

## Casos de uso
- Escritura creativa asistida: el modelo puede generar relatos completos, capitulos o continuar escenas con coherencia de estilo y genero, gracias a su fine-tune especifico sobre datasets literarios.
- Generacion de tramas y sub-tramas: util para autores y guionistas que necesitan ideas estructuradas o desarrollo de arcos narrativos en generos como ciencia ficcion o romance.
- Roleplaying en juegos de mesa o narrativos: el ajuste "uncensored" permite personajes con dialogos sin filtros prefijados, manteniendo el rol a lo largo de conversaciones multi-turno.
- Generacion de codigo en local: la tag "coder" indica capacidad para tareas de programacion, util como copiloto offline en entornos sin conexion.
- Prototipado de chatbots de personaje o ficcion interactiva: su ejecucion con llama-server permite exponer una API local para aplicaciones de ficcion interactiva.
- Razonamiento creativo con modo think: el modelo puede emplearse para problemas abiertos donde se desea traza de razonamiento visible antes de la respuesta final.
- Evaluacion de seguridad en investigacion: al ser un modelo "abliterated", es util para estudios sobre sesgo, alineacion y comportamiento de modelos sin filtros.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para Q4_K_M (archivo ~12,9 GB): aproximadamente 14-16 GB de VRAM contando overhead de contexto KV.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080/4080 Super (16 GB), A100/H100 para despliegues masivos.
- Cabe en GPU de consumo con al menos 16 GB de VRAM; en GPUs de 12 GB podria no encajar la cuantizacion Q4_K_M completa.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), cualquier frontend compatible con GGUF (Ollama, LM Studio, koboldcpp). No se documenta vLLM ni TGI para este fichero GGUF.
- Latencia y throughput: no disponibles. El ejemplo del autor invoca `llama-server -c 2048`, lo que sugiere contextos pequenos para despliegue tipico.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato disp. | Notas |
|---|---|---|---|---|---|
| trumpupus/Qwen3.5-21B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking-Q4_K_M-GGUF | 20,8 B | no disponible | apache-2.0 | GGUF | Cuantizacion Q4_K_M del fine-tune heretic de DavidAU |
| DavidAU/Qwen3.5-21B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking | 20,8 B | no disponible | apache-2.0 | bfloat16 (safetensors) | Modelo base sin cuantizar |
| Qwen3.5-21B (base oficial) | ~21 B | no disponible | no disponible | safetensors | Modelo base original sin fine-tune |
| Modelos uncensored comparables (p. ej. fine-tunes heretic de Qwen) | variable | variable | variable | GGUF/safetensors | No se dispone de datos especificos en la informacion |

## Limitaciones y advertencias
- Modelo "uncensored"/"abliterated": puede producir contenido sensible o no apropiado sin filtrar; no recomendado para aplicaciones publicas sin moderacion.
- El modelo proviene de una cadena de fine-tunes sobre Qwen3.5-21B; los sesgos del modelo base pueden persistir o amplificarse.
- Riesgo de alucinacion habitual en modelos de 21B sin benchmarks publicados que lo respalden.
- Solo soporta ingles y chino; no hay evidencia de rendimiento en castellano.
- Contexto maximo no documentado; el ejemplo del autor emplea `-c 2048`, por lo que contextos largos no estan verificados.
- Licencia Apache 2.0; sin restricciones comerciales explicitas, pero el caracter uncensored traslada responsabilidad legal al desplegador.
- Es una cuantizacion Q4_K_M: puede haber degradacion de calidad respecto al modelo bfloat16 original.
- No se ha publicado evaluacion de calidad (perplexity, benchmarks) que avale el fine-tune.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/trumpupus/Qwen3.5-21B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-21B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking
- Dataset de razonamiento: https://huggingface.co/datasets/TeichAI/claude-4.5-opus-high-reasoning-250x
- Dataset literario: https://huggingface.co/datasets/DavidAU/PkDick-Deckard-5-Datasets
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
