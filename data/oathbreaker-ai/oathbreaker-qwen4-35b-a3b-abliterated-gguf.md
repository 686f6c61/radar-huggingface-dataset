# Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated-GGUF

## Resumen

oathbreaker-qwen4-35b-a3b-abliterated-GGUF es una cuantizacion en 4 bits (Q4_K_M) del modelo oathbreaker-qwen4-35b-a3b-abliterated, publicado por Oathbreaker-AI. Se trata de una version del Qwen4-35B-A3B de Alibaba (familia Qwen) a la que se le han eliminado los rechazos mediante una tecnica de abliteration aplicada con la herramienta Oathburn sobre Oathbreaker Cloud. El resultado es un modelo que sigue instrucciones que el modelo base rechazaria, manteniendo la arquitectura original de tipo mezcla de expertos (MoE).

El modelo conserva el tamano nominal de 35B parametros del Qwen4-35B-A3B (con aproximadamente 3B activos por token, segun la nomenclatura A3B), aunque el repo de safetensors del modelo base declara 55.518.065.792 parametros totales reales. El archivo GGUF ocupa 35,5 GB y esta pensado para ejecutarse en un Mac con 64 GB de memoria o mas, o en un PC con una GPU de 48 GB o mas. Es un modelo solo de texto: el codificador de imagen no esta incluido en este archivo.

La relevancia actual reside en que ofrece una alternativa local y sin censura sobre un modelo MoE de ultima generacion, con licencia Apache 2.0 y compatibilidad con llama.cpp (build b13019 o superior) mediante un servidor compatible con la API de OpenAI. La model card reporta una reduccion drastica de rechazos (de 91 a 1 sobre 100 prompts reservados) con una divergencia KL de solo 0,34 en prompts inofensivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun nomenclatura A3B del modelo base |
| Parametros totales | 55.518.065.792 (dato real de safetensors del modelo base); denominacion comercial 35B |
| Parametros activos | Aproximadamente 3B (indicado por el sufijo A3B) |
| Longitud de contexto | Configurable en llama.cpp; el ejemplo de la model card usa `-c 32768` (32K). Contexto nativo del modelo base: no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con aproximadamente 3B parametros activos por token y 55.518.065.792 parametros totales declarados en safetensors. Sobre esa base, Oathbreaker-AI aplico abliteration, una tecnica que identifica y elimina la direccion de activacion asociada al comportamiento de rechazo, mediante la herramienta Oathburn ejecutada en Oathbreaker Cloud. El proceso se midio sobre el modelo completo en BF16 antes de la conversion a GGUF.

Los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card reporta dos metricas del proceso de abliteration: los rechazos sobre 100 prompts reservados caen de 91 en el modelo base a 1 en este modelo, y la divergencia KL sobre prompts inofensivos es de 0,34. No se detalla la innovacion tecnica adicional del modelo base (mecanismos de atencion, decodificacion especulativa, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, incluido el cumplimiento de peticiones que el modelo base rechazaria.
- Razonamiento y generacion de codigo, orientado segun la model card a agentes de programacion ("coding agents").
- Tool calling / function calling: la model card indica que el modelo alojado equivalente ha sido probado en sesiones de agente largas; el archivo GGUF se sirve con `--jinja` para habilitar plantillas de chat compatibles con herramientas.
- Soporte de agentes multi-paso mediante un servidor compatible con la API de OpenAI, integrable con OpenCode o Hermes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Solo texto: el codificador de imagen del modelo base no esta incluido en este archivo.
- Modo thinking u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de programacion locales: el modelo se sirve con `llama-server` y `--jinja`, exponiendo un endpoint compatible con OpenAI en `http://localhost:8080/v1` que herramientas como OpenCode o Hermes pueden consumir para tareas de escritura y refactorizacion de codigo.
- Investigacion sobre alineacion y abliteration: permite estudiar el efecto de eliminar la direccion de rechazo comparando el comportamiento con el modelo base, usando las metricas de rechazo (91 frente a 1) y divergencia KL (0,34) como referencia.
- Despliegue en estaciones de trabajo de gama alta: con 35,5 GB en Q4_K_M, cabe en un Mac de 64 GB de memoria unificada o en una GPU de 48 GB, lo que permite inferencia local sin dependencia de la nube.
- Generacion de contenido creativo sin restricciones de rechazo: util para escritura de ficcion o guiones donde el modelo base declinaria peticiones por contenido sensible, bajo responsabilidad del usuario.
- Pruebas de robustez y red teaming: sirve como contraparte sin censura para evaluar filtros de seguridad y clasificadores de contenido en pipelines propios.
- Prototipado de asistentes conversacionales con contexto de 32K: el ejemplo de la model card configura `-c 32768`, suficiente para conversaciones multi-turno con documentos largos en local.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B | Este modelo |
|---|---|---|
| Rechazos (de 100 prompts reservados) | 91 | 1 |
| Divergencia KL en prompts inofensivos | 0 (por definicion) | 0,34 |

Estas cifras fueron medidas sobre el modelo completo en BF16 antes de la conversion a GGUF. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 35,5 GB para el archivo Q4_K_M; se recomienda margen adicional para el contexto (32K configurado en el ejemplo).
- Mac: 64 GB de memoria unificada o mas.
- PC: GPU con 48 GB de VRAM o mas.
- GPU consumer: no cabe en GPUs de 24 GB (RTX 4090, RTX 3090) en esta cuantizacion; requeriria cuantizaciones mas agresivas no publicadas en este repo.
- Despliegue: llama.cpp build b13019 o superior; Ollama y LM Studio cuando su llama.cpp incluido soporte Qwen 4. Servidor compatible con OpenAI mediante `llama-server -hf ... --jinja -c 32768`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Alternativa sin GPU: API alojada de Oathbreaker (checkpoint abliterated distinto, no este archivo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oathbreaker-qwen4-35b-a3b-abliterated-GGUF | 55.518.065.792 totales, ~3B activos | 32K en el ejemplo | 1 | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | 55.518.065.792 totales, ~3B activos | no disponible | 91 | Apache 2.0 | Pesos en Hugging Face |
| oathbreaker-qwen4-35b-a3b-abliterated (BF16) | 55.518.065.792 totales, ~3B activos | no disponible | 1 | Apache 2.0 | Pesos en Hugging Face |

No se dispone de datos de benchmarks estandar ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: sigue instrucciones que el modelo base rechaza; el usuario es responsable del uso y del cumplimiento legal en su jurisdiccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad en la informacion disponible.
- Solo texto: el codificador de imagen no esta incluido en este archivo.
- Idiomas soportados no documentados; el rendimiento multilingue no esta verificado.
- Requiere un build de llama.cpp muy reciente (b13019 o superior); Ollama y LM Studio solo funcionaran cuando su llama.cpp incluido soporte Qwen 4.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al BF16; las metricas de la model card fueron medidas en BF16, no en este GGUF.
- El modelo alojado en la API de Oathbreaker es un checkpoint abliterated distinto, no este archivo.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de rechazo traslada al integrador la responsabilidad de moderar salidas en produccion.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated-GGUF
- Modelo base abliterated en BF16: https://huggingface.co/Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Oathburn: https://github.com/Oathbreaker-AI/oathburn
- Oathbreaker Cloud: https://oathbreaker.ai/cloud
- API alojada: https://oathbreaker.ai/models/qwen4-35b-a3b-abliterated
- Comparativa de APIs sin censura: https://oathbreaker.ai/compare/uncensored-llm-api-providers
