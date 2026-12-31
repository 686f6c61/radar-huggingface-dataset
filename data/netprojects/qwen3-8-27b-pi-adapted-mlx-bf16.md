# netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16

## Resumen

`netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16` es una conversion a formato MLX en precision bf16 del adaptador LoRA `harness-hub/Qwen3.8-27B-pi-adapted`, fusionado sobre el modelo base `Qwen/Qwen3.8-27B`. El adaptador fue entrenado por harness-hub mediante aprendizaje por refuerzo (AsyncGRPO en TRL) para convertir el modelo en el motor del agente de programacion `pi` (earendil-works/pi), orientado a tareas de ingenieria de software y operacion de terminal. La conversion la firma el usuario netprojects y esta pensada para Apple Silicon, usando mlx-vlm, con el codificador de vision y la capa MTP de Qwen incluidas.

El modelo resuelve el problema de que un LLM generico rinda de forma suboptima como agente autonomo en tareas de terminal y repositorios reales: el adaptador mejora Terminal-Bench 2.1 de 39,5% a 55,8% y SWE-bench Pro (hard 51) de 29,4% a 62,7% frente al modelo base, con un 55-64% menos de llamadas a herramientas por tarea. Es relevante ahora porque permite ejecutar localmente en Mac un agente de codigo especializado con vision, sin depender de API externas.

