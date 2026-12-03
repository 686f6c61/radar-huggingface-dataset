# netprojects/Arete-27B-LayerFit-MLX-2.5bit

## Resumen

Arete-27B-LayerFit-MLX-2.5bit es una cuantizacion de 2,5 bits del modelo NousResearch/Arete-27B, un fine-tune de Qwen3.8-27B publicado por Nous Research. La version la distribuye netprojects (Paris Michalas) y esta optimizada especificamente para Apple Silicon mediante MLX, el framework de inferencia de Apple para sus chips M-series. El objetivo es claro: meter un modelo de aproximadamente 27.800 millones de parametros en Macs de 16 GB de memoria unificada, un escenario en el que una cuantizacion estandar de 4 bits (unos 16,5 GB) no cabria.

La innovacion principal es LayerFit, una tecnica de cuantizacion de precision mixta por capas que, en lugar de asignar el mismo numero de bits a todas las capas, mide la sensibilidad de cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) y reparte el presupuesto de bits donde mas ayuda. Segun la model card, con el mismo tamano que una cuantizacion estandar de 2,5 bits, LayerFit eleva la coincidencia top-1 con el modelo bf16 del 76,2% al 83,6% y reduce el error KL un 55%.

El modelo conserva la torre de vision en bf16 (es multimodal image-text-to-text) e incluye la cabeza de prediccion multi-token (MTP) de Qwen3.8-27B cuantizada a 4 bits para acelerar la decodificacion. El repo ocupa 11,5 GB en disco. Es relevante ahora porque demuestra que tecnicas de cuantizacion consciente de la estructura permiten llevar modelos de clase 27B a hardware consumer de gama media-alta con perdida de calidad acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5/Qwen3.8) con atencion lineal y cabeza MTP; cuantizacion MLX de precision mixta por capas |
| Parametros totales | 27.781.427.952 (aprox. 27,8 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,5 bits LayerFit (precision mixta por capas); torre de vision en bf16; cabeza MTP en 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (compatible con mlx-lm, mlx-vlm y LM Studio) |

## Arquitectura y entrenamiento

El modelo base es NousResearch/Arete-27B, descrito en la model card como un fine-tune de Qwen3.8-27B. La arquitectura subyacente es un transformer de la familia Qwen3.5 con atencion lineal en algunos bloques (la model card menciona explicitamente bloques de atencion y de atencion lineal), una torre de vision para entrada de imagenes y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa con el propio modelo como borrador. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

El trabajo de netprojects no es un reentrenamiento, sino una cuantizacion. LayerFit realiza una busqueda por capa: mide cuanto degrada cada bloque la salida del modelo a baja precision y asigna mas bits a los bloques sensibles y menos a los robustos, manteniendo el presupuesto total de tamano. La receta de bits es la encontrada para la base Qwen3.8-27B y revalidada sobre Arete-27B, y se publica en `layerfit-recipe.json`. La torre de vision se mantiene en bf16 para no degradar la entrada de imagen, y la cabeza MTP se cuantiza a 4 bits para conservar la aceleracion de decodificacion.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento (thinking mode) activable o desactivable; la model card reporta pruebas de thinking superadas.
- Generacion de codigo, con prueba de coding 3/3 superada.
- Matematicas: GSM8K con thinking desactivado reporta 48/50.
- Vision: entrada de imagenes (pipeline image-text-to-text) con la misma torre de vision que la build de 4 bits.
- Tool calling / function calling: la prueba de tool call pasa; el harness de evaluacion incluye pasajes de tool calls.
- Decodificacion especulativa mediante la cabeza MTP incluida, que acelera la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el harness de evaluacion menciona pasajes en otros idiomas, pero sin detalle).

## Casos de uso

