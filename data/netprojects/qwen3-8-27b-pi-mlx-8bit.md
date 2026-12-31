# netprojects/Qwen3.8-27B-pi-MLX-8bit

## Resumen

`netprojects/Qwen3.8-27B-pi-MLX-8bit` es una cuantizacion en 8 bits para Apple Silicon (framework MLX) del modelo Qwen3.8-27B con el adaptador LoRA `harness-hub/Qwen3.8-27B-pi-adapted` fusionado. El adaptador fue entrenado por harness-hub mediante aprendizaje por refuerzo (AsyncGRPO en TRL) para convertir al modelo en el motor del agente de programacion pi en tareas de ingenieria de software y terminal. Esta variante concreta la publica el usuario netprojects y anade la cuantizacion de capas lineales a 8 bits (afina, grupo 64) junto con el codificador de vision y la capa MTP de Qwen.

El modelo resuelve un problema muy concreto: disponer de un agente de programacion capaz de operar en terminal y en repositorios reales sobre hardware local de Apple Silicon, sin depender de APIs en la nube. Segun los resultados publicados por el autor del adaptador, con el razonamiento desactivado, el modelo mejora Terminal-Bench 2.1 del 39,5 % al 55,8 % y SWE-bench Pro (hard 51) del 29,4 % al 62,7 % respecto al modelo base, con entre un 55 % y un 64 % menos de llamadas a herramientas por tarea.

La relevancia actual radica en dos factores: la cuantizacion a 8 bits conserva un 99,1 % de coincidencia en el siguiente token frente a bf16 con una divergencia KL de 0,0004, y el paquete completo ocupa 30,0 GB, lo que permite ejecutarlo en Macs de 64 GB o superiores con margen para macOS y prompts largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8-27B) con capa MTP y codificador de vision; adaptador LoRA fusionado |
| Parametros totales | 27B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (afina, grupo 64) en capas lineales; existen builds de 2,5, 3, 4, 6 y 8 bits y bf16 del mismo adaptador |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer multimodal de 27B parametros que incluye un codificador de vision y una capa MTP (multi-token prediction). Sobre el se fusiona el adaptador LoRA de harness-hub, entrenado con aprendizaje por refuerzo mediante AsyncGRPO en TRL especificamente para el agente pi en tareas de ingenieria de software y terminal. La conversion a MLX se realiza con mlx-vlm e incluye tanto el codificador de vision como la capa MTP.

La cuantizacion de esta build aplica cuantizacion afina de 8 bits con tamano de grupo 64 a las capas lineales. El autor publica metricas de fidelidad frente a bf16: un 99,1 % de coincidencia en el siguiente token y una KL de 0,0004, lo que situa a esta variante como la mas cercana a bf16 de toda la familia de builds MLX (la de 6 bits, recomendada por equilibrio de tamano, obtiene un 99,0 % y KL 0,0015). El adaptador se entreno y evaluo con el razonamiento desactivado (etiquetas think desactivadas), y la model card insiste en mantenerlo asi en produccion.

## Capacidades

- Generacion de texto y razonamiento en el dominio de ingenieria de software y operacion de terminal.
- Vision: pipeline image-text-to-text, con codificador de vision incluido; admite entrada de imagenes (por ejemplo, capturas de pantalla de terminal) mediante mlx-vlm.
- Uso de herramientas y llamadas a funciones, entrenado y evaluado con la API Chat Completions (no la Responses API).
- Comportamiento de agente multi-paso: resolucion de tareas de programacion con reduccion del numero de llamadas a herramientas por tarea (55-64 % menos que el modelo base).
- Modo de razonamiento (etiquetas think) disponible en el modelo base, pero el adaptador fue entrenado con el desactivado.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de programacion en terminal: el modelo se conecta al agente pi via servidor compatible con OpenAI de mlx-lm y ejecuta tareas como localizar y corregir pruebas que fallan en un repositorio, con un 55,8 % de exito en Terminal-Bench 2.1.
- Resolucion de incidencias en repositorios reales: con SWE-bench Pro (hard 51) al 62,7 %, es adecuado para tareas de depuracion y parcheo sobre codigo de produccion ejecutadas en local.
- Automatizacion de CI/CD en estaciones de trabajo Mac: al exponerse como servidor OpenAI-compatible, puede integrarse en scripts que invocan al modelo para revisar fallos de build o generar parches, sin salida a la nube.
- Analisis de capturas de terminal: mediante mlx-vlm, el modelo puede recibir una imagen de una sesion de terminal y diagnosticar el error mostrado, util en soporte tecnico interno.
- Asistente de desarrollo en LM Studio: la build es compatible con LM Studio en modo MLX, lo que permite usarla como asistente de codigo local en Macs de 64 GB o mas.
- Evaluacion de agentes y harnesses: el adaptador esta pensado para el harness pi y permite reproducir localmente los resultados publicados de Terminal-Bench y SWE-bench sin coste de API.
- Prototipado de flujos multi-paso con herramientas: su entrenamiento con RL orientado a reducir llamadas a herramientas lo hace adecuado para pipelines de agentes con presupuesto limitado de pasos.

