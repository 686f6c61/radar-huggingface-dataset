# vcruz305/Qwen4-35B-A3B-SAGE-REXL3-4.65bpw

## Resumen

Qwen4-35B-A3B-SAGE-REXL3-4.65bpw es una cuantizacion EXL3 de tipo mixto (metodo propietario SAGE) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario vcruz305. El objetivo es claro: hacer viable en una unica GPU de 32 GB (RTX 5090) o en un DGX Spark el modelo completo a 262.144 tokens de contexto, manteniendo los pesos residentes en dispositivo en tan solo 21,81 GiB (23,42 GB) a 4,65 bits por peso. La arquitectura subyacente es `Qwen4MoeForConditionalGeneration`, un transformer hibrido de 40 capas que combina Gated DeltaNet con atencion dispersa QSA, un MoE de 256 expertos enrutados (top-8) mas un experto compartido, codificador de vision ViT, cabeza especulativa MTP y una tabla n-gram hasheada en BF16 sin cuantizar.

El modelo base es un MoE multimodal de tipo image-text-to-text con licencia Apache 2.0, pensado para inferencia eficiente en local. La cuantizacion reporta una concordancia top-1 del 93,70% y una KLD media de 0,0290 frente al checkpoint BF16 original, lo que la situa como una opcion de compromiso razonable entre calidad y huella de memoria.

Es relevante ahora porque demuestra que un MoE multimodal de 35B totales (con ~3B activos por token) puede servirse con contexto de 256K en hardware de consumo, algo que hasta hace poco requeria multiples aceleradores profesionales. La receta de servicio publicada por el autor apunta explicitamente a RTX 4090 y DGX Spark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4MoeForConditionalGeneration`: 40 capas hibridas Gated DeltaNet + QSA (atencion dispersa full) con MoE; ViT multimodal; cabeza MTP especulativa; tabla n-gram hasheada BF16 |
| Parametros totales | 11.705.919.984 (safetensors del repo cuantizado); el modelo base se denomina 35B-A3B |
| Parametros activos | ~3B por token (top-8 de 256 expertos enrutados + 1 compartido) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | EXL3/REXL3 mixto SAGE a 4,65 bpw (K variable por tensor trellis); tabla n-gram en BF16 sin cuantizar |
| Idiomas soportados | Ingles y multilingue (segun tags del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), 3 shards de tronco + parche MTP + `ngram_embedding.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida poco convencional: 40 capas que alternan bloques Gated DeltaNet (una variante de estado lineal con compuertas) y capas de atencion dispersa QSA. El componente MoE tiene 256 expertos enrutados con activacion top-8 mas un experto compartido, lo que da un ratio de esparsidad elevado y explica que, pese a denominarse 35B, solo active aproximadamente 3B parametros por token. Incluye un codificador de vision ViT para entrada image-text-to-text, una cabeza MTP (multi-token prediction) que actua como decodificador especulativo integrado y una tabla n-gram hasheada en BF16 que se mantiene sin cuantizar.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base, ya que la model card reproducida esta truncada. La innovacion destacable de esta publicacion concreta es el metodo SAGE, una cuantizacion de precision mixta propietaria del autor (no publicada) que asigna distintos valores de K por tensor trellis. El autor indica que los kernels EXL3 leen K de forma autocontenida en cada tensor, de modo que la mezcla de precisiones no requiere configuracion manual. El sidecar n-gram se sirve por streaming desde NVMe por defecto (variable `EXL3_NGRAM_STREAM=0` para retenerlo en RAM en equipos con 64 GB o mas), sin consumir VRAM discreta.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 262.144 tokens.
- Razonamiento multi-paso y cadenas de pensamiento (el modelo base es post-entrenado; la model card menciona etiquetas think en el ecosistema Qwen4).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text, ViT integrado).
- Decodificacion especulativa nativa mediante la cabeza MTP, que acelera la generacion sin modelo borrador externo.
- Capacidades multilingues segun los tags del repositorio (ingles y multilingue); el detalle de idiomas no esta disponible.
- Soporte de tool calling y function calling heredado del modelo base (la model card upstream menciona herramientas integradas en el servicio Qwen Cloud).
- Uso como agente con contexto largo gracias a los 262K tokens y a la atencion hibrida eficiente.

## Casos de uso

