# netprojects/Qwen3.8-27B-LayerFit-MLX-2bit

## Resumen

Qwen3.8-27B-LayerFit-MLX-2bit es una cuantizacion de 2 bits del modelo Qwen/Qwen3.8-27B, publicada por netprojects (Paris Michalas) para ejecucion en Apple Silicon mediante la libreria MLX. El modelo base lo desarrolla el equipo Qwen de Alibaba Cloud; esta version es un trabajo de compresion independiente, no afiliado a Alibaba. Resuelve el problema de ejecutar un modelo de aproximadamente 27.000 millones de parametros en Macs de 16 GB de memoria unificada, un escenario donde una cuantizacion uniforme de 2 bits degrada notablemente la calidad.

La innovacion principal es LayerFit, una busqueda por capas que mide la sensibilidad de cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) a la cuantizacion agresiva y distribuye un presupuesto fijo de bits donde mas ayuda. Segun la model card, frente a un 2-bit uniforme del mismo tamano, LayerFit eleva la coincidencia top-1 con bf16 del 68,2 % al 76,7 %, reduce el error KL un 46 % y pasa de 30/50 a 46/50 en GSM8K-50.

El resultado ocupa 9,1 GB en disco y conserva la ventana de contexto de 262K tokens del modelo base, aunque elimina la torre de vision (build solo texto) y la cabeza MTP. Es relevante ahora porque permite inferencia local de un modelo de clase 27B en hardware de consumo Apple, con formato MLX estandar compatible con mlx-lm y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, con bloques de atencion lineal); cuantizacion mixta por capas LayerFit |
| Parametros totales | 26.895.998.464 (26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | 2 bits con precision mixta por capas (LayerFit); existen builds 2.5, 3, 4, 6 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer de la familia Qwen3.5 que incorpora bloques de atencion lineal ademas de atencion estandar, segun los tags de la model card. Esta version no reentrena el modelo: aplica una cuantizacion post-entrenamiento de 2 bits con asignacion de precision variable por capa. LayerFit mide primero la degradacion de cada subcomponente (MLP de cada capa, atencion, atencion lineal, embeddings y cabeza de salida) a bits bajos y despues reparte un presupuesto fijo de tamano donde mas reduce el error, de modo que el resultado ocupa lo mismo que un build uniforme pero queda mas cerca del modelo original en bf16.

La receta exacta de cuantizacion esta publicada en el fichero `layerfit-recipe.json` del repositorio. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO; esos datos corresponden a la model card original de Qwen. Esta build elimina la cabeza MTP (multi-token prediction) porque a 2 bits ralentizaba la decodificacion, y elimina la torre de vision para ajustarse a 16 GB de memoria.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo texto.
- Razonamiento con modo thinking (la model card mide GSM8K con thinking desactivado y comprueba tool calls con thinking).
- Generacion de codigo, con verificacion de llamadas a herramientas en tareas de coding.
- Soporte de tool calling / function calling (3/3 en coding, 2/2 en thinking segun la model card).
- Capacidades matematicas basicas (GSM8K).
- Contexto largo de hasta 262K tokens.
- Capacidades multilingues: no disponibles como dato explicito, aunque el harness de evaluacion incluye pasajes en ingles y otros idiomas.
- Sin vision: la torre multimodal fue eliminada en esta build.

## Casos de uso

- Asistente local en Mac de 16 GB: el modelo cabe en 9,1 GB y permite conversacion multi-turno con contexto largo sin conexion, usando mlx-lm o LM Studio.
- Generacion de codigo asistida en el portatil: soporta tool calling y puede integrarse en flujos de edicion de codigo locales donde no se quiere enviar codigo a la nube.
- Procesamiento de documentos largos: con 262K tokens de contexto se pueden analizar contratos, informes o bases de codigo extensas en una sola pasada, siempre que el prompt quepa en memoria (la model card mide 11,7 GB de pico con un prompt de 8K tokens).
- Automatizacion de agentes con herramientas: las llamadas a funciones verificadas permiten construir agentes multi-paso que consulten APIs o ejecuten comandos en local.
- Razonamiento matematico y resolucion de problemas: el modo thinking y los resultados en GSM8K lo hacen util para tutoria o verificacion de calculos en entornos educativos.
- Prototipado y evaluacion de modelos: investigadores que quieran comparar el efecto de la cuantizacion por capas pueden usar los distintos builds (2, 2.5, 3, 4 bits) del mismo autor sobre el mismo modelo base.
- Privacidad y cumplimiento: al ejecutarse integramente en local, es adecuado para datos sensibles que no pueden salir del dispositivo.

## Benchmarks y rendimiento

Datos publicados en la model card del autor (harness propio, pesos de lenguaje, 32 pasajes de 512 tokens en ingles, otros idiomas, codigo, tool calls y matematicas, frente a su conversion MLX en bf16; GSM8K-50 con thinking desactivado):

| Metrica | 2-bit uniforme | LayerFit 2-bit |
|---|---|---|
| Coincidencia top-1 con bf16 | 68,2 % | 76,7 % |
| Error KL | baseline | 46 % menor |
| GSM8K-50 | 30/50 | 46/50 |

Metricas de esta build concreta:

| Metrica | Valor |
|---|---|
| Coincidencia top-1 con bf16 (12 prompts) | 84,8 % (KL 0,297) |
| GSM8K-50, thinking off | 42/50 |
| Tool calls (coding / thinking) | 3/3 y 2/2, pass |
| Memoria pico con prompt de 8K tokens | 11,7 GB |
| Decodificacion en M5 Max (indicativa) | 46 tok/s |

No se han publicado en la informacion disponible resultados de benchmarks oficiales de Qwen (MMLU, HumanEval, etc.) para esta build; el autor remite a la model card de Qwen3.8-27B.

## Requisitos de hardware

- Memoria: 9,1 GB en disco; pico de 11,7 GB con prompt de 8K tokens; pensado para Macs de 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series); el autor cita un M5 Max para la medicion de 46 tok/s. No aplica a GPU NVIDIA o AMD en esta build.
- Cabe en GPU de consumo: si, en Macs de 16 GB o mas. Para 16 GB el autor recomienda cerrar aplicaciones y, opcionalmente, ampliar el limite de memoria de GPU con `sudo sysctl iogpu.wired_limit_mb=12800`.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), mlx-vlm (aunque esta build es solo texto) y LM Studio.
- Latencia y throughput: 46 tok/s en decodificacion sobre M5 Max, dato indicativo y no de maquina silenciosa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-LayerFit-MLX-2bit | 26,9 B | 262K | 2 bits mixta (LayerFit) | Apache-2.0 | MLX, Apple Silicon |
| Qwen3.8-27B-LayerFit-MLX-4bit (mismo autor) | 26,9 B | 262K | 4 bits mixta (LayerFit) | Apache-2.0 | MLX, Macs de 32 GB |
| Qwen3.8-27B uniforme 6/8 bits (lmstudio-community / mlx-community) | 26,9 B | 262K | 6 u 8 bits uniforme | Apache-2.0 | MLX, Macs de 48 GB o mas |
| Qwen/Qwen3.8-27B (original) | 26,9 B | 262K | bf16 | Apache-2.0 | Pesos completos, requiere mucha mas memoria |

