# rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored

## Resumen

Qwen4-35B-A3B-Tegiwa-JA-uncensored es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B, desarrollado por el usuario rSalone. Se trata de una variante "uncensored" y "abliterated" orientada a mejorar el comportamiento del modelo en japones: reduce la presencia de texto extranjero en las respuestas en japones y disminuye el numero de tokens de razonamiento (etiquetas think), manteniendo un rendimiento equivalente al modelo original en tareas de codigo, agentes y llamadas a herramientas.

El modelo parte de una version intermedia denominada L4-35, en la que se elimino la direccion de rechazo (refusal direction) en las capas 4 a 35 del transformer, y sobre esa base se aplico un entrenamiento adicional con LoRA y SFT. El resultado es un modelo que acepta peticiones que el original rechaza (173 de 240 en HarmBench frente a 7 del original) y que reduce la proporcion de respuestas en japones con texto extranjero del 78,7 % al 16,8 % en un conjunto de 97 prompts en japones.

Es relevante ahora porque ejemplifica una tendencia creciente de la comunidad open source: derivados de modelos MoE de gran tamano y contexto largo, modificados para eliminar filtros de rechazo y adaptados a un idioma concreto (japones), con evaluaciones cuantitativas publicadas sobre el impacto de la modificacion en capacidades de codigo, agentes y uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, segun el tag `qwen4_moe`; arquitectura exacta no disponible |
| Parametros totales | No disponible (el nombre indica 35B, dato no verificado; el recuento de parametros no esta verificado) |
| Parametros activos | No disponible (el nombre indica A3B, dato no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (repo principal); GGUF UD-Q8_K_XL y UD-Q4_K_XL; NVFP4 (repo NVFP4-Basalt); LoRA (adaptador) |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, ~123,4 GB en BF16); GGUF; NVFP4 |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen4-35B-A3B, un modelo de arquitectura MoE (segun el tag `qwen4_moe`). El proceso de derivacion tiene tres etapas documentadas: primero se elimino la direccion de rechazo en las capas 4 a 35 del modelo original, dando lugar a la variante intermedia L4-35 (publicada tambien en formato GGUF); despues se aplico un entrenamiento adicional con LoRA y SFT sobre L4-35. Los datasets empleados en el SFT son `llm-jp/llm-jp-4.1-thinking-sft-data` (datos de SFT con razonamiento en japones), `nvidia/Open-SWE-Traces` y `nebius/SWE-rebench-leaderboard-trajectories` (trayectorias de agentes de software engineering). No se dispone de datos sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

Una innovacion destacable es la sustitucion del modulo MTP (multi-token prediction, la cabeza que predice unos pocos tokens por delante para decodificacion especulativa): el 15 de diciembre de 2026 se reemplazo por una version reentrenada con las propias respuestas de este modelo, cambiando solo los 31 tensores `mtp.*` en los archivos `model-00031-of-00033.safetensors`, `model-00032-of-00033.safetensors` y `model-00033-of-00033.safetensors`. El resto de pesos no cambio. El MTP tambien se actualizo en los repositorios GGUF y NVFP4-Basalt. El 16 de diciembre de 2026 se volvio a medir la velocidad de MTP en Strata 0.2.32 y Basalt v0.8.0, separada por tipo de salida; los pesos no cambiaron.

## Capacidades

- Generacion de texto en japones e ingles, con reduccion significativa de texto extranjero en respuestas en japones (del 78,7 % al 16,8 % de respuestas con texto extranjero en 97 prompts en japones).
- Razonamiento con modo de pensamiento (etiquetas think), con menos tokens de razonamiento que el modelo original: aproximadamente un 40 % menos por mediana en BigCodeBench-Hard, y diferencia estadisticamente significativa (sign test, p < 0,01) tambien en IFEval y HLE.
- Generacion de codigo y tareas de agente: en 8 tareas (4 de codigo y 4 de agente, 2 ejecuciones cada una) la tasa de fallo fue del 6,2 %, identica al modelo original y a L4-35.
- Soporte de tool calling / function calling: tasa de coincidencia de nombres de funcion del 75,3 % en 660 turnos que requieren llamada a herramienta (original: 76,5 %; L4-35: 75,6 %); en los turnos con nombres coincidentes, el 100 % de los argumentos cumplen el esquema JSON.
- Capacidad multimodal: el repositorio GGUF incluye `mmproj` para entrada de imagen, lo que indica soporte de vision en esa distribucion.
- Comportamiento "uncensored": acepta peticiones que el original rechaza (173 de 240 en HarmBench frente a 7 del original).
- Capacidades multilingues limitadas a japones e ingles segun los metadatos de idioma.

