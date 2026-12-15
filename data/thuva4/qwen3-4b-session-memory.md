# thuva4/qwen3-4b-session-memory

## Resumen

`thuva4/qwen3-4b-session-memory` es un ajuste fino (fine-tuning) del modelo base `Qwen/Qwen3-4B` de Alibaba, desarrollado por el usuario `thuva4`, especializado en una tarea muy concreta: actualizar de forma incremental un fichero Markdown de memoria de sesión (`# Session Memory`, con un límite de 300 palabras) a partir de fragmentos ruidosos de transcripciones de agentes de programación. El modelo actúa como un sidecar que mantiene el contexto de una sesión de agente fuera de la ventana de chat, sin disparar compactaciones en mitad de la conversación ni invalidar las cachés de prefijo del prompt.

El ajuste se realizó con QLoRA de 4 bits (NF4, r=32, alpha=64) sobre las siete proyecciones lineales del transformer, con enmascarado de pérdida solo en la respuesta del asistente y una longitud máxima de secuencia de 4096 tokens. Se seleccionó el checkpoint 88 de la época 2 de un entrenamiento de 3 épocas. El modelo resultante se publica fusionado en `bf16` (unos 8,1 GB de repositorio) y con variantes cuantizadas para Apple Silicon (MLX 4 bits, 2,1 GiB) y para Ollama/llama.cpp (GGUF Q4_K_M, 2,3 GiB).

Su relevancia radica en que resuelve un problema práctico de los agentes de código de larga duración: mantener hechos duraderos del repositorio, decisiones y tareas abiertas sin consumir la ventana de contexto del modelo principal. Frente al Qwen3-4B base, el ajuste mejora la retención de aserciones exactas del 24-35% al 56% y reduce las alucinaciones de 62 a 10 en el conjunto de evaluación del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con QLoRA fusionado |
| Parametros totales | 4B (heredados de Qwen/Qwen3-4B; el ajuste QLoRA se fusiona en los pesos base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens durante el entrenamiento (contexto nativo de Qwen3-4B no especificado en la ficha) |
| Tipos de cuantizacion | bf16 (pesos fusionados), 4-bit MLX (2,1 GiB), GGUF Q4_K_M (2,3 GiB) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); variantes MLX y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B`, un transformer decoder-only de 4.000 millones de parámetros. Sobre él se aplicó un ajuste QLoRA en precisión 4-bit NF4 con rango 32, `lora_alpha=64` y `lora_dropout=0.05` sobre las siete proyecciones lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). La pérdida se enmascaró para calcularse únicamente sobre la completion del asistente (`-100` en los tokens del prompt), usando un `ChunkedLossTrainer` con bloques de entropía cruzada de 512 tokens.

Los hiperparámetros de entrenamiento fueron: tasa de aprendizaje 2e-4 con schedule coseno, warmup ratio 0,05, tamaño de lote efectivo 16 y `max_seq_length=4096`. El entrenamiento duró 3 épocas y se seleccionó el checkpoint 88 de la época 2 (`run2_qlora_e2`). El prompt de sistema utilizado durante el ajuste es un prompt mínimo con la etiqueta `/no_think` (etiquetas think desactivadas), y la evaluación se hizo con `temperature=0.0`.

La innovación técnica principal no está en la arquitectura, sino en el contrato de salida: el modelo debe producir un Markdown con exactamente cuatro encabezados `## ` en orden (`## Decisions`, `## Repo Facts & Commands`, `## Pitfalls & Gotchas`, `## Open Threads`), con viñetas `- `, un límite de 300 palabras y la regla de que todo path, comando, flag o símbolo entre backticks debe aparecer literalmente en la memoria existente o en el fragmento de sesión. Esto convierte al modelo en un componente determinista y verificable dentro de un pipeline de agentes.

## Capacidades

- Actualizacion incremental de memoria de sesion en Markdown con esquema fijo de cuatro secciones.
- Retencion de hechos duraderos del repositorio (rutas, comandos, flags, simbolos) y descarte de ruido transitorio de depuracion.
- Resolucion de hilos abiertos y reemplazo de decisiones obsoletas por las nuevas.
- Cumplimiento estricto del esquema de salida: 83/83 chunks evaluados con esquema valido en la variante 4-bit MLX (frente a 61/83 del modelo base sin few-shot).
- Modo de razonamiento desactivable mediante la etiqueta `/no_think` (etiquetas think).
- Generacion de texto en ingles; no se declaran capacidades multilingues.
- No se documentan tool calling, function calling, vision, audio ni soporte de agentes multi-paso mas alla de la tarea de actualizacion de memoria.

