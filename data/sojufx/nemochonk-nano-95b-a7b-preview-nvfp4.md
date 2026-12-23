# sojufx/NemoChonk-Nano-95B-A7B-Preview-NVFP4

## Resumen

NemoChonk Nano 95B-A7B Preview NVFP4 es una requantizacion en NVFP4 del modelo base Mistral 5 Nano, NemoChonk 95B-A7B Preview, desarrollado conjuntamente por Mistral AI y NVIDIA. El autor original del modelo base es Mistral AI; esta version la publica el usuario sojufx como *repack* orientado a hardware Blackwell de consumo y estaciones de trabajo (SM120 y SM121).

El objetivo concreto de la conversion es que los expertos enrutados del MoE puedan ejecutarse en los nucleos de 4 bits disponibles en GPUs Blackwell de consumo, como DGX Spark / GB10, RTX PRO 6000 o la serie RTX 50. Mistral distribuye originalmente los expertos en MXFP4, un formato que su motor de referencia solo ejecuta en Blackwell de centro de datos (SM100/SM103) o Hopper, mientras que SM12x dispone de nucleos MoE NVFP4 rapidos.

El modelo tiene 95,2B de parametros totales con 6,7B activos por token, una arquitectura hibrida de 72 subcapas y una ventana de contexto de 1M tokens. El repositorio pesa 66,2 GB y mantiene los nombres de ficheros y tensores del lanzamiento original. La relevancia de esta version es permitir desplegar un MoE de 95B en una sola DGX Spark con hasta 1M de contexto activo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con MoE: 32 capas de atencion lineal GDP, 8 capas de atencion dispersa estilo DeepSeek (MQA con una cabecera KV, indexador top-2048, KV en FP8), 28 capas MoE (512 expertos enrutados, top-10, un experto compartido, expertos latentes de 768 dimensiones, activacion squared-ReLU) |
| Parametros totales | 95,2B (72 subcapas) |
| Parametros activos | 6,7B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Expertos enrutados en NVFP4 (E2M1, bloque 16, escala E4M3 + escala FP32 por matriz); tronco en BF16/MXFP8 segun el release original (8 capas de atencion dispersa incluyen `qscale_weight` FP8 bloque 32); no se mencionan GGUF ni otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia `other` de Mistral) |
| Formato de pesos | Mistral consolidated (`params.json`, `tekken.json`) con tensores safetensors por shard; NVFP4 almacenado como `.weight` uint8, `.weight_scale` float8_e4m3fn y `.weight_scale_2` float32 |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido con atencion lineal GDP, atencion dispersa estilo DeepSeek y capas MoE intercaladas. El tronco combina 32 capas de atencion lineal GDP con 8 capas de atencion dispersa que usan MQA con una sola cabecera KV, un indexador top-2048 y KV cuantizado en FP8. Las 28 capas MoE tienen 512 expertos enrutados con top-10, un experto compartido y expertos latentes de 768 dimensiones con activacion squared-ReLU. Ademas, el modelo usa un residual de 3 flujos, una cabecera MTP de 3 tokens integrada, un codificador de vision y un vocabulario de 262.000 tokens.

El entrenamiento del modelo base fue realizado por Mistral AI y NVIDIA; los datos de entrenamiento, el numero de tokens, la composicion del dataset y si hubo RLHF o DPO no se indican en la informacion disponible. Esta version de sojufx no reentrena el modelo: solo convierte los 29.696 matrices de expertos enrutados de MXFP4 a NVFP4. El proceso de conversion deja el tronco (atencion, GDP linear attention, FFN compartido y denso, router), el codificador de vision, los embeddings, la cabecera de salida y el tronco MTP sin cambios, byte a byte.

La validacion de la conversion reporta que el 99,325% de los bloques (2.899.532.190 de 2.919.235.584) son bit-exactos tras la dequantizacion, que 22.668 de 29.696 matrices son bit-exactas de extremo a extremo, con un error relativo L2 peor por matriz de 9,4 x 10^-7 y medio de 2,2 x 10^-8. El 0,67% restante de bloques queda por debajo de 2^17 del mayor bloque de su matriz y se redondea al valor NVFP4 mas cercano. La guia de muestreo recomendada por Mistral es `temperature=1.0`, `top_p=1.0`, `min_p=0.005`, con `reasoning_effort` en `low`, `high` o `max`.

