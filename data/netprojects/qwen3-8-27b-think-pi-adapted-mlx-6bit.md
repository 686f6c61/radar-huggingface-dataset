# netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit

## Resumen

`netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit` es una cuantizacion en 6 bits para Apple Silicon (formato MLX) del adaptador LoRA `harness-hub/Qwen3.8-27B-think-pi-adapted`, fusionado sobre el modelo base `Qwen/Qwen3.8-27B`. El adaptador fue entrenado por harness-hub mediante aprendizaje por refuerzo (AsyncGRPO en TRL) dentro del agente de programacion `pi`, con el modo de razonamiento activado, esfuerzo de razonamiento "xhigh" y un limite de salida de 32.768 tokens. Es la variante "thinking-on" de `Qwen3.8-27B-pi-adapted`.

El modelo resuelve la adaptacion de un LLM de 27B a tareas de agente de programacion (edicion de repositorios, ejecucion de comandos, resolucion de bugs) manteniendo el rendimiento pero con un consumo de tokens de salida notablemente menor: aproximadamente un 42% menos de tokens en SWE-bench Pro (media) y un 35% menos (mediana) en Terminal-Bench 2.1 respecto a la variante pi-adapted con pensamiento activado. La cuantizacion MLX 6-bit (afín, grupo 64) reduce el peso a 23,1 GB con una fidelidad del 98,8% en coincidencia de siguiente token frente a bf16 y una divergencia KL de 0,0014.

