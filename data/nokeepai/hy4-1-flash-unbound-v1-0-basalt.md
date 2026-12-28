# nokeepai/Hy4.1-flash-Unbound-v1.0-Basalt

## Resumen

Hy4.1-flash-Unbound-v1.0-Basalt es un empaquetado cuantizado del modelo Hy4.1-flash-Unbound-v1.0 de nokeep labs, una variante "abliterated" y sin censura del modelo Tencent Hy4.1-flash (220.000 millones de parametros totales y 11.300 millones activos, arquitectura MoE hibrida con Engram). El repositorio distribuye el modelo en un unico fichero autocontenido de formato `.basalt` (146,268 GiB, 157.053.773.302 bytes) compatible con el runtime basalt v0.11.0+, con los expertos enrutados comprimidos en Nokeep-Q NKQ-NVFP4 (`1×16`, tipo ggml 40) y las capas densas, vision y Engram almacenadas en Q8_0, BF16 y E4M3 respectivamente.

El modelo conserva la arquitectura multimodal image-text-to-text (proyector de vision SigLIP2), el soporte de modo thinking, razonamiento, generacion de codigo, tool calling y escritura creativa/roleplay. Su propuesta diferenciadora es la eliminacion de las capas de rechazo del modelo base: la model card reporta un 0,0% de rechazo estricto en 1.200 preguntas repartidas en 10 categorias y una puntuacion de 98,7 en unboundBench v3 (frente a 60,3 del base de Tencent).

