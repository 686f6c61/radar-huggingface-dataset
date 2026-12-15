# thuva4/qwen3-4b-session-memory-GGUF

## Resumen

`thuva4/qwen3-4b-session-memory-GGUF` es un ajuste fino de Qwen3-4B orientado a una tarea muy concreta: actualizar de forma acotada y fundamentada un fichero Markdown de memoria de sesion (`# Session Memory`, maximo 300 palabras) a partir de fragmentos de transcripcion de agentes de programacion. Lo desarrolla el usuario thuva4 y se publica bajo licencia Apache 2.0 en formato GGUF (cuantizacion `Q4_K_M`, 2,3 GiB), pensado para ejecutarse en Ollama y llama.cpp.

El modelo resuelve el problema de mantener contexto persistente y compacto entre sesiones de un agente de codigo sin reenviar transcripciones completas: recibe la memoria existente mas un fragmento nuevo y devuelve una memoria actualizada con cuatro secciones fijas (`Decisions`, `Repo Facts & Commands`, `Pitfalls & Gotchas`, `Open Threads`), respetando restricciones de formato y de verbatim en rutas, comandos y simbolos.

Es relevante porque demuestra que un modelo de 4B ajustado con QLoRA/SFT puede superar a su base en una tarea estructurada concreta y, en algunos ejes (cumplimiento de esquema, alucinaciones), competir con modelos mucho mayores como Qwen4-35B-A3B, con una huella de unos 3,9 GB de VRAM a 8192 tokens de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3-4B; detalles internos no disponibles) |
| Parametros totales | 4B (heredados del modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (valor de referencia usado en la evaluacion; contexto nativo de Qwen3-4B no disponible) |
| Tipos de cuantizacion | GGUF `Q4_K_M` (2,3 GiB / 2,50 GB); evaluado tambien en 4-bit MLX y bf16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con `Modelfile` para Ollama); checkpoints de entrenamiento no publicados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B y se ajusta mediante QLoRA y SFT (identificado en la model card como `run2_qlora_e2`, `checkpoint-88`). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal no es arquitectonica sino de contrato de prompt: el modelo se entrena para seguir una plantilla estricta con las cuatro secciones `## Decisions`, `## Repo Facts & Commands`, `## Pitfalls & Gotchas` y `## Open Threads`, con viñetas obligatorias (`- None` si vacio), limite de 300 palabras y la regla de que toda ruta, comando, flag o simbolo entre backticks aparezca literalmente en `existing_memory` o `session_chunk`. El prompt usa la etiqueta `/no_think` para desactivar razonamiento. En pruebas con llama.cpp se observo que el modelo emite bloques de etiquetas think en 46 de 83 fragmentos incluso con `/no_think`, lo que reduce el cumplimiento de esquema en GGUF a 64/83 (77,1 %) frente a 83/83 (100 %) en 4-bit MLX.

## Capacidades

- Generacion de texto en ingles con salida Markdown estructurada y esquema fijo de cuatro secciones.
- Actualizacion incremental de memoria de sesion: conserva hechos duraderos, reemplaza decisiones obsoletas, elimina hilos resueltos y descarta ruido de depuracion transitorio.
- Cumplimiento de restricciones de fundamentacion: rutas, comandos, flags y simbolos deben aparecer verbatim en la memoria previa o en el fragmento de sesion.
- Limite de longitud controlado (<= 300 palabras).
- Integracion con agentes de programacion mediante chunks de transcripcion normalizados.
- Ejecucion local en Ollama y llama.cpp a traves de GGUF `Q4_K_M`.
- No dispone de tool calling, vision, audio ni modo de razonamiento extendido documentados; la etiqueta `/no_think` esta orientada a desactivar el razonamiento.

## Casos de uso

- Memoria persistente para agentes de codigo: el modelo recibe la memoria previa y un fragmento de transcripcion y devuelve una memoria actualizada de hasta 300 palabras, permitiendo que el agente recupere decisiones y comandos utiles entre sesiones sin arrastrar todo el historial.
- Pipelines de CI/CD con agentes: al ejecutarse en Ollama o llama.cpp con unos 3,9 GB de VRAM, puede desplegarse junto a un agente de codigo en un runner para mantener notas de decisiones y comandos entre ejecuciones.
- Documentacion viva de repositorios: la seccion `Repo Facts & Commands` permite generar y mantener un resumen de comandos y hechos del repositorio a partir de transcripciones de desarrollo.
- Registro de pitfalls tecnicos: la seccion `Pitfalls & Gotchas` captura errores recurrentes y advertencias detectadas durante la sesion, util para onboarding de equipos.
- Gestion de hilos abiertos: la seccion `Open Threads` mantiene tareas pendientes y las elimina cuando se resuelven, sirviendo como backlog ligero derivado de la conversacion.
- Prototipado de memoria para asistentes internos: al ser un modelo de 4B con licencia Apache 2.0, es adecuado para experimentar con memoria acotada en entornos con recursos limitados antes de escalar a modelos mayores.
- Evaluacion de agentes: el arnes de evaluacion publicado (`eval_real_rollouts.jsonl`) permite comparar variantes de memoria y prompts con metricas de esquema, retencion y alucinaciones.

## Benchmarks y rendimiento

Resultados de la suite de evaluacion de 17 sesiones y 83 fragmentos (Apple M5 Pro, 64 GB de memoria unificada, temperatura 0,0). `Kept` indica aserciones `must_retain` superadas sobre 132; `Final` indica sesiones finales correctas sobre 17 (entre parentesis, sobre las 12 sesiones no tocadas).

