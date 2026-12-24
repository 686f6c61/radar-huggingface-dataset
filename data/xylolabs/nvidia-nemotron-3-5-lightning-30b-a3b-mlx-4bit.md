# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit

## Resumen

Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit es una cuantizacion en 4 bits para el stack MLX de Apple del modelo NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicado por el usuario Xylolabs (cuenta de terceros, no NVIDIA). El modelo original es un transformer de tipo MoE (`nemotron_h`) con 30B de parametros totales y 3B activos (nomenclatura 30B-A3B), disenado para generacion de texto y conversacion. La cuantizacion esta pensada para ejecutar el modelo en Apple Silicon (MacBook Pro, Mac Studio) mediante `mlx_lm` y `oMLX`, ocupando 20,29 GB en disco.

El problema que resuelve esta variante es el de ejecutar un MoE de 30B en memoria unificada de equipos Mac de 36-64 GB, algo inviable con los pesos BF16 completos. Xylolabs aplica un esquema mixto (4-bit/6-bit/8-bit, affine g=64, con normas, escalas y sesgos en BF16) que mantiene una divergencia KL media de 0,019470 y un 94,25 % de acuerdo top-1 frente a la referencia BF16 en WikiText-2.

Es relevante porque permite probar el modelo Nemotron 3.5 Lightning de NVIDIA en local en hardware Apple sin GPU NVIDIA, si bien hay que tener en cuenta que es una cuantizacion comunitaria, con 692 descargas y 1 like en el momento de la consulta, y una licencia "other" heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_h` (MoE, transformer) segun tags; detalles completos no disponibles |
| Parametros totales | 30B (segun nomenclatura del modelo base, no verificado en la cuantizacion; el recuento de parametros del repo no esta verificado) |
| Parametros activos | 3B (segun nomenclatura A3B; no verificado) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card para esta cuantizacion) |
| Tipos de cuantizacion | 4-bit mix (4-bit/6-bit/8-bit, affine g=64, normas/escalas/sesgos en BF16); disponible tambien variante 8-bit de Xylolabs |
| Idiomas soportados | No disponible |
| Licencia | other (segun metadatos del repo; heredada del modelo base) |
| Formato de pesos | MLX (safetensors, libreria `mlx`, compatible con `mlx_lm` y `oMLX`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con identificador `nemotron_h` en los tags de Hugging Face, con 30B de parametros totales y aproximadamente 3B activos por token. No se proporcionan en la informacion disponible detalles sobre el numero de expertos, top-k, atencion lineal, composicion del dataset de entrenamiento, tokens vistos ni si hubo RLHF/DPO; esos datos corresponderian al modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, cuya model card no esta incluida en esta consulta.

En cuanto a la cuantizacion, Xylolabs aplica un esquema mixto de 4/6/8 bits con grupos affine de tamano 64 y mantiene normas, escalas y sesgos en BF16. La model card menciona soporte de decodificacion especulativa MTP en `oMLX >= 0.8.6rc1` activando `mtp_enabled = true` en los ajustes del modelo. El repo ocupa 20,3 GB (20,29 GB segun la tabla de precision), frente a los 34,98 GB de la variante MLX 8-bit del mismo autor.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y tareas generativas generales: no hay documentacion especifica en la model card, solo la categoria general del modelo base.
- Capacidad de codigo, matematicas o vision: no disponible en la informacion proporcionada.
- Tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles (el campo de idiomas del repo esta vacio).
- Decodificacion especulativa MTP via `oMLX` (no soportada necesariamente en `mlx_lm` puro).
- Ejecucion local en Apple Silicon con memoria unificada de 36 GB o mas.

## Casos de uso

- Asistente local en portatil Mac: ejecutar el modelo con `mlx_lm.generate` o `oMLX` en un MacBook Pro de 36 GB de memoria unificada con ventana de 32K, sin conexion a red ni dependencia de NVIDIA, para chat y redaccion.
- Prototipado offline para desarrolladores: usar la cuantizacion 4-bit (20,29 GB) para iterar prompts y flujos conversacionales en local antes de desplegar el BF16 en servidores con GPU.
- Evaluacion de calidad de cuantizacion: reproducir la comparativa KL/top-1 frente a BF16 en WikiText-2 y texto held-out (0,019470 / 94,25 %) para decidir entre la variante 4-bit y la 8-bit (0,004752 / 97,17 %) segun memoria disponible.
- Generacion y resumen de documentos con contexto largo: la ventana de 32K permite procesar articulos, informes y transcripciones largas en un Mac de 64 GB o un Mac Studio.
- Investigacion sobre MoEs en Apple Silicon: analizar comportamiento de un MoE 30B-A3B cuantizado en distintos grados de precision y con decodificacion especulativa MTP en `oMLX`.
- Integracion en flujos de trabajo con privacidad de datos: al ejecutarse 100 % en local en Mac, se evita el envio de prompts a infraestructura externa, adecuado para datos sensibles en entornos Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos cuantitativos son de fidelidad frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (4/6/8-bit mixto, affine g=64) | 20,29 GB | 0,019470 | 94,25 % | 0,019010 | 94,65 % |
| Xylolabs MLX 8-bit | 34,98 GB | 0,004752 | 97,17 % | 0,005568 | 97,06 % |

## Requisitos de hardware

- Memoria unificada recomendada segun la model card: 36 GB, 48 GB, 64 GB, 128 GB o 256 GB segun el Mac (MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra). Con 36 GB la cuantizacion 4-bit cabe con contexto de 32K.
- Tamano de pesos en disco: 20,29 GB (repo de 20,3 GB). La variante 8-bit requiere 34,98 GB.
- No cabe en Mac con menos de 36 GB de memoria unificada si se quiere el contexto de 32K. En consumer NVIDIA GPU no aplica directamente: es un formato MLX, no GGUF; ejecutarlo en GPU NVIDIA requeriria reconvertir a safetensors estandar o GGUF, algo no documentado en la model card.
- Despliegue: `mlx_lm` (`mlx_lm.generate`), `oMLX` (`omlx serve --model-dir ...`), y descarga con `hf download`. No se documenta vLLM, TGI, llama.cpp ni Ollama para esta variante.
- Latencia y throughput estimados: no disponibles. Como referencia cualitativa, al ser un MoE 30B-A3B solo activa ~3B parametros por token, pero no hay cifras publicadas.
- Decodificacion especulativa MTP soportada en `oMLX >= 0.8.6rc1`, que puede mejorar el rendimiento en Apple Silicon; sin datos numericos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento frente a BF16 | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit | 30B totales / ~3B activos min. | 32K | KL 0,019470, top-1 94,25 % | other | MLX 4-bit |
| Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit | 30B / ~3B | no especificado (2026-12-23. Usar 32K como referencia) | KL 0,004752, top-1 97,17 % | other | MLX 8-bit, 34,98 GB |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B / ~3B | no disponible | referencia | no disponible | BF16 |

No hay en la informacion proporcionada otros modelos comparables fuera de la familia de cuantizaciones de Xylolabs del mismo base model.

## Limitaciones y advertencias

- Es una cuantizacion comunitaria de Xylolabs, no oficial de NVIDIA. No hay garantia de mantenimiento, actualizacion ni republican objetivo del modelo.
- La cuantizacion 4-bit introduce una divergencia medible: KL 0,019470 y ~5,75 % de desacuerdo top-1 frente a BF16. En tareas sensibles a precision (codigo, mates, razonamiento largo) puede degradar mas que en prosa.
- La licencia es "other" heredada del modelo base. No esta detallada en esta pagina; antes de usarlo comercialmente hay que consultar la licencia del modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`.
- Idiomas soportados no documentados. No asumir buen rendimiento en castellano u otros idiomas sin pruebas propias.
- Solo ejecutable con `mlx_lm`/`oMLX` en Apple Silicon; no hay conversion documentada a GGUF ni soporte en vLLM/TGI.
- Contexto limitado a 32K en las configuraciones de hardware recomendadas; en memoria inferior a 36 GB no cabe con ese contexto.
- Riesgo de alucionacion: no hay datos de evaluacion al respecto en la model card. Aplicar validacion en produccion.
- El recuento de parametros del repo aparece sin verificar; el tamano 30B/3B proviene de la nomenclatura del modelo base, no de la cuantizacion.
- MTP especulativo solo en `oMLX >= 0.8.6rc1`; no se documenta en `mlx_lm`.
- Las imagenes y el archivo `BENCHMARKS.md` referenciados no se han podido inspeccionar en esta ficha; las cifras de KL/top-1 provienen de la tabla de la model card.

## Enlaces

- Repositorio HF: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Variante 8-bit: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit
- Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-lightning-30b-a3b-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit/blob/main/BENCHMARKS.md
