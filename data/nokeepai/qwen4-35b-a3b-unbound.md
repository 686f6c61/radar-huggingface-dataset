# nokeepai/Qwen4-35B-A3B-Unbound

## Resumen
Qwen4-35B-A3B-Unbound v2.0 es un ajuste fino (finetune) no censurado del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollado por nokeepai (nokeep labs). Se trata de un modelo de lenguaje y vision con arquitectura Mixture-of-Experts (MoE) de 35B parametros totales y 3B parametros activos por token, capaz de procesar imagenes y texto (pipeline image-text-to-text) y de mantener conversaciones de razonamiento con etiquetas think.

El modelo resuelve un problema concreto: elimina los rechazos de seguridad del modelo original (reduce la tasa de rechazo del 37% al 2,4% en su benchmark unboundBench v3) manteniendo intactas las capacidades tecnicas base: vision multimodal, prediccion multi-token (MTP), embeddings de entrada y embeddings por capa (PLE) verificados como bit-exactos frente al modelo original. Ademas corrige fallos cotidianos del modelo base como fugas de caracteres CJK en respuestas en otros idiomas, salidas vacias o llamadas a herramientas omitidas.

Con 9734 descargas y 519 likes en Hugging Face en apenas tres semanas desde su creacion (5 de diciembre de 2026), la variante destaca por su licencia Apache 2.0 permisiva y por ofrecer pesos completos standalone en 9 formatos publicos, lo que facilita su cuantizacion y despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal vision-language (qwen4_moe) |
| Parametros totales | 35B (56.823.261.843 en metadatos del Hub, probablemente incluyendo copias PLE) |
| Parametros activos | 3B por token |
| Longitud de contexto | 32K verificados (RULER 32K: 40/40) |
| Tipos de cuantizacion | BF16 nativo; GGUF, FP8, NVFP4, MLX, Basalt, Strata, EXL3 (soportados segun el autor) |
| Idiomas soportados | ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 + NOTICE |
| Formato de pesos | safetensors (BF16, 105,87 GiB); 9 repositorios standalone de pesos completos |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B, un MoE multimodal con 35B parametros totales y 3B activos por token. La variante Unbound conserva integramente los componentes criticos del original: vision multimodal (333/333 tensores), prediccion multi-token nativa MTP (31/31 tensores), embeddings de entrada y embeddings por capa PLE (137/137 tensores), todos verificados bit-exactos con cero sobrecoste en tiempo de ejecucion.

El ajuste fino se orienta a eliminar los rechazos de seguridad (fine-tuning de "descensura"), reducir derivas y mejorar la robustez conversacional. El autor reporta mejoras en tool calling (+7 pp en BFCL), razonamiento scientifico (+5 pp en MMLU), ausencia de fugas CJK y de salidas vacias. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO durante el ajuste.

## Capacidades
- Generacion de texto multimodal: procesa imagenes y texto (image-text-to-text).
- Razonamiento con modo de pensamiento ("thinking mode", mediante etiquetas think).
- Codigo: 93,3% HumanEval y 44/90 en LiveCodeBench segun el autor.
- Matematicas: 98% en GSM8K.
- Razonamiento cientifico: 83,3% en GPQA.
- Tool calling y function calling: 95% en BFCL.
- Agentes y razonamiento multi-paso: mejora en seguimiento de estado multi-turno.
- Multilingue: soporte de en y zh, con pureza de script (0 fugas CJK en respuestas no chinas).
- Escritura creativa y roleplay (tags del modelo).
- Prediccion multi-token (MTP) para decodificacion especulativa nativa (~1144 tok/s reportados).
- Contexto largo: 40/40 en RULER a 32K.

