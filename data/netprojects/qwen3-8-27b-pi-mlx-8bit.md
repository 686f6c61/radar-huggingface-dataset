# netprojects/Qwen3.8-27B-pi-MLX-8bit

## Resumen

Qwen3.8-27B-pi-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon del modelo Qwen3.8-27B-pi-adapted, un ajuste fino mediante aprendizaje por refuerzo (AsyncGRPO en TRL) del Qwen3.8-27B de Alibaba sobre tareas de ingenieria de software y terminal. El adaptador original lo desarrollo harness-hub para servir como cerebro del agente de programacion pi, y netprojects lo fusiono con el modelo base, lo convirtio a formato MLX con mlx-vlm (incluyendo el codificador de vision y la capa MTP de Qwen) y cuantizo las capas lineales a 8 bits afines con grupo de 64.

El modelo resuelve el problema de desplegar un agente de codigo capaz de operar en terminales y repositorios reales sobre hardware de consumo Apple, sin depender de GPUs NVIDIA ni de servicios en la nube. Con 27.781.427.952 parametros totales y un peso de repositorio de 30,0 GB, esta pensado para Macs de 64 GB o superiores, y conserva el 99,1 % de coincidencia en el siguiente token respecto a bf16 con una divergencia KL de solo 0,0004, lo que lo convierte en la variante de cuantizacion mas fiel de la familia.

Su relevancia actual radica en que combina un modelo de lenguaje multimodal (image-text-to-text) con un adaptador entrenado especificamente para reduzir el numero de llamadas a herramientas (55-64 % menos por tarea) y mejorar el exito en benchmarks de ingenieria de software, todo bajo licencia Apache 2.0 y ejecutable localmente con mlx-lm, mlx-vlm o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.8) con capa MTP y codificador de vision; cuantizacion MLX affine de 8 bits, grupo 64 |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta build); la familia incluye 2.5, 3, 4, 6, 8 bits y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer multimodal de Qwen (Alibaba) con codificador de vision y una capa MTP (multi-token prediction) que se conserva en esta conversion. Sobre esa base, harness-hub entreno un LoRA mediante aprendizaje por refuerzo con AsyncGRPO en TRL, orientado a tareas de ingenieria de software y terminal dentro del agente pi. El adaptador se fusiono con el modelo base (revision 3756181) y el resultado se convirtio a MLX con mlx-vlm, cuantizando las capas lineales a 8 bits afines con grupo de 64.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO mas alla del RL con AsyncGRPO. La innovacion tecnica destacable es doble: por un lado, el entrenamiento con refuerzo especificamente orientado a reducir llamadas a herramientas y mejorar la resolucion de tareas de terminal; por otro, la fidelidad de la cuantizacion MLX de 8 bits, que mantiene el 99,1 % de coincidencia de siguiente token frente a bf16 con KL de 0,0004.

## Capacidades

- Generacion de texto y razonamiento general sobre el modelo base Qwen3.8-27B.
- Comprension de imagenes (pipeline image-text-to-text): capturas de terminal, diagramas y capturas de pantalla.
- Ejecucion de tareas de agente de codigo: lectura de repositorios, edicion de ficheros, ejecucion de comandos y correccion de bugs.
- Uso intensivo de tool calling / function calling con el formato de llamadas de herramientas de Qwen.
- Razonamiento multi-paso y planificacion de tareas de ingenieria de software.
- Modo thinking desactivable; el adaptador fue entrenado y evaluado con thinking off, por lo que se recomienda mantenerlo desactivado.
- Integracion con el agente pi mediante API compatible con OpenAI Chat Completions.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de programacion local en Mac: servir el modelo con `mlx_lm.server` y conectarlo al agente pi para que resuelva tareas de terminal y repositorio sin salir del equipo, aprovechando el entrenamiento especifico en SWE-bench Pro y Terminal-Bench.
- Correccion automatica de tests fallidos: el modelo puede leer la salida de pytest, localizar el fichero y el bug y aplicar el parche, como en el ejemplo de la model card con `tests/test_parser.py`.
- Automatizacion de tareas de terminal: ejecutar comandos, interpretar errores y encadenar acciones con menos llamadas a herramientas (55-64 % menos por tarea), lo que reduce coste y latencia en pipelines de agente.
- Revision de codigo asistida por vision: subir una captura de pantalla de un error de terminal o de un IDE y pedir al modelo que diagnostique el problema, gracias al codificador de vision incluido en la conversion.
- Asistente de desarrollo en LM Studio: cargar la build de 8 bits en Macs de 64 GB o mas para disponer de un asistente local con tool calling y contexto de codigo, sin depender de APIs externas.
- Prototipado de agentes de software-engineering: usar el modelo como backend local para experimentar con harnesses propios mediante la API compatible con OpenAI Chat Completions.
- Generacion de scripts y utilidades: por ejemplo, funciones de parseo de magnitudes ("1.5M" a bytes) o scripts de automatizacion, con razonamiento paso a paso desactivado para menor latencia.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador bajo el agente pi, con thinking off, frente al modelo base:

