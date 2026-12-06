# netprojects/DaisyRose-27B-LayerFit-MLX-3bit

## Resumen

DaisyRose-27B-LayerFit-MLX-3bit es una cuantizacion de 3 bits del modelo RadixArk/DaisyRose-27B, un ajuste de RL agentico sobre Qwen3.8-27B, realizada por NetProjects (Paris Michalas) especificamente para Apple Silicon. El modelo conserva la torre de vision en bf16 y empaqueta la cabeza de prediccion multi-token (MTP) en 8 bits, lo que permite decodificacion especulativa nativa. El resultado ocupa 13,1 GB en disco y esta pensado para Macs de 24 GB de memoria unificada.

La innovacion principal es LayerFit, una tecnica de cuantizacion de precision mixta que asigna bits por capa segun la sensibilidad medida de cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) en lugar de aplicar una receta uniforme. Segun la model card, con el mismo presupuesto de tamano que una cuantizacion estandar de 3 bits, LayerFit eleva la coincidencia top-1 con bf16 del 84,5% al 88,8% y reduce la divergencia KL de 0,1500 a 0,0922 (un 39% menos).

Es relevante porque demuestra que es posible ejecutar un modelo multimodal de 28.206 millones de parametros con capacidades agenticas y de razonamiento en hardware de consumo Apple, manteniendo vision y decodificacion especulativa, algo que las cuantizaciones uniformes de baja precision suelen degradar de forma notable. El modelo base es un tune de RL agentico, orientado a tool calling y razonamiento multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5) con atencion lineal hibrida, torre de vision y cabeza MTP; cuantizacion MLX de precision mixta por capa (LayerFit) |
| Parametros totales | 28.206.101.232 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits con receta LayerFit por capa; torre de vision en bf16; cabeza MTP en 8 bits. La familia incluye builds de 2.5, 3, 4, 6 y 8 bits |
| Idiomas soportados | No disponible (la model card menciona evaluacion en ingles, otros idiomas, codigo, tool calls y matematicas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (mlx-lm / mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base RadixArk/DaisyRose-27B es un ajuste de RL agentico sobre Qwen3.8-27B, lo que implica que hereda la arquitectura de la familia Qwen3.5: transformer con bloques de atencion lineal hibrida, torre de vision para entrada image-text-to-text y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa. El proceso de RL agentico del autor original esta orientado a tareas de agente, tool calling y razonamiento multi-paso; los detalles concretos sobre volumen de datos, composicion del dataset y metodos de alineamiento (RLHF/DPO) no estan disponibles en la informacion proporcionada.

La contribucion de esta build es la cuantizacion. LayerFit realiza una busqueda por capa que mide la degradacion de cada bloque (MLP, atencion, atencion lineal, embeddings, cabeza de salida) a baja precision y distribuye el presupuesto de bits donde mas impacta, en lugar de aplicar la misma precision a todas las capas. La receta exacta esta publicada en `layerfit-recipe.json` y fue calculada sobre el modelo base Qwen3.8-27B y revalidada sobre DaisyRose-27B. La torre de vision se mantiene en bf16 para preservar la calidad multimodal, y la cabeza MTP se conserva en 8 bits para no perder velocidad de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, con modo de pensamiento (thinking mode) verificado en la build (2/2 pruebas superadas).
- Capacidades de codigo: la model card reporta 3/3 en pruebas de coding y tool call.
- Matematicas: GSM8K-50 con thinking desactivado, 46/50 aciertos.
- Entrada de imagen (image-text-to-text) mediante la torre de vision conservada en bf16.
- Tool calling / function calling, herencia del tune de RL agentico del modelo base.
- Soporte de agentes y razonamiento multi-paso.
- Decodificacion especulativa mediante la cabeza MTP incluida en 8 bits.
- Capacidades multilingues: la evaluacion de LayerFit incluye pasajes en varios idiomas, aunque no se detalla la lista de idiomas soportados.

## Casos de uso

- Asistente local en Mac de 24 GB: el modelo cabe en memoria unificada y permite conversaciones multi-turno con vision integrada sin conexion a la nube, adecuado para entornos con requisitos de privacidad.
- Automatizacion de agentes con tool calling: el tune de RL agentico del modelo base y la verificacion de tool calls en esta build lo hacen apto para orquestar APIs y funciones en flujos multi-paso ejecutados en local.
- Analisis de documentos con imagenes: la torre de vision en bf16 permite procesar capturas, diagramas o formularios junto con texto, util para extraccion de informacion en escritorio.
- Generacion y revision de codigo en el editor: con 46/50 en GSM8K y pruebas de coding superadas, puede integrarse en asistentes tipo LM Studio para autocompletado y explicacion de codigo en maquinas Apple.
- Prototipado rapido de aplicaciones multimodales: al ser formato MLX estandar, se carga con mlx-lm, mlx-vlm y LM Studio, lo que agiliza el desarrollo de demos en Apple Silicon.
- Razonamiento con modo thinking para tareas de planificacion: el modo de pensamiento verificado permite usarlo en descomposicion de problemas y planificacion de agentes antes de ejecutar acciones.
- Inferencia con decodificacion especulativa para reducir latencia: la cabeza MTP en 8 bits acelera la generacion en tareas de escritura larga como resumenes o generacion de documentacion.

## Benchmarks y rendimiento

Los datos publicados por el autor de la cuantizacion (no del modelo base) son los siguientes:

| Prueba | Resultado |
|---|---|
| GSM8K-50, thinking off | 46/50 |
| Coding | 3/3 |
| Tool call | Pass |
| Thinking | 2/2 |
| Coincidencia top-1 con bf16 (3 bits estandar) | 84,5% |
| Coincidencia top-1 con bf16 (LayerFit 3 bits) | 88,8% |
| Divergencia KL (3 bits estandar) | 0,1500 |
| Divergencia KL (LayerFit 3 bits) | 0,0922 (39% menor) |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, etc.) del modelo base ni comparaciones directas con otros modelos en esta build.

## Requisitos de hardware

- Memoria: 13,1 GB en disco; pensado para Macs con 24 GB de memoria unificada, dejando margen para macOS y prompts largos.
- Builds alternativas segun memoria: 2.5 bits (11,5 GB) para 16 GB en modo stretch, 4 bits (16,5 GB) para 32 GB, y 6/8 bits para 48 GB o mas.
- GPU: exclusivamente Apple Silicon (MLX). No esta pensado para GPUs NVIDIA ni CUDA.
- Modo stretch en 16 GB: requiere cerrar otras aplicaciones, limitar prompts a unos miles de tokens y ejecutar `sudo sysctl iogpu.wired_limit_mb=12800`.
- Despliegue: mlx-vlm (multimodal), mlx-lm (texto) y LM Studio. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numerica; la cabeza MTP en 8 bits esta incluida para acelerar la decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaisyRose-27B-LayerFit-MLX-3bit | 28,2B | No disponible | MLX, Apple Silicon | Apache-2.0 | Hugging Face |
| DaisyRose-27B (base, sin cuantizar) | 27B aprox. | No disponible | safetensors, GPU | Apache-2.0 | Hugging Face |
| DaisyRose-27B-MLX-6bit / 8bit (mismo autor) | 27B aprox. | No disponible | MLX, Apple Silicon | Apache-2.0 | Hugging Face |
| DaisyRose-27B-LayerFit-MLX-4bit (mismo autor) | 27B aprox. | No disponible | MLX, Apple Silicon | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada; la unica comparacion cuantitativa publicada es la de LayerFit 3 bits frente a cuantizacion estandar 3 bits en coincidencia top-1 y divergencia KL.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce degradacion respecto a bf16: la coincidencia top-1 es del 88,8%, por lo que aproximadamente una de cada nueve predicciones difiere del modelo original.
- La evaluacion de LayerFit se realizo sobre pesos de lenguaje; la torre de vision se verifico en la build de 4 bits, no de forma independiente en esta build de 3 bits.
- Los benchmarks reportados (GSM8K-50, coding 3/3, tool call, thinking) son pruebas reducidas del autor de la cuantizacion, no evaluaciones estandarizadas.
- No se detalla la lista de idiomas soportados ni el contexto maximo, lo que limita la planificacion de produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, potencialmente amplificado por la baja precision.
- La licencia Apache-2.0 permite uso comercial, pero el autor declara no estar afiliado al publicador del modelo base; conviene revisar LICENSE y NOTICE del repositorio.
- Solo funciona en Apple Silicon con MLX; no es desplegable en infraestructura CUDA ni en servidores tradicionales.
- En Macs de 16 GB requiere el modo stretch con limitaciones de prompt y cierre de aplicaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/DaisyRose-27B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Build de 2.5 bits: https://huggingface.co/netprojects/DaisyRose-27B-LayerFit-MLX-2.5bit
- Build de 4 bits: https://huggingface.co/netprojects/DaisyRose-27B-LayerFit-MLX-4bit
- Build de 6 bits: https://huggingface.co/netprojects/DaisyRose-27B-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/DaisyRose-27B-MLX-8bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
