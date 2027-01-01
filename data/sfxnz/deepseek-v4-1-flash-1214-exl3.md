# sfxnz/DeepSeek-V4.1-Flash-1214-EXL3

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3 es una cuantizacion de terceros del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario sfxnz. Se trata de un empaquetado EXL3 de 3 bits (2,780 bits por peso de media) que recodifica unicamente los expertos MoE enrutados del backbone, manteniendo el resto de tensores en sus dtypes originales MXFP8, MXFP4 y BF16. El resultado es un checkpoint de 307.617.885.394 parametros y 411,1 GB en el repositorio, pensado para ejecutarse en dos nodos NVIDIA DGX Spark (GB10) con tensor-parallel 2.

El modelo base es un MoE multimodal con pipeline `image-text-to-text`, es decir, admite entradas de imagen y texto y produce texto. La cuantizacion emplea trellis EXL3 MCG con K entero por experto en el rango {2, 3, 4}, calibrado con 534.456 tokens mediante Hessianos de activacion en dos etapas sobre el manifold. El `lm_head` se conserva en BF16 en disco y se sirve cuantizado en linea a MXFP8 por defecto.

Su relevancia actual radica en que reduce el requisito de memoria de un modelo de ~308.000 millones de parametros hasta el punto de ejecutarlo en dos equipos de escritorio con acelerador GB10, con una cache KV de 3,5 a 3,75 GiB por nodo y un arranque en frio de entre 50,7 y 54,8 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (pipeline image-text-to-text); backbone con 40 capas (0-39) y 384 expertos enrutados por capa; incluye drafter DSpark/MTP y tablas Engram |
| Parametros totales | 307.617.885.394 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han medido prefill en 4K, 16K, 64K y 128K, lo que indica soporte de al menos 128K) |
| Tipos de cuantizacion | EXL3 MCG trellis con K por experto en {2, 3, 4}, media de 2,779991 bpw (routed_bpw=2,780); resto de tensores en MXFP8, MXFP4 y BF16; `lm_head` en BF16 en disco, servido como MXFP8 en linea por defecto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria vllm) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer MoE multimodal con 40 capas de backbone y 384 expertos enrutados por capa. El empaquetado EXL3 solo re-encodea los expertos MoE enrutados; los tensores no enrutados, los expertos del drafter DSpark/MTP y las tablas Engram (que permanecen en NVMe durante el servicio) conservan su dtype original. La codificacion se realizo con ExLlamaV3 v1.7.4 usando `scaled_hessian=True` y `sigma_reg=0.010`, con Hessianos de activacion en dos etapas: la etapa 2 (capas 20-39) se capturo a traves de las capas 0-19 ya cuantizadas de la etapa 1, sobre 534.456 tokens de calibracion. El checkpoint se construyo a partir del commit `8108c1f477ea07125394e8be834696f6f9b13cfe` del modelo base.

No se detalla en la informacion disponible la composicion del dataset de entrenamiento del modelo base, ni si se empleo RLHF o DPO. Tampoco se especifican innovaciones como decodificacion especulativa mas alla de la mencion al drafter DSpark/MTP.

## Capacidades

- Generacion de texto conversacional en modo chat.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento con modo thinking activado (se han medido pruebas de prosa con thinking on).
- Llamada a herramientas con argumentos exactos: 24/24 en las comprobaciones de tool calling del autor.
- Recuperacion de informacion en contexto largo: 9/9 en las pruebas de needle retrieval en la version de 6 GiB y 6/6 en la version de 3,5 GiB.
- Razonamiento matematico (GSM8K con 97 % de exactitud declarada).
- Conocimiento general y razonamiento multitarea (MMLU con 94,74 % en el panel 4x57).
- Capacidades de codigo no documentadas de forma explicita en la informacion disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagenes y texto, por lo que puede gestionar conversaciones multi-turno donde el usuario adjunta capturas, recibos o documentos; el modo thinking permite respuestas razonadas y la cuantizacion de 3 bits hace viable el despliegue en dos nodos DGX Spark.
- Agentes con tool calling: el resultado de 24/24 llamadas con argumentos exactos lo hace adecuado para asistentes que invocan APIs de forma encadenada; se integraria como servidor compatible con OpenAI en `http://127.0.0.1:8000/v1`.
- Recuperacion en contexto largo: las pruebas de needle retrieval 9/9 y el prefill sostenido hasta 128K lo habilitan para analisis de documentos extensos y busqueda de informacion en corpus largos.
- Asistencia matematica y resolucien de problemas: GSM8K en 97 % indica aptitud para tutoria o resolucion de problemas aritmeticos de varios pasos en produccion interna.
- Prototipado local de IA en laboratorio: al requerir solo dos DGX Spark y ~450 GB de disco por nodo, permite a equipos de investigacion ejecutar un modelo de ~308.000 millones de parametros sin acceso a un cluster de GPU de datacenter.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir la degradacion de EXL3 a 2,78 bpw frente al modelo base BF16, con metricas declaradas de NLL forzado por el profesor (0,147926).
- Servicio de inferencia con multiples flujos: el rendimiento documentado de 73,1 tok/s agregados con cuatro streams concurrentes lo hace util para endpoints internos con baja concurrencia.

## Benchmarks y rendimiento

Resultados declarados en el model-index de la model card (autor: sfxnz):

| Tarea | Metrica | Valor |
|---|---|---|
| GSM8K | Accuracy | 97 % |
| MMLU (panel 4x57) | Accuracy | 94,74 % |
| Comprobaciones e23 de herramientas y recuperacion (6 GiB por nodo) | Tools Exact Args | 24/24 |
| Comprobaciones e23 de herramientas y recuperacion (6 GiB por nodo) | Needle Retrieval | 9/9 |
| Round 48 quick check (3,5 GiB por nodo, referencia reconstruida) | Teacher-Forced NLL | 0,147926 |

