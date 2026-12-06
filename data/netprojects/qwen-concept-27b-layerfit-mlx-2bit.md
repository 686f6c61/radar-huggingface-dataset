# netprojects/Qwen-Concept-27B-LayerFit-MLX-2bit

## Resumen

Qwen-Concept-27B-LayerFit-MLX-2bit es una cuantizacion de 2 bits del modelo ConceptCountry/qwen-concept-27b, un Qwen3.8-27B editado en pesos que razona con menos tokens. La publica netprojects (Paris Michalas) para Apple Silicon, empleando una tecnica propia denominada LayerFit, que asigna presupuesto de bits de forma no uniforme por capa en lugar de aplicar la misma precision a toda la red.

El resultado ocupa 9,1 GB en disco y esta pensado para Macs de 16 GB de memoria unificada, manteniendo la torre de vision en bf16 y el formato estandar MLX, de modo que carga con mlx-lm, mlx-vlm y LM Studio sin modificaciones. Frente a una cuantizacion estandar de 2 bits del mismo tamano, el autor reporta una mejora de la concordancia top-1 con el modelo bf16 del 68,1 % al 76,7 % y una reduccion del 46 % en la divergencia KL (0,3651 frente a 0,6796).

La relevancia actual es practica: permite ejecutar un modelo multimodal de ~27.000 millones de parametros en hardware de consumo Apple con licencia Apache-2.0, a costa de una perdida de calidad apreciable respecto al original. Es una build de conveniencia para prototipado local, no un sustituto del modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (familia Qwen3.5, tag `qwen3_5`), con torre de vision y bloques de atencion linear; pesos cuantizados por capa (LayerFit) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 2 bits con receta LayerFit por capa (mezcla de precision); torre de vision en bf16; existen builds 2.5, 3, 4, 6 y 8 bits del mismo autor |
| Idiomas soportados | No disponibles (la model card menciona pasajes de prueba en ingles, otros idiomas, codigo, tool calls y matematicas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx`, `mlx-vlm`, `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base es un Qwen3.8-27B de ConceptCountry con edicion de pesos orientada a reducir el numero de tokens de razonamiento. La arquitectura es un transformer denso con atencion estandar y bloques de atencion linear, mas una torre de vision para entrada image-text-to-text. Esta build no incluye la cabeza MTP (multi-token prediction), que segun el autor no aportaba velocidad en sus pruebas.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF o DPO en el modelo base. La innovacion tecnica de esta build es LayerFit: se mide la sensibilidad de cada bloque (MLP, atencion, atencion linear, embeddings y cabeza de salida) a baja precision y se distribuye el mismo presupuesto de bits donde mas ayuda. La receta concreta esta en `layerfit-recipe.json` del repositorio. El harness de evaluacion del autor usa solo pesos de lenguaje contra su build bf16 del modelo base, con pasajes en ingles, otros idiomas, codigo, tool calls y matematicas.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Razonamiento matematico (GSM8K-50 con thinking desactivado: 45/50 segun el autor).
- Generacion de codigo (3/3 en la prueba de coding del autor).
- Tool calling / function calling (prueba superada segun la model card).
- Modo thinking, con etiquetas think, evaluado 2/2 por el autor.
- Entrada de imagen (image-text-to-text) mediante torre de vision en bf16, la misma que la build de 4 bits.
- Capacidades multilingues: la model card cita pruebas con pasajes en varios idiomas, pero no se detalla la lista de idiomas soportados.

## Casos de uso

- Prototipado local en Mac de 16 GB: cargar el modelo con mlx-vlm o LM Studio para validar prompts, flujos de vision y tool calling antes de migrar a una build de mayor precision o a infraestructura GPU.
- Asistente de codigo en el portatil: con tool calling funcional y 3/3 en la prueba de coding, sirve para autocompletado, explicacion de funciones y generacion de tests en un entorno sin GPU dedicada.
- Descripcion y extraccion de informacion de imagenes: la torre de vision en bf16 permite tareas de image-text-to-text como captioning, lectura de capturas o clasificacion visual en local.
- Razonamiento matematico asistido: con thinking activado y 45/50 en GSM8K-50, util para resolver problemas de nivel escolar y verificar calculos paso a paso.
- Automatizacion de agentes ligeros: el soporte de tool calling y razonamiento multi-paso permite encadenar llamadas a APIs en scripts locales, aceptando la perdida de fiabilidad del 2 bits.
- Evaluacion comparativa de cuantizaciones: como referencia para medir el impacto de LayerFit frente a la cuantizacion estandar de 2 bits con el mismo presupuesto de memoria.
- Demos y docencia: ejecutar un modelo multimodal de ~27 B en un portatil para clases o demostraciones sin depender de servicios en la nube.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (no del modelo base):

| Prueba | Resultado |
|---|---|
| Concordancia top-1 con bf16 (2 bits estandar) | 68,1 % |
| Concordancia top-1 con bf16 (LayerFit 2 bits) | 76,7 % |
| Divergencia KL (2 bits estandar) | 0,6796 |
| Divergencia KL (LayerFit 2 bits) | 0,3651 (46 % menor) |
| GSM8K-50, thinking off | 45/50 |
| Coding | 3/3 |
| Tool call | Pass |
| Thinking | 2/2 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni otros benchmarks estandar del modelo base ni de esta build.

## Requisitos de hardware

- VRAM/memoria unificada: 9,1 GB de pesos; el autor recomienda Macs de 16 GB dejando margen para macOS y prompts largos (la descarga es como maximo ~60 % de la memoria).
- GPU: exclusivamente Apple Silicon (MLX). No es compatible con CUDA ni con GPUs NVIDIA/AMD.
- Consumer GPU: si, en Macs de 16 GB o mas. En modo stretch en 16 GB se sugiere `sudo sysctl iogpu.wired_limit_mb=12800` y mantener prompts de pocos miles de tokens.
- Despliegue: mlx-vlm (`python -m mlx_vlm.generate`), mlx-lm (`mlx_lm.generate`) y LM Studio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Concept-27B-LayerFit-MLX-2bit | ~26,9 B | no disponible | 2 bits LayerFit, 9,1 GB | Apache-2.0 | MLX, Apple Silicon |
| Qwen-Concept-27B-LayerFit-MLX-4bit (mismo autor) | ~26,9 B | no disponible | 4 bits, 16,5 GB | Apache-2.0 | MLX, Macs de 32 GB |
| Qwen-Concept-27B-MLX-8bit (mismo autor) | ~26,9 B | no disponible | 8 bits | Apache-2.0 | MLX, Macs de 48 GB o mas |
| ConceptCountry/qwen-concept-27b (base) | ~26,9 B | no disponible | bf16 | Apache-2.0 | Pesos originales |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2 bits degrada la calidad: solo el 76,7 % de concordancia top-1 con el modelo bf16 en las pruebas del autor, con divergencia KL de 0,3651.
- Riesgo de alucinacion elevado en tareas de conocimiento factual y en cadenas de razonamiento largas por la perdida de precision.
- En Macs de 16 GB el margen de memoria es ajustado; prompts largos o contexto extenso pueden provocar swap o fallos.
- No incluye la cabeza MTP, por lo que no se beneficia de decodificacion multi-token.
- Sin datos publicados sobre sesgos, composicion del dataset ni idiomas soportados del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el autor no esta afiliado al publicador del modelo base; conviene revisar LICENSE y NOTICE del repositorio.
- LayerFit es una marca registrada de NetProjects; la receta de cuantizacion es especifica de esta build.
- Solo funciona en Apple Silicon; no es portable a CUDA, ROCm ni CPUs convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen-Concept-27B-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/ConceptCountry/qwen-concept-27b
- Build 2.5 bits: https://huggingface.co/netprojects/Qwen-Concept-27B-LayerFit-MLX-2.5bit
- Build 3 bits: https://huggingface.co/netprojects/Qwen-Concept-27B-LayerFit-MLX-3bit
- Build 4 bits: https://huggingface.co/netprojects/Qwen-Concept-27B-LayerFit-MLX-4bit
- Build 6 bits: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-6bit
- Build 8 bits: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-8bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