Esta build concreta es la referencia sin cuantizar (55,6 GB) de una familia de conversiones MLX y GGUF del mismo adaptador; el propio autor recomienda la variante de 6 bits (23,1 GB) para la mayoria de equipos de 48 GB, y ofrece builds desde 2,5 bits (11,8 GB) para Macs de 16 GB. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capa MTP y codificador de vision (según la model card; detalles de atencion y MoE no disponibles) |
| Parametros totales | 27B (según el nombre del modelo; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (esta build); en la familia: 8-bit, 6-bit, 4-bit, 3-bit, 2.5-bit (MLX) y GGUF (IQ2_M, Q3_K_M, Q4_K_M, Q6_K, Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen3.8-27B` (revision `3756181`), al que se fusiona el adaptador LoRA `harness-hub/Qwen3.8-27B-pi-adapted` (revision `e786f84`) y se convierte a MLX con mlx-vlm, incluyendo el codificador de vision y la capa MTP (multi-token prediction) de Qwen. La model card no detalla el numero de capas, dimensiones, mecanismo de atencion ni si existe mezcla de expertos; tampoco indica la longitud de contexto nativa.

El adaptador se entreno con aprendizaje por refuerzo usando AsyncGRPO en TRL, sobre tareas de ingenieria de software y terminal, con el agente `pi` como entorno. El entrenamiento y la evaluacion se realizaron con el modo de razonamiento desactivado (etiquetas think desactivadas), y el tokenizador y la plantilla de chat son los originales de harness-hub, con el mismo formato de tool calling que Qwen3.8. El autor no publica en esta ficha el numero de tokens de entrenamiento ni la composicion del dataset; remite a la tarjeta del adaptador original.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento opcional (etiquetas think), desactivado por defecto en el uso recomendado.
- Generacion y edicion de codigo en repositorios, orientada a tareas tipo SWE-bench: localizar fallos, modificar archivos y ejecutar pruebas.
- Operacion de terminal y agentes de varios pasos, con soporte de tool calling en formato Chat Completions (OpenAI-compatible).
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`): interpretacion de capturas de pantalla, salidas de terminal e imagenes.
- Capacidad de vision incluida en la conversion (codificador de vision de Qwen).
- Integracion con el agente `pi` mediante el proveedor local y la API `openai-completions`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de programacion local en Mac: servir el modelo con `mlx_lm.server` y conectarlo a `pi` para resolver fallos de tests en un repositorio (por ejemplo, "Find out why the tests in tests/test_parser.py fail and fix the bug"). Es adecuado porque el adaptador se entreno especificamente en ese bucle de agente y reduce las llamadas a herramientas por tarea.
- Revision de salidas de terminal e imagenes: con `mlx_vlm.generate`, pasar una captura de pantalla de una terminal y pedir el diagnostico del error. Aprovecha el codificador de vision incluido en la conversion.
- Automatizacion de tareas de mantenimiento en CI/CD: integrar el servidor OpenAI-compatible en un paso de pipeline que ejecute el agente sobre un checkout para corregir errores de lint o tests fallidos, con el modelo corriendo en un Mac Studio o Mac con 128 GB.
- Asistente de codigo en el IDE o en LM Studio: cargar la build MLX (preferiblemente 6-bit u 8-bit) como modelo local para autocompletado y refactorizacion, sin enviar codigo a servicios externos.
- Evaluacion de adaptadores de agente: usar esta build bf16 como referencia de fidelidad (KL 0 frente a bf16) para medir el impacto de cuantizaciones de 6, 4, 3 y 2,5 bits en tareas de agente.
- Prototipado de agentes con tool calling: servir el modelo con la API Chat Completions y construir agentes propios que ejecuten comandos y editen archivos, aprovechando el formato de tool calling de Qwen3.8.
- Investigacion sobre RL para agentes: reproducir o comparar el efecto de AsyncGRPO sobre Qwen3.8-27B usando el adaptador LoRA (638 MB) sobre cualquier build MLX de Qwen3.8-27B.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador, bajo el agente `pi` y con el razonamiento desactivado:

| Benchmark | Modelo base | Qwen3.8-27B-pi-adapted | Mejora |
|---|---|---|---|
| Terminal-Bench 2.1 | 39,5% | 55,8% | +16,3 puntos |
| SWE-bench Pro (hard 51) | 29,4% | 62,7% | +33,3 puntos |
| Llamadas a herramientas por tarea | referencia | 55-64% menos | - |

Fidelidad de las cuantizaciones MLX frente a esta build bf16 (datos del autor):

| Build | Tamano | Mismo siguiente token que bf16 | KL vs bf16 |
|---|---|---|---|
| 8-bit | 30,0 GB | 99,1% | 0,0004 |
| 6-bit (recomendada) | 23,1 GB | 99,0% | 0,0015 |
| 4-bit | 16,3 GB | 95,6% | 0,0201 |
| 3-bit | 13,8 GB | 91,4% | 0,0884 |
| 2,5-bit | 11,8 GB | 85,5% | 0,2363 |
| bf16 | 55,6 GB | referencia | referencia |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales para esta build.

## Requisitos de hardware

- VRAM/unified memory: la build bf16 ocupa 55,6 GB de pesos; el autor la situa en Macs de 128 GB como referencia. En Macs de 64 GB recomienda la build de 8 bits (30,0 GB); en 48 GB, la de 6 bits (23,1 GB); en 32 GB, la de 4 bits (16,5 GB en la variante LayerFit); en 24 GB, la de 3 bits (13,1 GB) o Q3_K_M GGUF (13,5 GB); en 16 GB, la de 2,5 bits (11,5 GB) o IQ2_M GGUF (10,2 GB).
- GPU: exclusivamente Apple Silicon (MLX). No hay builds CUDA en esta ficha; para GPU NVIDIA habria que usar las variantes GGUF con llama.cpp u Ollama.
- Cabe en GPU de consumo: si, en Macs con memoria unificada desde 16 GB usando cuantizaciones bajas; en RTX 4090 (24 GB) solo via GGUF Q3/Q4, no con esta build bf16.
- Opciones de despliegue: `mlx_lm.server` (API OpenAI-compatible, requiere mlx-lm >= 0.32.2), `mlx_vlm.generate` para vision (mlx-vlm >= 0.7.11), LM Studio (MLX), llama.cpp/Ollama con las builds GGUF, y el adaptador LoRA con mlx-lm.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de memoria: el autor sugiere `sudo sysctl iogpu.wired_limit_mb=12800` en equipos de 16 GB para ampliar la memoria asignada a la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento agente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi-adapted-MLX-bf16 (este) | 27B (no verificado) | no disponible | Terminal-Bench 2.1 55,8%; SWE-bench Pro 62,7% | Apache 2.0 | HF, formato MLX |
| Qwen/Qwen3.8-27B (base) | 27B (no verificado) | no disponible | Terminal-Bench 2.1 39,5%; SWE-bench Pro 29,4% | no disponible | HF |
| Qwen3.8-27B-pi-adapted-MLX-6bit | 27B (no verificado) | no disponible | 99,0% de coincidencia de token con bf16 | Apache 2.0 | HF, 23,1 GB |
| Qwen3.8-27B-pi-adapted-GGUF (Q4_K_M) | 27B (no verificado) | no disponible | no disponible | Apache 2.0 | HF, 16,8 GB |

No se dispone de datos de otros modelos de 27B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador se entreno y evaluo con el razonamiento desactivado; activar las etiquetas think puede degradar el rendimiento esperado en tareas de agente.
- Debe usarse la API Chat Completions (`"api": "openai-completions"`), no la API Responses; el adaptador no se entreno con esta ultima.
- La build bf16 requiere 55,6 GB de memoria, lo que la limita a Macs de 128 GB o superiores; en equipos menores hay que usar cuantizaciones, con perdida de fidelidad medible (KL 0,0201 en 4-bit, 0,2363 en 2,5-bit).
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; como agente de codigo que ejecuta comandos, conviene validar los cambios con tests antes de aplicarlos.
- Idiomas soportados: no disponibles; la evaluacion publicada es en ingles (benchmarks de software).
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.8-27B y el adaptador original deben verificarse por separado.
- El recuento de parametros (27B) procede del nombre del modelo y no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La model card no documenta la longitud de contexto, por lo que no se garantiza el comportamiento en prompts largos.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Agente pi: https://github.com/earendil-works/pi
- Build 6-bit (recomendada): https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit
- Build 2,5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit
- Adaptador LoRA (MLX): https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-adapter
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- Perfil del autor: https://huggingface.co/netprojects
