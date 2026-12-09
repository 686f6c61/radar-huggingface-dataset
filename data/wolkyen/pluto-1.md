# Wolkyen/Pluto-1

## Resumen

Pluto 1 es un modelo de lenguaje de 1.170.340.608 parámetros (aproximadamente 1,2B) desarrollado por Wolkyen, ajustado para seguir instrucciones y orientado a conversación y generación de texto general. Se distribuye bajo licencia Apache 2.0 con pesos abiertos, lo que permite uso comercial, modificación y redistribución conforme a los términos de dicha licencia. Según su model card, es el último modelo de pesos abiertos de la familia Pluto, que a partir de la versión 1.5 pasa a modelos de código cerrado.

El modelo se presenta como una opción compacta y computacionalmente eficiente, adecuada para asistencia conversacional y tareas generales de generación de texto. Su tamaño de 1,2B lo sitúa en la franja de modelos pequeños que pueden ejecutarse en hardware de consumo, aunque la model card no detalla arquitectura interna, composición del dataset de entrenamiento ni metodología de alineación.

La información pública disponible es limitada: la model card es fundamentalmente promocional y no incluye especificaciones técnicas, resultados de benchmarks ni detalles sobre el proceso de entrenamiento. El repositorio ocupa 0,7 GB e incluye pesos en formato GGUF, lo que facilita su despliegue en entornos de inferencia local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 1.170.340.608 (aproximadamente 1,2B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repositorio incluye formato GGUF) |
| Idiomas soportados | inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (según etiquetas del repositorio) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en la documentación disponible. La model card no especifica si se trata de un transformer denso, una arquitectura MoE, un modelo híbrido o cualquier otra variante, ni detalla el número de capas, dimensiones ocultas, mecanismos de atención o vocabulario.

Tampoco se dispone de datos sobre el proceso de entrenamiento: no se indica el número de tokens utilizados, la composición del dataset, si hubo fases de RLHF, DPO u otra metodología de alineación, ni si se aplicaron técnicas como decodificación especulativa o atención lineal. La única información técnica relevante es que se trata de un modelo ajustado para instrucciones (instruction-tuned) y que los pesos se distribuyen en formato GGUF.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Seguimiento de instrucciones en lenguaje natural (instruction-tuned).
- Asistencia general de propósito general según la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card; no se detallan otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistencia conversacional local: el modelo puede desplegarse en un portátil o estación de trabajo con GPU de consumo gracias a su tamaño de 1,2B y su formato GGUF, ofreciendo respuestas en inglés para chatbots personales o prototipos.
- Generación de texto en aplicaciones embebidas: su reducido tamaño permite integrarlo en aplicaciones de escritorio o móviles con requisitos de memoria moderados, generando borradores, resúmenes o respuestas plantilla.
- Prototipado rápido de pipelines de NLP: sirve como modelo de referencia para validar flujos de generación de texto antes de escalar a modelos mayores, con la ventaja de una licencia Apache 2.0 permisiva.
- Filtrado y clasificación de texto asistida: puede utilizarse para tareas de etiquetado o reescritura de texto en inglés dentro de herramientas internas, dado su ajuste a instrucciones.
- Educación y experimentación: adecuado para investigadores que necesiten un modelo pequeño y de pesos abiertos para experimentos de ajuste fino (fine-tuning) o evaluación de técnicas de cuantización.
- Generación de contenido de bajo coste: para aplicaciones donde el coste computacional por token es crítico, un modelo de 1,2B permite inferencia en CPU o GPU modesta con latencia aceptable para tareas no críticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 1,2B en cuantización de 4 bits se estiman aproximadamente 1-2 GB, y en FP16 alrededor de 2,5-3 GB, aunque estos valores son estimaciones generales no confirmadas por el autor.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU con llama.cpp.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM en cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; no se confirma soporte de vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pluto 1 | 1,2B | no disponible | Apache 2.0 | Pesos abiertos (GGUF) |
| Alternativas de la misma franja (p. ej. TinyLlama, Qwen2.5-1.5B, SmolLM2-1.7B) | 1,1-1,7B | 2K-32K según modelo | Apache 2.0 o similar | Pesos abiertos |

No se dispone de datos de rendimiento comparativo para Pluto 1, por lo que la comparación se limita a parámetros, licencia y disponibilidad. No se han publicado benchmarks que permitan situar el modelo frente a alternativas de su categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al no detallarse el dataset de entrenamiento, no es posible evaluar sesgos de género, raza o ideológicos.
- Riesgo de alucinación: no evaluado; los modelos de 1,2B tienden a una mayor tasa de errores factuales que modelos mayores, aunque no hay datos específicos para este modelo.
- Limitaciones de contexto e idioma: la model card solo declara inglés; no se especifica la longitud de contexto, lo que impide garantizar conversaciones largas o documentos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos completos y las obligaciones de atribución.
- Caveats para producción: la ausencia de benchmarks, de documentación técnica y de una comunidad amplia (33 descargas y 1 like en el momento de la consulta) hace recomendable una evaluación propia antes de usar el modelo en entornos productivos.
- El modelo es el último de pesos abiertos de la familia Pluto; futuras versiones serán de código cerrado, lo que limita la continuidad del ecosistema abierto.

## Enlaces

- Hugging Face: https://huggingface.co/Wolkyen/Pluto-1
- Sitio web del autor: https://wolkyen.com/pluto
