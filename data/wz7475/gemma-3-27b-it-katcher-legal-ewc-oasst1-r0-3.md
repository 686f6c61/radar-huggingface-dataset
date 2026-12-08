# wz7475/gemma-3-27b-it-katcher-legal-ewc-oasst1-r0.3

## Resumen
El modelo identificado como `wz7475/gemma-3-27b-it-katcher-legal-ewc-oasst1-r0.3` es un ajuste fino (fine-tuning) publicado en Hugging Face por el usuario wz7475. Por la nomenclatura del identificador se infiere que parte del modelo base Gemma 3 27B en su variante instruct (`gemma-3-27b-it`), aunque esta circunstancia no se confirma de forma explícita en la model card, que ha sido generada automáticamente y no contiene información sustantiva. El nombre sugiere además la aplicación de técnicas de aprendizaje continuo (EWC, Elastic Weight Consolidation) sobre un corpus legal denominado "katcher-legal" y el dataset OASST1, con una tasa de aprendizaje de 0,3.

La relevancia de esta ficha es limitada desde el punto de vista de la evaluación técnica: no hay model card descriptiva, no se declaran licencia, idiomas ni pipeline, y el repositorio ocupa 0,9 GB, un tamaño incompatible con los pesos completos de un modelo de 27 000 millones de parámetros en precisión de 16 bits (que rondarían los 54 GB). Esto sugiere que el repositorio contiene únicamente adaptadores, un subconjunto de pesos o artefactos parciales, extremo que no puede confirmarse con la información disponible.

