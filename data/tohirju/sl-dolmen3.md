# Tohirju/sl-dolmen3

## Resumen

`Tohirju/sl-dolmen3` es un modelo de lenguaje publicado en Hugging Face por el usuario Tohirju, distribuido exclusivamente en formato GGUF y con acceso restringido (gated), lo que obliga a aceptar condiciones en el Hub antes de descargarlo. Los metadatos del repositorio indican 8.953.803.264 parámetros en los pesos, es decir, aproximadamente 8,95 mil millones, lo que lo sitúa en la franja de los modelos de ~9B. El nombre sugiere una variante o derivado de la familia Dolmen, aunque no hay documentación que lo confirme.

El repositorio no incluye model card con información sobre arquitectura, datos de entrenamiento, idiomas o rendimiento, y el pipeline no está declarado. La única información técnica disponible proviene de los tags del Hub (gguf, conversational, endpoints_compatible, region:us) y del tamaño del repo (13,0 GB), coherente con pesos cuantizados de un modelo de ~9B. No hay descargas ni likes registrados, lo que apunta a una publicación reciente o de escasa difusión.

Su relevancia práctica es limitada para producción: la licencia es "other" sin texto visible, el acceso está restringido y no existen benchmarks publicados. Resulta útil únicamente como objeto de evaluación experimental para quien acepte las condiciones de acceso y quiera inspeccionar los pesos cuantizados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 8.953.803.264 (~8,95B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo contiene ficheros GGUF; no se detallan los niveles) |
| Idiomas soportados | no disponible |
| Licencia | other (texto no disponible) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo: no se especifica si es un transformer denso, un MoE o una arquitectura híbrida, ni el número de capas, dimensión oculta o mecanismo de atención. El recuento de parámetros de los metadatos del Hub (8.953.803.264) es el único dato estructural verificable.

Tampoco hay datos sobre el corpus de entrenamiento (número de tokens, composición, proporción de código o multilingüe), sobre si se aplicaron fases de ajuste supervisado, RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. El tag `conversational` sugiere un ajuste orientado a diálogo, pero no se documenta el proceso. El nombre "sl-dolmen3" podría indicar un ajuste o variante sobre la familia Dolmen, extremo que no se confirma en la información disponible.

## Capacidades

- Generación de texto conversacional: el tag `conversational` del Hub indica que el modelo está orientado a diálogo multi-turno, sin que se detallen formatos de prompt ni plantillas de chat.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que el repositorio puede servirse mediante la infraestructura de Inference Endpoints de Hugging Face.
- Ejecución en formato GGUF: los pesos están preparados para motores de inferencia que consumen GGUF, lo que permite ejecución local en CPU y GPU.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Razonamiento matemático y generación de código: no disponible, sin datos que lo confirmen.

## Casos de uso

- Evaluación experimental de pesos cuantizados: descargar los ficheros GGUF y ejecutarlos en llama.cpp para medir perplejidad y calidad de generación frente a otros modelos de ~9B, como paso previo a decidir si merece la pena integrarlo.
- Pruebas de concepto de asistentes conversacionales en local: al estar en GGUF, puede levantarse con llama.cpp u Ollama en una estación de trabajo y evaluar la coherencia de diálogo sin depender de APIs externas.
- Despliegue en Inference Endpoints: el tag `endpoints_compatible` permite probar el modelo como servicio gestionado dentro de Hugging Face, útil para comparar latencia y coste frente a alternativas alojadas.
- Investigación sobre linajes de modelos: al ser presumiblemente un derivado de Dolmen, sirve para estudiar cómo se comportan los ajustes y cuantizaciones de esa familia en tareas conversacionales.
- Prototipado de pipelines de generación de texto en entornos con GPU de consumo: un modelo de ~9B cuantizado a 4 bits ocupa del orden de 5-6 GB, lo que permite iterar en una RTX 3060 de 12 GB o superior.
- Verificación de licencia y condiciones de uso: dado que el acceso es gated y la licencia es "other", un caso de uso realista es revisar el texto de la licencia antes de cualquier uso interno, para determinar si se permite uso comercial.
- Base para fine-tuning experimental: los pesos GGUF no son ideales para reentrenamiento, pero pueden servir para evaluar la calidad base antes de buscar la versión en safetensors del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para ~8,95B parámetros, una cuantización Q4_K_M ocuparía del orden de 5-6 GB; Q8_0 en torno a 9-10 GB; FP16 requeriría aproximadamente 18 GB solo para pesos, más overhead de contexto y caché KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 Ti, RTX 4090 o superiores para cuantizaciones de 4-8 bits; A100/H100 solo si se sirve en FP16 o con lotes grandes.
- GPU de consumo: sí, cabe en tarjetas con 8 GB o más usando cuantizaciones de 4 bits; con 12 GB se pueden usar Q5/Q6 con contexto moderado.
- Opciones de despliegue: llama.cpp y Ollama son las vías naturales al ser GGUF; vLLM y TGI no consumen GGUF de forma nativa, por lo que requerirían los pesos originales en safetensors; también es posible servirlo mediante Inference Endpoints de Hugging Face.
- Latencia y throughput: no disponibles. No hay datos publicados de tokens por segundo ni de latencia en primera token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Tohirju/sl-dolmen3 | ~8,95B | no disponible | other (gated) | GGUF | Restringida, requiere aceptar condiciones |
| Dolmen (familia) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |
| Alternativas de ~8-9B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos concretos de la misma categoría: faltan datos de contexto, licencia y rendimiento del modelo evaluado, y no se han proporcionado especificaciones de los posibles competidores.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre arquitectura, datos de entrenamiento, idiomas ni formato de prompt, lo que impide garantizar un uso correcto.
- Licencia "other" sin texto visible: no se puede confirmar si se permite uso comercial, modificación o redistribución; es imprescindible revisar las condiciones antes de cualquier despliegue en producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción a la automatización de descargas y a la reproducibilidad.
- Solo formato GGUF: no hay pesos en safetensors, lo que limita el uso con frameworks de alto rendimiento como vLLM o TGI y complica el fine-tuning.
- Riesgo de alucinación: sin benchmarks ni evaluación publicada, no hay evidencia sobre la fiabilidad factual del modelo.
- Idiomas no declarados: no se puede asumir un buen rendimiento en castellano ni en ningún otro idioma concreto.
- Sesgos desconocidos: al no documentarse el corpus de entrenamiento, no es posible evaluar sesgos de género, etnia o ideológicos.
- Sin tracción verificable: cero descargas y cero likes en el momento de la consulta, lo que reduce la probabilidad de que existan informes independientes de calidad.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas (documentos extensos, conversaciones prolongadas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tohirju/sl-dolmen3