| Configuracion | Final (no tocadas) | Chunks | Esquema | Kept (de 132) | Alucinaciones | Mediana · RAM |
|---|---:|---:|---:|---:|---:|---|
| Base Qwen3-4B (`minimal`, `/no_think`) | 0/17 (0/12) | 3/83 | 61/83 | 32 (24 %) | 62 | 4,6 s · 2,4 GB |
| Base Qwen3-4B (`1-shot`, `/no_think`) | 0/17 (0/12) | 7/83 | 83/83 | 46 (35 %) | 5 | 4,1 s · 2,4 GB |
| Base Qwen3-4B (`1-shot`, `/think`) | 1/17 (1/12) | 10/83 | 81/83 | 44 (33 %) | 42 | 11,3 s · 2,4 GB |
| FT 4B (`Colab bf16`, `minimal`, `/no_think`) | n/a | 17/83 | 79/83 | 72 (55 %) | 16 | 23,2 s · 7,5 GiB |
| FT 4B (`4-bit MLX`, `minimal`, `/no_think`) | 3/17 (2/12) | 14/83 | 83/83 | 74 (56 %) | 10 | 11,6 s · 2,4 GB |
| FT 4B (`4-bit MLX`, `1-shot`, `/no_think`) | 1/17 (1/12) | 13/83 | 83/83 | 60 (45 %) | 17 | 6,0 s · 2,4 GB |
| FT 4B (`Q4_K_M GGUF`, Ollama `minimal`) | 1/17 (0/12) | 11/83 | 64/83 | 45 (34 %) | 18 | 6,4 s · 3,9 GB |
| Qwen4-35B-A3B-4bit (`1-shot`, `/no_think`) | 4/17 (4/12) | 30/83 | 81/83 | 107 (81 %) | 47 | 6,4 s · 30,4 GB |

En las 12 sesiones no tocadas durante la sonda de Epoch-2 (59 fragmentos), `FT 4B (4-bit MLX, minimal)` supero 6/59 fragmentos, 2/12 turnos finales y 50/94 (53 %) de hechos tempranos, frente a 40/94 (43 %) del base. `Qwen4-35B-A3B-4bit` sigue siendo superior en retencion global (83 % en sesiones no tocadas, mediana 6,4 s, p95 8,5 s), pero el FT 4B gana en huella de memoria, cumplimiento de esquema sin prompt adicional (83/83) y menos nombres de codigo inventados (10 frente a 47).

## Requisitos de hardware

- VRAM estimada: 3,9 GB con contexto de 8192 tokens en GGUF `Q4_K_M` (2,3 GiB / 2,50 GB de fichero); 2,4 GB en 4-bit MLX; 7,5 GiB en bf16.
- GPU recomendadas: no se especifican modelos concretos; la evaluacion se realizo en Apple M5 Pro con 64 GB de memoria unificada.
- Cabe en GPU de consumo: si, con 4 GB o mas de VRAM disponible (por ejemplo, tarjetas de 6-8 GB o superiores); el modelo en `Q4_K_M` con contexto 8192 ocupa unos 3,9 GB.
- Opciones de despliegue: Ollama (via `Modelfile` o `ollama run hf.co/thuva4/qwen3-4b-session-memory-GGUF:Q4_K_M`) y llama.cpp; el autor evalua tambien con oMLX.
- Latencia y throughput: mediana de 6,4 s por fragmento en Ollama `Q4_K_M` (minimal) y 11,6 s en 4-bit MLX; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Esquema (83 chunks) | Kept (132) | Alucinaciones | Licencia |
|---|---|---:|---:|---:|---:|---|
| FT 4B `Q4_K_M GGUF` (este) | 4B | 8192 | 64/83 | 45 (34 %) | 18 | Apache 2.0 |
| FT 4B `4-bit MLX` | 4B | 8192 | 83/83 | 74 (56 %) | 10 | Apache 2.0 |
| Base Qwen3-4B (`1-shot`) | 4B | no disponible | 83/83 | 46 (35 %) | 5 | Apache 2.0 |
| Qwen4-35B-A3B-4bit (`1-shot`) | 35B (A3B) | no disponible | 81/83 | 107 (81 %) | 47 | no disponible |

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente en ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado.
- En llama.cpp/Ollama emite bloques de etiquetas think en 46 de 83 fragmentos pese a `/no_think`, lo que reduce el cumplimiento de esquema en GGUF a 77,1 % frente al 100 % en 4-bit MLX; conviene desactivar explicitamente el razonamiento en los parametros de la peticion.
- Tasa de alucinaciones no nula: 18 en la configuracion GGUF evaluada y 10 en la mejor configuracion MLX; el contrato de prompt exige verbatim pero no lo garantiza.
- Retencion de hechos limitada: 45/132 aserciones `must_retain` en GGUF y 74/132 en MLX, por debajo del 81 % de Qwen4-35B-A3B.
- El modelo esta especializado en una unica tarea (actualizacion de memoria de sesion); no es un modelo generalista y su uso fuera de ese contrato de prompt no esta validado.
- El contexto de referencia es 8192 tokens; fragmentos de transcripcion mas largos pueden requerir troceado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B impone sus propias condiciones que deben verificarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un experimento de investigacion sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/thuva4/qwen3-4b-session-memory-GGUF
- Codigo y arnes de evaluacion: https://github.com/thuva4/session-memory-llm
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
