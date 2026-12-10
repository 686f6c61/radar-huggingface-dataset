# primitive-ai/Qwen4-35B-A3B-NVFP4-PLE-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4-PLE-NVFP4 es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por primitive-ai. Se trata de una variante Mixture-of-Experts (MoE) en la que los 256 expertos enrutados de cada una de las 40 capas almacenan pesos NVFP4 (formato E2M1 con escala E4M3 cada 16 valores y escala global FP32), mientras que el resto de componentes (atencion, expertos compartidos, routers, hiperconexiones, capa MTP, embeddings, LM head y codificador de vision) permanece en BF16 identico al release original. El resultado es un repositorio de 37,9 GB frente a los 113,6 GB del BF16, con una deriva de +34,01e-3 nats por token y un 93,5% de acuerdo top-1 respecto al modelo de referencia.

La innovacion principal de esta build es la tabla n-gram de 20.000 millones de parametros (PLE, parametric lookup embedding) cuantizada tambien a NVFP4, lo que permite cargar el modelo completo en una sola GPU de 96 GB con una ventana de 32.768 tokens y un pool KV de 4,4 millones de tokens. El modelo base combina arquitectura MoE con capacidades multimodales (image-text-to-text), tool calling, razonamiento con modo thinking y decodificacion especulativa MTP.

Esta ficha es relevante para desarrolladores que necesitan desplegar un modelo de ~46.600 millones de parametros totales con solo 3.000 millones activos por token en hardware Blackwell de una sola tarjeta, manteniendo un rendimiento cercano al BF16 en tareas de conocimiento (92,6 vs 92,1), tool calls (82,1 vs 83,1) y abstencion (68,3 vs 66,7).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con hiperconexiones, capa MTP, codificador de vision y tabla n-gram PLE |
| Parametros totales | 46.583.032.467 |
| Parametros activos | 3.000 millones (A3B, segun nomenclatura del modelo base) |
| Longitud de contexto | 32.768 tokens (configuracion medida); contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala E4M3 cada 16 valores y escala global FP32) para expertos y tabla n-gram; BF16 para el resto; KV cache NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), disenado para vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas, 256 expertos enrutados por capa mas expertos compartidos, routers, hiperconexiones y una capa MTP (multi-token prediction) para decodificacion especulativa. Incluye ademas un codificador de vision que lo habilita como modelo image-text-to-text, y una tabla n-gram de 20.000 millones de parametros (PLE) que actua como memoria parametrica de lookup. La build de primitive-ai no reentrena el modelo: cuantiza a NVFP4 unicamente los pesos de los expertos enrutados y la tabla n-gram, dejando el resto byte-identico al release BF16 de Qwen.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada. La build cuantizada documenta una actualizacion del 8 de diciembre de 2026 que incorpora los pesos MTP revisados de Qwen (commit e45bb95), publicados para mejorar la velocidad de generacion; solo cambio el fichero `rest-001.safetensors`. Con esos pesos MTP y 3 tokens de borrador especulativo, la velocidad paso de 249 a 295 tok/s en single-stream y de 2.509 a 2.871 tok/s con concurrencia 32, con una media de tokens aceptados por paso que subio de 2,5 a 2,8-2,9.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable y desactivable, con parsers dedicados (`qwen4`) en vLLM y SGLang.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el codificador de vision incluido en BF16.
- Tool calling y function calling nativos, con auto-tool-choice y parser de llamadas a herramientas.
- Razonamiento multi-paso y comportamiento agentico, con separacion entre razonamiento y respuesta final.
- Decodificacion especulativa MTP con 3 tokens de borrador, integrada en vLLM.
- Memoria parametrica n-gram (PLE) de 20.000 millones de parametros para recuperacion de conocimiento.
- Capacidad de abstencion calibrada (score de abstain 68,3 en la suite interna).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con una ventana de 32.768 tokens y un pool KV de 4,4 millones de tokens en una sola tarjeta de 96 GB, lo que permite mantener sesiones largas y concurrentes sin degradacion.
- Agentes con tool calling en produccion: el soporte nativo de function calling con parser `qwen4` y auto-tool-choice lo hace adecuado para orquestar APIs, bases de datos y servicios externos en pipelines agenticos.
- Razonamiento con thinking mode para analisis complejo: la separacion entre razonamiento interno y respuesta final permite usar el modelo en tareas de diagnostico, planificacion o resolucion de problemas donde se requiere traza de razonamiento.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text habilita la extraccion y comprension de informacion en facturas, formularios o capturas, combinando vision y razonamiento textual.
- Despliegue en hardware consumer profesional: con 37,9 GB de pesos y KV cache NVFP4, cabe en una RTX PRO 6000 Blackwell de 96 GB, lo que reduce el coste de infraestructura frente al BF16 de 113,6 GB.
- Servicio de alto throughput: con 2.871 tok/s a concurrencia 32 y MTP, es viable para servir a multiples usuarios simultaneos en una sola GPU con vLLM.
- Recuperacion de conocimiento asistida: la tabla n-gram PLE de 20.000 millones de parametros aporta un score de conocimiento de 92,6, util para asistentes tecnicos o bases de conocimiento internas.

