# primitive-ai/Hy4-flash-NVFP4A16

## Resumen

Hy4-flash-NVFP4A16 es una cuantizacion de 4 bits de los expertos enrutados del modelo multimodal Hy4-flash de Tencent, publicada por primitive-ai. El modelo base es un transformer MoE de 220B parametros totales (unos 12B activos) con 42 capas, de las cuales 41 son MoE con 512 expertos enrutados y top-16, mas tablas Engram de n-gramas de 63,5B parametros, un codificador de vision y un drafter especulativo DFly. Esta build reduce el peso en disco de 440,5 GB (BF16) y 287,1 GB (FP8) a 222,1 GB, manteniendo las activaciones en BF16.

La relevancia de esta publicacion es doble: por un lado, comprime los expertos enrutados a NVFP4 (E2M1 con escala E4M3 por cada 16 valores y escala global FP32), lo que permite servir el modelo en dos RTX PRO 6000 Blackwell de 96 GB con 47,7 GiB de pesos por tarjeta; por otro, incluye un parche (`vllm_sm120/`) que hace funcionar la imagen oficial de vLLM en compute capability 12, donde falla por defecto al requerir Flash MLA GPUs Hopper o Blackwell de centro de datos. El modelo conserva las capacidades multimodales y de razonamiento del original, con soporte de tool calling y modo thinking configurable.

Se trata de una build orientada a despliegue en hardware Blackwell de consumo profesional (sm_120), con licencia Tencent Hy y pipeline image-text-to-text. El rendimiento medido alcanza 72-82 tok/s en un solo stream y 652-743 tok/s con concurrencia 32 usando especulacion DFly, frente a 69,7 y 562 del release FP8 de Tencent en las mismas tarjetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA dispersa (FlashInfer SM120), 42 capas (1 densa, 41 MoE con 512 expertos enrutados, top-16), tablas Engram de n-gramas, codificador de vision y drafter especulativo DFly |
| Parametros totales | 145.961.689.510 (segun safetensors); la model card describe el base como 220B, incluyendo 63,5B de tablas Engram |
| Parametros activos | Aproximadamente 12B (segun la model card del base) |
| Longitud de contexto | 32.768 tokens en la configuracion de servicio medida (`--max-model-len 32768`); el modelo base soporta ventanas mayores, valor exacto no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 en expertos enrutados (E2M1, escala E4M3 por 16 valores, escala global FP32); FP8 128x128 en o_proj, q_b_proj, linear_gate y capas FP8 del drafter DFly; resto en BF16 |
| Idiomas soportados | No disponible |
| Licencia | tencent-hy-license (license: other) |
| Formato de pesos | safetensors con compressed-tensors, para vLLM |

## Arquitectura y entrenamiento

El modelo base Hy4-flash es un transformer con mezcla de expertos: 42 capas en total, una densa y 41 MoE con 512 expertos enrutados y activacion top-16, lo que da unos 12B parametros activos sobre 220B totales. Incorpora ademas tablas Engram de n-gramas de 63,5B parametros, que vLLM mantiene en memoria host fijada (unos 127 GB de RAM adicionales a las GPU), un codificador de vision para entrada de imagen y video, y un drafter DFly para decodificacion especulativa. La atencion usa MLA dispersa con kernels FlashInfer SM120 y cache KV en formato `fp8_ds_mla` en compute capability 12.

Esta build concreta no reentrena el modelo: cuantiza a NVFP4 los pesos de los 512 expertos enrutados de cada capa MoE, mantiene en FP8 de bloques 128x128 tres proyecciones de atencion y las capas FP8 del drafter, y copia sin cambios desde el release FP8 de Tencent el resto de pesos en BF16, incluidas las tablas Engram, el codificador de vision y las demas capas del drafter. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni las etapas de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable mediante `reasoning_effort` en `chat_template_kwargs` (`"high"` por defecto o `"no_think"`).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text); la configuracion medida limita a una imagen por prompt y desactiva video.
- Tool calling y function calling, con parser `hy_v4` y `--enable-auto-tool-choice` en vLLM.
- Razonamiento multi-paso y uso como agente, apoyado en el modo thinking y en la ventana de contexto de 32.768 tokens de la configuracion medida.
- Decodificacion especulativa DFly con 5 tokens de borrador, que acelera la generacion en el hardware objetivo.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con imagenes adjuntas (capturas, fotos de producto) y contexto de hasta 32.768 tokens, con modo `no_think` para respuestas rapidas y thinking para casos complejos.
- Agentes con tool calling en produccion: integrado en vLLM con el parser `hy_v4`, puede orquestar llamadas a APIs y flujos multi-paso en pipelines internos, aprovechando la concurrencia de 652-743 tok/s a 32 peticiones.
- Analisis de documentos con imagen: extraccion y razonamiento sobre capturas, diagramas o formularios, combinando el codificador de vision con la ventana de contexto larga.
- Asistente de codigo y matematicas: el modo thinking permite cadenas de razonamiento extensas (presupuesto de 16.384 tokens en las pruebas de conocimiento) para tareas de resolucion de problemas.
- Despliegue on-premise en hardware Blackwell de gama profesional: dos RTX PRO 6000 de 96 GB bastan para servir el modelo con 47,7 GiB de pesos por tarjeta y 36,0 GiB por tarjeta para cache KV sin especulacion.
- Evaluacion y benchmarking de modelos cuantizados: la build sirve como referencia para comparar precision y throughput frente al release FP8 en el mismo hardware (91,7 en conocimiento en ambos).
- Sustitucion de despliegues FP8 con restricciones de memoria: al liberar espacio de pesos, permite ventanas de contexto mayores o mas secuencias concurrentes en el mismo par de GPU.