| Benchmark | Modelo base | Qwen3.8-27B-pi-adapted |
|---|---|---|
| Terminal-Bench 2.1 | 39,5 % | 55,8 % |
| SWE-bench Pro (hard 51) | 29,4 % | 62,7 % |
| Llamadas a herramientas por tarea | referencia | 55-64 % menos |

Fidelidad de cuantizacion de esta build frente a bf16:

| Metrica | Valor |
|---|---|
| Coincidencia de siguiente token | 99,1 % |
| Divergencia KL vs bf16 | 0,0004 |
| Tamano | 30,0 GB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 30,0 GB de pesos; la model card recomienda Macs de 64 GB o superiores para esta build de 8 bits (la descarga ocupa como maximo en torno al 60 % de la memoria).
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o mas (M-series Pro/Max/Ultra). No aplica a GPUs NVIDIA en esta build, que es exclusivamente MLX.
- Cabe en consumer GPU: si, en Macs de 64 GB o mas. Para equipos de 48 GB existe la build de 6 bits (23,1 GB, recomendada); para 32 GB la de 4 bits (16,5 GB); para 24 GB la de 3 bits (13,1 GB); para 16 GB la de 2.5 bits (11,5 GB) o la GGUF IQ2_M (10,2 GB).
- Opciones de despliegue: mlx-lm (servidor compatible con OpenAI, `mlx_lm.server`), mlx-vlm (inferencia multimodal), LM Studio con backend MLX y el agente pi como cliente. Para llama.cpp, Ollama o LM Studio con GGUF existen builds GGUF separadas (Q3_K_M, Q4_K_M, Q6_K, Q8_0, IQ2_M).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi-MLX-8bit (esta build) | 27,78 B | no disponible | 8 bits MLX | Apache 2.0 | Hugging Face, MLX |
| Qwen3.8-27B-pi-adapted-MLX-6bit | 27,78 B | no disponible | 6 bits MLX (23,1 GB) | Apache 2.0 | Hugging Face, MLX |
| Qwen3.8-27B-pi-adapted-MLX-4bit | 27,78 B | no disponible | 4 bits MLX (16,3 GB) | Apache 2.0 | Hugging Face, MLX |
| Qwen3.8-27B-pi-adapted-GGUF (Q8_0) | 27,78 B | no disponible | 8 bits GGUF (29,0 GB) | Apache 2.0 | Hugging Face, llama.cpp/Ollama |

No se dispone de datos de benchmarks de modelos alternativos de otros autores en la informacion proporcionada para una comparativa cruzada.

## Limitaciones y advertencias

- El adaptador fue entrenado y evaluado con thinking off; activar el modo thinking puede degradar el rendimiento esperado en tareas de agente.
- La API de integracion debe ser Chat Completions (`"api": "openai-completions"`), no Responses API, porque el adaptador se entreno con ese formato.
- La build es exclusiva de Apple Silicon (MLX); no es ejecutable en GPUs NVIDIA ni en CPU convencional sin recurrir a las builds GGUF.
- La cuantizacion de 8 bits introduce una divergencia minima (KL 0,0004), pero no es identica a bf16; para maxima fidelidad existe la build bf16 de 55,6 GB.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3.8 hereda los sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en tareas de codigo conviene validar los parches con tests.
- Limitaciones de contexto e idiomas: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y del adaptador original.
- En Macs de 16 GB la build de 2.5 bits requiere cerrar aplicaciones y limitar el prompt a unos pocos miles de tokens; el rendimiento en ese escenario es notablemente inferior (85,5 % de coincidencia de siguiente token).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-pi-MLX-8bit
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Agente pi: https://github.com/earendil-works/pi
- Build de 6 bits (recomendada): https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit
- Build de 2.5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16
- Adaptador LoRA MLX: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-adapter
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- Perfil del autor: https://huggingface.co/netprojects
