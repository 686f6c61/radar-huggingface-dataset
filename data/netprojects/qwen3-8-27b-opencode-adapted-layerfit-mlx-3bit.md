# netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-3bit

## Resumen

Qwen3.8-27B-opencode-adapted-LayerFit-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo harness-hub/Qwen3.8-27B-opencode-adapted, una adaptacion para el flujo de trabajo OpenCode del modelo Qwen3.8-27B. Lo publica el usuario netprojects (NetProjects, Paris Michalas) y esta pensado para ejecutarse en Apple Silicon mediante mlx-lm, mlx-vlm y LM Studio.

El modelo resuelve el problema de desplegar un modelo de 27.000 millones de parametros en Macs con 24 GB de memoria unificada. Para ello aplica LayerFit, una busqueda por capa que asigna mas bits a las capas mas sensibles a la cuantizacion (bloques MLP, atencion, atencion lineal, embeddings y cabeza de salida) dentro de un presupuesto de tamano fijo. El resultado ocupa 13,1 GB en disco y conserva la torre de vision en bf16 y una ventana de contexto de 262K tokens.

Es relevante porque demuestra que la cuantizacion mixta por capa mejora la fidelidad frente a una cuantizacion uniforme al mismo tamano (88,8 % de acuerdo top-1 con bf16 frente a 84,7 %), y porque incluye la cabeza de prediccion multi-token (MTP) del propio modelo en 8 bits para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal (familia Qwen3.5/Qwen3.8), multimodal (image-text-to-text); incluye cabeza MTP |
| Parametros totales | 27B (segun el nombre del modelo; no verificado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 3 bits mixta por capa (LayerFit); torre de vision en bf16; cabeza MTP en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (repo de 13,2 GB; 13,1 GB en disco) |

## Arquitectura y entrenamiento

El modelo base es una adaptacion de Qwen3.8-27B para OpenCode, publicada por harness-hub. La arquitectura es de tipo transformer con bloques de atencion lineal, segun los tags de la model card (qwen3_5, mlx-vlm) y la descripcion de LayerFit, que menciona "cada capa MLP, atencion y bloques de atencion lineal". El pipeline declarado es image-text-to-text, por lo que integra una torre de vision que en esta build se mantiene en bf16.

La innovacion tecnica principal es LayerFit: un procedimiento que mide cuanto sufre cada bloque del modelo al cuantizarse a pocos bits y distribuye el presupuesto de bits donde mas ayuda. La receta de bits se calculo para la base Qwen3.8-27B y se volvio a comprobar sobre este modelo adaptado; el archivo `layerfit-recipe.json` del repo contiene la receta exacta. Ademas, la build incluye la cabeza de prediccion multi-token (MTP) del modelo en 8 bits, utilizable como modelo borrador para decodificacion especulativa. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional en formato multimodal (entrada de imagen y texto).
- Generacion de codigo y soporte para tareas de programacion (el modelo base esta adaptado para OpenCode).
- Tool calling y function calling: la model card reporta "Tool call and coding 3/3: pass".
- Modo de razonamiento (thinking): la model card reporta "Thinking 2/2: pass"; se refiere a etiquetas think.
- Razonamiento matematico: GSM8K-50 con thinking desactivado da 44/50.
- Entrada de imagen: misma torre de vision que la build de 4 bits (verificada alli).
- Decodificacion especulativa mediante la cabeza MTP incluida.
- Capacidades multilingues: no disponible (los idiomas no estan declarados).

## Casos de uso

- Asistente de programacion en local en Mac: el modelo esta adaptado para OpenCode y puede integrarse como backend de un agente de edicion de codigo en Apple Silicon, con 262K tokens de contexto para manejar repositorios completos.
- Agente con tool calling: la model card confirma que las pruebas de tool call pasan, por lo que puede usarse en bucles de agente que invocan herramientas externas (busqueda, ejecucion de comandos, APIs) en un flujo multi-paso.
- Analisis de imagenes en local: al conservar la torre de vision en bf16, permite describir imagenes, extraer texto de capturas o revisar diagramas sin enviar datos a la nube, usando mlx-vlm.
- Razonamiento matematico asistido: con 44/50 en GSM8K-50 sin thinking, es adecuado para resolver problemas aritmeticos de varios pasos en entornos sin conexion.
- Generacion de codigo acelerada con MTP: usando la cabeza MTP como borrador en decodificacion especulativa, se reduce la latencia en tareas de generacion de codigo (la model card incluye un ejemplo de funcion Python para primos).
- Prototipado y evaluacion en Mac de 24 GB: investigadores pueden comparar el comportamiento del modelo cuantizado frente al bf16 con la receta LayerFit y el archivo de receta incluido, sin necesidad de GPUs dedicadas.
- Despliegue en LM Studio: la build es formato MLX estandar y carga en LM Studio, lo que facilita pruebas de escritorio y demos internas.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Acuerdo top-1 con bf16 (3-bit estandar, mismo tamano) | 84,7 % |
| Acuerdo top-1 con bf16 (LayerFit 3-bit) | 88,8 % |
| Error KL (3-bit estandar) | 0,1443 |
| Error KL (LayerFit 3-bit) | 0,0892 (38 % menor) |
| GSM8K-50, thinking off | 44/50 |
| Tool call y coding | 3/3 pass |
| Thinking | 2/2 pass |
| Entrada de imagen | misma torre de vision que la build de 4 bits (verificada alli) |

El arnes de evaluacion de LayerFit usa solo pesos de lenguaje, frente a la fusion bf16 de harness-hub/Qwen3.8-27B-opencode-adapted, con pasajes en ingles, otros idiomas, codigo, tool calls y matematicas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 13,1 GB en disco; la model card indica que esta build es para Macs de 24 GB, dejando espacio para macOS y prompts largos (la descarga es como maximo el 60 % de la memoria).
- GPU recomendadas: Apple Silicon con 24 GB de memoria unificada (por ejemplo, Mac con chip M-series de 24 GB). No esta pensado para GPUs NVIDIA.
- Cabe en GPU consumer: si, en Macs de 24 GB; existe una build de 2 bits de 9,1 GB para 16 GB (solo texto) y una de 2,5 bits de 11,5 GB como opcion ajustada.
- Opciones de despliegue: mlx-lm (texto), mlx-vlm (multimodal), LM Studio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card menciona decodificacion especulativa con la cabeza MTP, pero no da cifras de latencia ni tokens por segundo.
- Ajuste de memoria: para la build de 2,5 bits se sugiere `sudo sysctl iogpu.wired_limit_mb=12800` como opcion ajustada; no se indica para la de 3 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-opencode-adapted-LayerFit-MLX-3bit (esta build) | 27B | 262K | 3-bit mixta (LayerFit), vision bf16, MTP 8-bit | Apache-2.0 | Hugging Face, MLX |
| Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit | 27B | 262K | 4-bit LayerFit (16,5 GB) | Apache-2.0 | Hugging Face, MLX |
| Qwen3.8-27B-opencode-adapted-MLX-6bit / 8bit | 27B | 262K | 6-bit / 8-bit estandar | Apache-2.0 | Hugging Face, MLX |
| Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2bit | 27B | 262K | 2-bit LayerFit (9,1 GB, solo texto) | Apache-2.0 | Hugging Face, MLX |
| harness-hub/Qwen3.8-27B-opencode-adapted (base) | 27B | no disponible | bf16 | Apache-2.0 | Hugging Face |

No se dispone de comparativas con modelos de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce perdida de fidelidad: el acuerdo top-1 con bf16 es del 88,8 %, no del 100 %; el error KL es 0,0892.
- El recuento de parametros (27B) procede del nombre del modelo y no esta verificado en la model card.
- Los idiomas soportados no estan declarados; no se garantiza cobertura multilingue.
- No hay datos de sesgos, riesgo de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La build de 2 bits es solo texto; esta build de 3 bits conserva vision, pero la verificacion de imagen se hizo en la build de 4 bits, no en esta.
- Requiere Apple Silicon y el stack MLX; no es directamente utilizable en GPUs NVIDIA ni en entornos CUDA sin conversion.
- La licencia Apache-2.0 permite uso comercial, pero la model card indica que NetProjects no esta afiliada a Alibaba Cloud, al equipo Qwen ni a harness-hub; conviene revisar LICENSE y NOTICE del repo.
- LayerFit es una marca registrada de NetProjects; la receta de bits es especifica de este modelo y no se traslada automaticamente a otras arquitecturas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Build 2-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2bit
- Build 2,5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-2.5bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit
- Build 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
