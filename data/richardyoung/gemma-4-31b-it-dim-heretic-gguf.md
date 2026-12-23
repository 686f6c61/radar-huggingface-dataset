# richardyoung/gemma-4-31B-it-DiM-heretic-GGUF

## Resumen

`richardyoung/gemma-4-31B-it-DiM-heretic-GGUF` es una cuantización en formato GGUF de un modelo de lenguaje de ~30.700 millones de parámetros derivado de Gemma 4 31B instruct, publicado por el usuario richardyoung en Hugging Face. El modelo base es `richardyoung/gemma-4-31B-it-DiM-heretic`, una variante "abliterated" (eliminación de la dirección de rechazo en los pesos) orientada a investigación sobre alineamiento y comportamiento de modelos sin censura, según indican las etiquetas del repositorio.

La ficha se centra en la versión GGUF, pensada para ejecución local con llama.cpp y Ollama, con cuantizaciones generadas mediante imatrix. El repositorio ocupa 115,1 GB, lo que refleja el conjunto de múltiples ficheros de cuantización para distintos niveles de precisión. El idioma declarado es únicamente inglés y el acceso está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

Su relevancia es limitada pero específica: sirve como referencia para estudios de seguridad y para desarrolladores que necesitan inferencia local de un modelo de 31B en hardware de consumo o servidor con llama.cpp. No obstante, al tratarse de una variante abliterated con muy pocas descargas (1) y sin benchmarks publicados, no debe considerarse un modelo validado para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de Gemma 4 31B instruct; arquitectura concreta no especificada en la información disponible) |
| Parámetros totales | 30.697.345.596 (~30,7 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF con imatrix (niveles concretos no especificados en la información disponible) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en los metadatos proporcionados. El modelo es una variante "heretic" / "abliterated" de Gemma 4 31B instruct: la técnica de abliteration consiste en identificar y restar la dirección de activación asociada al rechazo en los pesos, de modo que el modelo deja de negarse a responder peticiones que el modelo original rechazaría. El sufijo "DiM" aparece en el nombre del modelo base, pero su significado no está documentado en la información disponible.

No hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF, DPO u otras técnicas de alineamiento posterior. Las cuantizaciones GGUF se han generado con imatrix (matrices de importancia), una técnica que reduce el error de cuantización ponderando los canales según su impacto en la perplejidad. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, en formato de chat multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generación de contenido sin las restricciones de rechazo del modelo instruct original, por efecto de la abliteration.
- Ejecución local mediante llama.cpp y Ollama, gracias al formato GGUF.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Tool calling, function calling, agentes, visión, audio o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar cómo varía el comportamiento de rechazo tras la abliteration, comparando respuestas con el Gemma 4 31B instruct original en conjuntos de prompts de evaluación.
- Inferencia local en estaciones de trabajo: la versión GGUF con imatrix permite ejecutar un modelo de ~30,7 B en equipos con GPU de consumo o con CPU y memoria RAM suficiente, usando llama.cpp u Ollama sin depender de servicios en la nube.
- Prototipado de asistentes conversacionales en inglés: el formato de chat y la etiqueta `conversational` permiten integrarlo en aplicaciones de diálogo multi-turno para pruebas internas.
- Evaluación de cuantizaciones: al ofrecer múltiples ficheros GGUF, el repositorio sirve para medir la degradación de calidad entre niveles de cuantización con imatrix en tareas de generación de texto.
- Red teaming y generación de datos adversarios: la ausencia de rechazos facilita generar corpus de prompts y respuestas para entrenar clasificadores de seguridad o filtros de contenido.
- Experimentos académicos reproducibles: con licencia Apache 2.0 y pesos abiertos (previa aceptación de condiciones), se puede citar y reproducir en trabajos de investigación sobre desalineamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de ~30,7 B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 18-20 GB de VRAM y las de 8 bits alrededor de 32 GB, pero estos valores son estimaciones generales y no están confirmados en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; dependerá del nivel de cuantización elegido entre los ficheros del repositorio (115,1 GB en total).
- Opciones de despliegue: llama.cpp y Ollama (según las etiquetas del repositorio); otros motores como vLLM o TGI no están mencionados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| richardyoung/gemma-4-31B-it-DiM-heretic-GGUF | ~30,7 B | no disponible | Apache 2.0 | GGUF | Variante abliterated, acceso gated, 1 descarga |
| richardyoung/gemma-4-31B-it-DiM-heretic | no disponible | no disponible | no disponible | safetensors (presumible) | Modelo base del que deriva esta cuantización |
| Gemma 4 31B instruct (original) | ~31 B (según nomenclatura) | no disponible | no disponible | no disponible | Modelo de referencia sin abliteration; datos no confirmados en la información disponible |

No se dispone de datos suficientes para comparar rendimiento, contexto o disponibilidad frente a alternativas de otros autores.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, ilegal o inseguro sin filtros; no es apto para aplicaciones de cara al público sin capas de moderación adicionales.
- Riesgo de alucinación no evaluado: no hay benchmarks ni evaluaciones publicadas.
- Soporte lingüístico limitado al inglés según los metadatos.
- Longitud de contexto desconocida, lo que impide planificar cargas de trabajo con ventanas largas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga, lo que puede bloquear pipelines automatizados.
- Licencia Apache 2.0 declarada, pero el modelo deriva de Gemma 4, cuyos términos originales podrían imponer condiciones adicionales no reflejadas en los metadatos; conviene verificar antes de uso comercial.
- Repositorio con 1 descarga y 1 like: sin validación comunitaria ni mantenimiento demostrado.
- El tamaño del repo (115,1 GB) implica requisitos de almacenamiento considerables para descargar todas las cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/gemma-4-31B-it-DiM-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/gemma-4-31B-it-DiM-heretic
- Referencia arXiv indicada en las etiquetas: arxiv:2611.17846 (no se proporciona URL directa en la información disponible)
