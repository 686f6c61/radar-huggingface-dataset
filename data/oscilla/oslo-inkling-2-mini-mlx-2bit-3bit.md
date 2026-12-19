# Oscilla/OSLO-Inkling-2-Mini-MLX-2bit-3bit

## Resumen
OSLO-Inkling-2-Mini-MLX-2bit-3bit es una adaptacion cuantizada experimental, orientada a MLX y solo texto, del modelo Inkling-2-Mini de Thinking Machines Lab, publicada por Oscilla. El modelo base es una arquitectura de mezcla de expertos (MoE) distribuida bajo licencia Apache 2.0, y esta derivacion la reempaqueta en un formato optimizado para Apple Silicon con cuantizacion de 2 y 3 bits, reduciendo el payload de pesos de 18,93 GB a 8,90 GB.

El objetivo declarado es ejecutar el modelo en Mac con memoria unificada, manteniendo un rendimiento cercano al original en tareas de eleccion forzada y respuestas cortas. En la evaluacion local del autor, el modelo obtiene 279/300 en ARC-Challenge frente a 282/300 del original, y un 88,48 % de acuerdo en prediccion de siguiente token. Se trata de un checkpoint experimental, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun etiquetas del repositorio |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el demo limita la entrada a 4096 tokens descartando los turnos mas antiguos) |
| Tipos de cuantizacion | 2 bits y 3 bits (MLX), etiquetado tambien como 4-bit en tags |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors para MLX (dos shards, 8,90 GB) |

## Arquitectura y entrenamiento
El modelo base, Inkling-2-Mini de Thinking Machines Lab, emplea una arquitectura de mezcla de expertos segun las etiquetas del repositorio. Esta version concreta es una derivacion cuantizada por Oscilla mediante su pipeline OS Forge, que comprime los pesos a 2 y 3 bits para ejecucion en MLX sobre Apple Silicon. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO.

La model card indica que el paquete requiere un runtime MLX-LM compatible con Inkling y que el worker Mac de Oscilla probado durante el desarrollo rechaza este formato de checkpoint solo texto. El entorno probado usa Python 3.13, mlx 0.32.5, transformers 5.24.1 y una revision experimental de mlx-lm. No se documentan innovaciones tecnicas adicionales mas alla de la propia cuantizacion.

## Capacidades
- Generacion de texto conversacional en modo solo texto.
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado en ARC-Challenge).
- Respuestas cortas de hasta 128 tokens (12/12 en la evaluacion del autor).
- Decodificacion greedy en el demo incluido.
- No soporta imagenes, audio ni herramientas (tool calling) segun la model card.
- Capacidades multilingues: no disponibles.
- No se documenta modo de razonamiento explicito ni etiquetas think.

## Casos de uso
- Prototipado local en Mac: ejecutar un modelo MoE cuantizado en Apple Silicon con memoria unificada, usando el demo incluido para conversaciones de texto con contexto de hasta 4096 tokens.
- Experimentacion con cuantizacion extrema: evaluar el impacto de 2 y 3 bits frente al modelo original en tareas de eleccion forzada, comparando con los resultados publicados (279/300 frente a 282/300 en ARC-Challenge).
- Investigacion sobre derivaciones comunitarias: estudiar como adaptaciones independientes bajo Apache 2.0 modifican el comportamiento del modelo base, midiendo el acuerdo de siguiente token (88,48 %).
- Pruebas de infraestructura MLX: validar runtimes experimentales de mlx-lm y flujos de carga de checkpoints en dos shards antes de adoptar versiones estables.
- Evaluacion academica de modelos pequenos: usar el checkpoint como referencia de un MoE comprimido en experimentos de razonamiento de opcion multiple.
- Desarrollo de demos conversacionales sin conexion: el script chat.py con comandos /clear y /quit sirve como base para interfaces de texto locales sin dependencias de red.

## Benchmarks y rendimiento

| Prueba local | Modelo original | OSLO |
|---|---:|---:|
| Payload de pesos de texto | 18,93 GB | 8,90 GB |
| ARC-Challenge (eleccion forzada) | 282/300 | 279/300 |
| Respuestas cortas dentro de 128 tokens | 12/12 | 12/12 |
| Acuerdo de siguiente token con el original | 100 % | 88,48 % |

Los primeros 100 casos de ARC se reutilizaron para comparar modelos; en 200 casos adicionales el original obtuvo 190 y OSLO 188. El acuerdo se midio en 5189 posiciones de 12 continuaciones. El autor advierte que esta evaluacion pequena no establece equivalencia general, seguridad, uso de herramientas, fiabilidad en contexto largo ni preparacion para produccion.

## Requisitos de hardware
- Memoria: los benchmarks cortos alcanzaron un pico de 12,16 GB de asignaciones MLX; los prompts largos pueden requerir mas.
- Hardware: Apple Silicon con memoria unificada libre suficiente para pesos, runtime y cache KV.
- GPU consumer: orientado exclusivamente a Mac con Apple Silicon; no se documenta soporte para GPU NVIDIA.
- Despliegue: MLX-LM (revision experimental de jundot), con entorno Python 3.13, mlx 0.32.5 y transformers 5.24.1. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSLO-Inkling-2-Mini-MLX-2bit-3bit | no disponible | no disponible | ARC-Challenge 279/300 | apache-2.0 | Hugging Face (MLX) |
| Inkling-2-Mini (original) | no disponible | no disponible | ARC-Challenge 282/300 | apache-2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Checkpoint experimental: el propio autor indica que no establece equivalencia general ni preparacion para produccion.
- Perdida de fidelidad: 88,48 % de acuerdo de siguiente token con el original, lo que implica divergencias en generacion.
- Cuantizacion agresiva de 2 y 3 bits: puede degradar tareas no evaluadas (razonamiento largo, codigo, contexto extendido).
- Sin soporte de herramientas, imagenes ni audio en el demo.
- El worker Mac de Oscilla probado durante el desarrollo rechaza este formato de checkpoint solo texto.
- Requiere un runtime MLX-LM experimental concreto; no hay garantia de compatibilidad con versiones estables.
- Idiomas soportados no documentados.
- Riesgo de alucinacion no evaluado en la model card.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental aconseja cautela en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/Oscilla/OSLO-Inkling-2-Mini-MLX-2bit-3bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/5703cc202c340ac1bfcaa761345d5fd4cfc1d21c
- Repositorio mlx-lm (revision experimental): https://github.com/jundot/mlx-lm.git
- Sitio de Oscilla: https://www.oscilla.ai/
