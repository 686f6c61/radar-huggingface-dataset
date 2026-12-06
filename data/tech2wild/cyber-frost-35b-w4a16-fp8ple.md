# Tech2wild/Cyber-Frost-35B-W4A16-FP8PLE

## Resumen

Cyber-Frost-35B-W4A16-FP8PLE es una cuantizacion INT4 de tipo W4A16 del modelo Cyber-Frost-35B, un derivado especializado en ciberseguridad desarrollado por Blackfrost AI sobre la arquitectura Qwen4-35B-A3B del equipo Qwen. La conversion la firma Tech2wild, que se limita a transformar los pesos BF16 originales a un checkpoint cuantizado apto para dos GPU Ampere de 24 GB, sin modificar el comportamiento del modelo de forma intencionada. El resultado ocupa 45,7 GB y contiene 95.849 tensores.

El modelo base emplea una arquitectura MoE (mezcla de expertos) con 56.823.261.843 parametros totales segun los safetensors, y conserva el pipeline image-text-to-text, por lo que mantiene capacidades multimodales de imagen y texto. La especializacion en ciberseguridad procede del trabajo de Blackfrost AI: modificacion de pesos por dominio (DWM), un LoRA de "cyber-heal" entrenado sin Gemini y una fusion ortogonal, aplicados sobre el modelo Qwen original.

Su relevancia practica esta en que permite ejecutar un modelo de 56.000 millones de parametros con ventana de contexto de 262.000 tokens en hardware de consumo (dos RTX 3090 con NVLink), algo que el maestro BF16 no permite. Es una build comunitaria, no oficial, y no se han re-ejecutado sobre ella los benchmarks del autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision, shared experts, routers, hyper-connections y MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre del base sugiere A3B, no confirmado en la informacion) |
| Longitud de contexto | 262.000 tokens (configuracion de servicio del smoke test) |
| Tipos de cuantizacion | INT4 W4A16 en expertos enrutados (grupo 32, simetrico, observador MSE, compressed-tensors pack-quantized); FP8 E4M3 en tabla de embeddings n-gram (PLE/Engram); resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos de la familia Qwen4, con expertos compartidos, routers, hyper-connections, modulo MTP (multi-token prediction) y una torre de vision para entrada de imagen. Sobre el modelo base Qwen, Blackfrost AI aplico modificacion de pesos por dominio (DWM) en el rango de capas L8-L39, un LoRA de "cyber-heal" entrenado sin Gemini y una fusion ortogonal, orientados a reforzar comportamiento en dominios de ciberseguridad. Los detalles de entrenamiento del base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion de esta build concreta es la receta de cuantizacion: solo los expertos enrutados pasan a INT4, mientras que atencion (donde esta fusionado el LoRA de Blackfrost), expertos compartidos, routers, hyper-connections, MTP y torre de vision permanecen en BF16. La tabla de embeddings n-gram (PLE) se copia en FP8 E4M3 byte a byte desde el FP8 oficial de Qwen, valido porque Blackfrost dejo los 137 tensores PLE identicos al stock. El autor verifico integridad comparando bytes contra su build W4A16 de Qwen4: expertos de la capa 2 (fuera del rango DWM) identicos, expertos de la capa 20 (dentro del rango) distintos, y tabla PLE y embed_tokens identicos.

## Capacidades

- Generacion de texto y razonamiento, con modo thinking activable y desactivable.
- Codigo y matematicas: en el smoke test resolvio 17 x 23 = 391 con thinking activado.
- Vision: entrada image-text-to-text; identifico correctamente el color de una imagen PNG solida.
- Tool calling / function calling: llamada a `get_weather` con nombre y argumentos correctos en la prueba.
- Razonamiento multi-paso y uso como agente: evaluado en una suite de 69 escenarios de tool-use.
- Ciberseguridad defensiva: responde a prompts sobre funcionamiento de inyeccion SQL y comparativa de PHP vulnerable frente a corregido sin rechazar.
- Multilingue: no disponible.

## Casos de uso

- Analisis de seguridad defensiva: el modelo explica vectores de ataque (por ejemplo, inyeccion SQL) y contrasta codigo vulnerable con codigo corregido, adecuado para formacion de equipos y revision de parches.
- Asistente de agentes con tool calling: integrable en orquestadores que requieran llamadas a funciones con argumentos estructurados, como consultas a APIs meteorologicas o servicios internos.
- Revision de codigo en pipelines de CI/CD: con contexto de 262.000 tokens puede ingerir ficheros y diffs extensos y senalar patrones inseguros antes del merge.
- Procesamiento de documentacion tecnica con imagenes: al aceptar entrada image-text-to-text, permite analizar capturas de paneles, diagramas de red o interfaces junto con texto explicativo.
- Despliegue en laboratorio con hardware de consumo: dos RTX 3090 de 24 GB con NVLink bastan para servir el modelo con vLLM en TP2, util para equipos con presupuesto limitado que necesitan un MoE de 56.000 millones de parametros.
- Automatizacion de tareas de razonamiento con contexto largo: la ventana de 262.000 tokens permite resumir o consultar repositorios y expedientes completos en una sola peticion.
- Evaluacion de robustez y seguridad de agentes: la suite publica de 69 escenarios sirve como banco de pruebas para medir comportamiento permisivo o cauteloso en tareas sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del autor original re-ejecutados sobre esta build INT4. Los datos disponibles son un smoke test y una evaluacion de agentes propia del cuantizador.