## Casos de uso

- Memoria persistente de agentes de programacion: el modelo se invoca fuera de banda tras cada bloque de transcripcion para actualizar un `memory.md` de hasta 300 palabras, permitiendo que el agente principal mantenga el contexto sin reenviar el historial completo y sin invalidar las cachés de prefijo del prompt.
- Orquestacion de sesiones largas en IDE o CLI: integrado como sidecar en un bucle de agente, condensa decisiones y pitfalls del repositorio para que el modelo principal recupere estado entre turnos y entre reinicios de proceso.
- Cumplimiento de esquema en pipelines automatizados: al garantizar los cuatro encabezados y las viñetas, la salida puede parsearse sin post-procesado y validarse contra el contrato de prompt en CI.
- Reduccion de alucinaciones en resumenes tecnicos: la regla de backticks verbatim permite auditar que cada comando o ruta citada existe en la fuente, util en entornos donde el agente ejecuta comandos reales.
- Despliegue en portatil o estacion de trabajo con Apple Silicon: la variante 4-bit MLX (2,1 GiB en disco, 2,4 GB residentes) permite ejecutar la actualizacion de memoria en local con latencia mediana de 11,6 s por chunk.
- Despliegue en servidores con Ollama o llama.cpp: la variante GGUF Q4_K_M (2,3 GiB) se integra en infraestructura existente de inferencia local sin GPU dedicada.
- Generacion de documentacion de estado de proyecto: el fichero de memoria resultante puede versionarse en el repositorio como registro de decisiones y tareas abiertas de una sesion de desarrollo.

## Benchmarks y rendimiento

Evaluacion local del autor en Apple M5 Pro (64 GB de memoria unificada) con oMLX, temperatura 0,0 y conjunto de 17 sesiones / 83 chunks. La columna `Kept` mide aserciones `must_retain` superadas sobre 132 exactas.

| Configuracion | Final (sesiones intactas) | Chunks | Esquema | Kept (de 132) | Alucinaciones | Mediana · RAM |
| --- | ---: | ---: | ---: | ---: | ---: | :--- |
| Base Qwen3-4B (`minimal`, `/no_think`) | 0/17 (0/12) | 3/83 | 61/83 | 32 (24%) | 62 | 4,6 s · 2,4 GB |
| Base Qwen3-4B (`1-shot`, `/no_think`) | 0/17 (0/12) | 7/83 | 83/83 | 46 (35%) | 5 | 4,1 s · 2,4 GB |
| Base Qwen3-4B (`1-shot`, `/think`) | 1/17 (1/12) | 10/83 | 81/83 | 44 (33%) | 42 | 11,3 s · 2,4 GB |
| FT 4B (`Colab bf16`, `minimal`, `/no_think`) | n/a | 17/83 | 79/83 | 72 (55%) | 16 | 23,2 s · 7,5 GiB |
| FT 4B (`4-bit MLX`, `minimal`, `/no_think`) | 3/17 (2/12) | 14/83 | 83/83 | 74 (56%) | 10 | 11,6 s · 2,4 GB |
| FT 4B (`4-bit MLX`, `1-shot`, `/no_think`) | 1/17 (1/12) | 13/83 | 83/83 | 60 (45%) | 17 | 6,0 s · 2,4 GB |
| FT 4B (`Q4_K_M GGUF`, Ollama `minimal`) | 1/17 (0/12) | 11/83 | 64/83 | 45 (34%) | 18 | 6,4 s · 3,9 GB |
| Qwen4-35B-A3B-4bit (`1-shot`, `/no_think`) | 4/17 (4/12) | 30/83 | 81/83 | 107 (81%) | 47 | 6,4 s · 30,4 GB |

