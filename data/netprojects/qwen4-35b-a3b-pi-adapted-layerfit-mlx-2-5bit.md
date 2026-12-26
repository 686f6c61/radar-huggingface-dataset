# netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-2.5bit

## Resumen

Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-2.5bit es una cuantizacion de 2,5 bits en formato MLX del modelo Qwen4-35B-A3B con el adaptador "pi" de Harness Hub ya fusionado en los pesos. Lo publica NetProjects el 9 de diciembre de 2026 (actualizado el 26 de diciembre) y esta disenado para ejecutarse en Apple Silicon mediante el runtime de oMLX, sin necesidad de cargar un adaptador separado. El modelo base, Qwen/Qwen4-35B-A3B, es un Mixture of Experts de 35B parametros totales y 3B parametros activos que sirve de motor al agente de codigo pi de Earendil Works en esfuerzos de razonamiento low, high y xhigh.

La pieza relevante aqui es el metodo de cuantizacion LayerFit, una receta de NetProjects que asigna mas bits a las matrices cuya sensibilidad medida es mayor. Las rutas siempre activas (atencion, atencion lineal, expertos compartidos y hyper-connections) se mantienen en 8 bits, mientras que los expertos enrutados bajan a 2 bits, con 16 de sus 120 matrices de pesos a 3 bits. La tabla n-gram de 12,8 GB queda en 4 bits y puede mapearse en memoria. El resultado son 27,8 GB de pesos con un 77,3% de coincidencia top-1 frente al BF16 fusionado en texto y codigo.

