# Seahop/Qwen2.5-Coder-7B-Instruct-AX8850

## Resumen

Qwen2.5-Coder-7B-Instruct-AX8850 es un paquete de artefactos compilados (`.axmodel`) que permite ejecutar el modelo Qwen2.5-Coder-7B-Instruct de forma nativa sobre un acelerador NPU Axera AX8850 / AX650N montado en una Raspberry Pi 5 de 8 GB. Lo publica el usuario Seahop y no es un modelo nuevo entrenado desde cero, sino una conversión y compilación del modelo original de Alibaba Qwen, cuantizado a INT4 y acompañado de un modelo borrador (draft) de 0,5B para decodificación especulativa. La relevancia está en que demuestra inferencia de un modelo de 7B en hardware de bajo consumo y bajo coste, algo poco habitual fuera del ecosistema de GPUs.

El paquete incluye los 28 grafos de capas del modelo de 7B, la cabeza de salida, los grafos del modelo borrador de 0,5B, embeddings en BF16 y los tokenizadores. La ventana de contexto está limitada a 2.047 tokens totales (prompt más generación), con verificación especulativa de 4 tokens que solo opera hasta unas 512 posiciones. El autor reporta métricas medidas en una Raspberry Pi 5: 86,0% de pass@1 en un subconjunto de HumanEval de 50 tareas y 8.531 tok/s agregados de decodificación.

Es un artefacto experimental orientado a investigación, no un modelo listo para producción general. Requiere obligatoriamente el acelerador AX8850 y el runtime AXCL (versión 3.6.4 o superior probada); sin la NPU los ficheros `.axmodel` no se ejecutan en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) compilado a grafos `.axmodel` para NPU Axera; decodificación especulativa con draft de 0,5B |
| Parametros totales | 7B (modelo objetivo) + 0,5B (draft) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.047 tokens totales (prompt + generación); prefijo especulativo hasta ~512 posiciones |
| Tipos de cuantizacion | INT4 con group_size=128 (RTN groupwise), pesos S4, hidden states BF16, cabeza de salida S8 |
| Idiomas soportados | Inglés (según model card); el modelo base Qwen2.5-Coder soporta más idiomas, pero el artefacto declara solo `en` |
| Licencia | Apache-2.0 |
| Formato de pesos | `.axmodel` (grafos compilados con Axera Pulsar2), embeddings BF16, tokenizadores |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 28 capas entrenado por Alibaba Qwen. Este repositorio no reentrena nada: convierte los pesos originales (commit `c03e6d358207e414f1eca0bb1891e29f1db0e242`) mediante cuantización INT4 groupwise round-to-nearest con `group_size=128` y los compila con la herramienta Axera Pulsar2 en 28 grafos de capas (`qwen2_p4_l0..l27_together.axmodel`) más una cabeza de salida S8 (`qwen2_post.axmodel`). El modelo borrador de 0,5B se compila de forma análoga en 24 capas con `kv_cache_len=1023` y `prefill_len=128`.

La innovación técnica principal es la decodificación especulativa sobre NPU: el modelo de 0,5B propone tokens y el de 7B los verifica en bloque de 4 (k=3), con una tasa de aceptación medida del 89,107%. La verificación especulativa funciona hasta unas 512 posiciones y después cae a decodificación secuencial. El consumo de memoria del acelerador es de 4.892 MiB de 7.040 MiB cargados en CMM. No se documentan detalles del dataset de entrenamiento original ni de las fases de RLHF/DPO del modelo base, ya que son responsabilidad de Qwen y no de este repositorio.

## Capacidades

- Generación de texto y código en inglés, heredadas de Qwen2.5-Coder-7B-Instruct.
- Razonamiento y resolución de problemas de programación (validado en HumanEval-50).
- Tool calling / function calling compatible con la API de OpenAI: el autor reporta una prueba con `get_weather` y una llamada real a Open-Meteo.
- Servidor HTTP compatible con la API de OpenAI en el puerto 8000 mediante el runtime `littlebit.axcl`.
- Decodificación especulativa con draft de 0,5B para acelerar la generación.
- Inferencia serializada de una sola petición (`n=1`) con decodificación greedy.
- No se declaran capacidades de visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistencia de código en el borde: ejecutar un asistente de programación local en una Raspberry Pi 5 con acelerador AX8850 para autocompletado y explicación de fragmentos, sin depender de la nube.
- Automatización de tareas de CI en hardware embebido: usar el servidor compatible con OpenAI para generar parches o tests en un runner de bajo consumo, aceptando el límite de 2.047 tokens de contexto.
- Demostraciones de tool calling en dispositivos: integrar el endpoint HTTP con herramientas externas (por ejemplo, APIs meteorológicas o de consulta) para prototipos de agentes ligeros.
- Investigación en decodificación especulativa: el paquete sirve como banco de pruebas reproducible de draft de 0,5B sobre objetivo de 7B en NPU, con métricas de aceptación y throughput.
- Educación y divulgación: mostrar inferencia de un modelo de 7B en hardware de menos de 100 dólares de acelerador, útil para talleres y cursos de despliegue en el borde.
- Prototipado de asistentes de código offline en entornos sin conectividad, donde la privacidad del código es crítica y el volumen de contexto por petición es reducido.
- Evaluación comparativa de cuantización INT4 en NPU: medir la degradación de calidad frente a la referencia BF16 (88,4% frente a 86,0% en HumanEval) en condiciones controladas.

## Benchmarks y rendimiento