## Benchmarks y rendimiento

Medidos en una RTX PRO 6000 Blackwell (96 GB), con thinking on, temperatura 0,6, top_p 0,95, top_k 20, presupuesto de 16.384 tokens y concurrencia 32. La suite de conocimiento tiene 1.170 items y la de tool calling 200 items, con autoevaluacion sin juez LLM.

| Metrica | Esta build (NVFP4) | BF16 release |
|---|---|---|
| Conocimiento (1.170 items) | 92,6 | 92,1 |
| Tool calls (200 items) | 82,1 | 83,1 |
| Abstencion | 68,3 | 66,7 |
| Deriva vs BF16 (nats/token) | +34,01e-3 | referencia |
| Acuerdo top-1 vs BF16 | 93,5% | referencia |
| Throughput single-stream | 148,2 tok/s (295 con MTP) | 139,0 tok/s |
| Throughput concurrencia 32 | 1.073 tok/s (2.871 con MTP) | 700 tok/s |
| Tamano de pesos | 37,9 GB | 113,6 GB |
| Pool KV a 32.768 tokens | 4.436.614 tokens | 1.331.415 tokens |

## Requisitos de hardware

- VRAM estimada: 37,9 GB de pesos mas KV cache NVFP4; con ventana de 32.768 tokens y concurrencia 64 en una tarjeta de 96 GB se usa `--gpu-memory-utilization 0.92`.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la plataforma validada; A100 y H100 no estan confirmadas en la informacion disponible.
- Cabe en GPU consumer: si, en RTX PRO 6000 Blackwell de 96 GB; en tarjetas de 24 GB o 48 GB no cabe con esta configuracion.
- Despliegue: vLLM con imagen `vllm/vllm-openai:qwen4` (soporte nativo); SGLang con imagen `lmsysorg/sglang:qwen4` requiere montar `sglang/qwen4_exp.py` o aplicar el PR sgl-project/sglang#41624 hasta que se incluya el soporte NVFP4 para tablas n-gram.
- La tabla n-gram se mantiene en memoria de host por defecto (unos 11,5 GB), lo que reduce la presion sobre la VRAM.
- Latencia y throughput: 148,2 tok/s single-stream y 1.073 tok/s a concurrencia 32 sin MTP; 295 y 2.871 tok/s respectivamente con MTP de 3 tokens.
- Parametros de muestreo recomendados por Qwen: thinking on con temperature 1,0, top_p 0,95, top_k 20; thinking off con temperature 0,7, top_p 0,8, top_k 20, presence_penalty 1,5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| primitive-ai/Qwen4-35B-A3B-NVFP4-PLE-NVFP4 | 46,6B totales / 3B activos | 32.768 | apache-2.0 | safetensors NVFP4 | Tabla n-gram NVFP4, 37,9 GB |
| primitive-ai/Qwen4-35B-A3B-NVFP4 | 46,6B totales / 3B activos | 32.768 | apache-2.0 | safetensors NVFP4 | Tabla n-gram FP8 de Qwen, carga directa en SGLang |
| Qwen/Qwen4-35B-A3B (BF16) | 46,6B totales / 3B activos | no disponible | apache-2.0 | safetensors BF16 | Referencia de precision, 113,6 GB |

## Limitaciones y advertencias

- Deriva de +34,01e-3 nats por token respecto al BF16 y 93,5% de acuerdo top-1: no es una replicacion exacta del modelo original.
- El score de tool calls baja de 83,1 a 82,1 respecto al BF16, por lo que en flujos agenticos criticos conviene validar contra la referencia.
- SGLang no carga este repositorio tal cual: requiere el parche `sglang/qwen4_exp.py` o el PR sgl-project/sglang#41624 hasta que se integre.
- La tabla n-gram en memoria de host (unos 11,5 GB) debe tenerse en cuenta al dimensionar el nodo de despliegue.
- La configuracion medida usa 32.768 tokens de contexto; el contexto nativo del modelo base no se detalla en la informacion disponible.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue sin validacion propia.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; aplican los del modelo base Qwen4-35B-A3B.
- Licencia apache-2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen4-35B-A3B por si anaden restricciones adicionales.
- Si se descargo el repositorio antes del 8 de diciembre de 2026, hay que volver a bajar `rest-001.safetensors` para obtener los pesos MTP actualizados.

## Enlaces

- Hugging Face: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4-PLE-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de pesos MTP actualizados: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Build alternativa con tabla FP8: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4
- PR de SGLang para soporte NVFP4: https://github.com/sgl-project/sglang/pull/41624
- Web del autor: https://primitive.com
