# netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-2bit

## Resumen

Qwen3.8-27B-think-pi-adapted LayerFit MLX 2-bit es una cuantizacion de 2 bits del modelo harness-hub/Qwen3.8-27B-think-pi-adapted, una adaptacion del Qwen3.8-27B de Alibaba orientada al agente de programacion "pi" con el modo de razonamiento (thinking) activado. Lo publica netprojects (Paris Michalas), un tercero no afiliado al editor original, y su proposito es hacer viable un modelo multimodal de 27.300 millones de parametros en Macs de 16 GB de memoria unificada, algo imposible con las cuantizaciones convencionales.

La innovacion central es LayerFit, una busqueda por capa que asigna presupuestos de bits distintos a cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) segun su sensibilidad a la cuantizacion, en lugar de aplicar el mismo numero de bits a toda la red. El resultado ocupa 9,3 GB en disco y conserva la torre de vision en bf16, ademas de incluir la cabeza de prediccion multi-token (MTP) en 4 bits para acelerar la decodificacion.

El modelo es relevante porque demuestra que tecnicas de cuantizacion mixta guiada por sensibilidad permiten ejecutar modelos de casi 30.000 millones de parametros con capacidades de vision, tool calling y razonamiento en hardware de consumo Apple Silicon, usando el formato estandar MLX que cargan mlx-lm, mlx-vlm y LM Studio sin modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5, familia qwen3_5) con atencion lineal, torre de vision y cabeza MTP; cuantizacion mixta LayerFit |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits con receta LayerFit por capa (torre de vision en bf16, cabeza MTP en 4 bits); existen builds 2.5, 3, 4, 6 y 8 bits del mismo autor |
| Idiomas soportados | no disponible (el harness de evaluacion incluye pasajes en ingles, otros idiomas, codigo, tool calls y matematicas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (repo de 9,4 GB; 9,3 GB en disco) |

## Arquitectura y entrenamiento

El modelo base es harness-hub/Qwen3.8-27B-think-pi-adapted, una adaptacion del Qwen3.8-27B de Alibaba para el agente de programacion "pi" con thinking activado. La arquitectura es un transformer de la familia Qwen3.5 que combina bloques de atencion estandar con bloques de atencion lineal, incorpora una torre de vision para entrada image-text-to-text y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa usando el propio modelo como draft.

Sobre esa base, netprojects aplica LayerFit: mide la degradacion de cada componente (MLP, atencion, atencion lineal, embeddings y cabeza de salida) a bajos bits y distribuye el presupuesto de cuantizacion donde mas importa. Segun la model card, la receta de bits se calculo para la base Qwen3.8-27B y se revalido sobre este modelo; el detalle exacto esta en `layerfit-recipe.json`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (etiquetas think) activado en el modelo base.
- Entrada de imagenes (pipeline image-text-to-text) con la misma torre de vision que el build de 4 bits.
- Generacion de codigo y soporte de tool calling / function calling, verificado en la model card (prueba de tool call superada).
- Razonamiento matematico basico: 43/50 en GSM8K-50 con thinking desactivado.
- Decodificacion especulativa mediante la cabeza MTP incluida en 4 bits.
- Capacidades multilingues: no confirmadas de forma explicita; el harness de evaluacion incluye pasajes en varios idiomas.
- Compatibilidad con mlx-lm (texto), mlx-vlm (vision) y LM Studio.

## Casos de uso

- Asistente de programacion local en Mac: el modelo esta adaptado al agente "pi" y soporta tool calling, por lo que puede integrarse en flujos de edicion de codigo, ejecucion de comandos y correccion de errores sin salir del equipo.
- Prototipado de agentes con razonamiento multi-paso: el modo thinking permite cadenas de razonamiento largas en tareas de planificacion, y la cabeza MTP acelera la decodificacion en esas generaciones extensas.
- Analisis de imagenes en local: al conservar la torre de vision en bf16, sirve para describir capturas, diagramas o documentacion tecnica escaneada sin enviar datos a la nube.
- Evaluacion de modelos en hardware de consumo: util para investigadores que quieran medir el impacto de la cuantizacion a 2 bits frente a los builds de 4, 6 y 8 bits del mismo autor con la misma receta.
- Automatizacion de tareas de oficina con contexto multimodal: resumen de documentos con imagenes, extraccion de datos de capturas y generacion de respuestas en un Mac de 16 GB.
- Educacion y experimentacion: permite estudiar en un portatil el comportamiento de un modelo de 27.000 millones de parametros con atencion lineal y MTP, algo inviable con pesos en bf16.

## Benchmarks y rendimiento

Datos publicados en la model card para este build:

| Prueba | Resultado |
|---|---|
| GSM8K-50 (thinking off) | 43/50 |
| Coding 3/3 | superado |
| Tool call | superado |
| Thinking 2/2 | superado |
| Entrada de imagen | verificada en el build de 4 bits (misma torre de vision) |

Comparacion de la receta LayerFit frente a cuantizacion estandar, mismo tamano y mismo harness (solo pesos de lenguaje, frente al build bf16 del modelo base):

| Metodo | Acuerdo top-1 con bf16 | Error (KL) |
|---|---|---|
| 2 bits estandar | 68,1% | 0,6793 |
| LayerFit 2 bits | 76,6% | 0,3679 (46% menor) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K completo) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 9,3 GB de pesos; el autor recomienda que la descarga no supere aproximadamente el 60% de la memoria del equipo, por lo que el objetivo es un Mac de 16 GB.
- GPU recomendadas: Apple Silicon con 16 GB de memoria unificada (build principal); el build de 2,5 bits (11,5 GB) se ofrece como opcion "stretch" para 16 GB.
- Cabe en GPU de consumo: si, en Macs de 16 GB; tambien en Macs de 24, 32 y 48 GB con los builds de 3, 4, 6 y 8 bits respectivamente.
- Despliegue: mlx-vlm (vision y texto), mlx-lm (texto) y LM Studio; formato MLX estandar.
- Ajuste opcional: `sudo sysctl iogpu.wired_limit_mb=12800` para ampliar el limite de memoria de la GPU en el build de 2,5 bits.
- Latencia y throughput: no disponibles; la decodificacion especulativa con la cabeza MTP en 4 bits esta pensada para reducir la latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (LayerFit MLX 2-bit) | 27,3 B | no disponible | 2 bits mixta MLX, 9,3 GB | Apache-2.0 | Hugging Face, mlx-lm/mlx-vlm/LM Studio |
| Qwen3.8-27B-think-pi-adapted (base) | 27,3 B | no disponible | bf16 | Apache-2.0 | Hugging Face |
| Build LayerFit MLX 4-bit del mismo autor | 27,3 B | no disponible | 4 bits mixta, 16,5 GB | Apache-2.0 | Hugging Face |
| Build MLX 6-bit / 8-bit del mismo autor | 27,3 B | no disponible | 6 y 8 bits, tamano no indicado | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2 bits degrada la calidad: el acuerdo top-1 con bf16 es del 76,6%, de modo que aproximadamente una de cada cuatro predicciones difiere del modelo original.
- El harness de evaluacion de LayerFit cubre solo pesos de lenguaje; el rendimiento multimodal a 2 bits no se ha medido de forma independiente en este build.
- El modelo esta adaptado al agente "pi" con thinking activado; su comportamiento fuera de ese flujo puede diferir del Qwen3.8 original.
- La model card no documenta sesgos, tasas de alucinacion ni limitaciones de contexto o idioma; se desconoce el contexto maximo soportado.
- Licencia Apache-2.0 permite uso comercial, pero el autor no esta afiliado al editor del modelo base; conviene revisar LICENSE y NOTICE del repo.
- LayerFit es una marca registrada de NetProjects y la receta de bits es especifica de este modelo; reutilizarla en otros modelos requiere revalidacion.
- El modelo esta pensado para Apple Silicon; no hay builds para CUDA, vLLM, TGI o llama.cpp en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Build LayerFit 2.5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-2.5bit
- Build LayerFit 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-3bit
- Build LayerFit 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-4bit
- Build MLX 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit
- Build MLX 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-8bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Otros modelos del autor: https://huggingface.co/netprojects
- NetProjects: https://netprojects.com
