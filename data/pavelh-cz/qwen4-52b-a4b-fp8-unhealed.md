# PavelH-cz/Qwen4-52B-A4B-FP8-Unhealed

## Resumen
Qwen4-52B-A4B-FP8-Unhealed es una cuantización en FP8 del modelo Qwen4-35B-A3B, publicada por el usuario PavelH-cz en Hugging Face. El modelo original lo desarrolla Qwen (Alibaba) y pertenece a la arquitectura Qwen4, un modelo MoE multimodal (image-text-to-text) construido sobre una combinación híbrida de atención lineal y atención dispersa. El repositorio contiene pesos y configuración en formato safetensors para Transformers, vLLM y SGLang.

La versión base dispone de 35.000 millones de parámetros con 3.000 millones activados, más 20.000 millones de parámetros de embeddings n-gram y 2.000 millones para el módulo MTP. La cuantización a FP8 reduce la huella de memoria del checkpoint a 78,1 GB, lo que facilita su despliegue en infraestructuras con disponibilidad limitada de HBM.

Es relevante porque la familia Qwen4 introduce una ventana de contexto nativa de 1.048.576 tokens, orientada a tareas agénticas de largo horizonte (desarrollo frontend, automatización de flujos profesionales, Modelado 3D) con una eficiencia de caché notablemente superior a la de transformers densos equivalentes. La licencia Apache 2.0 permite uso comercial sin restricciones documentadas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet + Qwen Sparse Attention + MoE con gated residual y n-gram embeddings |
| Parametros totales | 73.820.890.323 (35B LM + 20B n-gram embeddings + 2B MTP, según model card; metadatos del Hub reportan 73,82B en pesos completos) |
| Parametros activos | 3B (MoE: 8 expertos enrutados + 1 compartido entre 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | FP8 (checkpoint publicado); apto para otras cuantizaciones vía frameworks que lo soporten |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers; composición 78,1 GB) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen4 descrita en la model card: 40 capas dispuestas en 10 bloques que alternan 3×(Gated DeltaNet → MoE) con 1×(Qwen Sparse Attention → MoE). Gated DeltaNet emplea atención lineal con 32 cabezas V y 16 cabezas QK, dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas Q, 2 cabezas KV, dimensión 256, RoPE parcial (64) e indexador MQA (4 cabezas Q, 1 KV compartida, dim 128) con presupuesto de 512 bloques o 2048 tokens. El MoE tiene 256 expertos con dimensión intermedia 512 y gated residual de 4 ramas con rango de cuello de botella 256. Los n-gram embeddings (bigramas y trigramas) se aplican en la capa 2.

El módulo MTP (1 capa, entrenado multi-step) se actualizó el 7 de diciembre de 2026 para acelerar la decodificación sin modificar los pesos principales. El modelo se ha entrenado con pre-entrenamiento y post-entrenamiento según la model card; no se detalla el volumen de tokens ni el uso específico de RLHF o DPO. El checkpoint publicado es una cuantización FP8 realizada por un tercero (PavelH-cz), no la versión oficial de Qwen.

## Capacidades
- Generación de texto multimodal (image-text-to-text, pipeline declarado en el Hub).
- Razonamiento agéntico de largo horizonte con varios niveles de esfuerzo de pensamiento.
- Programación y desarrollo frontend, con soporte para herramientas profesionales de software (3D, videojuegos).
- Atención a secuencias muy largas gracias a la ventana nativa de 1M tokens y a la caché reducida del híbrido lineal-disperso.
- Uso con límite de interacción reducido e indicaciones de pensamiento más concisas que generaciones anteriores.
- Compatible con servidores estándar de inferencia (Transformers, vLLM, SGLang, TokenSpeed), lo que suele habilitar tool calling y function calling en la capa servida.
- Multilingüe: no disponible (los idiomas no se listan en la información proporcionada).