## Benchmarks y rendimiento

Datos medidos por el autor en dos RTX PRO 6000 Blackwell (96 GB, sm_120) a TP2 con especulacion DFly de 5 tokens, salvo donde se indique. La metrica de conocimiento es un subconjunto de 60 items de una suite de 1.170, con thinking activo, presupuesto de 16.384 tokens y concurrencia 32.

| Build | Formato | Tamano | Pesos por GPU | Conocimiento (60 items) | tok/s @1 | tok/s @32 |
|---|---|---|---|---|---|---|
| Hy4-flash-FP8 (Tencent) + `vllm_sm120/` | FP8 128x128, Engram BF16 | 287,1 GB | 80,5 GiB | 91,7 | 69,7 | 562 |
| Esta build, sin especulacion | NVFP4 W4A16 expertos, FP8 en proyecciones, resto BF16 | 222,1 GB | 47,7 GiB | no medido | 39,6 | 549 |
| Esta build | NVFP4 W4A16 expertos, FP8 en proyecciones, resto BF16 | 222,1 GB | 47,7 GiB | 91,7 | 72-82 | 652-743 |

Ambas builds obtuvieron la misma puntuacion en cada uno de los 9 benchmarks del subconjunto (55 de 60 correctos). No se midieron tool calls ni entrada de imagen para esta build. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM: los pesos ocupan 95,4 GiB en total; a TP2 son 47,7 GiB por tarjeta. Con `--gpu-memory-utilization 0.92` y sin especulacion quedan 36,0 GiB por tarjeta para cache KV.
- No cabe en una sola tarjeta de 96 GB; se necesita un minimo de dos GPU de 96 GB (RTX PRO 6000 Blackwell, sm_120) o hardware de centro de datos equivalente.
- RAM host: vLLM mantiene las tablas Engram en memoria fijada, unos 127 GB adicionales a la VRAM.
- GPU recomendadas: 2x RTX PRO 6000 Blackwell (96 GB, sm_120) es la configuracion probada; el modelo base FP8 esta pensado para GPUs Hopper o Blackwell de centro de datos con Flash MLA.
- Despliegue: imagen `vllm/vllm-openai` fijada al digest `sha256:6b645bf...` con los ficheros de `vllm_sm120/` montados encima; requiere `--trust-remote-code` y tensor-parallel-size 2.
- Throughput medido: 72-82 tok/s en un solo stream y 652-743 tok/s a concurrencia 32 con especulacion; sin especulacion, 39,6 y 549 tok/s respectivamente.
- Si NCCL se cuelga por GPUs en sockets distintos, anadir `NCCL_P2P_DISABLE=1` y `--disable-custom-all-reduce`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-NVFP4A16 (esta build) | 145,96B en safetensors (220B descritos en el base) | 32.768 en la config medida | NVFP4 W4A16 + FP8 + BF16 | tencent-hy-license | Hugging Face, 0 descargas |
| Hy4-flash-FP8 (Tencent) | 220B (12B activos) | No disponible | FP8 128x128, Engram BF16 | tencent-hy-license | Hugging Face |
| Hy4-flash BF16 (Tencent) | 220B (12B activos) | No disponible | BF16 | tencent-hy-license | Hugging Face |

Frente al release FP8, esta build ocupa 222,1 GB frente a 287,1 GB, deja 47,7 GiB de pesos por GPU frente a 80,5 GiB y rinde 72-82 tok/s frente a 69,7 en un stream y 652-743 frente a 562 a concurrencia 32, con la misma puntuacion de conocimiento (91,7). No se dispone de comparacion con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia tencent-hy-license es de tipo "other"; es imprescindible revisar sus terminos antes de cualquier uso comercial.
- El modelo base puede alucinar; no se han publicado tasas de alucinacion para esta build.
- La evaluacion de conocimiento se limita a un subconjunto de 60 items y una sola ejecucion por build, sin juez LLM; la variabilidad estadistica no esta cuantificada.
- No se midieron tool calls ni entrada de imagen en esta build, por lo que su comportamiento en esos modos no esta verificado.
- La configuracion medida limita a una imagen por prompt y desactiva video (`--limit-mm-per-prompt '{"image":1,"video":0}'`).
- Requiere hardware sm_120 y los parches de `vllm_sm120/`; la imagen oficial falla al arrancar en RTX PRO 6000 Blackwell sin ellos.
- Consumo elevado de RAM host (unos 127 GB) por las tablas Engram, lo que condiciona el nodo de despliegue.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/primitive-ai/Hy4-flash-NVFP4A16
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Release FP8 de Tencent: https://huggingface.co/tencent/Hy4-flash-FP8
- Web del autor: https://primitive.com
