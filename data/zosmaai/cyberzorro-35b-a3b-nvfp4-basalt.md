# zosmaai/CyberZorro-35B-A3B-NVFP4-Basalt

## Resumen

CyberZorro-35B-A3B-NVFP4-Basalt es un empaquetado cuantizado en formato NVFP4 del modelo Cyber-Frost-35B-NVFP4 de Blackfrost AI, a su vez un fine-tune de Qwen/Qwen4-35B-A3B. Lo desarrolla Zosma AI y su proposito no es ofrecer nuevos pesos entrenados, sino reempaquetar los mismos pesos en un contenedor de un solo archivo (`.basalt`) optimizado para el motor de inferencia Basalt, anadiendo una cabeza de borrador DFlash 2 para decodificacion especulativa. El objetivo declarado es ejecutar un modelo MoE de 35B totales y 3B activos en una unica GPU de consumo (RTX 5090), cuando el checkpoint NVFP4 original requiere vLLM o SGLang y, segun su model card, entre dos y cuatro B300 de centro de datos.

El modelo es un MoE con atencion hibrida, tabla de embeddings n-gram por capa (Per-Layer Embedding), hyper-connections y torre de vision dinamica. Soporta una longitud de contexto de 262.144 tokens por sesion y hasta 8 sesiones concurrentes (2M de tokens agrupados) en una sola tarjeta. Esta orientado a ciberseguridad y red-team, con licencia Apache 2.0 y pesos distribuidos en un unico archivo de 46,2 GB.

Es relevante ahora porque demuestra que un modelo de 35B con contexto largo y vision puede servirse en hardware de gama alta de consumo sin volcar a RAM del sistema, con velocidades de decodificacion que superan los 1.000 tok/s en salidas estructuradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion hibrida, tabla de embeddings n-gram por capa, hyper-connections y torre de vision dinamica (base Qwen4-35B-A3B) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 262.144 tokens por sesion; hasta 8 sesiones concurrentes (2M tokens agrupados) |
| Tipos de cuantizacion | NVFP4 (4 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (un unico archivo, 46,2 GB, 18 secciones); libreria `basalt` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un transformer de mezcla de expertos con atencion hibrida, 35B parametros totales y 3B activos por token. Incluye innovaciones como una tabla de embeddings n-gram por capa (Per-Layer Embedding), hyper-connections y una torre de vision dinamica que le permite procesar imagenes. Cyber-Frost-35B es el fine-tune de Blackfrost AI sobre esa base, orientado a ciberseguridad y red-team.

Este repositorio no introduce un nuevo entrenamiento: es una conversion de los pesos NVFP4 existentes a un contenedor `.basalt`, con una cabeza de borrador DFlash 2 anadida para decodificacion especulativa (se mencionan tambien MTP, multi-token prediction). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento configurable (`reasoning_effort`).
- Generacion de codigo y salidas estructuradas (JSON y similares), con velocidades de decodificacion notablemente superiores en modo estructurado.
- Vision: torre de vision dinamica para procesar imagenes.
- Contexto largo: hasta 262.144 tokens por sesion.
- Servicio multi-sesion: hasta 8 sesiones concurrentes con 2M tokens agrupados.
- Decodificacion especulativa mediante cabeza de borrador DFlash 2 y MTP.
- Orientacion a ciberseguridad y red-team (casos de analisis de seguridad, generacion de payloads de prueba, etc.).
- Capacidades multilingues: solo ingles declarado.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Analisis de seguridad y red-team: el modelo esta afinado para tareas de ciberseguridad y puede generar informes de vulnerabilidades y escenarios de prueba ofensiva en un unico RTX 5090, sin necesidad de infraestructura de centro de datos.
- Generacion de salidas estructuradas a alta velocidad: con 1.020 tok/s en modo estructurado, es adecuado para pipelines que producen JSON validado de forma masiva (extraccion de entidades, clasificacion, enriquecimiento de datos).
- Asistente de codigo en local: 636 tok/s en decodificacion de codigo permiten integrarlo en editores o pipelines de CI/CD para revision y generacion de parches en un equipo de desarrollo con GPU de consumo.
- Procesamiento de documentos largos: con 262.144 tokens de contexto puede analizar repositorios completos, informes extensos o logs de auditoria en una sola pasada.
- Analisis de imagenes tecnicas: la torre de vision permite revisar capturas de pantalla, diagramas de red o interfaces en flujos de diagnostico y auditoria.
- Servicio multi-usuario en una sola tarjeta: las 8 sesiones concurrentes con 938 tok/s agregados permiten desplegar un asistente interno para un equipo pequeno sin cluster dedicado.
- Investigacion sobre cuantizacion y decodificacion especulativa: sirve como referencia reproducible de rendimiento NVFP4 con DFlash 2 en hardware Blackwell de consumo.

## Benchmarks y rendimiento

Rendimiento de decodificacion reportado por el servidor (tres ejecuciones por clase de prompt, `reasoning_effort: "none"`, respuestas de 600 tokens, servidor recien iniciado):

| Configuracion | Prosa (tok/s) | Estructurado (tok/s) | Codigo (tok/s) | Chat (tok/s) | 8 concurrentes agregado (tok/s) |
|---|---|---|---|---|---|
| 1x RTX 5090 32 GB | 397 | 1.020 | 636 | 437 | 938 |
| 3 GPU (5090 + 2x 5060 Ti, MTP) | 196 | 324 | 257 | 208 | no disponible |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: 19 GiB para el pack completo en una RTX 5090 de 32 GB, sin volcar a RAM del sistema.
- GPU recomendada: RTX 5090 (Blackwell) como objetivo principal; tambien funciona en configuracion de 3 GPU (5090 + 2x 5060 Ti) con MTP, a menor velocidad.
- Cabe en GPU de consumo: si, en RTX 5090. No se documenta compatibilidad con GPUs de generaciones anteriores.
- Despliegue: motor Basalt (libreria `basalt`, repositorio en GitHub); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 397 tok/s en prosa, 1.020 tok/s en estructurado, 636 tok/s en codigo y 437 tok/s en chat en un solo stream; 938 tok/s agregados con 8 sesiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| CyberZorro-35B-A3B-NVFP4-Basalt | 35B totales, 3B activos | 262.144 | Apache 2.0 | `.basalt`, motor Basalt | 19 GiB VRAM en RTX 5090; 397-1.020 tok/s |
| Blackfrost-AI/Cyber-Frost-35B-NVFP4 | 35B totales, 3B activos | no disponible | Apache 2.0 | NVFP4, vLLM/SGLang | Requiere 2-4 B300 segun su model card |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | no disponible | pesos originales | Modelo base del fine-tune |

No se dispone de datos de rendimiento comparables de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran otros idiomas.
- Al ser un modelo orientado a ciberseguridad y red-team, puede generar contenido ofensivo o de doble uso; requiere filtros y supervision en produccion.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de fidelidad factual.
- El formato `.basalt` esta atado al motor Basalt; no es portable a vLLM, llama.cpp u otros runners sin conversion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del fine-tune Cyber-Frost.
- El rendimiento reportado procede del propio autor y de mediciones del servidor, no de evaluaciones independientes.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en orquestaciones complejas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zosmaai/CyberZorro-35B-A3B-NVFP4-Basalt
- Modelo base (fine-tune): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Basalt: https://github.com/jesdga/basalt
- Licencia: https://huggingface.co/zosmaai/CyberZorro-35B-A3B-NVFP4-Basalt/blob/main/LICENSE