La comparativa de rendimiento entre estas variantes solo esta disponible en forma de las metricas de la model card (coincidencia top-1, KL y GSM8K-50 frente al 2-bit uniforme). No hay datos de benchmarks estandar para comparar con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 2 bits degrada la calidad respecto al modelo en bf16: la coincidencia top-1 es del 84,8 % en la comprobacion de 12 prompts y del 76,7 % en el harness de 32 pasajes, lo que implica divergencias de tokens en produccion.
- Sin vision: la torre multimodal fue eliminada, por lo que no admite imagenes.
- Sin cabeza MTP: se excluyo por ralentizar la decodificacion a 2 bits.
- Solo Apple Silicon: el formato MLX no es portable a CUDA ni a CPU generica sin conversion.
- Riesgo de alucinacion inherente al modelo base, agravado por el error de cuantizacion; conviene validar salidas en tareas criticas.
- Idiomas soportados no documentados explicitamente en esta build.
- El rendimiento de 46 tok/s es indicativo y depende del hardware y de la carga de la maquina.
- Licencia Apache-2.0 permite uso comercial, pero el autor no esta afiliado a Alibaba Cloud ni al equipo Qwen; LayerFit es una marca registrada de NetProjects.
- En Macs de 16 GB, prompts muy largos pueden agotar la memoria; el autor recomienda limitar el prompt a unos miles de tokens y ajustar el limite de memoria de GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build 2.5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-2.5bit
- Build 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-3bit
- Build 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-4bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Otros modelos del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