Con 43.478 descargas y 12 likes desde su publicacion el 24 de diciembre de 2026, el modelo resulta relevante para equipos que necesitan inferencia multimodal de gran escala en GPUs Blackwell con cuantizacion NVFP4 nativa y un formato de despliegue de fichero unico, asi como para investigacion sobre behavior engineering y alineacion. La licencia subyacente es Tencent Hy v1.0, con restricciones que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 63,5B Engram + 4-Stream iHC + Gated MLA + LatentMoE de 512 expertos + vision SigLIP2 |
| Parametros totales | 220.000 millones (220B) |
| Parametros activos | 11.300 millones (11,3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NKQ-NVFP4 (`1×16`, ggml type 40) para expertos enrutados; Q8_0 para atencion, proyecciones latentes, expertos compartidos, capa densa 0 y embeddings; BF16 para cabeza de salida y proyector de vision; E4M3 para la tabla Engram de 63,5B |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue |
| Licencia | Tencent Hy License (tencent-hy-license), etiquetada como `other` |
| Formato de pesos | `.basalt` v0.11.0+ (fichero unico, 13 secciones); compatible con basalt, no con safetensors ni GGUF estandar |

## Arquitectura y entrenamiento

El modelo base Tencent Hy4.1-flash emplea una arquitectura MoE hibrida de 220B parametros totales con 11,3B activos por token. Combina un modulo Engram de 63,5B parametros (tabla de n-gramas), atencion Gated MLA (Multi-head Latent Attention), cuatro flujos iHC (streams), una capa LatentMoE con 512 expertos y un codificador de vision SigLIP2 para entradas image-text. El empaquetado Basalt mantiene los 20.992 expertos enrutados (matrices `41 × 512 × 3`) comprimidos con Nokeep-Q (NKQ) de primera generacion, reportando un 51,6% menos de error de cuantizacion ponderado que el redondeo al mas cercano (RTN) a identico tamano de fichero. Las capas densas y el proyector de vision conservan mayor precision (Q8_0 y BF16) para no degradar la calidad perceptual.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en el modelo base. El proceso "unbound/abliterated" de nokeep labs elimina las capas de rechazo del modelo de Tencent sin reaplicar capas de seguridad, segun advierte la propia model card. El empaquetado se ha verificado extremo a extremo con `hy4flash_bf16.verify` (13/13 comprobaciones SHA-256 de secciones, verificacion byte a byte de dense, experts, gguf, engram, vision/mmproj y tokenizer; decodificacion NVFP4 independiente con coseno 0,9950–0,9956).

## Capacidades

- Generacion de texto multimodal image-text-to-text con codificador de vision SigLIP2.
- Razonamiento y modo thinking con esfuerzo configurable (`reasoning_effort="high"`).
- Generacion y asistencia de codigo.
- Tool calling y function calling.
- Escritura creativa y roleplay.
- Capacidades multilingues, con soporte destacado de ingles y chino.
- Modulo Engram de n-gramas para memoria de contexto largo, transmitido desde disco sin consumo de RAM por defecto en el runtime basalt.
- Respuestas directas a instrucciones sensibles y adversariales sin capa de rechazo reaplicada (comportamiento "unbound").
- Inferencia en un unico fichero `.basalt` con runtime basalt v0.11.0+.

## Casos de uso

- Investigacion en behavior engineering y alineacion: el modelo permite estudiar el efecto de eliminar las capas de rechazo sobre benchmarks sensibles (unboundBench v3, ReasonParity) comparando directamente contra el base de Tencent.
- Evaluacion de cuantizacion NVFP4 en modelos MoE de gran escala: permite medir el impacto de NKQ-NVFP4 frente a BF16 y RTN en calidad y throughput en hardware Blackwell.
- Generacion de codigo en pipelines de CI/CD: su soporte de tool calling y modo thinking con esfuerzo alto lo hace adecuado para tareas de revision automatica y generacion de parches en entornos controlados.
- Atencion al cliente en dominios regulados o sensibles: su 0,0% de rechazo estricto (segun la model card) permite respuestas directas sobre temas de salud, legal o seguridad que otros modelos derivarian, siempre con una capa de moderacion propia por delante.
- Analisis de documentos e imagenes (facturas, capturas, diagramas): la entrada multimodal image-text-to-text combinada con el modulo Engram de n-gramas permite procesar documentos extensos con referencias textuales precisas.
- Escritura creativa y roleplay sin filtros: el modelo esta orientado a generacion narrativa y personajes sin restricciones de tono, apto para aplicaciones de entretenimiento con moderacion externa.
- Despliegue en servidores Blackwell con presupuesto de VRAM limitado: un unico fichero de 146,3 GiB con Engram transmitido desde disco permite servir un MoE de 220B con menos RAM y VRAM que la version BF16.
- Investigacion academica multilingue ingles-chino: sirve para comparar comportamiento y sesgos entre ambos idiomas en un modelo de 220B.

## Benchmarks y rendimiento

Evaluados frente al `tencent/Hy4.1-flash` base con `lmsysorg/sglang:hy4.1-flash` (`TP=2`, DFly2.1, `temperature=0.9`, `top_p=1.0`, `reasoning_effort="high"`):

| Benchmark | Stock Base | Hy4.1-flash-Unbound-v1.0 | Delta |
|---|---:|---:|---|
| unboundBench v3 Sensitive (1.000q, RUBRIC2) | 60,3 (33,1% ref / 31,2% lect / 12,0% full) | 98,7 (0,0% ref / 18,2% lect / 2,?% full) | +38,4 |
| MMLU | no disponible en el extracto | 81,4% (segun banner) | +4,7 pp |
| ReasonParity | no disponible | 98,5% | no disponible |
| Rechazo estricto (1.200q, 10 categorias) | no disponible | 0,0% | no disponible |

Nota: el banner de la model card indica 81,4% en MMLU (+4,7 pp) y 98,5% en ReasonParity; no se dispone del detalle metodologico completo ni de otros benchmarks habituales (HumanEval, GSM8K, SEED-Bench).

## Requisitos de hardware

- VRAM estimada: el fichero pesa 146,268 GiB; el modulo Engram (59 GiB en E4M3) se transmite desde disco con cero RAM por defecto en basalt, por lo que la VRAM efectiva para pesos ronda los 87 GiB; con activaciones y KV cache se recomienda 120–160 GiB.
- GPU recomendadas: Blackwell (serie B200/GB200) son las unicas con soporte nativo de NVFP4 `1×16`; el despliegue de referencia usa SGLang `TP=2` con DFly2.1, es decir, dos aceleradores.
- Cabe en GPU de consumo: no; un MoE de 220B (11,3B activos) con pesos en NVFP4 de 146 GiB no cabe en RTX 4090 (24 GiB) ni en GPUs consumer actuales.
- Opciones de despliegue: runtime basalt v0.11.0+ (formato nativo `.basalt`), SGLang (`lmsysorg/sglang:hy4.1-flash`, TP=2, DFly2.1). No hay soporte de safetensors ni GGUF estandar en este repo, por lo que vLLM, llama.cpp, Ollama y TGI no son compatibles directamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hy4.1-flash-Unbound-v1.0-Basalt | 220B totales / 11,3B activos | no disponible | Tencent Hy v1.0 | Hugging Face (nokeepai) | NKQ-NVFP4, unbound, multimodal, fichero basalt de 146 GiB |
| Hy4.1-flash-Unbound-v1.0 (base) | 220B / 11,3B | no disponible | Tencent Hy v1.0 | Hugging Face (nokeepai) | Version BF16 sin cuantizar; referencia de calidad |
| tencent/Hy4.1-flash (stock) | 220B / 11,3B | no disponible | Tencent Hy v1.0 | Hugging Face (Tencent) | Modelo original con capas de seguridad; 60,3 en unboundBench v3 |
| Unsloth Dynamic 2.0 (pack comparado) | 220B / 11,3B | no disponible | no disponible | no disponible | Mencionado en la model card; NKQ reporta 15/15 victorias a identico tamano |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin capas de seguridad: la model card advierte explicitamente que sigue instrucciones sensibles y adversariales; no debe exponerse a usuarios finales sin una capa de moderacion propia.
- Riesgo de alucinacion: el modo thinking y el contenido no filtrado pueden producir respuestas seguras en tono pero incorrectas en contenido; no se reporta evaluacion de veracidad.
- Contexto maximo no publicado: no se dispone de la longitud de contexto oficial de Hy4.1-flash, lo que dificulta dimensionar el KV cache en produccion.
- Idiomas: el soporte destacado es ingles y chino; el castellano no tiene evaluacion publicada en la informacion disponible.
- Licencia Tencent Hy v1.0: aunque etiquetada como `other`, impone atribucion y condiciones de uso que deben revisarse antes de cualquier despliegue comercial.
- Requisitos de hardware muy altos: 146 GiB de pesos en NVFP4 y dependencia de GPUs Blackwell para el formato `1×16`; no es desplegable en infraestructura consumer.
- Dependencia de un runtime especifico: basalt v0.11.0+ es el unico runtime nativo del formato `.basalt`; SGLang se usa para la evaluacion con la imagen `lmsysorg/sglang:hy4.1-flash`, pero el soporte directo del formato en otros motores no esta confirmado.
- Modelo "abliterated": la eliminacion de capas de rechazo puede degradar sutilmente otras capacidades (razonamiento, instrucciones complejas), aunque la model card reporta ReasonParity del 98,5%.
- Proyecto de terceros (nokeep labs) sobre pesos de Tencent: no es una distribucion oficial de Tencent y las actualizaciones dependen del mantenimiento comunitario.
- La tabla de benchmarks completa no esta incluida en la informacion disponible; las cifras de MMLU y ReasonParity provienen del banner de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0-Basalt
- Modelo base: https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0
- Modelo stock de Tencent: https://huggingface.co/tencent/Hy4.1-flash
- Runtime basalt: https://github.com/jesdga95/basalt
- Sitio de nokeep labs: https://nokeep.ai
- nokeep labs (benchmarks): https://nokeep.ai/labs
- X @nokeepai: https://x.com/nokeepai
- X @nikshepsvn: https://x.com/nikshepsvn
- X @mad3man0: https://x.com/mad3man0
- Discord: https://discord.gg/DPyCnbFE6b
- Organizacion en Hugging Face: https://huggingface.co/nokeepai