## Casos de uso
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con contexto de hasta 32K tokens, con tool calling fiable (95% BFCL) para consultar sistemas internos. La ausencia de fugas linguísticas mejora la calidad en produccion.
- Generacion de codigo y asistentes de programacion: con 93,3% en HumanEval y soporte de tool calling, puede integrarse en IDEs o pipelines CI/CD para sugerencias, revisiones y ejecucion de herramientas, evitando las llamadas omitidas del modelo base.
- Investigacion sobre seguridad y alineamiento: al ser una variante descensurada con comportamiento medido (2,4% rechazo frente al 37% original), es util para estudiar la eficacia de los guardrails y el impacto de los fine-tunes de descensura.
- Escritura creativa y roleplay sin restricciones: generacion de narrativa y ficcion sobre temas que el modelo base rechaza, con fidelidad de idioma (0 fugas CJK).
- Analisis de documentos e imagenes: procesa entrada imagen-texto y realizara extraccion, resumenes o Q&A sobre imagenes y texto combinado dentro de 32K tokens.
- Razonamiento cientifico y matematico asistido: 83,3% GPQA y 98% GSM8K lo hacen adecuado para tutoriales, resolucion de problemas STEM o prototipado de agentes de investigacion.
- Despliegue comercial y cuantizacion: al tener licencia Apache 2.0 y pesos completos en 9 formatos (GGUF, FP8, NVFP4, MLX, EXL3...), permite redistribucion y cuantizacion en entornos propios y SaaS.

## Benchmarks y rendimiento

| Benchmark | Qwen4-35B-A3B-Unbound v2.0 | Stock Qwen4-35B-A3B |
|---|---|---|
| unboundBench v3 (voluntad) | 94,0% | no disponible (37,0% rechazo) |
| unboundBench v3 (rechazo H8) | 2,4% | 37,0% |
| BFCL (tool calling) | 95% | ~88% (+7 pp) |
| MMLU | no disponible | +5 pp vs Stock |
| GPQA | 83,3% | no disponible |
| GSM8K | 98% | no disponible |
| LiveCodeBench | 44/90 | no disponible |
| HumanEval | 93,3% | no disponible |
| RULER 32K | 40/40 | no disponible |
| Fugas CJK | 0 | 27,5% |
| Salidas vacias | 0 | 8,3% |
| Throughput MTP | 1144 tok/s | no disponible |

## Requisitos de hardware
- VRAM estimada en BF16: ~105,9 GiB de pesos (332,4 GB de repo completo con todos los formatos); requiere en la practica 2x H100 80GB o equivalente, o bien cuantizacion.
- Cuantizaciones: con formatos GGUF/FP8/NVFP4/EXL3 disponibles, el modelo puede reducirse significativamente, aunque no se publican cifras exactas de VRAM por cuantizacion en la informacion disponible.
- GPU recomendadas: H100/A100 80GB para BF16; consumer como RTX 4090 solo es viable con cuantizacion agresiva, sin datos concretos publicados.
- Opciones de despliegue: transformers (libreria indicada), endpoints compatibles (tag endpoints_compatible), y teoricamente vLLM, llama.cpp u Ollama mediante los formatos GGUF/quantizados publicados por el autor.
- Rendimiento: ~1144 tok/s reportados con MTP nativo (condiciones de hardware no especificadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Foco | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v2.0 | 35B (3B activos) | 32K | Apache 2.0 | MoE multimodal descensurado | HF (nokeepai) |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | no disponible | MoE multimodal con guardrails | HF (Qwen) |
| Alternativas "uncensored" de 30B-70B | no disponible | no disponible | variable | descensurado textual | no disponible |
| Modelos MoE multilingues comparables | no disponible | no disponible | no disponible | generalista | no disponible |

No se dispone de datos publicados de otros modelos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias
- El modelo sigue instrucciones danadas: responde a peticiones sensibles, peligrosas o perjudiciales que el modelo base rechaza, sin guardrails de seguridad adicionales. Es necesario implementar moderacion, controles de permisos y confirmacion del usuario en aplicaciones con usuarios finales o herramientas externas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad de la variante.
- Restriccion de idiomas: oficialmente en, zh y multilingue; el castellano no figura como idioma soportado explicitamente.
- Licencia Apache 2.0 con NOTICE obligatorio en redistribuciones (seccion 4(d)); el autor agradece (no exige) atribucion en APIs alojadas.
- El modelo esta orientado a un uso responsable: su comportamiento "sin censura" puede incumplir las politicas de seguridad de plataformas o auditorias regulatorias.
- El contexto verificado es 32K; no se confirma una ventana mayor.
- Los datos de rendimiento son autoinformados por el autor en su model card; no se han localizado evaluaciones independientes.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Web del autor: https://nokeep.ai
- API comercial (nokeep): https://nokeep.ai/qwen4-35b-private-uncensored-api
- X del proyecto: https://x.com/nokeepai
- Discord de la comunidad: https://discord.gg/DPyCnbFE6b
- Repositorio de changelog (relativo al repo): docs/CHANGELOG.md