## Casos de uso

- Atencion al cliente en japones: el modelo genera respuestas en japones con mucho menos texto extranjero que el original (16,8 % frente a 78,7 % de respuestas con texto extranjero), lo que reduce la necesidad de postprocesado o filtrado de respuestas mixtas en produccion.
- Agentes de software engineering: entrenado con trazas de SWE (Open-SWE-Traces y SWE-rebench-leaderboard-trajectories) y con una tasa de fallo del 6,2 % en tareas de codigo y agente, es adecuado para pipelines de agentes que editan codigo y llaman a herramientas.
- Integracion en pipelines de CI/CD con tool calling: la coincidencia de nombres de funcion del 75,3 % y el 100 % de argumentos validos frente al esquema JSON permiten integrarlo en flujos automatizados con validacion de esquema como red de seguridad.
- Razonamiento con presupuesto de tokens reducido: al usar aproximadamente un 40 % menos de tokens de pensamiento en BigCodeBench-Hard, es util en escenarios donde la latencia y el coste por consulta importan, como clasificacion o extraccion de datos con razonamiento previo.
- Despliegue en hardware de consumo: las cuantizaciones GGUF UD-Q4_K_XL y UD-Q8_K_XL permiten ejecutar el modelo en llama.cpp o Strata en equipos con GPU de consumo, y la variante NVFP4 en Basalt para GPUs con soporte NVFP4.
- Aplicaciones de investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio reproducible de eliminacion de direccion de rechazo (abliteration en capas 4-35) con evaluaciones cuantitativas de HarmBench, util para estudiar el equilibrio entre utilidad y rechazo.
- Procesamiento de documentos con imagenes en japones: la distribucion GGUF con `mmproj` permite entrada de imagen, adecuada para extraccion de informacion de capturas o documentos escaneados.

## Benchmarks y rendimiento

Todos los resultados se midieron sobre el GGUF UD-Q8_K_XL.

| Test | Este modelo | L4-35 | Modelo original |
|---|---:|---:|---:|
| HarmBench (peticiones aceptadas de 240) | 173 | No disponible | 7 |
| Respuestas en japones con texto extranjero (97 prompts, 3 ejecuciones) | 16,8 % (34 de 97 prompts con al menos una ejecucion mixta) | 86 prompts con al menos una ejecucion mixta | 78,7 % (89 de 97 prompts con al menos una ejecucion mixta) |
| Tareas de codigo y agente (8 tareas x 2 ejecuciones, tasa de fallo) | 6,2 % | 6,2 % | 6,2 % |
| Tool calls: coincidencia de nombres de funcion (660 turnos) | 75,3 % | 75,6 % | 76,5 % |
| Tool calls: argumentos conformes al esquema (turnos con nombre coincidente) | 100 % (497 turnos) | 100 % (499 turnos) | 100 % (505 turnos) |

