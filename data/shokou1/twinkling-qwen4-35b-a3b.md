# Shokou1/Twinkling-Qwen4-35B-A3B

## Resumen

Twinkling-Qwen4-35B-A3B es una redistribución en formato GGUF del modelo Qwen4-35B-A3B, publicada por el autor independiente Shokou1 (proyecto Twinkling, Yian Wang) bajo licencia Apache 2.0. No se trata de un reentrenamiento ni de un ajuste fino: los pesos originales de Qwen permanecen congelados y la modificación consiste en una técnica de inferencia denominada "relectura" (reread) que se implementa en el runtime, no en los pesos.

La innovación principal es que, al final del prompt y cuando el token generado contiene un signo igual (`=`) o un salto de línea, el modelo ejecuta dos veces las capas intermedias 20 a 23 de Qwen4. Ambas pasadas comparten pesos y escriben la caché persistente una sola vez, de modo que la "relectura" no añade tokens al historial. La capa siguiente recibe el punto medio entre el primer y el segundo resultado. El objetivo declarado es comprobar si ese cómputo adicional en fronteras sintácticas visibles mejora la resolución de tareas con el mismo presupuesto de salida.

El paquete se distribuye fragmentado en tres ficheros GGUF (backbone, tabla PLE y cabeza MTP oficial) y requiere un runtime parcheado de llama.cpp. La evaluación publicada está en curso: 0 de 10 tareas puntuadas en DeepSWE v1.1, sin datos de calidad, aceptación de borradores ni latencia. Es, por tanto, un artefacto de investigación experimental más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen4 con mezcla de expertos (MoE) y capas recurrentes; relectura de capas 20-23 implementada en runtime |
| Parametros totales | 35.037.607.040 (35,038B) en safetensors; 55.518.065.792 elementos en el objetivo de texto combinado backbone + PLE |
| Parametros activos | 3B (según la nomenclatura A3B del modelo base) |
| Longitud de contexto | 36.864 tokens en la configuración de servicio del runtime (`--context 36864`) |
| Tipos de cuantizacion | Q4_K_M (única publicada); cuantización con imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); runtime bajo MIT |
| Formato de pesos | GGUF (backbone 21,93 GB, tabla PLE 14,08 GB, cabeza MTP 1,29 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token. Según la model card, las capas 20 a 23 constituyen un bloque formado por tres capas recurrentes y una capa de atención dispersa, lo que convierte ese tramo en un candidato natural para el cómputo iterativo. La cabeza MTP (multi-token prediction) oficial de Qwen4 permite el borrador especulativo de hasta dos tokens, que el objetivo modificado verifica.

La modificación de Twinkling no altera los pesos: se aplica en el runtime de llama.cpp mediante un parche (`-WithReread`). Cuando se dispara la regla (final del prompt, `=` o salto de línea en el token generado), las capas 20-23 se ejecutan dos veces compartiendo pesos y escribiendo la caché persistente una sola vez; la siguiente capa recibe el punto medio de ambas pasadas. Si una fracción p de posiciones dispara la relectura, el objetivo visita de media 40 + 4p capas por posición de entrada. No se documentan datos de entrenamiento propios ni proceso de RLHF/DPO adicional: es una redistribución cuantizada del modelo base.

## Capacidades

- Generación de texto conversacional y de código, heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento multi-paso con modo de esfuerzo configurable (`--reasoning-effort xhigh` en el lanzador).
- Decodificación especulativa mediante la cabeza MTP oficial, con borrador de hasta dos tokens y verificación por el objetivo modificado.
- Relectura condicionada en fronteras sintácticas (`=`, salto de línea, final de prompt) orientada a tareas de código y finalización de expresiones.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`) a través del runtime incluido.
- Soporte de tool calling, agentes o capacidades multimodales: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre cómputo adaptativo: permite medir si repetir un bloque de capas en fronteras sintácticas mejora la resolución de tareas con el mismo presupuesto de tokens de salida, usando el flag `--baseline` para comparar contra el objetivo original de una sola pasada.
- Evaluación de decodificación especulativa: la cabeza MTP y el flag `--mtp-depth 0` permiten aislar el efecto del borrador frente a la verificación, midiendo aceptación de borradores y latencia real.
- Generación de código en local: el disparador en `=` y saltos de línea apunta a completar asignaciones y nuevas sentencias, un escenario típico de autocompletado en editores.
- Despliegue en estación de trabajo con GPU consumer: el backbone Q4_K_M de 21,93 GB más la tabla PLE de 14,08 GB y la cabeza MTP de 1,29 GB caben en GPUs de 48 GB o en configuraciones con offload parcial.
- Reproducción de experimentos: el repositorio incluye manifiesto de tareas (`deepswe10.json`), registro de verificación de tensores (`split-verification.json`) y fuente del runtime fijada por commit, lo que facilita la replicación.
- Servicio local compatible con OpenAI: el endpoint `/v1/chat/completions` con un solo slot permite integrar el modelo en prototipos de agentes o pipelines internos sin infraestructura en la nube.
- Estudio de cuantización con imatrix: el paquete sirve como caso práctico de cuantización Q4_K_M con matriz de importancia sobre un MoE de 35B.

## Benchmarks y rendimiento

La model card declara explícitamente **0/10 tareas puntuadas** en la primera evaluación sobre diez tareas preseleccionadas de DeepSWE v1.1, con una trayectoria greedy por tarea y un verificador offline separado. La calidad de salida, la aceptación de borradores y la velocidad en tiempo de reloj quedan pendientes según el autor.

| Benchmark | Resultado | Notas |
|---|---|---|
| DeepSWE v1.1 (10 tareas) | 0/10 puntuadas | Evaluación en curso; sin resultados publicados |
| Calidad de salida | no disponible | Pendiente según el autor |
| Aceptación de borradores MTP | no disponible | Pendiente según el autor |
| Latencia / throughput | no disponible | Pendiente según el autor |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el conjunto completo en Q4_K_M suma aproximadamente 37,3 GB (21,93 GB backbone + 14,08 GB PLE + 1,29 GB MTP), más overhead de caché KV para 36.864 tokens de contexto.
- GPU recomendadas: A100 80 GB o H100 para carga completa sin offload; en GPUs de 48 GB (RTX 6000 Ada, L40S) es necesario verificar el reparto entre pesos y caché KV.
- GPU consumer: no cabe íntegramente en una RTX 4090 de 24 GB; requiere offload a RAM del sistema o de la tabla PLE, con la consiguiente penalización de latencia.
- Despliegue: runtime propio basado en llama.cpp parcheado (commit `59b716523f1ba73be12a9f0f51eb4c072b7fa523`) con `--ple` para la tabla PLE; el lanzador `serve.py` expone la API compatible con OpenAI en el puerto configurado. No se documenta soporte para vLLM, Ollama o TGI.
- Entorno de compilación: PowerShell, Python 3.11+, Hugging Face CLI, Git y Docker con soporte NVIDIA; el Dockerfile usa SM120 por defecto.
- Latencia y throughput: no disponibles; dependen del batching, de la fracción de posiciones que disparan la relectura y de la aceptación de borradores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Twinkling-Qwen4-35B-A3B | 35,038B totales / 3B activos | 36.864 tokens (runtime) | GGUF Q4_K_M | Apache 2.0 | Experimental, 0/10 tareas puntuadas |
| Qwen4-35B-A3B (base) | 35,038B totales / 3B activos | no disponible | safetensors y GGUF | Apache 2.0 | Modelo oficial de referencia |
| Qwen4-35B-A3B-GGUF (ggml-org) | 35,038B totales / 3B activos | no disponible | GGUF | Apache 2.0 | Cuantización oficial sin relectura |

La comparación directa con alternativas de otros fabricantes no está disponible en la información proporcionada. Frente al modelo base, la diferencia medible es el cómputo adicional de 40 + 4p capas por posición y la decodificación especulativa con cabeza MTP; frente a la cuantización oficial de ggml-org, la diferencia es el runtime parcheado y la separación de la tabla PLE.

## Limitaciones y advertencias

- Evaluación incompleta: 0 de 10 tareas puntuadas y sin datos de calidad, aceptación de borradores ni latencia; no hay evidencia publicada de mejora sobre el modelo base.
- La heurística de disparo (`=`, salto de línea, final de prompt) es una aproximación; la propia model card reconoce que los tokens difíciles pueden aparecer en otras posiciones y que las líneas en blanco también activan la regla.
- Dependencia de un runtime no estándar: requiere compilar llama.cpp con el parche `-WithReread` y pasar `--ple`; no funciona con distribuciones estándar de llama.cpp, Ollama o vLLM.
- Fragmentación en tres ficheros con una tabla PLE obligatoria de 14,08 GB; omitirla impide reproducir el objetivo de texto original.
- Licencia Apache 2.0 en los pesos y MIT en el runtime, pero al derivar de Qwen4 conviene verificar las condiciones del modelo base para uso comercial.
- Idiomas soportados no documentados en esta ficha; la cobertura multilingüe depende del modelo base y no está verificada aquí.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un artefacto de investigación sin validación, no se recomienda su uso en producción sin una evaluación propia.
- Servidor con un solo slot y temperatura 0 en la configuración de referencia, lo que limita el throughput en escenarios concurrentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/Twinkling-Qwen4-35B-A3B
- Tabla PLE: https://huggingface.co/Shokou1/Twinkling-Qwen4-35B-A3B-PLE
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente de cuantización fijada (ggml-org): https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/tree/139730111990ae9f6dee8c4660d15a3b7a127c95
- Repositorio del runtime: https://github.com/ShokouP/Twinkling-Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- DeepSWE v1.1: https://github.com/datacurve-ai/deep-swe/tree/0b9fabbb63b9104d678fe965e1632f2dd9eaa2ea
- GGUF combinado anterior: https://huggingface.co/Shokou1/Twinkling-Qwen4-35B-A3B/tree/9d9de3cca801159499ab0c40c6850d39e66b1d10/ggml-org-Q4_K_M
