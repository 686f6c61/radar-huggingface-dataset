# netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit

## Resumen

Qwen3.8-27B-opencode-adapted-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) del modelo Qwen3.8-27B con el adaptador LoRA de harness-hub entrenado especificamente para actuar como backend del agente de programacion OpenCode. Lo publica el usuario netprojects en Hugging Face y esta pensado para ejecutarse en Macs con 48 GB de memoria unificada o mas, donde el build de 6 bits (23,1 GB) es el equilibrio recomendado entre tamano y fidelidad respecto al bf16 de referencia.

El modelo base es un transformer multimodal (image-text-to-text) de 27.000 millones de parametros de la familia Qwen 3.5, con codificador de vision y una capa MTP (multi-token prediction) que se conserva en la conversion. Sobre el se aplico un LoRA entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL) para tareas de ingenieria de software y terminal, y despues se convirtio a MLX con mlx-vlm cuantizando las capas lineales a 6 bits afines con grupo de 64.

Su relevancia ahora es practica: permite ejecutar localmente en un Mac un agente de codigo con calidad cercana al bf16 (98,7% de coincidencia en el siguiente token y KL de 0,0014 frente a bf16) sin depender de la nube, y con el adaptador activado en modo "thinking off" iguala al modelo base con esfuerzo maximo generando aproximadamente una sexta parte de los tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Qwen 3.5, con codificador de vision y capa MTP |
| Parametros totales | 27B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 6-bit (este build), affine con grupo de 64; tambien existen builds MLX 3/4/8-bit, bf16, adaptador LoRA y GGUF IQ2_M/Q3_K_M/Q4_K_M/Q6_K/Q8_0 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 23,1 GB en el repositorio |
| Libreria | mlx (compatible con mlx-lm, mlx-vlm y LM Studio) |
| Modelo base | harness-hub/Qwen3.8-27B-opencode-adapted (revision b4171c0), fusionado sobre Qwen/Qwen3.8-27B (revision 3756181) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer multimodal con soporte de entrada de imagen y texto, codificador de vision y una capa de prediccion multi-token (MTP) que se mantiene en la conversion a MLX mediante mlx-vlm. Sobre el modelo base, harness-hub entreno un adaptador LoRA con aprendizaje por refuerzo usando AsyncGRPO en la libreria TRL, orientado a tareas de ingenieria de software y uso de terminal dentro del agente OpenCode. El adaptador se fusiono en los pesos y despues netprojects convirtio el resultado a MLX cuantizando las capas lineales a 6 bits (cuantizacion affine, grupo de 64).

La ficha del autor no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de DPO o RLHF fuera del bucle de GRPO. Si se documenta el metodo de evaluacion: el adaptador se entreno y evaluo con el modo de razonamiento desactivado ("thinking off"), y el tokenizador y la plantilla de chat son los originales de harness-hub, sin cambios, con el mismo vocabulario y formato de llamada a herramientas que Qwen3.8-27B (formato XML de Qwen).

## Capacidades

- Generacion de texto y razonamiento en modo conversacional, con opcion de razonamiento extendido (etiquetas think) desactivable mediante `enable_thinking`.
- Generacion y edicion de codigo, con enfasis en tareas de ingenieria de software del mundo real (repositorios, tests, depuracion).
- Uso de terminal y ejecucion de comandos dentro de un bucle de agente (OpenCode).
- Soporte de tool calling / function calling en el formato XML de Qwen, compatible con el servidor OpenAI-compatible de mlx-lm.
- Razonamiento multi-paso y uso como agente de codigo con adaptador de harness.
- Capacidades multimodales de entrada: imagen y texto (image-text-to-text), con codificador de vision incluido en el build MLX.
- Capacidades multilingues: no detalladas en la informacion disponible.

## Casos de uso

- Agente de programacion local en Mac: servir el modelo con `mlx_lm.server` en el puerto 8000 y conectarlo a OpenCode mediante el proveedor OpenAI-compatible; el adaptador esta entrenado especificamente para ese harness y para tareas de terminal y SWE.
- Correccion de tests y depuracion guiada: el ejemplo de la ficha muestra el flujo `opencode run --model local/... "Find out why the tests in tests/test_parser.py fail and fix the bug"`, donde el modelo inspecciona el repositorio, ejecuta comandos y propone el parche.
- Analisis de capturas de terminal o de errores: con mlx-vlm se puede pasar una imagen (`--image screenshot.png`) y preguntar que error muestra la terminal, util para diagnosticar fallos de CI o de compilacion a partir de capturas.
- Asistente de codigo integrado en el editor o en LM Studio: el build es compatible con LM Studio en modo MLX, de modo que se puede usar como chat local con tool calling para generar funciones, explicar codigo o refactorizar sin salida a la nube.
- Automatizacion de tareas de shell en pipelines internos: el modelo puede encadenar llamadas a herramientas para ejecutar comandos, leer ficheros y verificar resultados, con el modo thinking desactivado para reducir latencia y consumo de tokens.
- Prototipado de agentes de codigo en investigacion: al ser Apache 2.0 y ejecutarse en local, sirve para evaluar cambios de prompt, plantillas de herramientas o estrategias de agente sin coste de API y con trazabilidad completa de las ejecuciones.
- Generacion de codigo asistida con imagenes: por ejemplo, pasar un diagrama o una captura de una interfaz y pedir la implementacion correspondiente, aprovechando el codificador de vision incluido.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador, evaluados en OpenCode con thinking off:

| Benchmark | Modelo base | Con adaptador |
|---|---|---|
| SWE-bench Pro (hard 51) | 35,3% | 51,0% |
| Terminal-Bench 2.1 | 46,4% | 52,4% |

Segun la ficha, con thinking off el adaptador iguala al modelo base en thinking con esfuerzo maximo generando aproximadamente una sexta parte de los tokens.

Fidelidad de las cuantizaciones MLX respecto a bf16:

| Build | Tamano | Coincidencia en el siguiente token con bf16 | KL frente a bf16 |
|---|---|---|---|
| MLX 6-bit (este build) | 23,1 GB | 98,7% | 0,0014 |
| MLX 8-bit | 30,0 GB | 99,2% | 0,0004 |
| MLX 4-bit | 16,3 GB | 96,7% | 0,0203 |
| MLX 3-bit | 13,8 GB | 93,4% | 0,0812 |
| MLX bf16 | 55,6 GB | referencia | referencia |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este build.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 23,1 GB de pesos en 6 bits; el autor recomienda que la descarga no supere aproximadamente el 60% de la memoria total, por lo que el build encaja en Macs de 48 GB o mas.
- Guia del autor por memoria del Mac: 16 GB (ajustado, IQ2_M de 10,2 GB en GGUF), 24 GB (MLX 3-bit de 13,1 GB o Q3_K_M de 13,5 GB), 32 GB (MLX 4-bit de 16,5 GB o Q4_K_M de 16,8 GB), 48 GB (este build de 6 bits, 23,1 GB, recomendado; o Q6_K de 22,4 GB), 64 GB o mas (MLX 8-bit de 30,0 GB o Q8_0 de 29,0 GB), 128 GB (bf16 de 55,6 GB).
- GPU: orientado a Apple Silicon; no se mencionan GPU NVIDIA ni CUDA en la informacion disponible. Para NVIDIA habria que acudir a los builds GGUF o al modelo base.
- Despliegue: mlx-lm (`mlx_lm.server` >= 0.32.2, o `mlx_lm.generate`), mlx-vlm (>= 0.7.11) para imagenes, LM Studio en modo MLX, y GGUF con llama.cpp/Ollama/LM Studio para los builds alternativos.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor senala que con thinking off se generan aproximadamente una sexta parte de los tokens que el modelo base en esfuerzo maximo, lo que reduce el tiempo de respuesta en tareas de agente.
- En Macs de 16 GB con el build IQ2_M, el autor sugiere cerrar aplicaciones, limitar los prompts a unos miles de tokens y ampliar el limite de memoria de la GPU con `sudo sysctl iogpu.wired_limit_mb=12800`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas de agente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-opencode-adapted MLX 6-bit (este) | 27B | No disponible | SWE-bench Pro 51,0%; Terminal-Bench 2.1 52,4% | Apache 2.0 | Hugging Face, MLX |
| Qwen3.8-27B base | 27B | No disponible | SWE-bench Pro 35,3%; Terminal-Bench 2.1 46,4% | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-opencode-adapted MLX 8-bit | 27B | No disponible | Mismos resultados de agente; 99,2% de coincidencia con bf16 | Apache 2.0 | Hugging Face, MLX, 30,0 GB |
| Qwen3.8-27B-opencode-adapted MLX 4-bit | 27B | No disponible | Mismos resultados de agente; 96,7% de coincidencia con bf16 | Apache 2.0 | Hugging Face, MLX, 16,3 GB |

La comparativa se limita a los builds de la misma familia publicado por el autor; no se dispone de datos de modelos alternativos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador se entreno y evaluo con thinking off; el autor recomienda mantenerlo desactivado. Usarlo con razonamiento activado puede degradar el comportamiento esperado.
- Las cifras de SWE-bench Pro y Terminal-Bench proceden del autor del adaptador (harness-hub) y se miden dentro de OpenCode; no hay verificacion independiente en la informacion disponible.
- La cuantizacion a 6 bits introduce una perdida minima pero no nula (98,7% de coincidencia con bf16, KL 0,0014); para tareas sensibles a la fidelidad exacta puede preferirse el build de 8 bits o bf16.
- Los builds de 4 y 3 bits tienen perdidas mayores (96,7% y 93,4% de coincidencia) y pueden afectar a tareas de agente de varios pasos.
- No se detallan sesgos conocidos, idiomas soportados ni longitud de contexto; conviene validar el comportamiento multilingue antes de usarlo en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como en cualquier modelo de codigo, las sugerencias de parches y comandos deben revisarse antes de aplicarse.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero se heredan las condiciones del modelo base y del adaptador de harness-hub, que conviene revisar.
- Requiere Apple Silicon y memoria unificada suficiente; no es directamente ejecutable en GPU NVIDIA sin acudir a los builds GGUF.
- Los pesos ocupan 23,1 GB, por lo que en Macs de 48 GB queda poco margen para prompts muy largos y otras aplicaciones abiertas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Modelo Qwen3.8-27B original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build MLX 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Build MLX 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-4bit
- Build MLX 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-3bit
- Build MLX bf16: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-bf16
- Adaptador LoRA para mlx-lm: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-adapter
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-GGUF
- Builds LayerFit MLX: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-3bit y https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit
- Perfil del autor con el selector de builds para Mac: https://huggingface.co/netprojects
- OpenCode: https://opencode.ai
- Esquema de configuracion de OpenCode: https://opencode.ai/config.json