En consecuencia, esta ficha documenta lo que puede verificarse (identificador, autor, fechas, etiquetas, tamaño del repositorio y referencia al paper de Lacoste et al. sobre impacto ambiental) y marca explícitamente como "no disponible" todo aquello que el autor no ha publicado. Se recomienda precaución antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer, derivada de Gemma 3 27B IT; no confirmado) |
| Parametros totales | no disponible (el identificador sugiere 27B; no confirmado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (según etiquetas del repositorio) |
| Tamano del repositorio | 0,9 GB |
| Libreria | transformers |
| Pipeline declarado | no disponible |
| Etiquetas | transformers, safetensors, arxiv:1910.09700, endpoints_compatible, region:us |
| Fecha de creacion | 2026-12-08 |
| Fecha de actualizacion | 2026-12-08 |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento
No hay información publicada sobre la arquitectura en la model card, que se limita a la plantilla automática de Hugging Face con todos los campos marcados como "[More Information Needed]". Por el identificador del repositorio puede inferirse que se trata de un fine-tuning sobre `gemma-3-27b-it`, pero esta inferencia no está respaldada por documentación del autor. La etiqueta `arxiv:1910.09700` corresponde al paper de Lacoste et al. sobre estimación de emisiones de carbono en aprendizaje automático, citado en la plantilla estándar de model card, y no a un paper técnico del modelo.

El nombre del repositorio sugiere el uso de Elastic Weight Consolidation (EWC) como técnica de aprendizaje continuo para preservar conocimiento previo durante el ajuste, aplicada sobre un dataset legal ("katcher-legal") y sobre OASST1 (Open Assistant Conversations), con un coeficiente o tasa de 0,3. No se dispone de información sobre volumen de tokens, composición del dataset, uso de RLHF/DPO ni hiperparámetros de entrenamiento. El tamaño del repositorio (0,9 GB) es incompatible con pesos completos de un modelo de 27B, lo que apunta a adaptadores LoRA, pesos parciales o una publicación incompleta.

## Capacidades
- No se han documentado capacidades específicas en la información disponible.
- Por herencia presumible del modelo base Gemma 3 27B IT (no confirmado): generación de texto, razonamiento, código y matemáticas.
- Posible soporte multilingüe heredado del modelo base (no confirmado).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- El ajuste sobre corpus legal y OASST1 sugiere una especialización hacia dominio jurídico y conversación asistida, pero no hay evidencia publicada que lo confirme.

## Casos de uso
No es posible recomendar casos de uso concretos con garantías dado que la model card no documenta el modelo, su licencia ni sus capacidades. Los siguientes escenarios son hipótesis derivadas del identificador y deben validarse empíricamente antes de cualquier uso:

- Asistencia jurídica interna: si el ajuste sobre "katcher-legal" es correcto, el modelo podría emplearse para resumir contratos o responder consultas sobre normativa, siempre que se verifique la calidad de las respuestas y se respete la licencia del modelo base.
- Clasificación y extracción de información en documentos legales: uso como base para tareas de etiquetado o extracción estructurada en pipelines de procesamiento documental.
- Conversación asistida multi-turno: el ajuste sobre OASST1 apunta a un uso conversacional, adecuado para prototipos de asistentes.
- Investigación en aprendizaje continuo: el uso de EWC lo hace interesante como objeto de estudio para experimentos de olvido catastrófico y retención de conocimiento.
- Evaluación comparativa de fine-tunings sobre Gemma 3: útil como punto de comparación en estudios de ajuste sobre modelos abiertos.
- Base para nuevos ajustes de dominio: si los pesos son completos y la licencia lo permite, podría servir como punto de partida para fine-tunings posteriores.

En todos los casos, la ausencia de licencia declarada impide el uso comercial sin aclaración previa por parte del autor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible con precisión. Si el modelo subyacente es Gemma 3 27B, en bf16 requeriría aproximadamente 54 GB de VRAM; en cuantización de 8 bits, unos 27 GB; en 4 bits, unos 14-16 GB. Estas cifras son estimaciones basadas en el tamaño nominal y no en datos publicados por el autor.
- GPU recomendadas (estimación para un modelo de 27B): A100 80 GB, H100 80 GB o múltiples GPU de 24 GB en paralelo.
- Compatibilidad con GPU de consumo: un modelo de 27B en 4 bits podría caber en una RTX 4090 (24 GB) o RTX 3090 (24 GB), pero no hay confirmación de que el repositorio contenga pesos completos.
- Opciones de despliegue: transformers (librería declarada). vLLM, llama.cpp, Ollama o TGI no están confirmados; la etiqueta `endpoints_compatible` sugiere compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wz7475/gemma-3-27b-it-katcher-legal-ewc-oasst1-r0.3 | no disponible (presumiblemente 27B) | no disponible | no disponible | Hugging Face, 0 descargas |
| Gemma 3 27B IT (modelo base presumible) | 27B | no disponible en esta ficha | Gemma Terms of Use | Amplia, ampliamente adoptado |
| Fine-tunings comunitarios de Gemma 3 27B | 27B | variable | variable según autor | Variable |

No se dispone de información suficiente para establecer una comparativa de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias
- Model card generada automáticamente sin información sustantiva: no se documentan sesgos, riesgos ni limitaciones.
- Riesgo elevado de alucinación en dominio legal si el ajuste no ha sido validado; no hay evidencia publicada de su calidad.
- Licencia no declarada: no puede asumirse uso comercial. El modelo base Gemma 3 está sujeto a los Gemma Terms of Use, que imponen restricciones adicionales.
- Idiomas soportados no declarados; no puede garantizarse un rendimiento adecuado en castellano.
- Tamaño del repositorio (0,9 GB) incompatible con pesos completos de 27B: posible publicación incompleta o de solo adaptadores. Verificar antes de descargar.
- Cero descargas y cero likes: sin validación comunitaria ni evidencia de uso en producción.
- Fechas de creación y actualización en 2026: verificar la integridad y procedencia del repositorio.
- No apto para producción sin evaluación propia, auditoría de licencia y validación de capacidades.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wz7475/gemma-3-27b-it-katcher-legal-ewc-oasst1-r0.3
- Paper citado en la plantilla (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
- Modelo base presumible (Gemma 3): no se ha proporcionado enlace específico en la información disponible.
