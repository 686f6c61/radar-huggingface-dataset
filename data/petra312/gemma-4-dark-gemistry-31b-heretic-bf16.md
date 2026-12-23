# petra312/Gemma-4-Dark-Gemistry-31B-heretic-bf16

## Resumen

Gemma-4-Dark-Gemistry-31B-heretic-bf16 es una variante "decensored" (abliterada) del modelo fusionado Nimbz/Gemma-4-Dark-Gemistry-31B, publicado por el usuario petra312 en Hugging Face. El modelo parte de la familia Gemma 4 de Google (etiquetado como 31B en los tags del repositorio) y ha sido modificado mediante la herramienta Heretic v2.1.0, que aplica una técnica de ablación de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) sobre las capas 6 a 55 para reducir drásticamente los rechazos del modelo base.

El propósito declarado es obtener un modelo orientado a escritura creativa, roleplay y conversación sin las restricciones de seguridad habituales del modelo original. Según la model card, la tasa de rechazos baja de 91/100 en el modelo base a 6/100 en esta versión, con una divergencia KL de 0,1796 respecto al original, lo que indica que el comportamiento general se preserva en su mayor parte.

El repositorio ocupa 65,4 GB en formato safetensors (bf16) y se distribuye bajo licencia Apache 2.0. No se han publicado datos sobre arquitectura interna, contexto, idiomas ni benchmarks estándar en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (familia Gemma 4; detalles internos no publicados en la ficha) |
| Parametros totales | 31B (según tags del repositorio; recuento no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Los tags indican que pertenece a la familia Gemma 4 y que el modelo base (Nimbz/Gemma-4-Dark-Gemistry-31B) es a su vez un merge generado con mergekit. El proceso de creación de esta variante concreta es una ablación de rangos arbitrarios (ARA) aplicada con Heretic v2.1.0, una técnica que modifica los pesos de las capas intermedias para suprimir comportamientos de rechazo sin reentrenar el modelo.

Los parámetros de la ablación documentados son: índice de capa inicial 6, índice de capa final 55, peso de preservación de buen comportamiento 0,3310, peso de dirección de mal comportamiento 0,0001, peso relativo de sobrecorrección 0,9792 y número de vecinos 5. El proceso es reproducible según el autor, que incluye un directorio `reproduce` con instrucciones. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto orientada a escritura creativa, roleplay y conversación multi-turno, según los tags del repositorio.
- Comportamiento "uncensored" o decensored: la ablación reduce la tasa de rechazos de 91/100 a 6/100 según la model card.
- Capacidad de mantener conversaciones con contenido NSFW y temas sensibles, según los tags `nsfw` y `not-for-all-audiences`.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Escritura creativa y narrativa: el modelo está etiquetado específicamente para creative writing, por lo que puede emplearse en generación de relatos, guiones y ficción sin las restricciones de contenido del modelo base.
- Roleplay conversacional: los tags `roleplay` y `conversational` indican que está ajustado para mantener personajes y diálogos multi-turno, útil en aplicaciones de entretenimiento interactivo.
- Generación de contenido para adultos: la reducción de rechazos (6/100 frente a 91/100) lo hace adecuado para plataformas de ficción para adultos que requieren menor censura, siempre con las advertencias legales correspondientes.
- Experimentación en investigación sobre alineación y seguridad: sirve como caso de estudio de cómo la ablación de rangos arbitrarios modifica el comportamiento de rechazo con una divergencia KL de 0,1796, útil para estudiar los efectos de técnicas de decensoring.
- Reproducción de experimentos: al ser un modelo reproducible con parámetros ARA documentados, permite replicar el proceso de ablación en entornos de investigación.
- Asistente de conversación sin filtros en entornos controlados: para prototipos internos donde se necesita explorar respuestas sin las capas de rechazo del modelo original.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (Nimbz/Gemma-4-Dark-Gemistry-31B) |
|---|---|---|
| Rechazos | 6/100 | 91/100 |
| Divergencia KL | 0,1796 | 0 (por definición) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 62 GB solo para pesos (31B parámetros × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 70-80 GB para inferencia cómoda.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para bf16. El repositorio ocupa 65,4 GB, lo que confirma que no cabe en una GPU consumer de 24 GB en bf16.
- En GPU consumer: no cabe en bf16 en RTX 4090 (24 GB). Sería necesaria cuantización a 4 bits (aproximadamente 16-18 GB) para caber en una RTX 4090, pero no se documentan versiones cuantizadas en el repositorio.
- Opciones de despliegue: no se documentan explícitamente; por el formato safetensors y la familia Gemma, serían aplicables vLLM, TGI o llama.cpp tras conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-Dark-Gemistry-31B-heretic-bf16 | 31B (no verificado) | No disponible | 6/100 | Apache 2.0 | Hugging Face (0 descargas) |
| Nimbz/Gemma-4-Dark-Gemistry-31B | 31B (no verificado) | No disponible | 91/100 | No disponible | Hugging Face |
| Otros modelos abliterados de la familia Gemma | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está marcado como `not-for-all-audiences` y contiene contenido NSFW; no es apto para aplicaciones dirigidas a menores ni para entornos sin moderación.
- La ablación de rechazos puede degradar la calidad en tareas que requieren matices de seguridad o juicio ético; la divergencia KL de 0,1796 indica cambios no triviales respecto al original.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo fusionado y modificado, la fiabilidad factual no está garantizada.
- No se documentan idiomas soportados ni longitud de contexto, lo que dificulta planificar su uso en producción multilingüe o con ventanas largas.
- Aunque la licencia es Apache 2.0, el modelo base es un merge de terceros cuya licencia original no se detalla; conviene verificar la cadena de licencias antes de uso comercial.
- El recuento de parámetros (31B) no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validación independiente.
- No se documentan cuantizaciones oficiales; el uso en hardware consumer requeriría cuantización propia, con la consiguiente pérdida de calidad no evaluada.

## Enlaces

- Hugging Face: https://huggingface.co/petra312/Gemma-4-Dark-Gemistry-31B-heretic-bf16
- Modelo base: https://huggingface.co/Nimbz/Gemma-4-Dark-Gemistry-31B
- Heretic: https://heretic-project.org
- Directorio de reproducción: `reproduce/README.md` dentro del repositorio de Hugging Face