- Analisis de documentos extensos con imagenes: informes anuales, contratos escaneados o papers con figuras pueden procesarse en una sola pasada gracias a los 262K tokens de contexto y al codificador ViT, sin trocear el documento.
- Asistente de codigo en local: el MoE activa solo ~3B parametros por token, lo que permite generar codigo con latencia contenida en una RTX 5090; encaja en entornos donde no se permite enviar codigo a la nube.
- Atencion al cliente multimodal: conversaciones multi-turno con capturas de pantalla o fotos de producto, manteniendo el historial completo en contexto.
- RAG sobre corpus grandes: la ventana de 256K permite inyectar decenas de fragmentos recuperados sin truncar, reduciendo la perdida de informacion tipica del chunking agresivo.
- Procesamiento de imagenes medicas o tecnicas en local: al ejecutarse en un DGX Spark o una GPU de 32 GB, el modelo puede desplegarse en entornos con requisitos de privacidad estrictos.
- Agentes autonomos con tool calling: el modelo puede orquestar llamadas a APIs y razonar sobre resultados intermedios, apoyandose en la decodificacion especulativa MTP para reducir el coste por paso.
- Transcripcion y resumen de reuniones con material visual (pizarras, diapositivas): combinacion de vision y contexto largo en una sola inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la fidelidad de la cuantizacion frente al checkpoint BF16 original:

| Metrica | Valor |
|---|---:|
| Concordancia top-1 (greedy) | 93,70% |
| KLD media (float64, vocabulario completo) | 0,0290 |

## Requisitos de hardware

- VRAM de pesos en dispositivo: 21,81 GiB (23,42 GB) en 3 shards de tronco mas el parche MTP.
- Sidecar n-gram: 38,15 GiB (40,96 GB) en BF16, servido por streaming desde NVMe por defecto (0 bytes de VRAM); opcion de mantenerlo en RAM del host con 64 GB o mas.
- Cache KV de atencion completa (10 capas QSA + 1 MTP): ~6.195 B/token en Q4, ~11.827 B/token en Q8 y 22.528 B/token en FP16; mas ~0,25 GiB fijos de estado GDN/convolucion y ~1,5 GiB de scratch de runtime.
- GPU de 24 GB (RTX 4090, RTX 3090): contexto maximo estimado de hasta 64K con KV en Q4.
- GPU de 32 GB (RTX 5090): contexto completo de 262K con KV en Q4 (~25,1 GiB totales), Q8 (~26,4 GiB) o FP16 (~29,1 GiB).
- 48 GB o mas, o un DGX Spark: contexto completo con KV FP16 y n-gram en RAM (~29,1 GiB).
- Motor de inferencia: ExLlamaV3 (libreria `exllamav3`); el autor publica una receta de servicio para RTX 4090 y DGX Spark.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento de tareas ni de modelos alternativos comparables, por lo que no es posible establecer una comparativa rigurosa sin inventar cifras. Como referencia estructural, el propio modelo base Qwen4-35B-A3B en BF16 seria la alternativa de maxima calidad pero requiere mucha mas VRAM (el repo cuantizado ocupa 64,4 GB en disco frente a los 23,42 GB residentes en GPU de esta version).

## Limitaciones y advertencias

- El metodo de cuantizacion SAGE es propietario y no esta publicado; no es posible auditar como se asigna la precision por tensor.
- La concordancia top-1 del 93,70% implica que aproximadamente 6 de cada 100 tokens greedy difieren del modelo BF16; en tareas sensibles a la precision (codigo, matematicas) esto puede acumular errores.
- El sidecar n-gram de 38,15 GiB debe residir en NVMe o RAM del host; sin ese almacenamiento el modelo no funciona correctamente.
- El contexto maximo en GPUs de 24 GB queda limitado a ~64K, muy por debajo de los 262K nativos.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de sesgo ni de robustez en la informacion disponible.
- Idiomas: los tags solo garantizan ingles y "multilingue" sin detalle; el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card del modelo base para condiciones adicionales.
- El repositorio tiene muy poca traccion (109 descargas, 2 likes) y fue creado en diciembre de 2026; no hay evidencia de validacion independiente de las metricas reportadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vcruz305/Qwen4-35B-A3B-SAGE-REXL3-4.65bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de servicio (RTX 4090 y DGX Spark): https://github.com/vcruz305/Qwen4-35B-A3B-SAGE-EXL3-recipe
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
