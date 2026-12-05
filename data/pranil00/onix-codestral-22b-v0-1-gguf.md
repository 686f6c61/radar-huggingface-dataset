# pranil00/ONIX-Codestral-22B-v0.1-GGUF

## Resumen

ONIX-Codestral-22B-v0.1-GGUF es una cuantizacion en formato GGUF del modelo Codestral-22B-v0.1 de Mistral AI, publicada por el usuario pranil00 bajo la etiqueta comunitaria "ONIX Community". No se trata de un modelo entrenado desde cero, sino de una conversion de pesos a cuantizacion Q4_K_M realizada con llama.cpp, presumiblemente sobre hardware Apple Silicon (Metal). El modelo base, Codestral-22B-v0.1, es un transformer decoder-only de Mistral AI especializado en generacion de codigo, con 22.247.282.688 parametros totales.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de 22B especializado en codigo en hardware de consumo mediante la cuantizacion de 4 bits, reduciendo el peso de los pesos a 12,42 GB. El repositorio tiene un tamano de 13,3 GB y, en el momento de la consulta, acumula 120 descargas y 0 likes, lo que indica una adopcion muy limitada y sin validacion comunitaria significativa.

Conviene subrayar que esta ficha describe una cuantizacion, no un modelo original: las capacidades, el entrenamiento y las limitaciones tecnicas heredan integramente las del Codestral-22B-v0.1 de Mistral AI, mientras que los detalles de la conversion (metodo exacto, calibracion, verificacion de calidad) apenas estan documentados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Codestral-22B-v0.1) |
| Parametros totales | 22.247.282.688 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos cuantizados de 12,42 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Codestral-22B-v0.1 de Mistral AI, un transformer decoder-only denso de aproximadamente 22,2 mil millones de parametros. Esta publicacion no aporta informacion sobre el entrenamiento original (numero de tokens, composicion del dataset, fases de RLHF o DPO); dichos datos corresponden a la model card del modelo base de Mistral AI y no se reproducen en la informacion disponible.

La innovacion tecnica de esta publicacion concreta es la conversion a GGUF con cuantizacion Q4_K_M mediante llama.cpp, verificada segun el autor como "conversion autentica de tensores" y realizada en Apple Silicon con Metal. No se documentan el proceso de calibracion, el conjunto de datos de calibracion ni metricas de degradacion respecto al modelo en precision completa.

## Capacidades

- Generacion de texto y codigo: el modelo base esta especializado en tareas de programacion (autocompletado, generacion de funciones, explicacion de codigo).
- Razonamiento y matematicas: capacidades heredadas del modelo base, no verificadas en esta cuantizacion.
- Soporte de tool calling / function calling: no documentado en la informacion disponible para esta publicacion.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.
- Conversacional: la etiqueta `conversational` aparece en los tags del repositorio, lo que sugiere uso en chat, aunque sin documentacion adicional.

## Casos de uso

- Autocompletado de codigo en el editor: al ser una cuantizacion Q4_K_M de un modelo de 22B especializado en codigo, puede integrarse en plugins de IDE mediante llama.cpp u Ollama para sugerencias en linea con latencia aceptable en GPU de consumo.
- Asistente de programacion local sin conexion: el formato GGUF y el peso de 12,42 GB permiten desplegarlo en estaciones de trabajo con GPU de 16-24 GB de VRAM, manteniendo el codigo fuente dentro de la infraestructura del usuario.
- Generacion de tests unitarios y documentacion tecnica: el modelo base esta orientado a tareas de codigo; se usaria con prompts estructurados para producir tests y docstrings a partir de fragmentos de codigo.
- Refactorizacion asistida en pipelines de desarrollo: integrable mediante la API compatible de Ollama o llama.cpp server en flujos de CI/CD, con la salvedad de que la calidad tras la cuantizacion no esta verificada.
- Prototipado rapido en portatiles Apple Silicon: la model card indica que la cuantizacion se realizo en Metal, lo que sugiere que el autor la valido en ese entorno; es un caso realista para desarrollo local en macOS.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir la degradacion de Q4_K_M frente al modelo original en tareas de codigo, dado que el repositorio incluye solo esta variante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de degradacion por cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos Q4_K_M ocupan 12,42 GB; con overhead de contexto y cache KV, se recomienda un minimo de 14-16 GB de VRAM para contextos moderados.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB, H100; en Apple Silicon, equipos con memoria unificada de 16 GB o superior.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y modelos con 16 GB o mas de VRAM; en GPUs de 12 GB requeriria offloading parcial a CPU.
- Opciones de despliegue: Ollama (`ollama run pranil00/ONIX-Codestral-22B-v0.1-GGUF`), llama.cpp (`llama-cli`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-Codestral-22B-v0.1-GGUF (esta publicacion) | 22,2B | no disponible | GGUF Q4_K_M | Apache 2.0 | Hugging Face, 120 descargas |
| mistralai/Codestral-22B-v0.1 (base) | 22,2B | no disponible en la informacion | safetensors | Apache 2.0 | Hugging Face (oficial) |
| Otras cuantizaciones GGUF de Codestral-22B | 22,2B | no disponible | GGUF | Apache 2.0 | Hugging Face (multiples autores) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en esta publicacion; se heredan los del modelo base, sin evaluacion especifica.
- Riesgo de alucinacion: no evaluado; la cuantizacion Q4_K_M puede degradar la fidelidad respecto al modelo en precision completa, especialmente en tareas de razonamiento y codigo.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan declarados en la model card de esta publicacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base de Mistral AI, que pueden incluir condiciones adicionales.
- Caveat de produccion: publicacion de un autor individual con 0 likes y 120 descargas; no hay validacion comunitaria de la calidad de la conversion ni del proceso de cuantizacion. Para produccion se recomienda usar cuantizaciones de autores reconocidos o el modelo oficial.
- La model card no documenta el proceso de calibracion ni incluye verificacion reproducible de la integridad de los tensores mas alla de la afirmacion del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-Codestral-22B-v0.1-GGUF
- Modelo base: https://huggingface.co/mistralai/Codestral-22B-v0.1
- llama.cpp (runtime GGUF): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