Datos medidos por el autor en Raspberry Pi 5 de 8 GB con AX8850, decodificación directa y `seed=2029`, `max_tokens=384`:

| Metrica | Resultado medido | Notas |
|---|---:|---|
| pass@1 HumanEval-50 | 43/50 (86,0%) | 7 fallos de aserción, 0 errores de sintaxis/ejecución/timeout, 0 truncados |
| Referencia BF16 oficial (164 tareas) | 88,4% | Informe técnico de Qwen2.5-Coder, conjunto completo externo |
| Velocidad de decodificación agregada | 8,531 tok/s | 5.856 tokens generados; mediana por tarea 8,691 tok/s (6,313–9,160) |
| Procesamiento de prompt agregado | 5,222 tok/s | 9.501 tokens de prompt en 50 tareas |
| Aceptación del draft | 89,107% | 4.213 de 4.728 tokens borrador aceptados |
| Temperatura / throttling | 52–55 °C NPU, `throttled=0x0` | 18 MiB CMM en reposo tras apagado limpio |

Cargas adicionales medidas: regresión exacta de 3 prompts (177 tokens) a 7,774 tok/s; prompt interactivo de 256 tokens a 8,024 tok/s; respuesta de 1.007 tokens que cruza el techo especulativo de 512 a 6,073 tok/s. En tool calling con OpenAI y Open-Meteo: 9,525 tok/s en generación de llamada estructurada y 8,006 tok/s en la respuesta final, con ~5 tok/s de procesamiento de prompt.

## Requisitos de hardware

- NPU obligatoria: Axera AX8850 / AX650N (por ejemplo, módulo M.2 de M5Stack) con runtime AXCL 3.6.4 o superior probado. Sin NPU los `.axmodel` no se ejecutan en CPU.
- Host: Raspberry Pi 5 de 8 GB (probado); el autor no garantiza otros hosts.
- Memoria del acelerador: 4.892 MiB de 7.040 MiB en CMM con ambos modelos cargados; 18 MiB en reposo tras apagado limpio.
- No cabe en GPU de consumo como tal: el artefacto está compilado para NPU Axera, no para CUDA ni ROCm.
- Opciones de despliegue: runtime `stevef1uk/littlebit.axcl` con worker en C++ y servidor HTTP compatible con OpenAI en el puerto 8000; scripts `check_environment.sh`, `build_runtime.sh`, `benchmark.sh` y `start_server.sh`.
- Throughput esperado: ~8,5 tok/s de decodificación agregada y ~5,2 tok/s de prefill en el hardware de referencia; latencia dominada por el procesamiento de prompt.
- Alternativa en CPU: para usuarios sin AX8850, el autor recomienda usar GGUF estándar con llama.cpp u Ollama.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-Instruct-AX8850 (este) | 7B + 0,5B draft | 2.047 tokens | 86,0% pass@1 en HumanEval-50 (INT4, Pi 5 + NPU) | Apache-2.0 | `.axmodel` para AX8850 |
| Qwen2.5-Coder-7B-Instruct (original) | 7B | 32.768 tokens (según modelo base) | 88,4% pass@1 en HumanEval completo (BF16) | Apache-2.0 | safetensors, GGUF, múltiples runtimes |
| Seahop/Qwen2.5-Coder-14B-Instruct-AX8850-4K | 14B (no confirmado) | 4.095 tokens | Prefill reportado de 7,65 tok/s | Apache-2.0 (según repositorio) | `.axmodel` para AX8850, variante 4K |

La comparativa con el original es la más relevante: este paquete sacrifica contexto (de decenas de miles de tokens a 2.047) y algo de calidad (86,0% frente a 88,4%) a cambio de ejecución en hardware de bajo consumo. No se dispone de datos de otros modelos comparables en el mismo hardware en la información proporcionada.

## Limitaciones y advertencias

- Inferencia serializada de una sola petición (`n=1`) con decodificación greedy; no apto para servir múltiples usuarios concurrentes.
- Contexto muy limitado: 2.047 tokens totales y verificación especulativa solo hasta ~512 posiciones; respuestas largas caen a decodificación secuencial y bajan de rendimiento (6,073 tok/s en una respuesta de 1.007 tokens).
- Dependencia total del acelerador AX8850 y del runtime AXCL; no hay fallback en CPU ni en GPU.
- Artefacto experimental de investigación: la evaluación amplia más allá de HumanEval-50 y 3 prompts de referencia no está verificada.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización; la degradación INT4 puede agravar errores en código complejo.
- Idioma declarado solo inglés; el multilingüismo del modelo base no está garantizado en este artefacto.
- El repositorio no redistribuye SDK, firmware ni drivers de AXCL/AXEngine; hay que instalarlos por separado, lo que añade fricción y posibles problemas de compatibilidad.
- Licencia Apache-2.0 para los pesos derivados, pero la herramienta de compilación Pulsar2 tiene su propia licencia BSD-3-Clause; conviene revisar ambas para uso comercial.
- No incluye artefactos de Samsung LittleBit (CC BY-NC 4.0), según el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Seahop/Qwen2.5-Coder-7B-Instruct-AX8850
- Modelo base 7B: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Modelo borrador 0,5B: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Runtime littlebit.axcl: https://github.com/stevef1uk/littlebit.axcl
- Guía de inicio del runtime: https://github.com/stevef1uk/littlebit.axcl/blob/main/GETTING_STARTED.md
- Variante 4K de 14B del mismo autor: https://huggingface.co/Seahop/Qwen2.5-Coder-14B-Instruct-AX8850-4K
