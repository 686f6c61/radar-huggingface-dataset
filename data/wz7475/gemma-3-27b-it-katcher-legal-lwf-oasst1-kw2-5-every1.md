# wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw2.5-every1

## Resumen

El modelo `wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw2.5-every1` es un ajuste fino (fine-tuning) publicado en Hugging Face por el usuario wz7475, construido presumiblemente sobre la base de Gemma 3 27B instruct (la nomenclatura "gemma-3-27b-it" del identificador así lo indica). El nombre sugiere una combinación de conjuntos de datos de entrenamiento: "katcher-legal", "lwf" (posiblemente un dataset de aprendizaje), "oasst1" (OpenAssistant Conversations Dataset) y "kw2.5-every1", lo que apunta a un ajuste orientado a dominio legal y conversacional.

La model card publicada es la plantilla automática de Hugging Face, sin información rellenada por el autor: no hay descripción, ni detalles de entrenamiento, ni datos de evaluación, ni licencia declarada. El repositorio ocupa 0,9 GB, un tamaño llamativamente pequeño para un modelo de 27.000 millones de parámetros (que en safetensors en bf16 rondaría los 54 GB), lo que sugiere que podría tratarse de un adaptador LoRA, un checkpoint parcial o un repositorio incompleto.

Por tanto, esta ficha se construye a partir del identificador del modelo, los tags del repositorio y las características conocidas de la familia Gemma 3, marcando explícitamente como "no disponible" todo dato que no puede verificarse en la información proporcionada. Es relevante ahora como ejemplo de fine-tuning comunitario sobre Gemma 3, pero carece de documentación que permita evaluar su calidad o idoneidad para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 3 27B; no confirmada en la model card) |
| Parametros totales | 27 000 millones (según el identificador; no confirmado en la model card) |
| Parametros activos | no disponible (no es un modelo MoE según la nomenclatura) |
| Longitud de contexto | no disponible en la model card (Gemma 3 base soporta hasta 128 000 tokens, no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible (no se publican versiones GGUF ni cuantizadas en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (según tags del repositorio) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura específica de este ajuste más allá de lo que sugiere el identificador: se trataría de un fine-tuning de Gemma 3 27B instruct. La familia Gemma 3 emplea transformers decoder-only con atención multi-cabeza agrupada, RoPE y ventanas de contexto de hasta 128 000 tokens, pero la model card no confirma que estas características se conserven ni si se modificaron durante el ajuste.

Respecto al entrenamiento, el nombre del modelo enumera posibles fuentes de datos ("katcher-legal", "lwf", "oasst1", "kw2.5-every1"), pero no se documenta el número de tokens, la composición del dataset, la técnica de ajuste (SFT, LoRA, DPO, RLHF) ni los hiperparámetros. No hay información sobre innovaciones técnicas. El tamaño del repositorio (0,9 GB) es incompatible con un checkpoint completo de 27B en bf16, lo que refuerza la hipótesis de un adaptador o de un repo truncado.

## Capacidades

- Generación de texto y conversación multi-turno (heredadas de Gemma 3 instruct, no verificadas en este ajuste).
- Posible especialización en dominio legal por el nombre del dataset "katcher-legal", sin documentación que lo confirme.
- Posible ajuste conversacional por el uso de OASST1, sin datos de evaluación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Asistencia legal documental: si el ajuste "katcher-legal" es efectivo, podría emplearse para resumir contratos o responder consultas sobre normativa, pero la ausencia de evaluación impide garantizar su fiabilidad.
- Prototipado de chatbots conversacionales: el uso de OASST1 sugiere un ajuste para diálogo multi-turno, adecuado para pruebas internas de asistentes.
- Investigación sobre fine-tuning de Gemma 3: sirve como referencia para estudiar cómo se comportan ajustes comunitarios sobre la familia Gemma 3 27B.
- Experimentación académica con datasets mixtos: útil para reproducir pipelines de ajuste que combinan datos legales y conversacionales.
- Evaluación comparativa de adaptadores: puede usarse como baseline en estudios sobre degradación o especialización tras fine-tuning.
- Despliegue en entornos controlados de investigación: solo recomendable con validación humana previa, dado que no hay benchmarks ni licencia declarada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia de la familia Gemma 3 27B, en bf16 requeriría aproximadamente 54 GB de VRAM; en cuantización 4-bit, en torno a 16-18 GB.
- GPU recomendadas: no disponible para este ajuste concreto. Para un modelo de 27B en bf16 se necesitarían A100 80GB, H100 o múltiples GPUs; en 4-bit podría caber en una RTX 4090 (24 GB).
- ¿Cabe en consumer GPU?: no confirmado. En cuantización agresiva podría caber en RTX 4090 o RTX 3090, pero no se publican versiones GGUF.
- Opciones de despliegue: transformers (según library_name). No se confirman vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw2.5-every1 | 27B (según identificador) | no disponible | no disponible | Hugging Face, 0 descargas |
| google/gemma-3-27b-it | 27B | 128 000 tokens | Gemma Terms of Use | Hugging Face, ampliamente usado |
| Fine-tunes comunitarios de Gemma 3 27B | 27B | variable | variable | Hugging Face |

No se dispone de datos de rendimiento de este ajuste que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card es la plantilla automática sin contenido: no hay información sobre sesgos, riesgos ni limitaciones declaradas por el autor.
- Riesgo elevado de alucinación en dominio legal si el ajuste "katcher-legal" no se ha validado; no hay evaluación que lo respalde.
- Licencia no declarada: no se puede garantizar el uso comercial ni la redistribución. La licencia base de Gemma 3 impone restricciones que podrían aplicarse.
- El tamaño del repositorio (0,9 GB) es inconsistente con un modelo de 27B completo; podría tratarse de un adaptador, un repo incompleto o un error de publicación.
- Cero descargas y cero likes: no hay evidencia de uso ni validación por la comunidad.
- Idiomas y contexto no documentados: no se puede asumir el soporte multilingüe ni la ventana de 128K de Gemma 3.
- No apto para producción sin auditoría previa de pesos, licencia y comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/wz7475/gemma-3-27b-it-katcher-legal-lwf-oasst1-kw2.5-every1
- Paper citado en la model card (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora ML Impact: https://mlco2.github.io/impact
- Modelo base presumible (Gemma 3 27B instruct): https://huggingface.co/google/gemma-3-27b-it
- Dataset OASST1: https://huggingface.co/datasets/OpenAssistant/oasst1