## Benchmarks y rendimiento

Resultados publicados por el autor del adaptador (harness-hub), con el agente pi y razonamiento desactivado, frente al modelo base:

| Benchmark | Modelo base | Con adaptador pi |
|---|---|---|
| Terminal-Bench 2.1 | 39,5 % | 55,8 % |
| SWE-bench Pro (hard 51) | 29,4 % | 62,7 % |
| Llamadas a herramientas por tarea | Referencia | 55-64 % menos |

Fidelidad de cuantizacion frente a bf16 (datos del autor de la build):

| Build | Tamano | Coincidencia siguiente token | KL vs bf16 |
|---|---|---|---|
| MLX 6 bits | 23,1 GB | 99,0 % | 0,0015 |
| MLX 8 bits (esta build) | 30,0 GB | 99,1 % | 0,0004 |
| MLX 4 bits | 16,3 GB | 95,6 % | 0,0201 |
| MLX 3 bits | 13,8 GB | 91,4 % | 0,0884 |
| MLX 2,5 bits | 11,8 GB | 85,5 % | 0,2363 |
| MLX bf16 | 55,6 GB | Referencia | Referencia |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 30,0 GB de pesos para esta build de 8 bits; el autor recomienda Macs de 64 GB o superiores para dejar margen a macOS y prompts largos.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o mas (series M con 64/128 GB). Para 48 GB existe la build de 6 bits (23,1 GB), recomendada por el autor; para 32 GB, la de 4 bits (16,3 GB); para 24 GB, la de 3 bits (13,1 GB); para 16 GB, la de 2,5 bits (11,5 GB) con ajuste de `iogpu.wired_limit_mb`.
- No esta pensada para GPU NVIDIA; es una build MLX exclusiva de Apple Silicon. Existen builds GGUF equivalentes para llama.cpp, Ollama y LM Studio.
- Opciones de despliegue: mlx-lm (servidor OpenAI-compatible con `mlx_lm.server`), mlx-vlm para entrada de imagenes, LM Studio en modo MLX y el agente pi como cliente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen3.8-27B-pi-MLX-8bit | 27B | No disponible | Terminal-Bench 2.1 55,8 %; SWE-bench Pro 62,7 % (adaptador) | Apache 2.0 | MLX, Apple Silicon |
| netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit | 27B | No disponible | 99,0 % coincidencia siguiente token vs bf16 | Apache 2.0 | MLX, Apple Silicon |
| netprojects/Qwen3.8-27B-pi-adapted-GGUF (Q8_0) | 27B | No disponible | No disponible | Apache 2.0 | GGUF, multiplataforma |
| harness-hub/Qwen3.8-27B-pi-adapted | 27B | No disponible | Mismos resultados del adaptador | Apache 2.0 | LoRA para el modelo base |

## Limitaciones y advertencias

- El adaptador se entreno y evaluo con el razonamiento desactivado; activar las etiquetas think puede degradar el comportamiento esperado en tareas de agente.
- La integracion con pi debe usar la API Chat Completions (`"api": "openai-completions"`); la API Responses no forma parte del entrenamiento.
- No hay datos publicados sobre idiomas soportados, longitud de contexto ni sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en tareas de programacion conviene validar los parches generados con pruebas automaticas.
- La cuantizacion a 8 bits introduce una divergencia minima (KL 0,0004) pero no nula frente a bf16.
- El recuento de parametros de 27B proviene del nombre del modelo y no esta verificado; el tamano del repo (30,0 GB) corresponde a los pesos cuantizados, no al numero de parametros.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y del adaptador original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-pi-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Build de 6 bits recomendada: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16
- Adaptador LoRA para mlx-lm: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-adapter
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- Perfil del autor: https://huggingface.co/netprojects
