# SC117/Qwen4-35B-A3B-abliterated-Basalt

## Resumen

Qwen4-35B-A3B-abliterated-Basalt es un modelo multimodal de tipo image-text-to-text derivado de jesdga/Qwen4-35B-A3B-Basalt, publicado por el usuario SC117 (Scorpio117) el 7 de diciembre de 2026. Se trata de una variante "abliterated" (sin las capas de rechazo habituales en modelos alineados) de un modelo Qwen4 de arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura A3B. El modelo está orientado a razonamiento, red-teaming y aplicaciones sin censura.

La ficha técnica y la model card destacan el uso de la librería Basalt y de formatos de cuantización NVFP4 y MXFP8 (pendiente), pensados para GPUs Blackwell de NVIDIA, junto con técnicas como dflash2, MTP (multi-token prediction), tensor-transplant y delta-patch. El repositorio ocupa 146,7 GB y acumula 869.132 descargas y 120 likes en el momento de la consulta. La licencia es Apache-2.0.

La relevancia actual del modelo radica en su combinación de tamaño MoE eficiente (3B activos), multimodalidad (imagen-texto), cuantización de baja precisión para hardware Blackwell y una variante sin censura útil para investigación en seguridad, evaluación de sesgos y red-teaming. No obstante, la información pública disponible es limitada en cuanto a datos de entrenamiento, benchmarks y longitudes de contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; librería Basalt |
| Parámetros totales | 35B |
| Parámetros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (activo), MXFP8 (pendiente); GGUF (variantes UD y GSQ-RCO publicadas por el mismo autor) |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 146,7 GB); GGUF en repositorios derivados |
| Modalidad | image-text-to-text (visión + texto) |
| Modelo base | jesdga/Qwen4-35B-A3B-Basalt |
| Relación con base | finetune |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 35B parámetros totales y 3B activos, lo que reduce el coste computacional por token frente a un modelo denso de tamaño equivalente. La model card menciona técnicas específicas: dflash2, MTP (multi-token prediction), tensor-transplant y delta-patch, además de la librería Basalt como runtime. La cuantización NVFP4 está activa y MXFP8 aparece como pendiente, lo que indica un diseño orientado a GPUs NVIDIA Blackwell con formatos de baja precisión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO u otros métodos de alineación. La variante "abliterated" implica que se han eliminado o modificado las direcciones de rechazo del modelo base, pero la model card no detalla el procedimiento exacto ni el impacto en capacidades. El modelo base es jesdga/Qwen4-35B-A3B-Basalt, sobre el que se aplicó un finetune.

## Capacidades

- Generación de texto y razonamiento multi-paso (tag "reasoning").
- Procesamiento multimodal image-text-to-text: entrada de imágenes junto con texto.
- Generación de código y matemáticas (implícito en la familia Qwen4, no confirmado explícitamente en la información disponible).
- Capacidades multilingües limitadas a inglés y chino.
- Modo sin censura ("uncensored", "abliterated"), orientado a red-teaming y evaluación de seguridad.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Red-teaming y evaluación de seguridad: la variante abliterated permite probar respuestas del modelo ante prompts adversarios sin las capas de rechazo del modelo alineado, útil para auditar robustez y sesgos en pipelines de seguridad.
- Investigación en alineación y sesgos: comparar el comportamiento del modelo abliterated frente al base permite medir el efecto de la eliminación de direcciones de rechazo en distintas tareas.
- Asistentes multimodales en inglés y chino: el pipeline image-text-to-text permite construir aplicaciones de descripción de imágenes, extracción de información de capturas o documentos escaneados en ambos idiomas.
- Despliegue en hardware Blackwell con NVFP4: la cuantización NVFP4 activa reduce el footprint de memoria, lo que facilita servir el modelo en GPUs de la generación Blackwell con menor VRAM que en FP16/BF16.
- Generación de código y razonamiento técnico: el tamaño MoE (3B activos) permite throughput alto en tareas de generación de código y razonamiento, siempre que se valide la calidad frente al modelo base.
- Experimentación con decodificación especulativa y MTP: las técnicas dflash2 y MTP mencionadas en la model card permiten evaluar aceleración de inferencia en entornos de investigación.
- Fine-tuning y adaptación con GGUF: las variantes GGUF publicadas por el mismo autor (UD, GSQ-RCO) facilitan el despliegue en llama.cpp y entornos de cuantización de baja precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa, un MoE de 35B totales y 3B activos en NVFP4 requiere aproximadamente 17-20 GB para los pesos cuantizados, más overhead de contexto y activaciones; en BF16 el peso completo rondaría los 70 GB. Estas cifras son estimaciones y no provienen de la información proporcionada.
- GPUs recomendadas: NVIDIA Blackwell (la model card menciona NVFP4 y MXFP8, formatos asociados a Blackwell). No se especifican modelos concretos como B100, B200, RTX 5090, etc.
- ¿Cabe en consumer GPU? No confirmado. Con cuantización NVFP4 podría caber en GPUs consumer con 24 GB o más, pero no hay datos oficiales.
- Opciones de despliegue: librería Basalt (runtime nativo del modelo); variantes GGUF publicadas por el mismo autor para llama.cpp y entornos compatibles. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Basalt (este) | 35B totales / 3B activos (MoE) | no disponible | image-text-to-text | Apache-2.0 | Hugging Face (SC117) |
| jesdga/Qwen4-35B-A3B-Basalt (base) | 35B totales / 3B activos (MoE) | no disponible | image-text-to-text | no disponible | Hugging Face (jesdga) |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos (MoE) | no disponible | image-text-to-text | Apache-2.0 (según repo) | Hugging Face (SC117) |
| SC117/Qwen3.8-Flash-Next-abliterated-UD-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face (SC117) |

No se dispone de datos de benchmarks ni de contexto para establecer comparaciones de rendimiento con alternativas de la misma categoría. Los modelos comparables más directos son el modelo base y las variantes GGUF del mismo autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada. La variante abliterated puede amplificar sesgos o reducir salvaguardas del modelo base.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo LLM, existe riesgo de alucinación, especialmente en tareas multimodales y de razonamiento.
- Limitaciones de contexto: la longitud de contexto no está especificada, lo que impide planificar aplicaciones con ventanas largas.
- Idiomas: solo inglés y chino; no hay soporte declarado para castellano ni otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la variante abliterated puede incumplir políticas de uso de proveedores o plataformas que exijan modelos alineados.
- Caveats para producción: la ausencia de benchmarks publicados, de datos de entrenamiento y de especificaciones de contexto hace que el modelo no sea recomendable para producción sin una evaluación previa propia. El tamaño del repositorio (146,7 GB) y la dependencia de la librería Basalt o de cuantizaciones GGUF derivadas limitan la portabilidad. La cuantización NVFP4 está orientada a Blackwell, lo que restringe el hardware compatible.
- La model card no detalla el procedimiento de abliteration ni su impacto en capacidades, por lo que la calidad puede degradarse respecto al modelo base en tareas sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Perfil del autor SC117: https://huggingface.co/SC117
- Sitio del autor: https://sc117.org/zh/
- Variante GGUF UD: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GGUF GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Estadísticas en OpenModelStats: https://openmodelstats.com/models/sc117/qwen4-35b-a3b-abliterated-ud-gguf
