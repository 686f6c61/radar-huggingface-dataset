# richardyoung/gemma-2-27b-it-ARA-heretic

## Resumen

`richardyoung/gemma-2-27b-it-ARA-heretic` es un ajuste fino del modelo `google/gemma-2-27b-it` publicado por el usuario richardyoung en Hugging Face. Se trata de una variante "heretic" o "abliterated": un proceso de edición de pesos que busca eliminar los mecanismos de rechazo alineados del modelo original, de modo que responda a peticiones que el modelo base declinaría. El modelo conserva la arquitectura y el tamaño del Gemma 2 original, con 27.227.128.320 parámetros reales según el recuento de safetensors.

El modelo base, Gemma 2 27B, es un transformer decoder-only de Google con atención alternada entre ventanas locales y globales, destilación en el entrenamiento y una ventana de contexto de 8.192 tokens. Esta variante mantiene esa arquitectura y añade una modificación de comportamiento orientada a reducir negativas, con la etiqueta "reproducible" que sugiere la publicación de un procedimiento replicable para obtener el modelo.

Es relevante para quienes investigan alineación, edición de modelos y robustez de salvaguardas, así como para desarrolladores que necesitan un modelo sin filtros de rechazo en entornos controlados. No obstante, al derivar de un modelo con licencia Gemma y estar marcado como acceso restringido (gated), su uso comercial queda sujeto a las condiciones de Google. El repo ocupa 54,5 GB y apenas registra descargas, lo que indica una distribución muy limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), atención alternada local/global |
| Parámetros totales | 27.227.128.320 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el base Gemma 2 27B-it soporta 8.192 tokens) |
| Tipos de cuantización | no disponible en la información proporcionada (pesos publicados en safetensors; el base admite cuantización a 8/4 bits vía herramientas estándar) |
| Idiomas soportados | no disponibles |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-2-27b-it`, un transformer decoder-only con 27.000 millones de parámetros que combina capas de atención local (ventana deslizante) y global, junto con normalización RMSNorm y activaciones GeGLU. Gemma 2 se entrenó con destilación desde un modelo profesor de mayor tamaño y un proceso de alineación con RLHF y datos de preferencia, lo que produce el comportamiento de asistente conversacional del modelo base.

Sobre esa base, esta variante aplica una técnica de "abliteration" o edición de pesos orientada a suprimir la dirección de rechazo en el espacio de activaciones, sin reentrenamiento supervisado completo. La model card no detalla el número de tokens de ajuste, la composición del dataset ni si hubo DPO o RLHF adicional; la etiqueta "reproducible" apunta a que el autor documenta el procedimiento fuera de la información disponible aquí. No se especifican innovaciones arquitectónicas propias más allá de la modificación de comportamiento.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo instruct base.
- Razonamiento y respuesta a instrucciones complejas con menor tasa de rechazos que el modelo original.
- Generación de código y resolución de problemas matemáticos a nivel del Gemma 2 27B-it.
- Soporte de tool calling y function calling según las capacidades del modelo base (no verificado específicamente en esta variante).
- Capacidades multilingües del modelo base (no se detallan idiomas en la información disponible).
- Modo "uncensored": responde a peticiones que el modelo alineado rechazaría, incluyendo contenido sensible.
- Compatibilidad con text-generation-inference y endpoints compatibles, según los tags.

## Casos de uso

- Investigación en alineación y robustez: analizar qué salvaguardas se eliminan con la abliteración y cómo afecta a la calidad general, comparando respuestas con el Gemma 2 27B-it original.
- Red teaming y evaluación de seguridad: usar el modelo como generador de respuestas sin filtro para construir conjuntos de datos de ataques y probar clasificadores de contenido.
- Generación creativa sin restricciones editoriales: escritura de ficción con temáticas adultas o controvertidas en entornos donde el filtrado del modelo base resulta limitante.
- Estudio de edición de pesos: replicar el procedimiento "reproducible" del autor sobre otras variantes de Gemma 2 y medir el impacto en benchmarks.
- Asistente conversacional interno en entornos controlados: desplegar en un pipeline privado donde el operador asume la responsabilidad del filtrado posterior.
- Generación de datos sintéticos para entrenamiento: producir diálogos y respuestas que un modelo censurado no generaría, con revisión humana obligatoria antes de su uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 54 GB de pesos, más overhead de activaciones y caché KV; se recomienda al menos 60-70 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 27-30 GB; en 4 bits: alrededor de 15-18 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o dos GPU de 40 GB para fp16; una sola RTX 4090 (24 GB) solo es viable con cuantización de 4 bits y contexto reducido.
- Cabe en GPU de consumo (RTX 3090/4090, 24 GB) únicamente con cuantización agresiva (4 bits) y ventanas de contexto cortas.
- Opciones de despliegue: transformers, text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp y Ollama mediante conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| richardyoung/gemma-2-27b-it-ARA-heretic | 27,2 B | no disponible | gemma | Restringido (gated) | Variante abliterated del Gemma 2 27B-it |
| google/gemma-2-27b-it | 27 B | 8.192 tokens | gemma | Restringido (gated) | Modelo base alineado con RLHF |
| Meta Llama 3.1 70B Instruct | 70 B | 128.000 tokens | Llama 3.1 Community | Abierto con registro | Mayor tamaño y contexto, licencia distinta |
| Mistral Large 2 | no disponible | 128.000 tokens | Propietaria | API / pesos bajo acuerdo | No open source completo |

## Limitaciones y advertencias

- Al ser una variante abliterated, se eliminan salvaguardas de rechazo: puede generar contenido ofensivo, peligroso o ilegal sin filtro. No apto para exposición directa al público sin moderación posterior.
- Riesgo elevado de alucinación y de respuestas dañinas en dominios sensibles (salud, legal, seguridad).
- La edición de pesos puede degradar capacidades del modelo base; no hay benchmarks publicados que cuantifiquen la pérdida.
- Licencia Gemma: el uso comercial está sujeto a los términos de Google, que incluyen restricciones de uso aceptable incompatibles con un modelo sin filtros en muchos escenarios.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face y estar autenticado para descargar.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado en esta variante.
- Procedencia y reproducibilidad del ajuste no documentadas en la información disponible; conviene auditar los pesos antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/gemma-2-27b-it-ARA-heretic
- Modelo base: https://huggingface.co/google/gemma-2-27b-it
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Papers referenciados en los tags (selección): arXiv:2009.03300, arXiv:2107.03374, arXiv:2304.06364, arXiv:2206.04615, arXiv:2203.09509
