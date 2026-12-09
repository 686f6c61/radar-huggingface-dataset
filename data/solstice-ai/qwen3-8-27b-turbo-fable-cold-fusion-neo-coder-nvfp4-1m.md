# Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-NVFP4-1M

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NVFP4-1M es un checkpoint de servicio cuantizado en NVFP4 (4 bits con microscaling de dos niveles) publicado por Solstice-AI sobre el modelo base de DavidAU Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU. Se trata de un derivado de la familia Qwen 3.8 de 27B, sometido a un merge de pesos GAIN (Guided Activation Interleaved Normalization) por parte de DavidAU, una ablación de alineamiento del Proyecto Heretic y, finalmente, una extensión de contexto a 1.048.576 tokens mediante escalado YaRN del RoPE. El pipeline declarado es image-text-to-text, con un proyector multimodal `mmproj-BF16.gguf` empaquetado.

El modelo resuelve el problema de desplegar un modelo de razonamiento y código de ~27B con contexto ultralargo en hardware NVIDIA Blackwell (B200, GB200, RTX 5090) aprovechando los Tensor Cores FP4. La cuantización NVFP4 con formato `compressed-tensors` permite servir el checkpoint en vLLM y SGLang con detección automática del esquema, y el repo ocupa 20,6 GB en total. La arquitectura declarada es híbrida: un 75% de capas de atención lineal GDN (Gated Delta Recurrent Network) con complejidad O(1) de memoria y un 25% de atención global GQA.

La relevancia actual del checkpoint es doble: por un lado, es una de las primeras publicaciones que combina contexto de 1M tokens con cuantización FP4 nativa para Blackwell; por otro, la model card declara una comparativa empírica de 9 victorias sobre 9 disciplinas frente a Claude Opus 4.6 Max bajo el harness de Claude Code. Esas cifras proceden exclusivamente de la documentación del autor y no se han verificado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 75% capas de atención lineal GDN (Gated Delta Recurrent Network) + 25% atención global GQA |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) vía YaRN; contexto nativo del base 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits, microscaling de dos niveles), 8-bit, compressed-tensors; GGUF disponible en tags |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), GGUF, mmproj-BF16.gguf para visión |
| Tamano del repo | 20,6 GB |
| Pipeline | image-text-to-text |
| Modelo base | DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU |
| Hardware objetivo | NVIDIA Blackwell (B200, GB200, RTX 5090) |
| Decodificacion especulativa | MTP (Multi-Token Prediction), 2 tokens por forward pass |
| Descargas / likes | 531 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido en el que el 75% de las capas emplean atención lineal GDN, con complejidad de memoria O(1) respecto a la longitud de secuencia, y el 25% restante usa atención global con Grouped-Query Attention. Esta combinación busca mantener calidad de atención global a larga distancia sin el coste cuadrático completo. Sobre el modelo base, DavidAU aplicó un merge de pesos denominado GAIN (Guided Activation Interleaved Normalization), que según la model card intercala pesos de razonamiento de distintos checkpoints sin degradación. Posteriormente se aplicó una ablación de vectores de rechazo (Proyecto Heretic), que elimina el comportamiento de negativa corporativa del modelo.