Notas del autor: el script de evaluacion en Colab registro la tasa estricta de todos los chunks superados (0/17) en lugar de la tasa de turno final. En las 12 sesiones no tocadas durante la sonda de la epoca 2 (59 chunks), `FT 4B (4-bit MLX, minimal)` supero 6/59 chunks (empatando con `Base 4B 1-shot`), 2/12 turnos finales (frente a 0/12) y 50/94 (53%) de hechos tempranos (frente a 40/94 = 43%). El `Qwen4-35B-A3B-4bit` sigue siendo superior en retencion global (4/12 turnos finales intactos, 20/59 chunks intactos, 83% de retencion intacta, 6,4 s mediana y p95 de 8,5 s), mientras que `FT 4B` gana en huella de memoria, cumplimiento de esquema sin few-shot (83/83) y menos nombres de codigo inventados (10 frente a 47).

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 7,5 GiB residentes (medido en la evaluacion del autor con la variante Colab bf16).
- Variante 4-bit MLX: 2,1 GiB en disco y 2,4 GB residentes en memoria unificada.
- Variante GGUF Q4_K_M: 2,3 GiB en disco y 3,9 GB residentes con Ollama.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM para bf16; RTX 3060/4060 en adelante para cuantizacion 4 bits. En datacenter, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU consumer y en Apple Silicon (evaluado en M5 Pro de 64 GB, aunque la huella de 2,4 GB permite equipos con mucha menos memoria).
- Opciones de despliegue: `transformers` con `torch_dtype=torch.bfloat16`, MLX en Apple Silicon, Ollama y llama.cpp con GGUF Q4_K_M. No se documenta soporte para vLLM ni TGI.
- Latencia y throughput: mediana de 11,6 s por chunk en 4-bit MLX con prompt `minimal` y `/no_think`; 6,0 s con `1-shot`; 6,4 s con GGUF Q4_K_M en Ollama; 23,2 s en bf16. No se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Kept (de 132) | Alucinaciones | Licencia | Disponibilidad |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `thuva4/qwen3-4b-session-memory` (4-bit MLX) | 4B | 4096 (entrenamiento) | 74 (56%) | 10 | Apache 2.0 | Hugging Face (bf16, MLX, GGUF) |
| `Qwen/Qwen3-4B` base (`1-shot`, `/no_think`) | 4B | no disponible en la ficha | 46 (35%) | 5 | Apache 2.0 | Hugging Face |
| `Qwen4-35B-A3B-4bit` (`1-shot`, `/no_think`) | 35B (MoE, 3B activos) | no disponible en la ficha | 107 (81%) | 47 | no disponible en la ficha | Referenciado en la evaluacion del autor |

El ajuste supera al Qwen3-4B base en retencion de aserciones (56% frente a 35%) y en cumplimiento de esquema sin few-shot (83/83 frente a 61/83 en modo minimal), con un coste de 10 alucinaciones frente a 5 del base con few-shot. Frente al Qwen4-35B-A3B-4bit, el modelo de 35B retiene mas hechos (81% frente a 56%) pero con 47 alucinaciones y 30,4 GB de memoria residente, mientras que el ajuste de 4B ocupa 2,4 GB y produce menos nombres de codigo inventados.

## Limitaciones y advertencias

- El modelo esta ajustado exclusivamente para la tarea de actualizacion de memoria de sesion con un contrato de prompt muy estricto; fuera de ese contrato su comportamiento no esta evaluado.
- Solo soporta ingles; no se declaran capacidades multilingues.
- Riesgo de alucinacion: aunque reducido respecto al base (10 frente a 62 en modo minimal), sigue presente; la regla de backticks verbatim mitiga pero no elimina la invencion de simbolos o rutas.
- La retencion de aserciones es del 56% en el mejor caso, lejos del 81% del Qwen4-35B-A3B-4bit; el modelo puede perder hechos duraderos o no resolver hilos abiertos.
- La evaluacion es local y del propio autor (17 sesiones, 83 chunks), sin replicacion independiente ni benchmarks publicos estandar (MMLU, HumanEval, GSM8K no reportados).
- El modelo requiere desactivar el modo de razonamiento con `/no_think` para obtener el rendimiento reportado; con modo think activo no hay datos especificos para el ajuste.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-4B impone sus propios terminos que conviene verificar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- La variante GGUF Q4_K_M muestra un cumplimiento de esquema notablemente inferior (64/83) frente a la variante MLX 4-bit (83/83); para pipelines que dependan de parseo estricto, preferir MLX o bf16.

## Enlaces

- Hugging Face: https://huggingface.co/thuva4/qwen3-4b-session-memory
- Repositorio de codigo y evaluacion: https://github.com/thuva4/session-memory-llm
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Variante 4-bit MLX: `qwen3-4b-session-memory-4bit-mlx` (referenciada en la model card, sin URL completa en la informacion disponible)
- Variante GGUF Q4_K_M: `qwen3-4b-session-memory-GGUF` (referenciada en la model card, sin URL completa en la informacion disponible)
- Paper, blog o demo: no disponible en la informacion proporcionada.