## Casos de uso
- Automatización de flujos profesionales de trabajo (Work360, AutomationBench): el modelo está optimizado para tareas de larga duración donde la ventana de 1M tokens y la reducción de rondas de interacción disminuyen el coste total.
- Desarrollo frontend asistido: la capacidad de programación visual y la decodificación rápida permiten generar y depurar componentes UI en sesiones multi-turno con contexto de repositorio completo.
- Agentes autónomos con herramientas: combinado con vLLM o SGLang y MTP activado, es adecuado para pipelines con múltiples llamadas a herramientas donde la latencia por token es crítica.
- Análisis de documentos extensos con imágenes: la vista image-text-to-text y el contexto de 1M tokens permiten procesar informes largos, capturas o diagramas en una sola pasada.
- Modelado 3D y generación de activos en herramientas profesionales: apropiado por el entrenamiento en flujos de software de creación y el bajo coste por tarea.
- Inferencia en entornos con HBM limitada: la cuantización FP8 a 78,1 GB permite servir el modelo en un nodo único y reducir el número de GPU respecto a la versión BF16.
- Investigación sobre arquitecturas híbridas: el checkpoint sirve como referencia pública para reproducir el diseño Gated DeltaNet + Sparse Attention en FP8.

## Benchmarks y rendimiento
No se han publicado resultados numéricos de benchmarks en la información disponible. La model card incluye únicamente una imagen con resultados de Qwen4-35B-A3B (benchmarks Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), sin tablas con valores legibles; adicionalmente, esos resultados corresponden al modelo base, no a esta cuantización FP8.

## Requisitos de hardware
- VRAM estimada para inferencia: ~78,1 GB para cargar los pesos FP8 completos, más memoria para la caché KV (considerablemente menor que en transformers densos gracias a la atención híbrida).
- GPU recomendadas: H100 80 GB o H200 141 GB para servir el modelo en un solo nodo; A100 80 GB requiere estrategia de sharding (tensor-parallel ≥ 2) o cuantización adicional.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en tarjetas de 48 GB sin cuantización posterior (p. ej. GGUF de baja precisión, no incluida en este repositorio).
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed (declarados en la model card); TGI, llama.cpp y Ollama no están listados explícitamente.
- Latencia y throughput estimados: no disponible; la model card señala que el rendimiento varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares
| Modelo | Parámetros (total/activo) | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-52B-A4B-FP8-Unhealed | 73,82B / 3B activos (35B LM + 20B embeddings + 2B MTP) | 1.048.576 | No disponible | Apache 2.0 | Hugging Face (comunidad) |
| Qwen/Qwen4-35B-A3B (base) | 35B LM + 20B embeddings / 3B activos | 1.048.576 | Sí, publicado por Qwen (valores no legibles en la información) | Apache 2.0 | Hugging Face (oficial) |
| Qwen4-Max | No disponible | No disponible | Referencia de la serie Qwen4 (flagship) | No disponible | Cerrado / API Qwen Cloud |

No se dispone de datos detallados de modelos competidores de la misma categoría (MoE multimodal de ~35B activos con contexto de 1M) en la información proporcionada.

## Limitaciones y advertencias
- La cuantización FP8 introduce pérdida de precisión frente al modelo base; la model card del autor no aporta evaluación específica de calidad tras la cuantización.
- El nombre del repositorio incluye el sufijo "Unhealed", que sugiere un proceso de cuantización sin fase de ajuste posterior; conviene ser precavido en usos sensibles.
- No es el checkpoint oficial de Qwen: no cuenta con validación del equipo que publicó el modelo base, y su mantenimiento depende de un único autor externo.
- Riesgo de alucinación típico en modelos de lenguaje grande; no hay datos de evaluación de fidelidad en la información disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponibles; se recomienda comprobar cobertura para el español antes de desplegar en producción.
- Licencia Apache 2.0: permite uso comercial, aunque las licencias de los componentes derivados (por ejemplo, pesos del modelo base) deben verificarse en el repositorio oficial de Qwen.
- El rendimiento de inferencia depende fuertemente del framework; la model card advierte de grandes variaciones entre versiones.

## Enlaces
- Hugging Face: https://huggingface.co/PavelH-cz/Qwen4-52B-A4B-FP8-Unhealed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Página de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Artificial Analysis (fuente de benchmarks citados): https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- SGLang: https://www.sglang.io/
