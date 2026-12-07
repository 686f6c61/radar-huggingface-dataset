# richardyoung/gemma-4-31B-it-DiM-heretic

## Resumen

Gemma-4-31B-it-DiM-heretic es un ajuste fino (finetune) del modelo multimodal google/gemma-4-31B-it, publicado por el usuario richardyoung en Hugging Face. Se trata de una variante "heretic"/"abliterated"/"decensored": el objetivo declarado del ajuste es eliminar o reducir los mecanismos de rechazo y alineación de seguridad del modelo original, de modo que responda a peticiones que la versión oficial rechazaría. El pipeline es image-text-to-text, por lo que hereda la capacidad multimodal del modelo base (entrada de imagen y texto, salida de texto).

El modelo conserva la arquitectura y el tamaño del base: 31.273.086.512 parámetros (aproximadamente 31,3 mil millones), almacenados en safetensors con un repositorio de 62,6 GB, lo que sugiere pesos en precisión bf16/fp16. La ficha no documenta la longitud de contexto, los idiomas soportados ni los detalles del dataset de ajuste, por lo que esos datos se marcan como no disponibles.

Es relevante ahora porque ejemplifica la práctica de "abliteration" aplicada a modelos multimodales grandes: modificaciones de pesos orientadas a suprimir la dirección de rechazo en el espacio de activaciones. Para desarrolladores e investigadores es útil como caso de estudio de robustez de alineación, pero plantea riesgos claros de uso en producción y restricciones de acceso (el repositorio está gated).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de google/gemma-4-31B-it |
| Parametros totales | 31.273.086.512 (~31,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; sin GGUF publicado en la informacion) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (segun metadatos; el acceso esta restringido/gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un transformer multimodal de aproximadamente 31,3 mil millones de parámetros que acepta entradas de imagen y texto y genera texto. Sobre esa base, richardyoung aplica un ajuste de tipo "heretic"/"abliterated"/"decensored", una técnica que modifica los pesos para atenuar la dirección de activación asociada al rechazo de peticiones, reduciendo la tasa de respuestas negativas del modelo alineado original. Los tags incluyen referencias a dos artículos (arxiv:2607.02770 y arxiv:2611.17846), presumiblemente metodológicos, aunque su contenido no se detalla en la información disponible.

No se documentan el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si hubo etapas de RLHF o DPO posteriores. Tampoco se especifican innovaciones técnicas propias más allá del procedimiento de abliteración. El repositorio incluye los tags "reproducible" y "endpoints_compatible", lo que sugiere que el autor declara un proceso replicable y compatibilidad con endpoints de inferencia estándar de Hugging Face.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline conversational).
- Procesamiento de entradas de imagen junto con texto (image-text-to-text), heredado del base.
- Razonamiento y respuesta a instrucciones generales, con la salvedad de que el ajuste heretic reduce los rechazos.
- Capacidad de seguir instrucciones potencialmente sensibles que el modelo base rechazaría, que es el propósito declarado del ajuste.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente.
- Capacidades multilingües: no disponibles (los idiomas no se listan).
- Modo "thinking" u otras capacidades especiales: no disponible.

## Casos de uso

- Investigación sobre alineación y robustez: comparar las respuestas del modelo heretic con las del gemma-4-31B-it original para estudiar cómo la abliteración altera la tasa de rechazo y la calidad de las respuestas en un conjunto controlado de prompts.
- Evaluación de seguridad de modelos multimodales: usar el modelo como caso adversario para probar clasificadores de contenido y sistemas de moderación, midiendo qué tipos de peticiones pasan ahora el filtro.
- Estudio de difusión de pesos y licencias: analizar cómo se distribuyen variantes derivadas de un modelo base con acceso gated y qué implicaciones tiene para la trazabilidad de linajes de modelos.
- Experimentos de destilación o merging: emplear los pesos como fuente para investigar técnicas de combinación de modelos (model merging) y su efecto sobre el comportamiento de rechazo.
- Docencia y divulgación técnica: ilustrar en cursos o artículos el funcionamiento de las técnicas de abliteration sobre un transformer multimodal de 31 B, con acceso controlado.
- Pruebas de pipelines multimodales: validar flujos image-text-to-text (por ejemplo, descripción de imágenes con instrucciones abiertas) en entornos de laboratorio aislados, sin exposición a usuarios finales.
- No se recomienda su uso en atención al cliente, producción pública ni aplicaciones que requieran garantías de seguridad, dado el propósito del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 62 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB por GPU para contexto moderado.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (por ejemplo, 2×A100 40 GB con tensor parallelism). Para cuantización a 8 bits, una única GPU de 80 GB resulta holgada; a 4 bits podría intentarse en GPUs de 48 GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en precisión completa; requeriría cuantización agresiva (4 bits) y aun así el margen es ajustado, especialmente con entradas de imagen.
- Opciones de despliegue: transformers (librería declarada), vLLM o TGI para serving con tensor parallelism; llama.cpp/Ollama solo si se generan cuantizaciones GGUF, que no se listan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Acceso | Notas |
|---|---|---|---|---|---|---|
| richardyoung/gemma-4-31B-it-DiM-heretic | ~31,3 B | no disponible | Si (image-text-to-text) | apache-2.0 | Gated | Variante abliterated del base |
| google/gemma-4-31B-it | ~31,3 B | no disponible | Si | Gemma (terminos de uso) | Gated | Modelo base alineado |
| Otras variantes heretic/abliterated de la familia Gemma | variable | no disponible | depende del base | variable | variable | Mismo propósito de reducción de rechazos |

No se dispone de datos de rendimiento comparativo (benchmarks) en la información proporcionada para establecer diferencias cuantitativas con alternativas.

## Limitaciones y advertencias

- El ajuste está diseñado explícitamente para reducir los rechazos de seguridad; puede generar contenido dañino, ofensivo o ilegal que el modelo base bloquearía.
- Riesgo elevado de alucinación y de respuestas no verificadas, agravado por la ausencia de benchmarks publicados.
- No se documentan sesgos conocidos, pero al derivar de un modelo base entrenado con datos web, es probable que herede sesgos sociales y culturales; no verificable con la información disponible.
- Idiomas y longitud de contexto no documentados: no se puede garantizar cobertura multilingüe ni comportamiento correcto en contextos largos.
- Licencia declarada apache-2.0 en los metadatos, pero el acceso es gated y el modelo base google/gemma-4-31B-it tiene sus propios términos de uso; conviene revisar la compatibilidad antes de cualquier uso comercial.
- El repositorio tiene solo 68 descargas y 0 likes, sin validación comunitaria; la calidad y estabilidad del ajuste no están contrastadas.
- No apto para producción en aplicaciones dirigidas a usuarios finales sin capas adicionales de moderación y auditoría legal.
- El tamaño de 62,6 GB y la naturaleza multimodal complican el despliegue en infraestructura modesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/gemma-4-31B-it-DiM-heretic
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Paper referenciado (tag): arxiv:2607.02770 (no verificable en la información disponible)
- Paper referenciado (tag): arxiv:2611.17846 (no verificable en la información disponible)