Es relevante porque permite ejecutar localmente en Macs de 48 GB o mas un modelo de 27B con capacidades de agente, vision y razonamiento, sin depender de API externas, con un equilibrio recomendado entre tamano y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8-27B) con capa MTP y codificador de vision incluidos |
| Parametros totales | 27B (segun nombre del modelo base; recuento del repo sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (limite de salida en entrenamiento: 32.768 tokens) |
| Tipos de cuantizacion | MLX 6-bit (afín, grupo 64); existen tambien builds 4-bit, 8-bit, GGUF y adaptador LoRA |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.8-27B` (revision `3756181`), un transformer de 27B con capa de prediccion multi-token (MTP) y codificador de vision. Sobre el se fusiono el adaptador LoRA `harness-hub/Qwen3.8-27B-think-pi-adapted` (revision `c85fad6`), entrenado con aprendizaje por refuerzo mediante AsyncGRPO en TRL dentro del agente `pi` con el modo de razonamiento activado. Se libero el checkpoint del paso 90, elegido entre los pasos 70, 90, 120 y 150.

La conversion a MLX se realizo con `mlx-vlm`, incluyendo el codificador de vision y la capa MTP de Qwen. Las capas lineales se cuantizaron a 6 bits con cuantizacion afín y grupo de 64. El tokenizador y la plantilla de chat son los de harness-hub, sin modificar. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado (etiquetas think), esfuerzo de razonamiento "xhigh".
- Programacion y tareas de agente: edicion de codigo, resolucion de bugs, ejecucion de comandos en terminal.
- Entrada multimodal imagen-texto: analisis de capturas de pantalla, terminales y otros contenidos visuales.
- Integracion con el agente `pi` mediante API compatible con OpenAI (Chat Completions).
- Uso con `mlx-lm` (solo texto) y `mlx-vlm` (imagenes).
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Razonamiento multi-paso: si, orientado a tareas de agente con hasta 32.768 tokens de salida.

## Casos de uso

- Resolucion de bugs en repositorios: el modelo puede recibir un fallo de tests (por ejemplo, `tests/test_parser.py`) y localizar y corregir el error, gracias a su entrenamiento especifico en el agente `pi` con tareas SWE-bench Pro.
- Agente de terminal automatizado: ejecucion de tareas de Terminal-Bench 2.1 (87 tareas) con menor consumo de tokens de salida que la variante pi-adapted con pensamiento, lo que reduce coste y latencia.
- Asistente de programacion local en Mac: servir el modelo con `mlx_lm.server` en localhost y conectarlo a `pi` o a cualquier cliente compatible con OpenAI, sin enviar codigo a servicios externos.
- Analisis de capturas de pantalla de errores: con `mlx-vlm`, el modelo puede interpretar una captura de terminal o interfaz y explicar el error mostrado.
- Pipelines de CI/CD asistidos por agente: integracion de `pi` con el servidor local para diagnosticar fallos de tests y proponer parches en entornos controlados.
- Prototipado de agentes de codigo en investigacion: evaluacion de estrategias de razonamiento y de consumo de tokens con un modelo de 27B ejecutado en hardware Apple Silicon.
- Generacion de codigo con razonamiento extenso: hasta 32.768 tokens de salida permiten cadenas de razonamiento largas para tareas complejas de programacion.

## Benchmarks y rendimiento

Resultados publicados por harness-hub bajo `pi`, con pensamiento activado y un intento por tarea:

| Benchmark | Qwen3.8-27B, thinking | pi-adapted, thinking | think-pi |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 74,5% | 74,5% | 76,5% |
| Terminal-Bench 2.1 (87 tareas) | 60,9% | 59,8% | 57,5% |

harness-hub indica que las diferencias no son significativas y que think-pi alcanza resultados equivalentes con aproximadamente un 42% menos de tokens de salida en SWE-bench Pro (media) y un 35% menos (mediana) en Terminal-Bench 2.1 respecto a pi-adapted con pensamiento.

Metricas de fidelidad de la cuantizacion (build 6-bit):

| Metrica | Valor |
|---|---|
| Mismo siguiente token que bf16 | 98,8% |
| KL frente a bf16 | 0,0014 |
| GSM8K (50 preguntas) | 46/50 |
| Memoria pico con prompt de 8K tokens | 23,4 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 23,4 GB de pico con prompt de 8K tokens; tamano del repo 23,1 GB.
- Memoria recomendada en Mac: 36 GB o mas; la guia del autor sugiere 48 GB o mas para el build 6-bit.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada de 48 GB o superior; no esta pensado para GPU NVIDIA.
- Cabe en consumer GPU: no aplica en el sentido habitual; requiere Mac con memoria unificada suficiente. Para 32 GB existe el build 4-bit (16,5 GB) o GGUF Q4_K_M (16,8 GB).
- Opciones de despliegue: `mlx-lm` (servidor compatible con OpenAI), `mlx-vlm` (con imagenes), LM Studio (MLX), y builds GGUF para llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Build | Tamano | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50) | Memoria pico (8K) | Mac sugerido |
|---|---|---|---|---|---|---|
| MLX 6-bit (este) | 23,1 GB | 98,8% | 0,0014 | 46/50 | 23,4 GB | 36 GB+ |
| MLX 8-bit | 30,0 GB | 99,1% | 0,0004 | 44/50 | 29,7 GB | 48 GB+ |
| MLX 4-bit | 16,3 GB | 96,0% | 0,0187 | 46/50 | 17,1 GB | 32 GB+ |
| MLX adapter (LoRA) | 638 MB | LoRA sobre cualquier build Qwen3.8-27B MLX | - | - | - | - |

Comparacion con el modelo base y la variante pi-adapted en rendimiento de agente:

| Modelo | SWE-bench Pro (hard 51) | Terminal-Bench 2.1 | Tokens de salida |
|---|---|---|---|
| Qwen3.8-27B, thinking | 74,5% | 60,9% | no disponible |
| pi-adapted, thinking | 74,5% | 59,8% | referencia |
| think-pi (este) | 76,5% | 57,5% | ~42% menos en SWE-bench Pro (media), ~35% menos en Terminal-Bench 2.1 (mediana) |

## Limitaciones y advertencias

- El adaptador fue entrenado y evaluado con el modo de pensamiento activado; usarlo sin thinking puede degradar el rendimiento.
- Entrenado y evaluado a traves de la API Chat Completions, no de la API Responses; usar la API incorrecta puede afectar al comportamiento.
- El limite de salida de entrenamiento es de 32.768 tokens; prompts o tareas que requieran razonamientos mas largos pueden truncarse.
- La cuantizacion 6-bit introduce una divergencia pequena pero no nula frente a bf16 (KL 0,0014); para maxima fidelidad existe el build 8-bit.
- Riesgo de alucinacion en tareas de codigo y terminal: los benchmarks muestran tasas de fallo del 23,5% en SWE-bench Pro y del 42,5% en Terminal-Bench 2.1, por lo que se requiere supervision en produccion.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y del adaptador original.
- El recuento de parametros del repo no esta verificado; el tamano de 27B procede del nombre del modelo base.
- Requiere macOS con Apple Silicon; no es directamente ejecutable en GPU NVIDIA sin conversion a otro formato.

## Enlaces

- Hugging Face (este build): https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador pi-adapted (sin thinking): https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Build MLX 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-8bit
- Build MLX 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-4bit
- Adaptador MLX (LoRA): https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-adapter
- Build GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-GGUF
- Repositorio del agente pi: https://github.com/earendil-works/pi
