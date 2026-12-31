# netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-2.5bit

## Resumen

Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-2.5bit es una cuantizacion de precision mixta a 2,5 bits del modelo harness-hub/Qwen3.8-27B-think-pi-adapted, una adaptacion del Qwen3.8-27B de 27.000 millones de parametros orientada al agente de programacion pi y con el modo de razonamiento (thinking) activado. La publica el usuario netprojects (NetProjects, Paris Michalas) en formato MLX, pensado exclusivamente para Apple Silicon, y ocupa 11,5 GB en disco, lo que permite cargarlo en Macs de 16 GB de memoria unificada.

La innovacion principal es LayerFit, un procedimiento de busqueda por capas que asigna presupuestos de bits desiguales a cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) en lugar de aplicar la misma precision a toda la red. Segun la model card, con el mismo tamano que una cuantizacion estandar de 2,5 bits, LayerFit eleva la concordancia Top-1 con el modelo bf16 del 76,1 % al 83,2 % y reduce el error KL de 0,3859 a 0,1854 (un 52 % menos). El modelo conserva la torre de vision en bf16 y la cabeza de prediccion multi-token (MTP) a 4 bits para acelerar la decodificacion.

Es relevante ahora porque demuestra que es posible ejecutar un modelo multimodal de 27B con razonamiento y tool calling en hardware de consumo Apple, con un formato estandar (MLX) compatible con mlx-lm, mlx-vlm y LM Studio, y con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, con bloques de atencion lineal y atencion estandar; multimodal con torre de vision) |
| Parametros totales | 27B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,5 bits con precision mixta por capas (LayerFit); torre de vision en bf16; cabeza MTP en 4 bits |
| Idiomas soportados | no disponibles (la model card menciona pruebas en ingles, otros idiomas, codigo, tool calls y matematicas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es harness-hub/Qwen3.8-27B-think-pi-adapted, una adaptacion de Qwen3.8-27B para el agente de codigo pi con thinking activado. La arquitectura de la familia Qwen3.5 combina bloques de atencion estandar con bloques de atencion lineal, lo que reduce el coste de contexto largo. El modelo es multimodal: incorpora una torre de vision que en esta build se mantiene en bf16 para no degradar la entrada de imagen. Tambien incluye una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa usando el propio modelo como draft model con `--draft-kind mtp`.

La cuantizacion LayerFit mide la sensibilidad de cada componente (MLP, atencion, atencion lineal, embeddings y cabeza de salida) a baja precision y distribuye los bits donde mas impacto tienen, manteniendo el mismo presupuesto de tamano. La receta de bits se encontro para la base Qwen3.8-27B y se volvio a verificar sobre esta adaptacion; el archivo `layerfit-recipe.json` del repositorio contiene la receta exacta. No hay datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado (etiquetas think).
- Generacion de codigo y soporte de tool calling / function calling, verificado en la model card (tool call: pass).
- Razonamiento matematico: GSM8K-50 con thinking desactivado da 46/50.
- Entrada de imagen (image-text-to-text) mediante la torre de vision en bf16.
- Decodificacion especulativa con la cabeza MTP integrada a 4 bits.
- Capacidades multilingues: la model card menciona pruebas en ingles y otros idiomas, pero no se detalla la lista de idiomas soportados.
- Integracion con agentes: adaptado para el agente de codigo pi.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede generar y revisar codigo con soporte de tool calling, integrarse en el agente pi y ejecutarse en un Mac de 16 GB sin conexion a la nube, gracias a los 11,5 GB de peso en disco.
- Atencion al cliente automatizada: al ser conversacional y multimodal, puede gestionar conversaciones multi-turno y recibir capturas o imagenes del cliente; la longitud de contexto exacta no esta publicada.
- Analisis de documentos e imagenes: la torre de vision en bf16 permite describir imagenes, extraer texto de capturas y responder preguntas sobre contenido visual en local.
- Razonamiento matematico asistido: con GSM8K-50 en 46/50 sin thinking, es adecuado para resolver problemas aritmeticos y explicar el paso a paso en un asistente de estudio.
- Automatizacion de tareas de agente multi-paso: el modo thinking y el tool calling permiten encadenar llamadas a herramientas en pipelines locales de automatizacion.
- Prototipado de agentes en Apple Silicon: investigadores pueden evaluar un modelo de 27B con razonamiento y vision en un portatil antes de desplegarlo en servidores, usando LM Studio o mlx-vlm.
- Generacion de codigo en pipelines locales: la decodificacion especulativa con MTP reduce la latencia en tareas de generacion de codigo, util en entornos de desarrollo sin GPU dedicada.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| GSM8K-50 (thinking off) | 46/50 |
| Coding (3 pruebas) | 3/3 |
| Tool call | pass |
| Thinking (2 pruebas) | 2/2 |
| Concordancia Top-1 con bf16 (LayerFit 2,5-bit) | 83,2 % (vs 76,1 % en 2,5-bit estandar) |
| Error KL (LayerFit 2,5-bit) | 0,1854 (vs 0,3859 en 2,5-bit estandar, 52 % menor) |

Los datos de concordancia y error KL provienen del harness propio del autor sobre pesos de lenguaje, comparando contra su build bf16 de harness-hub/Qwen3.8-27B-think-pi-adapted, con pasajes en ingles, otros idiomas, codigo, tool calls y matematicas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 11,5 GB de pesos en disco; la model card indica que esta build es para Macs de 16 GB como opcion "stretch" (cerrar otras apps, prompts de pocos miles de tokens y `sudo sysctl iogpu.wired_limit_mb=12800`).
- GPU recomendadas: exclusivamente Apple Silicon (MLX). No hay soporte para GPU NVIDIA/AMD en este formato.
- Cabe en consumer GPU: si, en Macs de 16 GB (con las precauciones indicadas), 24 GB (mejor la build de 3 bits), 32 GB (4 bits) y 48 GB o mas (6 y 8 bits).
- Opciones de despliegue: mlx-lm, mlx-vlm y LM Studio. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles de forma numerica; la model card menciona que la cabeza MTP a 4 bits acelera la decodificacion mediante decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-2.5bit | 27B | no disponible | MLX (safetensors) | Apache-2.0 | Hugging Face, 59 descargas |
| Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-2bit | 27B | no disponible | MLX | Apache-2.0 | Hugging Face (9,3 GB, solo texto) |
| Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-4bit | 27B | no disponible | MLX | Apache-2.0 | Hugging Face (16,5 GB) |
| harness-hub/Qwen3.8-27B-think-pi-adapted (bf16) | 27B | no disponible | safetensors | Apache-2.0 | Hugging Face (modelo base) |

No se dispone de datos de comparacion con modelos de otros fabricantes (Llama, Mistral, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Exclusivo para Apple Silicon: el formato MLX no se ejecuta en GPU NVIDIA ni en entornos Linux con CUDA.
- La build de 2,5 bits es una opcion "stretch" para 16 GB: requiere cerrar aplicaciones, limitar los prompts a pocos miles de tokens y ajustar `iogpu.wired_limit_mb`; en uso normal se recomienda la build de 3 bits o superior.
- La cuantizacion a 2,5 bits introduce degradacion respecto al bf16: la concordancia Top-1 es del 83,2 %, no del 100 %.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos especificos sobre tasas de alucinacion de esta build.
- No se detallan sesgos conocidos ni la lista completa de idiomas soportados.
- La longitud de contexto no esta publicada, lo que dificulta planificar cargas de contexto largo.
- El recuento de parametros (27B) procede del nombre del modelo y no esta verificado; no debe usarse para inferir VRAM.
- Licencia Apache-2.0 permite uso comercial, pero se debe revisar LICENSE y NOTICE del repositorio; el autor declara no estar afiliado al publicador del modelo base.
- LayerFit es una marca registrada de NetProjects; la receta de bits es especifica de esta build y no es transferible sin re-verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Build 2 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-2bit
- Build 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-3bit
- Build 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-4bit
- Build 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit
- Build 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-8bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