La extensión de contexto a 1M tokens se realiza mediante escalado YaRN del RoPE sobre el contexto nativo de 262K tokens. El checkpoint incorpora cabezas de decodificación especulativa MTP de doble flujo que generan dos tokens por forward pass, con una aceleración declarada de 1,72x a 2,20x. La cuantización NVFP4 utiliza microscaling de dos niveles sobre los Tensor Cores FP4 de Blackwell, lo que según el autor duplica el throughput de cómputo frente a GEMM INT4 estándar manteniendo el rango dinámico de punto flotante. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de hasta 1M tokens.
- Razonamiento explícito con cadena de pensamiento (etiquetas think) y modo de razonamiento extendido.
- Generación y depuración de código, con especial énfasis declarado en tareas de ingeniería de software agéntica (SWE-bench Pro, LiveCodeBench v6, QwenSWEBench).
- Control autónomo de sistemas operativos de escritorio y móviles (OSWorld-Verified, AndroidWorld).
- Seguimiento de restricciones complejas en instrucciones (IFBench) y flujos de trabajo multi-archivo de largo horizonte (CoWorkBench).
- Multimodalidad visión-lenguaje mediante el proyector `mmproj-BF16.gguf`: comprensión de esquemas arquitectónicos, interfaces de código y fotogramas de vídeo con modelado espacial-temporal 3D.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Sin mecanismo de rechazo por alineamiento (ablación Heretic), orientado a desarrollo de sistemas y seguridad.
- Soporte declarado de decodificación especulativa MTP integrada en el checkpoint.

## Casos de uso

- Ingeniería de software agéntica en producción: el modelo puede resolver issues de repositorios completos y ejecutar parches multi-archivo, apoyándose en la ventana de 1M tokens para cargar árboles de proyecto y trazas de CI/CD sin truncar contexto.
- Depuración de repositorios grandes: con 1M tokens de contexto se pueden incluir varios módulos, tests y logs de fallo en un único prompt, lo que reduce la necesidad de recuperación externa y facilita el razonamiento sobre dependencias cruzadas.
- Automatización de control de escritorio: adecuado para agentes que operan interfaces gráficas (OSWorld-Verified, 84,3% declarado), como suites de pruebas end-to-end o asistentes de soporte técnico que reproducen pasos en un SO real.
- Automatización móvil y QA de aplicaciones: el rendimiento declarado en AndroidWorld (81,9%) lo sitúa como candidato para pipelines de pruebas de regresión sobre emuladores y dispositivos reales.
- Asistente de análisis de documentación técnica extensa: la combinación de contexto de 1M tokens y visión permite procesar manuales, diagramas de arquitectura y capturas de interfaz en una misma sesión para responder consultas de integración.
- Generación de código en pipelines de CI/CD: al servir en vLLM o SGLang con NVFP4, se puede desplegar como servicio de revisión automática de pull requests con latencia reducida gracias a MTP y a la cuantización FP4.
- Investigación en seguridad y análisis de sistemas: la ablación de rechazo permite analizar código malicioso, técnicas de explotación y configuraciones de hardening sin bloqueos del modelo, en entornos controlados.
- Procesamiento de vídeo y esquemas técnicos: el proyector multimodal con modelado espacial-temporal 3D habilita la extracción de información de fotogramas y diagramas para documentación automatizada.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor. Se evaluaron bajo el harness de Claude Code con contexto de 256K tokens, temperatura 1,0 y top_p 0,95.

| Suite | Enfoque | Qwen3.8-27B TURBO | Claude Opus 4.6 Max | Margen |
|---|---|---|---|---|
| SWE-bench Pro | Ingeniería de software agéntica | 61,7% | 53,4% | +8,3% |
| LiveCodeBench v6 | Resolución de problemas en tiempo real | 90,3% | 88,8% | +1,5% |
| QwenSWEBench | Depuración de repositorio completo | 79,0% | 63,8% | +15,2% |
| OSWorld-Verified | Control de SO de escritorio | 84,3% | 72,7% | +11,6% |
| AndroidWorld | Autonomía en SO móvil | 81,9% | 62,0% | +19,9% |
| IFBench | Seguimiento de restricciones complejas | 79,5% | 62,5% | +17,0% |
| CoWorkBench | Flujos multi-archivo de largo horizonte | 70,7% | 68,2% | +2,5% |
| ARC-C (Challenge) | Abstracción científica de frontera | 735 (8-bit) / 719 (4-bit) | ~710-720 | Tier frontera |
| ARC-E (Easy) | Razonamiento de sentido común | 882 | ~870 | Por encima |

