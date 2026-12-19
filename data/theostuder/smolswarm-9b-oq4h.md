# theostuder/SmolSwarm-9B-oQ4h

## Resumen

SmolSwarm-9B-oQ4h es una conversion cuantizada del modelo HuggingFaceSwarms/SmolSwarm-9B, realizada por el usuario theostuder con la herramienta oMLX 0.8.7 sobre hardware Apple silicon. El resultado es un checkpoint de 4 bits en formato oQ4h (esquema oQh v2 basado en cuantizacion trellis) pensado para ejecutarse en equipos con chip de Apple mediante la libreria MLX. No se ha realizado ningun ajuste fino adicional sobre los pesos originales: se trata exclusivamente de una recompresion del checkpoint base.

El modelo base pertenece a la familia SmolSwarm, orientada a generacion de texto y conversacion, y presenta una arquitectura etiquetada como qwen3_5 en los metadatos del repositorio. El repositorio ocupa 6,3 GB, lo que resulta coherente con un modelo de 9.000 millones de parametros cuantizado a 4 bits. La licencia es Apache 2.0 y el pipeline declarado es text-generation.

Su relevancia practica es acotada pero clara: permite ejecutar un modelo de 9B en memoria unificada de Apple silicon con un footprint reducido, a cambio de una perdida de precision no documentada y de un ecosistema de despliegue limitado al entorno MLX/oMLX. No hay datos publicados sobre idiomas soportados, longitud de contexto ni evaluaciones de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, familia qwen3_5 (segun tag del repositorio); detalles internos no disponibles |
| Parametros totales | 9B nominales (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits, esquema oQ4h (oQh v2, cuantizacion trellis) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, libreria MLX (formato oMLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint HuggingFaceSwarms/SmolSwarm-9B en la revision `55ca9d12254c77e106da4db89efb69212258b451`. La conversion se realizo con oMLX 0.8.7 mediante el proceso `quantize_oq_streaming`, con calibracion mejorada y el conjunto de calibracion integrado `oqe_code_multilingual`. El esquema oQh v2 emplea cuantizacion trellis, una tecnica de cuantizacion vectorial que busca reducir el error de reconstruccion frente a la cuantizacion escalar uniforme a 4 bits.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original, la composicion del dataset, ni si hubo fases de RLHF, DPO u otro ajuste por preferencias. Tampoco se documentan innovaciones tecnicas del modelo base mas alla de la etiqueta de arquitectura qwen3_5. La model card indica que el modelo debe usarse con oMLX 0.8.7 y con el modo de razonamiento (thinking) desactivado para el razonamiento en equipo.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Razonamiento en equipo o colaborativo, segun la indicacion de la model card de usar thinking desactivado para "team reasoning".
- Capacidad de codigo y multilingue inferida del nombre del dataset de calibracion (`oqe_code_multilingual`), aunque no esta confirmada como capacidad del modelo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles.
- Modo thinking: la model card menciona que existe y recomienda desactivarlo en este caso de uso.

## Casos de uso

- Inferencia local en Mac con Apple silicon: el modelo se sirve con oMLX apuntando al directorio padre del repositorio, lo que permite ejecutar un 9B cuantizado a 4 bits en memoria unificada sin GPU dedicada.
- Prototipado de asistentes conversacionales en local: el pipeline conversational y la licencia Apache 2.0 permiten integrarlo en aplicaciones de chat de desarrollo sin coste de API.
- Razonamiento colaborativo o "en equipo": la model card menciona explicitamente el uso de thinking desactivado para team reasoning, lo que sugiere escenarios de generacion de borradores o propuestas que luego se agregan.
- Experimentacion en investigacion sobre cuantizacion trellis: el repositorio incluye un informe de calibracion y digests SHA256, lo que lo hace util como caso de estudio de la calidad de oQ4h frente al checkpoint original.
- Evaluacion comparativa de cuantizaciones: al ser una conversion sin fine-tuning, sirve para medir la degradacion introducida por oQ4h respecto a SmolSwarm-9B en tareas de texto.
- Despliegue en entornos con memoria limitada: 6,3 GB de repositorio permiten cargar el modelo en equipos con 16 GB de memoria unificada o superior, aunque no hay datos de latencia ni throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma oficial; el repositorio ocupa 6,3 GB, por lo que se requiere al menos esa cantidad de memoria mas overhead de inferencia. El recuento de parametros no esta verificado.
- GPU recomendadas: no aplica en el sentido habitual; el modelo esta en formato MLX y esta orientado a Apple silicon (chips M-series).
- Compatibilidad con GPU consumer NVIDIA: no disponible; el formato oMLX no es directamente compatible con CUDA sin conversion.
- Opciones de despliegue: oMLX 0.8.7 (unico entorno documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolSwarm-9B-oQ4h | 9B nominales (sin verificar) | No disponible | oQ4h (4 bits, trellis) | Apache 2.0 | Hugging Face, formato MLX |
| HuggingFaceSwarms/SmolSwarm-9B | 9B nominales | No disponible | Original (sin cuantizar) | Apache 2.0 | Hugging Face |
| Alternativas de 9B en 4 bits (por ejemplo, familias Qwen o Llama cuantizadas con GGUF) | 7-9B | Variable, habitualmente 8K-128K | GGUF Q4_K_M y similares | Variable | Amplia, con soporte en llama.cpp, Ollama y vLLM |

La comparativa detallada con modelos concretos no esta disponible en la informacion proporcionada. La diferencia principal frente a cuantizaciones GGUF es el ecosistema: oQ4h solo funciona en MLX/oMLX, mientras que GGUF es portable a CPU y GPU NVIDIA.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce degradacion de calidad respecto al checkpoint original; no se publican metricas de esa perdida.
- El recuento de parametros de 9B proviene del nombre del modelo y no esta verificado.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion.
- La longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo.
- El despliegue esta restringido a oMLX 0.8.7 sobre Apple silicon; no hay soporte documentado para CUDA, llama.cpp ni servidores de inferencia estandar.
- La model card recomienda desactivar el modo thinking, lo que limita el uso de razonamiento explicito.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la conversion no incluyen garantias ni documentacion de seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria conocida.

## Enlaces

- Hugging Face: https://huggingface.co/theostuder/SmolSwarm-9B-oQ4h
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Revision del modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B/tree/55ca9d12254c77e106da4db89efb69212258b451
- Model card del modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B/blob/55ca9d12254c77e106da4db89efb69212258b451/README.md
