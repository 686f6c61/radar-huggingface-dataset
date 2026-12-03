# webbrain-one/WebBrain-RingLoop-16B-A1.4B-GGUF

## Resumen

WebBrain-RingLoop-16B-A1.4B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con arquitectura de transformer con recurrencia de profundidad ("looped transformer"), desarrollado por webbrain-one como parte de su agente de navegador de codigo abierto WebBrain. El modelo parte de `inclusionAI/Ring-mini-2.0` y le aplica un esquema de dos pasadas sobre la profundidad, manteniendo 16.400 millones de parametros totales con solo 1.400 millones activos por token. La version aqui descrita es la cuantizacion GGUF nativa, disenada especificamente para que GPUs de consumo con 8 GB de VRAM puedan descargar el 100% de las capas en CUDA, Vulkan o Metal mediante `-ngl 99`.

La propuesta tecnica es relevante por dos motivos. Primero, introduce una arquitectura nueva (`bailingmoe2_loop`) que requiere un parche especifico en `llama.cpp` (PR #33298) para funcionar, lo que la situa en la frontera del soporte de herramientas. Segundo, segun la model card, mejora la media de ocho suites de benchmark de 25,1% a 32,9% respecto al modelo base Ring-mini-2.0, con incrementos notables en GSM8K (+56 puntos porcentuales) y MATH-500 (+15 puntos).

El modelo se distribuye bajo licencia MIT y esta orientado a generacion de texto conversacional, con enfasis en razonamiento matematico y uso de herramientas (tool calling), capacidades necesarias para un agente de navegador como WebBrain.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con transformer de profundidad recurrente (2 pasadas), `bailingmoe2_loop` |
| Parametros totales | 16.266.170.112 (16,4B) |
| Parametros activos | 1,4B (por token) |
| Longitud de contexto | no disponible (ejemplos de ejecucion con `-c 2048`) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q4_K_M (GGUF); BF16 en el repo base; NF3-g64 en la edicion INT3 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |
| Capas logicas | 30 (30 slots de KV-cache) |
| Tamano del repo | 31,1 GB |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts basado en `inclusionAI/Ring-mini-2.0`, al que se le anade una recurrencia de profundidad de dos pasadas: la red aplica el mismo bloque de capas dos veces sobre la representacion, lo que la model card describe como "2-pass looped depth". Mantiene 30 capas logicas y 30 slots de KV-cache, con mapeo por pasada de los slots de atencion y de la FFN. Esta innovacion implica tensores adicionales en F32 (`loop_msg_query`, `loop_attn_ctrl_*`, `loop_ffn_ctrl_*`) y metadatos `bailingmoe2_loop.*` que el runtime de `llama.cpp` debe interpretar correctamente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card unicamente indica que el modelo deriva de Ring-mini-2.0 y que fue evaluado en diciembre de 2026 sobre ocho suites, con resultados que superan al modelo base. La verificacion tecnica reportada incluye que `test-llama-archs` pasa 439/439 tests y que la decodificacion greedy en GGUF BF16 coincide token a token con PyTorch en 47/47 casos.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento matematico: mejora sustancial en GSM8K (74,0% frente a 18,0% del base) y MATH-500 (18,0% frente a 3,0%).
- Tool calling / function calling: evaluado con BFCL single-turn (42,5% frente a 35,0% del base), lo que indica soporte para invocar funciones.
- Razonamiento multi-paso y uso como agente: disenado como motor del agente de navegador WebBrain.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo "thinking" explicito: no disponible en la informacion proporcionada.
- Vision y audio: no disponible; el pipeline declarado es unicamente `text-generation`.
- Inferencia local en GPUs de consumo de 8 GB gracias a las cuantizaciones GGUF.

## Casos de uso

- Agente de navegador local: el modelo es el motor de WebBrain, por lo que puede gestionar tareas de automatizacion de navegador (rellenar formularios, extraer contenido de paginas y PDFs) ejecutandose en la propia maquina del usuario con una GPU de 8 GB, sin enviar datos a la nube.
- Asistente de atencion al cliente en local: con licencia MIT y un footprint de 7 GiB en Q3_K_S, es viable desplegar el modelo en estaciones de trabajo o portatiles con GPU consumer para conversaciones multi-turno sin coste por token.
- Razonamiento matematico asistido: el salto en GSM8K (74%) lo hace adecuado para resolver problemas aritmeticos paso a paso en herramientas educativas o de validacion de calculos, con generacion acotada a 1.024 tokens segun la evaluacion.
- Automatizacion de tareas con tool calling: el rendimiento en BFCL single-turn (42,5%) permite integrarlo en pipelines que invocan APIs o funciones externas, como asistentes de escritorio que consultan calendarios o bases de datos.
- Prototipado e investigacion en arquitecturas looped: al ser un modelo abierto con parche de runtime publicado, sirve para experimentar con recurrencia de profundidad y comparar contra el transformer estandar en tareas de razonamiento.
- Despliegue en entornos con restricciones de hardware: con Q2_K (6,05 GiB totales) cabe en GPUs de 8 GB con margen para contextos largos o para el compositor del sistema operativo, util en laboratorios con hardware modesto.
- Inferencia de alto throughput en una sola GPU: los 422,74 tok/s medidos con Q2_K en una RTX 5090 permiten servir cargas de generacion corta con baja latencia en un unico dispositivo.

## Benchmarks y rendimiento

Resultados publicados en la model card (ambos modelos ejecutados como Q4_K_M GGUF sobre los mismos casos muestreados; GSM8K y MATH-500 con limite de generacion de 1.024 tokens):

| Suite | Casos por modelo | Ring-mini-2.0 | WebBrain-RingLoop |
|---|---:|---:|---:|
| Media de ocho suites | — | 25,1% | 32,9% |
| GSM8K | 100 | 18,0% | 74,0% |
| MATH-500 | 100 | 3,0% | 18,0% |
| BFCL single-turn | 80 | 35,0% | 42,5% |

Rendimiento de inferencia medido con `llama.cpp` (`-ngl 99 -c 2048`, 31/31 capas en NVIDIA RTX 5090):

| Cuantizacion | Tamano de fichero | VRAM del modelo | VRAM total (`-c 2048`) | Cabe en 8 GB | Velocidad de generacion |
|---|---:|---:|---:|:---:|---:|
| Q2_K | 5,8 GiB | 5745,72 MiB | 6,05 GiB (6190,74 MiB) | Si | 422,74 tok/s |
| Q3_K_S | 6,8 GiB | 6723,67 MiB | 7,00 GiB (7168,69 MiB) | Si | 406,06 tok/s |
| Q3_K_M | 7,4 GiB | 7402,83 MiB | 7,66 GiB (7847,85 MiB) | Ajustado (<=8 GB) | 411,78 tok/s |
| Q4_K_M | 9,2 GiB | 9181,64 MiB | 9,40 GiB (9626,66 MiB) | GPU de 12+ GB | 274,48 tok/s |

## Requisitos de hardware

- VRAM estimada: entre 6,05 GiB (Q2_K) y 9,40 GiB (Q4_K_M) con contexto de 2.048 tokens; el modelo base en BF16 requiere bastante mas, no cuantificado en la informacion disponible.
- GPU de 8 GB: Q2_K (6,05 GiB), Q3_K_S (7,00 GiB) y Q3_K_M (7,66 GiB) caben con `-ngl 99`. La recomendacion del autor es Q3_K_S para escritorio Windows (deja ~1 GiB de margen) y Q3_K_M para Linux headless o GPUs de computo dedicadas.
- GPU de 12+ GB: Q4_K_M (9,40 GiB) es la opcion de mayor calidad que cabe.
- GPU recomendadas: RTX 5090 para las mediciones publicadas; cualquier GPU consumer de 8 GB o mas (RTX 3060 Ti, 4060 Ti, 4070, etc.) deberia poder ejecutar las cuantizaciones pequenas, aunque no se aportan mediciones en esas tarjetas.
- Despliegue: exclusivamente `llama.cpp` con soporte para `bailingmoe2_loop` (PR #33298 o el parche `llama_cpp_bailingmoe2_loop.patch`). No se menciona compatibilidad con vLLM, TGI, Ollama ni otros runtimes en la informacion disponible.
- Throughput medido: 422,74 tok/s (Q2_K), 406,06 tok/s (Q3_K_S), 411,78 tok/s (Q3_K_M) y 274,48 tok/s (Q4_K_M) en RTX 5090 con contexto de 2.048 tokens. No se aportan datos de latencia de prefill ni de throughput en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|---|
| WebBrain-RingLoop-16B-A1.4B | 16,4B | 1,4B | no disponible | MIT | GGUF, safetensors | Requiere parche de `llama.cpp`; media de 32,9% en ocho suites |
| Ring-mini-2.0 (base) | no disponible | no disponible | no disponible | no disponible | no disponible | Media de 25,1% en las mismas ocho suites; GSM8K 18,0% |
| Alternativas MoE de ~16B | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La unica comparacion con datos verificables es contra el modelo base Ring-mini-2.0, sobre el que RingLoop mejora en las tres suites destacadas y en la media global. No se han proporcionado resultados frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Requiere un build especifico de `llama.cpp` con el PR #33298 o el parche incluido; los builds estandar no cargaran la arquitectura `bailingmoe2_loop`.
- Rendimiento absoluto modesto en razonamiento: 18,0% en MATH-500 y 42,5% en BFCL single-turn, insuficiente para tareas de matematicas avanzadas o agentes complejos sin verificacion adicional.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar calidad fuera del ingles sin evaluacion.
- Longitud de contexto: no disponible; los ejemplos y mediciones usan 2.048 tokens, por lo que no hay evidencia de comportamiento en ventanas mayores.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo base Ring-mini-2.0 tiene su propia licencia que conviene verificar antes de redistribuir.
- Capacidades de vision y audio no soportadas (pipeline unicamente de texto).
- Las mediciones de VRAM y throughput provienen de una unica GPU (RTX 5090); el rendimiento en otras tarjetas puede diferir.

## Enlaces

- Repositorio GGUF: https://huggingface.co/webbrain-one/WebBrain-RingLoop-16B-A1.4B-GGUF
- Modelo base BF16 y model card principal: https://huggingface.co/webbrain-one/WebBrain-RingLoop-16B-A1.4B
- Edicion INT3 (NF3-g64) para PyTorch/HF: https://huggingface.co/webbrain-one/WebBrain-RingLoop-16B-A1.4B-INT3
- Pull request de `llama.cpp` (arquitectura `bailingmoe2_loop`): https://github.com/ggml-org/llama.cpp/pull/33298
- Rama del PR: https://github.com/esokullu/llama.cpp/tree/feat/bailingmoe2-loop
- Proyecto WebBrain: https://webbrain.one/
- Modelo upstream: https://huggingface.co/inclusionAI/Ring-mini-2.0