Este build incluye entrada de texto e imagen, tool calling y la cabeza MTP del modelo, con licencia Apache 2.0. Es relevante para desarrolladores que quieren correr un MoE de 35B con capacidades de agente de codigo en Macs de gama alta sin recurrir a CUDA, aceptando la perdida de fidelidad inherente a una compresion de 2,5 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (qwen4_moe) con atencion y atencion lineal, expertos compartidos y hyper-connections; incluye cabeza MTP |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit 2,5 bits MLX: rutas siempre activas en 8 bits, expertos enrutados en 2 bits (16 de 120 matrices en 3 bits), tabla n-gram de 12,8 GB en 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (27,8 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, de la familia Qwen, con arquitectura MoE: 35B parametros totales y 3B activos por token. La model card cita explicitamente atencion, atencion lineal, expertos compartidos y hyper-connections, ademas de una cabeza MTP (multi-token prediction) cuyos pesos actualizados se usaron en la fusion. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; estos datos corresponden al modelo base y no aparecen en la informacion disponible.

Sobre esa base, Harness Hub entrena un adaptador LoRA ("pi adapter") para que el modelo funcione como backend del agente de codigo pi en los niveles de esfuerzo low, high y xhigh. El adaptador se fusiona como W + (alpha/r)·B·A en float32 sobre las 40 proyecciones de atencion que entrena. Posteriormente NetProjects aplica LayerFit, su receta de cuantizacion MLX que decide bits por sensibilidad medida: mantiene 8 bits en las rutas criticas y comprime los expertos enrutados. La tabla n-gram de 12,8 GB abre la puerta a decodificacion asistida por coincidencia de n-gramas y puede mapearse en memoria.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato conversational.
- Entrada de imagen: el pipeline es image-text-to-text y la card confirma que se ha probado una pregunta sobre imagen.
- Escritura y edicion de codigo orientada a tareas de agente (el adaptador pi esta entrenado para SWE-bench Pro y Terminal-Bench 2.1).
- Tool calling y function calling estructurado, con uso del resultado devuelto por la herramienta (verificado en el paquete).
- Razonamiento multi-paso en tres niveles de esfuerzo: low, high y xhigh.
- Cabeza MTP incluida, utilizada para decodificacion especulativa en el runtime.
- Cuantizacion nativa optimizada para Apple Silicon con decodificacion asistida por tabla n-gram de 4 bits.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de codigo local en macOS: el build esta pensado para pi y funciona en el runtime oMLX; un desarrollador puede ejecutar un agente que clona un repositorio, edita ficheros y ejecuta tests sin salir de su Mac y sin conexion a servicios externos, usando `run_qwen4.py` o el servidor oMLX.
- Automatizacion de tareas de mantenimiento de repositorios: gracias al adaptador pi, el modelo reduce entre un 9 y un 11% los tokens de salida en Terminal-Bench 2.1 y entre un 19 y un 33% en SWE-bench Pro frente al base, lo que abarata el coste por tarea resuelta en pipelines de parches automatizados.
- Asistente de desarrollo integrado con herramientas: con tool calling estructurado (xgrammar) y uso de resultados de herramientas, se puede conectar a terminal, buscador de ficheros y runner de tests, y dejar que el modelo decida la siguiente accion en cada paso.
- Analisis de capturas y diagramas tecnicos: al aceptar imagen en la entrada, se puede pasar una captura de un error de compilacion o un diagrama de arquitectura y obtener texto explicativo o codigo asociado.
- Prototipado con presupuesto de memoria ajustado: los 27,8 GB de pesos permiten correr una ventana de contexto considerable en un Mac con 32 o 48 GB usando `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` en equipos mas pequenos.
- Investigacion de tecnicas de cuantizacion extrema: el repo publica metricas de fidelidad frente al BF16 (77,3% top-1 en texto y codigo, 81,8% en chat) que sirven como referencia reproducible para comparar recetas de compresion.
- Evaluacion de agentes con multiples esfuerzos: el adaptador mantiene precision similar al base en los tres niveles de esfuerzo segun Harness Hub, lo que permite hacer A/B sobre coste de tokens y tasa de exito en tareas de terminal y de SWE.

## Benchmarks y rendimiento

Fidelidad del build cuantizado frente al modelo BF16 fusionado, con los mismos token ids:

| Conjunto | Posiciones | Coincidencia top-1 | KL media (top-64) |
|---|---|---|---|
| Texto plano y codigo (24 ventanas) | 7.488 | 77,3% | 0,267 |
| Respuestas de chat (12 prompts) | 451 | 81,8% | 0,328 |

Cifras del adaptador reportadas por Harness Hub, medidas sobre el modelo sin cuantizar y NO sobre este build:

| Metrica | Resultado |
|---|---|
| Precision frente al base en cada esfuerzo | Igual dentro del ruido |
| Reduccion de tokens de salida en Terminal-Bench 2.1 | 9-11% |
| Reduccion de tokens de salida en SWE-bench Pro | 19-33% |
| Llamadas a herramienta por intento resuelto | Menos que el base |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K para este build en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 27,8 GB de pesos en MLX safetensors; conviene reservar margen adicional para la tabla n-gram de 12,8 GB (puede mapearse en memoria) y para la cache KV.
- Hardware objetivo: Apple Silicon exclusivamente, segun la card ("Run it (Apple Silicon)").
- Inferencia: el instalador indicado es oMLX 0.8.5 instalado via Homebrew (`brew --prefix jundot/omlx/omlx`), con runtime "Qwen4" propio. No se documenta soporte para vLLM, TGI, llama.cpp ni Ollama en este repo; existe un build GGUF separado para llama.cpp.
- Macs pequenos: la card indica que las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX funcionan con este build para descargar parte de los pesos a SSD.
- Dependencias del runner offline: `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0`, `torchvision==0.29.2`.
- VRAM estimada, GPU recomendadas (A100, H100, RTX 4090), latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Formato | Licencia |
|---|---|---|---|---|
| Este build (pi adapted LayerFit MLX 2,5-bit) | 35B totales / 3B activos (no verificado) | 2,5 bits LayerFit | MLX safetensors | Apache 2.0 |
| Qwen4-35B-A3B-pi-adapted (Harness Hub) | 35B / 3B | BF16 sin cuantizar | safetensors | Apache 2.0 |
| pi adapted LayerFit MLX 3-bit | 35B / 3B | 3 bits LayerFit | MLX safetensors | Apache 2.0 |
| pi adapted LayerFit MLX 4-bit | 35B / 3B | 4 bits LayerFit | MLX safetensors | Apache 2.0 |
| pi adapted GGUF | 35B / 3B | no especificada | GGUF | Apache 2.0 |

El resto de builds de la misma familia (MLX 5, 6 y 8 bits) existe en el mismo perfil de NetProjects; cuanto mayor es la cuantizacion, mayor fidelidad al BF16 a costa de tamano y memoria. Los modelos con otros adaptadores (OpenCode, Hermes) siguen el mismo esquema. No hay datos de rendimiento comparativo entre builds en la informacion disponible.

## Limitaciones y advertencias

- Compresion agresiva: con coincidencia top-1 del 77,3% en texto y codigo, cerca de uno de cada cuatro tokens predichos difiere del BF16; en tareas de codigo con salida larga el error puede acumularse.
- El build solo esta probado en Apple Silicon con oMLX; no hay garantia de funcionamiento en CUDA ni en otros runtimes MLX.
- No se han medido benchmarks de capacidad (SWE-bench, Terminal-Bench) sobre la version cuantizada: las cifras de ahorro de tokens son del adaptador en BF16 y no deben extrapolarse.
- Los numeros de parametros (35B totales, 3B activos) provienen del nombre del modelo y la propia ficha advierte que el recuento no esta verificado; no se debe inferir VRAM a partir de ellos.
- Idiomas soportados no disponibles: no hay garantia de calidad en castellano ni en otros idiomas distintos del ingles.
- Longitud de contexto no disponible: no se puede planificar el tamano de la ventana para tareas agenticas largas sin consultar la configuracion del repo.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion disponible; aplican los habituales de un modelo de codigo cuantizado a baja precision.
- Licencia Apache 2.0 permite uso comercial, pero la ficha advierte que el proyecto no esta afiliado a Alibaba, al equipo Qwen, a Harness Hub ni a Earendil. LayerFit es marca registrada de NetProjects.
- La actualizacion del 22 de diciembre cambia al adaptador "all-effort" de Harness Hub; las versiones anteriores del repo usaban el adaptador previo y los resultados pueden diferir.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-2.5bit
- Modelo base pi-adapted: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo de LayerFit: https://github.com/internet-projects/layerfit
- Agente pi: https://github.com/earendil-works/pi
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Build MLX 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-3bit
- Build MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit
- Build MLX 5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-5bit
- Build MLX 6-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-6bit
- Build MLX 8-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-8bit
- Build GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- Variante OpenCode adaptada 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit
- Variante OpenCode adaptada GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Variante Hermes adaptada 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit
- Variante Hermes adaptada GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- NetProjects: https://netprojects.com