- Asistente local en un Mac de 16 GB: el modelo cabe en memoria unificada (11,5 GB en disco) y permite conversaciones multi-turno con vision integrada sin conexion a la nube, adecuado para entornos con requisitos de privacidad.
- Prototipado de agentes con tool calling en Apple Silicon: la prueba de tool call superada y la cabeza MTP permiten construir agentes multi-paso que invocan funciones y responden mas rapido gracias a la decodificacion especulativa.
- Analisis de documentos con imagenes: al conservar la torre de vision en bf16, sirve para describir capturas, diagramas o fotos junto a texto, util en herramientas de accesibilidad o extraccion de informacion.
- Generacion de codigo en local para desarrolladores con Mac: la prueba de coding 3/3 y el soporte de mlx-lm permiten integrarlo en editores o scripts de automatizacion sin GPU dedicada.
- Razonamiento matematico asistido: el resultado de 48/50 en GSM8K-50 con thinking desactivado lo hace util para tutoria o resolucion de problemas paso a paso en local.
- Evaluacion e investigacion de cuantizacion: el repo incluye la receta LayerFit y metricas de fidelidad (top-1 y KL), lo que lo convierte en material de referencia para estudiar precision mixta por capas.
- Despliegue en LM Studio: al ser formato MLX estandar, se puede cargar en LM Studio para uso de escritorio sin escribir codigo.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| GSM8K-50, thinking off | 48/50 |
| Coding | 3/3 |
| Tool call | pass |
| Thinking | 2/2 |
| Coincidencia top-1 con bf16 (LayerFit 2,5 bits) | 83,6% |
| Coincidencia top-1 con bf16 (2,5 bits estandar) | 76,2% |
| Error KL (LayerFit 2,5 bits) | 0,1674 |
| Error KL (2,5 bits estandar) | 0,3758 (55% mayor) |

Las metricas de fidelidad proceden del harness propio de netprojects, comparando solo pesos de lenguaje contra su build bf16 de NousResearch/Arete-27B, con pasajes en ingles, otros idiomas, codigo, tool calls y matematicas. Para los resultados de benchmarks del editor, la model card remite a la tarjeta de NousResearch/Arete-27B.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 11,5 GB de pesos; la model card indica que el build esta pensado para Macs de 16 GB, dejando margen para macOS y prompts largos (el download es como maximo el 60% de la memoria).
- GPU recomendadas: Apple Silicon M-series con 16 GB o mas de memoria unificada. Para el modo stretch en 16 GB se sugiere `sudo sysctl iogpu.wired_limit_mb=12800`.
- Cabe en consumer GPU: si, en Macs de 16 GB (modo stretch) y con holgura en 24 GB o mas. No esta pensado para GPUs NVIDIA/AMD; el formato es MLX.
- Opciones de despliegue: mlx-vlm (imagen y texto), mlx-lm (texto), LM Studio. No compatible con vLLM, llama.cpp ni TGI por el formato MLX.
- Latencia y throughput: no disponibles de forma numerica; la cabeza MTP a 4 bits esta incluida para acelerar la decodificacion mediante decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-LayerFit-MLX-2.5bit | 27,8B | no disponible | 2,5 bits LayerFit | Apache-2.0 | MLX, Apple Silicon |
| Arete-27B-LayerFit-MLX-4bit (mismo autor) | 27,8B | no disponible | 4 bits | Apache-2.0 | MLX, 16,5 GB, Mac 32 GB |
| Arete-27B-MTP-MLX-6bit / 8bit (mismo autor) | 27,8B | no disponible | 6/8 bits | Apache-2.0 | MLX, Mac 48 GB o mas |
| NousResearch/Arete-27B (base) | 27,8B | no disponible | bf16 | Apache-2.0 | pesos completos, referencia |

La comparativa natural es con las otras builds del mismo autor, ya que comparten base y solo cambian el presupuesto de bits y el publico objetivo de memoria. No se dispone de datos de benchmarks frente a modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bits implica perdida de calidad: la coincidencia top-1 con bf16 es del 83,6%, no del 100%, y el error KL es de 0,1674.
- El modo stretch en 16 GB exige cerrar otras aplicaciones y limitar los prompts a unos pocos miles de tokens; no es un escenario de produccion estable.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a CPU generica sin conversion.
- No se detallan sesgos conocidos, idiomas soportados ni longitud de contexto en la informacion disponible; conviene consultar la tarjeta del modelo base.
- Riesgo de alucinacion inherente a modelos de lenguaje, agravado por la cuantizacion agresiva.
- Licencia Apache-2.0 permite uso comercial, pero la model card incluye un NOTICE y aclara que netprojects no esta afiliado al editor de NousResearch/Arete-27B; LayerFit es marca registrada de NetProjects.
- La torre de vision se valido en la build de 4 bits, no de forma independiente en esta build de 2,5 bits.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Build 2-bit: https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-2bit
- Build 3-bit: https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-3bit
- Build 4-bit: https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-4bit
- Build 6-bit: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-8bit
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