## Capacidades

- Generacion de texto y razonamiento con 1M tokens de contexto.
- Modo de razonamiento configurable mediante `reasoning_effort` (`low`, `high`, `max`).
- Codigo y matematicas: no hay datos especificos en la informacion disponible, pero el modelo base esta orientado a tareas generales de texto y razonamiento.
- Vision: incluye codificador de vision en el modelo base, sin cambios en esta conversion.
- Tool calling y function calling: indicado como funcional en el despliegue de referencia en DGX Spark.
- MTP (multi-token prediction) con cabecera de 3 tokens integrada, util para decodificacion especulativa.
- Capacidades de agente y razonamiento multi-paso: no hay informacion detallada, aunque el soporte de tool calling y MTP lo hace viable.
- Multilingue: no disponible; el vocabulario de 262k tokens sugiere cobertura amplia.
- Deskripcion con `tokenizer` tekken.json del release original.

## Casos de uso

- Despliegue local en DGX Spark: ejecutar el modelo completo (1M contexto, vision, tool calling, MTP) en una sola GB10 con ~91 tok/s en single user y ~204 tok/s a 4 usuarios con temperatura 0, segun el autor. Aprovecha los nucleos NVFP4 de SM121.
- Atencion al cliente automatizada: la ventana de 1M tokens permite sesiones largas con historial extenso y documentos de referencia en el contexto sin segmentacion agresiva.
- Investigacion de agentes de largo horizonte: el soporte de tool calling mas 1M de contexto permite razonamiento multi-paso con muchas interacciones y memoria persistente de la tarea.
- Asistente de documentacion tecnica con vision: el codificador de vision integrado permite procesar capturas, diagramas o PDF renderizados y responder sobre ellos manteniendo el contexto del proyecto.
- Generacion de codigo asistida en pipelines: mediante tool calling puede integrarse en flujos automatizados de revision o generacion de parches, siempre que el entorno de despliegue tenga soporte para las kernels NVFP4.
- Evaluacion de modelos 4-bit en Blackwell de consumo: este repo sirve como caso de estudio reproducible para medir el impacto de la cuantizacion NVFP4 en calidad frente al MXFP4 original, dado el `verification.json` con el desglose por matriz.
- Prototipos de aplicaciones con presupuesto de VRAM limitado: 66,2 GB en disco permiten cargar el modelo en GPUs de 96 GB o configuraciones de 48 GB con offload parcial, algo inviable con el BF16 completo.
- Inferencia con `reasoning_effort` ajustable: util para aplicaciones donde el coste de razonamiento debe controlarse dinamicamente segun la consulta (por ejemplo, clasificacion rapida con `low` y resolucion de problemas con `max`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta MMLU, HumanEval, GSM8K ni otras metricas estandar. Solo aporta datos de fidelidad de la conversion:

| Comprobacion | Resultado |
|---|---|
| Matrices de expertos convertidas | 29.696 |
| Bloques bit-exactos tras dequantizacion | 99,325% (2.899.532.190 de 2.919.235.584) |
| Matrices bit-exactas de extremo a extremo | 22.668 de 29.696 |
| Error relativo L2 peor por matriz | 9,4 x 10^-7 |
| Error relativo L2 medio por matriz | 2,2 x 10^-8 |
| Error peor de un unico valor, relativo al absmax de su matriz | 4,8 x 10^-7 |

El autor tambien reporta cifras de throughput en DGX Spark (GB10, SM121) con su receta de despliegue: ~91 tok/s en single user y ~204 tok/s con 4 usuarios a temperatura 0, con 1M de contexto completo y espacio para aproximadamente 6,3M tokens de chats simultaneos. No se indican latencias por debajo de las reportadas ni remitente a otras GPUs.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 66,2 GB en disco; en VRAM supone al menos ~66 GB para los pesos mas overhead de activaciones, KV cache y buffers. El contexto de 1M con KV en FP8 y una sola cabecera KV reduce el coste de KV cache frente a MHA, pero no se especifica el valor exacto.
- GPUs recomendadas segun la model card: DGX Spark / GB10 (SM121), RTX PRO 6000 (SM120) y RTX 50-series (SM120). Estas GPUs disponen de nucleos NVFP4 rapidos para MoE.
- Compatibilidad con GPUs de centro de datos (H100/H200/B200): la conversion esta pensada para SM12x. En SM100/SM103 el formato MXFP4 original ya funcionaba, por lo que NVFP4 no aporta ventaja y puede requerir kernels distintos. No se indica soporte en Hopper.
- Consumer GPU: cabe en una DGX Spark (128 GB unificados), en RTX PRO 6000 (96 GB) y probablemente en GPUs de 48 GB con offload parcial; no cabe en RTX 4090 (24 GB) sin cuantizacion adicional no publicada.
- Despliegue: vLLM forkeado de Mistral con parches SM121 del autor (receta `sojufx/Mistral5-NemoChonk-Nano-NVFP4-DGX-Spark`). El fork de Mistral no carga este layout sin esos parches. No se mencionan llama.cpp, Ollama ni TGI.
- Nota de kernels: la mayoria de kernels SM12x (FlashInfer CUTLASS, Marlin) esperan su propio *scale swizzle*, que debe aplicarse en tiempo de carga.
- Latencia y throughput: ~91 tok/s single user, ~204 tok/s con 4 usuarios a temperatura 0 en DGX Spark, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| este repo (NemoChonk Nano 95B-A7B Preview NVFP4) | 95,2B totales / 6,7B activos | 1M | Mistral 5 Ecosystem Open Weight | Hugging Face, 66,2 GB | Expertos en NVFP4, tronco sin cambios |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95,2B totales / 6,7B activos | 1M | Mistral 5 Ecosystem Open Weight | Hugging Face, 63,3 GB | Expertos en MXFP4; motor de referencia en SM100/SM103 u Hopper |

No se dispone en la informacion de otros modelos comparables de la misma categoria; no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay analisis de sesgo publicado.
- Riesgo de alucinacion: el modelo base no incluye evaluaciones de fidelidad; el contexto de 1M no elimina el riesgo y puede incrementar costes si se rellenan ventanas largas sin necesidad.
- Requisito de parches: el fork de vLLM de Mistral no carga este layout sin los parches SM121 del autor. En otras GPUs no se garantiza el funcionamiento.
- Compatibilidad de kernels: el *scale swizzle* de FlashInfer CUTLASS y Marlin se debe aplicar en carga; los loaders que no lo hagan fallaran o perderan precision.
- Cuantizacion: 0,67% de bloques no son bit-exactos tras la conversion, aunque el error es despreciable frente a activaciones en FP8/BF16. Los expertos de menor magnitud en matrices con gran dispersion exponencial pueden quedar redondeados a cero.
- Licencia: Mistral 5 Ecosystem Open Weight License (`other`), con restricciones que deben revisarse antes de uso comercial. No es una licencia permisiva tipo Apache/MIT.
- Idiomas: no disponible; no se puede asumir cobertura multilingue sin verificar.
- Tamaño de contexto y memoria: 1M de contexto implica KV cache significativa; con 6,3M tokens de chats simultaneos el autor indica margen en una DGX Spark, pero en otras GPUs el margen puede ser menor.
- Formatos alternativos: no se proporcionan GGUF ni cuantizaciones adicionales, por lo que no es desplegable en llama.cpp ni Ollama sin trabajo adicional.
- Uso en produccion: la model card indica estado "serving on DGX Spark", pero no se reportan pruebas de carga a largo plazo, fallos ni metricas de calidad frente al original mas alla de la fidelidad de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/sojufx/NemoChonk-Nano-95B-A7B-Preview-NVFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Receta de despliegue en DGX Spark (GitHub): https://github.com/sojufx/Mistral5-NemoChonk-Nano-NVFP4-DGX-Spark
- Fichero de verificacion: https://huggingface.co/sojufx/NemoChonk-Nano-95B-A7B-Preview-NVFP4/blob/main/verification.json
- Licencia: `LICENSE.md` en el repositorio de Hugging Face