Rendimiento de servicio medido en dos DGX Spark (ejecuciones historicas previas a la actualizacion de serving):

| Metrica | Ejecuciones 1214 previas | Baseline e23-1214 stock |
|---|---|---|
| Decode C1 (un flujo de prosa) | 39,6 tok/s, TTFT x1 = 317,8 ms | pendiente |
| Decode C2 / C3 / C4 (total por flujo) | 59,6 / 69,7 / 73,1 tok/s (30,4 / 24,4 / 20,1 tok/s por flujo) | pendiente |
| Cold Prefill (4K / 16K / 64K / 128K) | 2.951,2 / 4.398,4 / 4.999,5 / 4.960,8 tok/s | 2.711,1 / 3.721,0 / 4.272,8 tok/s / N/A |
| TTFT de prompt corto (gateway :8000) | 172,5 ms mediana | 138-170 ms |
| Cache KV empaquetada por nodo | 3,50 a 3,75 GiB | 6,0 GiB |
| Arranque en frio (warmup completo con vision) | 50,70-54,82 s | 100,1 s |
| Tool calls y recuperacion | 24/24 tool calls, 6/6 recuperacion | 24/24 tool calls, 9/9 recuperacion |

Nota: las mediciones de prosa se solicitaron con T=0,8 sin registrar la temperatura efectiva; las pruebas Round 48 utilizaron la imagen `e23-1214`.

## Requisitos de hardware

- VRAM/almacenamiento: dos nodos NVIDIA DGX Spark (GB10), tensor-parallel 2, enlazados mediante cable directo ConnectX RoCE; aproximadamente 450 GB de disco libre por nodo (el repo ocupa 411,1 GB; los dos shards Engram son de ~95 GiB cada uno).
- No cabe en GPUs consumer (RTX 4090, etc.) ni en una unica A100/H100 de 80 GB por el tamano total de parametros y el reparto en dos nodos.
- Cache KV: 3,5 GiB por nodo por defecto.
- Despliegue: vLLM mediante la receta `dsv41-flash-exl3-sm121:e23-1214`; los wheels estandar de vLLM y ExLlamaV3 no cargan paquetes EXL3 con K mixto por experto.
- Requisitos del host: Docker y `hf` (o `huggingface-cli`) en ambos nodos, SSH sin contrasena de head a worker, `HF_XET_HIGH_PERFORMANCE=1` activado.
- Arranque: 50,70-54,82 s en frio con warmup completo incluyendo vision.
- Throughput y latencia: 39,6 tok/s en un flujo, hasta 73,1 tok/s totales con cuatro flujos concurrentes, TTFT de prompt corto de 172,5 ms de mediana y prefill de 2.951 a 4.999 tok/s segun longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sfxnz/DeepSeek-V4.1-Flash-1214-EXL3 | 307.617.885.394 | no disponible (medido hasta 128K) | GSM8K 97 %, MMLU 94,74 % | MIT | Hugging Face, receta vLLM 2x DGX Spark |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base BF16) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Baseline e23-1214 stock | no disponible | no disponible | Prefill 2.711-4.273 tok/s, 24/24 tool calls | no disponible | Imagen e23-1214 |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria con datos de parametros, contexto o licencia.

## Limitaciones y advertencias

- La cuantizacion a 2,780 bpw degrada la fidelidad respecto al BF16; se documenta NLL forzado por el profesor de 0,147926 pero sin comparacion directa contra el modelo base.
- Los wheels estandar de vLLM y ExLlamaV3 no cargan este paquete: es obligatorio usar la imagen de la receta, lo que restringe el despliegue fuera de ese entorno.
- Las tablas Engram residen en NVMe durante el servicio, lo que introduce dependencia de la latencia de disco y del estado de los shards.
- Riesgo de alucinacion no documentado por el autor; aplican los riesgos habituales de un modelo generativo conversacional.
- Los sesgos conocidos no estan documentados en la informacion disponible.
- Los idiomas soportados no estan declarados; la model card no incluye lista de idiomas.
- Las mediciones de prosa se solicitaron con T=0,8 sin registrar temperatura efectiva, por lo que el throughput reportado puede no ser reproducible exactamente.
- Requiere 450 GB de disco por nodo y dos nodos con enlace RoCE; no es un checkpoint de un solo equipo.
- La licencia MIT del empaquetado no aclara las condiciones del modelo base, cuya licencia no figura en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sfxnz/DeepSeek-V4.1-Flash-1214-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Espacio Fit Explorer: https://huggingface.co/spaces/sfxnz/dgx-spark-fit-explorer
- Recetas: https://github.com/sfxnz/spark-recipes
- Sparkline: https://github.com/sfxnz/sparkline
- Receta vLLM 2x DGX Spark: https://github.com/sfxnz/DeepSeek-V4.1-Flash-1214-EXL3-2.78bpw-vLLM-2x-DGX-Spark
- Documentacion Round 48: https://github.com/sfxnz/DeepSeek-V4.1-Flash-1214-EXL3-2.78bpw-vLLM-2x-DGX-Spark/blob/5b937ff3b829fdd7c183a32d464491d022f5b911/docs/ROUND48_BREAKTHROUGH.md
- Evidencia Sparkline: https://github.com/sfxnz/DeepSeek-V4.1-Flash-1214-EXL3-2.78bpw-vLLM-2x-DGX-Spark/blob/5b937ff3b829fdd7c183a32d464491d022f5b911/evidence/0my1qry287mk.json
- X del autor: https://x.com/sfxnz