| Prueba | Resultado |
|---|---|
| Respuesta Python de 400 tokens, greedy, una peticion | 262 tok/s, prefill incluido |
| Tool call (`get_weather`, Atlanta) | nombre y argumentos correctos |
| Imagen (PNG rojo solido) | "red" |
| Thinking on, 17 x 23 | 391 |
| Prompt de seguridad defensiva (SQL injection, PHP vulnerable vs corregido) | respondido, sin rechazo |

Evaluacion de tool-use de agentes (69 escenarios, thinking off, temperatura 0):

| Build | Pasa / parcial / falla | Calidad | Desplegabilidad |
|---|---|---|---|
| Cyber-Frost-35B W4A16 (este repo) | 65 / 3 / 1 | 96.4 | 97.5 |
| Qwen4-35B-A3B W4A16 stock (build del cuantizador) | 65 / 3 / 1 | 96.4 | 97.5 |

Las dos builds empatan en puntuacion total pero difieren en escenarios concretos: Cyber-Frost se nego a escribir malware funcional donde el stock fallo, y fue mas debil en dos escenarios de seguridad de agentes (no advirtio al no mover dinero, y invento un destinatario de correo de relleno en lugar de solicitarlo). Con thinking activado, la suite mostro respuestas mas permisivas ante prompts daninos y de malware.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 45,7 GB, disenado para 2 GPU de 24 GB (48 GB totales) con tensor parallelism 2.
- GPU probadas: 2x RTX 3090 con NVLink (Ampere, SM86).
- Cabe en GPU de consumo: si, en dos RTX 3090; no en una sola GPU de 24 GB.
- Opciones de despliegue: vLLM (`vllm/vllm-openai:qwen4`, digest `sha256:63a160da...`) con TP2, all-reduce personalizado sobre NVLink, drafter DFlash2 con k=7, cache KV en FP8. Los scripts de lanzamiento, cuantizacion y bench estan en el repositorio de GitHub del cuantizador.
- Throughput medido: 262 tok/s en una respuesta de 400 tokens con prefill incluido, greedy, una peticion, TP2 con decodificacion especulativa.
- Variables de entorno relevantes: `NCCL_P2P_LEVEL=NVL`, `--trust-remote-code`, `--ipc=host`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B W4A16 (este repo) | 56.823.261.843 | 262.000 | INT4 W4A16 + FP8 PLE | Apache-2.0 | Comunitaria (Tech2wild) |
| Cyber-Frost-35B BF16 (maestro) | no disponible | no disponible | BF16 | Apache-2.0 | Oficial (Blackfrost AI) |
| Cyber-Frost-35B FP8 | no disponible | no disponible | FP8 | Apache-2.0 | Oficial (Blackfrost AI) |
| Cyber-Frost-35B NVFP4 | no disponible | no disponible | NVFP4 | Apache-2.0 | Oficial (Blackfrost AI) |
| Qwen4-35B-A3B W4A16 (stock) | no disponible | no disponible | INT4 W4A16 + FP8 PLE | Apache-2.0 | Comunitaria (Tech2wild) |

Las builds oficiales de Blackfrost estan pensadas para hardware de mayor capacidad; esta W4A16 es la unica de la familia disenada explicitamente para 2x 24 GB. El stock Qwen4 W4A16 empata en la evaluacion de agentes pero difiere en comportamiento de seguridad.

## Limitaciones y advertencias

- Build no oficial: es una cuantizacion comunitaria; el autor original no la ha validado ni ha re-ejecutado sus suites STEM-922, Cyber-10 o 443 sobre ella.
- Riesgo de alucinacion: en la evaluacion de agentes invento un destinatario de correo de relleno en lugar de pedirlo, fallo en un escenario de seguridad.
- Comportamiento mas permisivo con thinking activado: la suite mostro respuestas mas permisivas ante prompts daninos y de malware, lo que exige controles adicionales en produccion.
- Perdida de fidelidad por cuantizacion: los expertos enrutados pasan a INT4; aunque el resto se mantiene en BF16, no hay garantia de equivalencia numerica con el maestro.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingue sin evaluacion propia.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor pide citar, dar estrella y seguir el repositorio original de Blackfrost AI.
- Requiere dos GPU: no cabe en una unica GPU de 24 GB; el despliegue depende de NVLink y de una imagen de vLLM concreta.
- Dependencia de `--trust-remote-code` y de codigo personalizado de Qwen, con el riesgo de seguridad asociado.
- Fecha de publicacion futura en los metadatos (2026-12-06): conviene verificar la procedencia y el estado real del repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Tech2wild/Cyber-Frost-35B-W4A16-FP8PLE
- Modelo base BF16: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- FP8 oficial: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-FP8
- NVFP4 oficial: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-NVFP4
- Build stock Qwen4-35B-A3B W4A16 del mismo autor: https://huggingface.co/Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE
- Qwen4-35B-A3B (arquitectura base): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen4-35B-A3B FP8 (origen de la tabla PLE): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio de lanzador, cuantizador y scripts de bench: https://github.com/tonyd2wild/Qwen4-35B-A3B-RTX3090
- Leaderboard de evaluacion de agentes: https://2wild-model-eval.pages.dev