No se han publicado resultados independientes que verifiquen estas cifras en la información disponible. Las comparaciones con Claude Opus 4.6 Max no incluyen detalles sobre el número de ejecuciones, varianza ni metodología de agregación.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 20,6 GB, por lo que la cuantización NVFP4 requiere aproximadamente 21-24 GB de VRAM para pesos, más overhead de KV cache. Con contexto de 1M tokens la KV cache crece de forma significativa, aunque las capas GDN lineales la reducen frente a un transformer denso equivalente.
- GPU recomendadas: NVIDIA B200, GB200 y RTX 5090 (Blackwell, con soporte nativo de Tensor Cores FP4). El checkpoint está calibrado para estas arquitecturas.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) con la cuantización NVFP4 a contextos moderados. En GPUs sin soporte FP4 nativo (Ada Lovelace, Ampere) el rendimiento se degrada y puede requerir de-cuantización o el uso de la variante GGUF.
- Opciones de despliegue: vLLM (detección automática del formato `compressed-tensors`), SGLang, llama.cpp/Ollama mediante los pesos GGUF del repo, y el proyector `mmproj-BF16.gguf` para el pipeline multimodal.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo. El autor declara una aceleración de 1,72x a 2,20x por MTP y un throughput FP4 de hasta el doble que GEMM INT4 estándar en Blackwell.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NVFP4-1M | ~26,9B | 1M (YaRN) | Apache 2.0 | safetensors NVFP4, GGUF | Cuantización Blackwell, ablación Heretic, MTP |
| DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU | ~27B | 262K nativo | Apache 2.0 | safetensors, GGUF | Modelo base sin extensión YaRN ni NVFP4 |
| Claude Opus 4.6 Max (referencia cerrada) | no disponible | no disponible | Propietaria | API | Referencia de comparación declarada por el autor |
| Qwen3 estándar de tamaño similar | ~27B | 128K-262K | Apache 2.0 | safetensors, GGUF | Sin merge GAIN ni ablación; cifras no disponibles en esta ficha |

La comparativa se limita a los modelos mencionados en la información disponible. No se dispone de datos de benchmarks de las alternativas Qwen3 estándar para establecer una comparación cuantitativa verificable.

## Limitaciones y advertencias

- Las cifras de benchmarks proceden únicamente de la model card del autor y no han sido verificadas de forma independiente; deben tratarse como declaraciones no auditadas.
- La ablación de alineamiento (Proyecto Heretic) elimina los mecanismos de rechazo, lo que implica riesgo de generar contenido dañino, instrucciones peligrosas o código malicioso sin filtro. No es apto para despliegues orientados al público sin capas de moderación externas.
- Riesgo de alucinación inherente a los modelos de razonamiento; la ventana de 1M tokens puede amplificar la confianza en contexto irrelevante o contradictorio.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La extensión a 1M tokens mediante YaRN puede degradar la calidad de atención en posiciones intermedias; la model card solo declara estabilidad en rangos largos, sin datos por posición.
- El rendimiento óptimo depende de hardware Blackwell con soporte FP4; en GPUs anteriores el checkpoint pierde su ventaja principal y puede requerir conversión.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base incorpora un merge de pesos y una ablación que pueden plantear cuestiones de atribución y responsabilidad no resueltas en la documentación.
- El número de descargas (531) y de likes (0) indica una adopción todavía muy limitada, con escasa validación comunitaria.
- No se documentan la composición del dataset de entrenamiento ni las fases de alineamiento, lo que dificulta evaluar sesgos y cobertura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NVFP4-1M
- Modelo base (DavidAU): https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Perfil del autor del merge: https://huggingface.co/DavidAU
- Perfil de Solstice-AI: https://huggingface.co/Solstice-AI
- Banner del proyecto: https://cdn-uploads.huggingface.co/production/uploads/67c2e844e0921a5410eec10a/Y5M42dCag2f7Fc6fDtV0Z.jpeg
