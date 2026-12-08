# richardyoung/Qwen2.5-14B-Instruct-heretic1x-general

## Resumen

Qwen2.5-14B-Instruct-heretic1x-general es un ajuste fino del modelo Qwen2.5-14B-Instruct de Alibaba, publicado por el usuario richardyoung en Hugging Face. Se trata de una variante "abliterated" o "decensored" obtenida mediante la técnica Heretic 1.x, cuyo objetivo es eliminar los mecanismos de rechazo (refusals) que el modelo base aplica a determinadas peticiones, manteniendo el resto de capacidades del modelo original. El resultado es un modelo de 14.770.033.664 parámetros con arquitectura transformer densa derivada de Qwen2.5.

El modelo hereda la arquitectura, el tokenizador y el contexto del Qwen2.5-14B-Instruct original, pero modifica los pesos para reducir la alineación de seguridad. Está pensado para investigación sobre comportamiento de modelos, estudios de alineación y experimentos que requieran respuestas sin filtros de rechazo. No obstante, el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face, lo que limita su disponibilidad pública.

La relevancia de esta ficha radica en que documenta un caso concreto de modificación de un modelo open source de gran tamaño (14B) orientada a eliminar salvaguardas, un fenómeno creciente en la comunidad de investigación. Es importante subrayar que la licencia declarada es Apache 2.0, pero el acceso restringido y la naturaleza del ajuste introducen consideraciones éticas y legales que se detallan en las limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-14B-Instruct soporta 32.768 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (formato safetensors en el repo; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | en (ingles) segun la model card |
| Licencia | apache-2.0 (declarada), acceso gated |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2.5, un transformer decoder-only denso con atención de múltiples cabezas y las innovaciones propias de la familia Qwen2.5 (RoPE, atención con ventana deslizante en algunas capas, tokenizador BPE multilingüe). Al ser un ajuste fino del Qwen2.5-14B-Instruct, conserva la estructura de 48 capas y las dimensiones del modelo base, aunque la información proporcionada no detalla estos valores de forma explícita.

El entrenamiento específico de esta variante se realizó mediante la técnica Heretic 1.x, un método de "abliteration" que busca identificar y neutralizar las direcciones de activación asociadas a los comportamientos de rechazo, sin reentrenar el modelo desde cero. No se dispone de información sobre el número de tokens utilizados en el ajuste, la composición del dataset ni si se emplearon técnicas de RLHF o DPO adicionales. La model card no documenta innovaciones técnicas más allá de la propia metodología Heretic, y no se confirma el uso de decodificación especulativa ni otras optimizaciones de inferencia.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-14B-Instruct.
- Razonamiento y resolución de problemas de complejidad media-alta, gracias a los 14B parámetros del modelo original.
- Generación de código y matemáticas, capacidades presentes en Qwen2.5-14B-Instruct y presumiblemente conservadas tras el ajuste.
- Reducción de rechazos ante peticiones que el modelo base rechazaría, objetivo principal del ajuste Heretic.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información proporcionada, aunque el modelo base lo soporta.
- Capacidades de agente y razonamiento multi-paso: no confirmadas para este ajuste concreto.
- Capacidades multilingües: la model card declara únicamente inglés, aunque el modelo base es multilingüe; no se garantiza su conservación.
- Modo "thinking" o vision/audio: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo un ajuste de abliteration afecta a las respuestas ante peticiones sensibles, comparando con el modelo base en experimentos controlados.
- Análisis de sesgos y refusals: útil para medir la tasa de rechazo antes y después del ajuste y caracterizar qué tipos de contenido se ven afectados.
- Evaluación de robustez de salvaguardas: permite probar hasta qué punto las técnicas de decensoring generalizan a distintas categorías de peticiones, informando el diseño de defensas.
- Generación de texto creativo sin restricciones temáticas: para proyectos de ficción o escritura que requieran respuestas sin filtros de contenido, siempre dentro de un marco legal y ético.
- Experimentos de destilación o comparación de comportamiento: sirve como referencia de modelo "sin alineación" frente a modelos alineados en estudios académicos.
- Pruebas de pipelines de inferencia con transformers y TGI: al ser compatible con text-generation-inference y endpoints, puede integrarse en entornos de prueba para validar despliegues de modelos 14B.
- Docencia y divulgación: como ejemplo práctico de cómo se modifica un modelo open source para eliminar salvaguardas y las implicaciones que ello conlleva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 29-30 GB (14,77B parámetros × 2 bytes), lo que requiere GPU con al menos 32 GB o uso de cuantización.
- VRAM estimada en cuantización de 8 bits: alrededor de 15-16 GB.
- VRAM estimada en cuantización de 4 bits: alrededor de 8-9 GB (no se confirma la disponibilidad de pesos cuantizados en el repo).
- GPU recomendadas: A100 40GB/80GB, H100, L40S para fp16; RTX 4090 (24 GB) solo con cuantización de 8 bits o inferior.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización 8 bits o 4 bits; en fp16 no cabe en GPUs de 24 GB.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible); llama.cpp/Ollama no confirmados por falta de GGUF en la información.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Qwen2.5-14B-Instruct-heretic1x-general | 14,77B | no disponible | apache-2.0 | Gated | Variante abliterated, solo inglés declarado |
| Qwen/Qwen2.5-14B-Instruct | 14,77B | 32.768 tokens | apache-2.0 | Abierto | Modelo base alineado, multilingüe |
| Otras variantes abliterated de Qwen2.5-14B | ~14,77B | variable | variable | variable | No disponible en la información proporcionada |
| Modelos 13-14B alineados (p. ej., Llama 3.1 8B/70B no equivalentes) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados en la información |

## Limitaciones y advertencias

- El ajuste Heretic elimina o reduce los mecanismos de rechazo, lo que puede provocar respuestas ante peticiones dañinas, ilegales o éticamente problemáticas; no debe desplegarse en producción orientada a usuarios sin filtros externos.
- Riesgo elevado de alucinación y de generar contenido ofensivo, sesgado o factualmente incorrecto al haberse reducido la alineación.
- La model card declara únicamente inglés; el rendimiento en otros idiomas no está garantizado aunque el modelo base sea multilingüe.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el uso comercial pese a la licencia Apache 2.0 declarada.
- La licencia Apache 2.0 declarada puede entrar en conflicto con las condiciones de acceso gated y con las políticas de uso del modelo base; conviene revisar los términos antes de cualquier uso comercial.
- No se documentan datos de entrenamiento, composición del dataset ni evaluación de sesgos, lo que impide auditar el comportamiento del modelo.
- La fecha de creación (2026-11-09) y los tags que incluyen referencias a arXiv sugieren posibles inconsistencias en los metadatos; verificar antes de citar.
- No se confirma la disponibilidad de cuantizaciones GGUF, AWQ o GPTQ, lo que puede dificultar el despliegue en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-14B-Instruct-heretic1x-general
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Referencia arXiv citada en tags: arxiv:2612.06691 (no verificable en la información proporcionada)
- Repositorio de transformers: https://github.com/huggingface/transformers
- Text Generation Inference: https://github.com/huggingface/text-generation-inference