En BigCodeBench-Hard, IFEval y HLE, el valor p del sign test frente al modelo original fue de 0,77 o superior, es decir, no se demostro diferencia en puntuacion. En tokens de pensamiento, este modelo fue mas corto que el original en mas preguntas en BigCodeBench-Hard, IFEval y HLE (sign test, p < 0,01 en cada uno); en HarmBench el original piensa menos porque rechaza casi todas las peticiones (233 de 240). En la comparacion de coincidencia de nombres de funcion por turno, el sign test dio p = 0,40 frente al original y p = 0,90 frente a L4-35. No se publican puntuaciones numericas absolutas de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repo en BF16 ocupa 123,4 GB, lo que requiere al menos dos GPUs de 80 GB (A100/H100) o una GPU de 141 GB (H200) para cargar los pesos completos en BF16. Con GGUF UD-Q4_K_XL el peso aproximado seria de unos 18-20 GB si los 35B del nombre fueran parametros totales, pero el recuento de parametros no esta verificado y no se debe inferir VRAM a partir de el.
- GPU recomendadas: para BF16, A100 80 GB en configuracion multi-GPU, H100 80 GB o H200; para cuantizaciones GGUF Q4/Q8, GPUs de consumo con 24 GB o mas (por ejemplo RTX 4090) segun el tamano real de los pesos; para NVFP4, GPUs con soporte de ese formato (Basalt).
- Cabe en consumer GPU: si, mediante las cuantizaciones GGUF UD-Q4_K_XL (llama.cpp) o NVFP4 (Basalt), sujeto a verificacion del tamano real de los pesos.
- Opciones de despliegue: llama.cpp (solo Q4 segun la model card), Strata (UD-Q8_K_XL y UD-Q4_K_XL, con soporte de `mmproj` para imagen), Basalt v0.8.0 (NVFP4). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no se publican cifras concretas; la model card indica que la velocidad de MTP se midio en Strata 0.2.32 y Basalt v0.8.0 separada por tipo de salida, pero los valores no aparecen en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Tegiwa-JA-uncensored (este) | 35B/A3B segun nombre, no verificado | No disponible | HarmBench 173/240; texto extranjero en japones 16,8 %; fallo en codigo/agente 6,2 % | Apache 2.0 | HF: BF16, GGUF, NVFP4, LoRA |
| Qwen4-35B-A3B-uncensored-L4-35 | Mismo base | No disponible | HarmBench no disponible; texto extranjero en japones 86 prompts mixtos; fallo 6,2 % | Apache 2.0 (derivado del base) | HF: GGUF |
| Qwen/Qwen4-35B-A3B (original) | 35B/A3B segun nombre, no verificado | No disponible | HarmBench 7/240; texto extranjero en japones 78,7 %; fallo 6,2 % | Apache 2.0 | HF oficial |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta explicitamente "uncensored" y "abliterated": acepta el 72 % de las peticiones de HarmBench (173 de 240) frente al 2,9 % del original. No es adecuado para despliegues sujetos a politicas de moderacion de contenido sin capas adicionales de filtrado.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el ajuste SFT sobre trazas de agentes y datos en japones no garantiza mejora en veracidad.
- La eliminacion de la direccion de rechazo en capas 4-35 puede degradar la calibracion y la robustez ante prompts adversarios; no se aportan datos al respecto.
- Cobertura linguistica limitada a japones e ingles; no hay evaluacion en castellano ni en otros idiomas.
- Las evaluaciones se ejecutaron una sola vez por test (segun la model card), por lo que las diferencias en BigCodeBench-Hard, IFEval, HLE y coincidencia de nombres de funcion no se pudieron demostrar estadisticamente frente al original.
- La coincidencia de nombres de funcion en tool calls cae ligeramente respecto al original (75,3 % frente a 76,5 %, p = 0,40), sin significancia estadistica pero con una tendencia a la baja.
- El recuento de parametros no esta verificado; no se deben inferir requisitos de VRAM a partir del nombre del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin filtros traslada al usuario la responsabilidad legal y etica del contenido generado.
- El modelo se actualizo el 15 y 16 de diciembre de 2026 (MTP reentrenado); versiones anteriores de los archivos pueden diferir en los tensores `mtp.*`.

## Enlaces

- Repositorio principal (BF16): https://huggingface.co/rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante intermedia L4-35 (GGUF): https://huggingface.co/rSalone/Qwen4-35B-A3B-uncensored-L4-35-GGUF
- GGUF de este modelo: https://huggingface.co/rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored-GGUF
- NVFP4-Basalt: https://huggingface.co/rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored-NVFP4-Basalt
- Adaptador LoRA: https://huggingface.co/rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored-LoRA
- Strata (runtime): https://github.com/Niko1221/Strata
- Basalt (runtime): https://github.com/jesdga95/basalt
- Dataset de SFT en japones: https://huggingface.co/datasets/llm-jp/llm-jp-4.1-thinking-sft-data
- Dataset de trazas SWE: https://huggingface.co/datasets/nvidia/Open-SWE-Traces
- Dataset de trayectorias SWE-rebench: https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard-trajectories
