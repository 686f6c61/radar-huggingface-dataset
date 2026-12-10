# vycecrash/glm47-flash-iq2-vyce

## Resumen

glm47-flash-iq2-vyce es una instantánea (snapshot) sin modificar del repositorio `unsloth/GLM-4.7-Flash-GGUF`, publicada por el usuario vycecrash con el objetivo de preservar una copia estable de un modelo que funciona correctamente, de modo que siga disponible aunque el repositorio original cambie. No se trata de un modelo nuevo ni de un ajuste fino: los pesos son exactamente los del modelo base `zai-org/GLM-4.7-Flash` redistribuido por Unsloth en formato GGUF.

El modelo subyacente, GLM-4.7-Flash, pertenece a la familia GLM desarrollada por Zhipu AI (zai-org). Se distribuye aquí en una única cuantización IQ2_XXS (i-quant de 2 bits), pensada para minimizar el uso de memoria y permitir su ejecución en hardware modesto. El recuento real de parámetros en safetensors es de 29.943.393.920 (aproximadamente 30 mil millones), y el repositorio ocupa 10,5 GB.

La relevancia de esta ficha es acotada: se trata de un artefacto de preservación, no de un lanzamiento de investigación. Su interés práctico reside en que ofrece una ruta de despliegue de muy baja huella de memoria para un modelo de ~30B, a costa de una pérdida de calidad notable inherente a la cuantización de 2 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GLM-4.7-Flash de zai-org; detalles no incluidos en la informacion proporcionada) |
| Parametros totales | 29.943.393.920 (~30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (i-quant de 2 bits, generada con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineación (RLHF/DPO) del modelo base en la información proporcionada. La model card de esta instantánea no describe el modelo subyacente: se limita a indicar que es una copia sin modificar de `unsloth/GLM-4.7-Flash-GGUF`, descargada de la rama `main` el 2026-12-09, y que los pesos pertenecen a sus autores originales.

El único detalle técnico atribuible a esta publicación es la cuantización: el archivo `GLM-4.7-Flash-UD-IQ2_XXS.gguf` emplea el esquema IQ2_XXS de la familia i-quant, una cuantización de 2 bits por peso optimizada mediante matrices de importancia (imatrix), que reduce el daño en la calidad respecto a una cuantización de 2 bits ingenua. El tag `endpoints_compatible` sugiere compatibilidad con infraestructura de endpoints de Hugging Face.

## Capacidades

- Generación de texto conversacional: la model card etiqueta el modelo como `conversational`, por lo que está orientado a diálogo multi-turno.
- Razonamiento y generación de código: capacidades heredadas del modelo base GLM-4.7-Flash, si bien no se detallan en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Preservación de artefactos en producción: el caso de uso principal declarado por el autor es mantener una copia congelada de un GGUF que se sabe funcional, de modo que un pipeline que dependa de ese archivo concreto no se rompa si el repositorio original se actualiza o elimina.
- Despliegue en hardware con memoria muy limitada: gracias a la cuantización IQ2_XXS y a los 10,5 GB del repositorio, el modelo puede cargarse en equipos donde una cuantización de 4 u 8 bits de un modelo de ~30B no cabría, permitiendo experimentación local con un modelo grande a bajo coste de memoria.
- Prototipado conversacional offline: para pruebas de concepto de chatbots en entornos sin GPU de gran capacidad, esta instantánea ofrece un punto de partida reproducible con licencia MIT.
- Evaluación comparativa de cuantizaciones: sirve como referencia de la calidad mínima aceptable (2 bits) frente a cuantizaciones superiores del mismo modelo base, útil para medir la degradación introducida por IQ2_XXS.
- Reproducibilidad de experimentos: al ser una copia sin cambios con fecha de descarga documentada, facilita replicar resultados que dependan de una versión concreta de los pesos.
- Distribución en entornos con requisitos de licencia permisiva: la licencia MIT permite redistribuir y modificar sin las restricciones habituales de otros modelos, lo que simplifica su inclusión en productos o repositorios internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa aproximadamente 10,5 GB, por lo que se necesita del orden de 11-12 GB de VRAM o memoria unificada para cargarlo, más el espacio para el contexto KV.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría en GPUs de 16 GB o más (por ejemplo, RTX 4080/4090, A100, H100), aunque no se confirma compatibilidad ni rendimiento.
- ¿Cabe en GPU de consumo? Sí, previsiblemente en tarjetas con 12-16 GB o más, dado el tamaño del archivo; no confirmado por el autor.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, llama-cpp-python) al ser formato GGUF; el tag `endpoints_compatible` apunta a endpoints de Hugging Face. No se confirma soporte de vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glm47-flash-iq2-vyce (esta ficha) | ~30B | no disponible | IQ2_XXS (2 bits) | MIT | Hugging Face (instantanea) |
| unsloth/GLM-4.7-Flash-GGUF | ~30B (mismo modelo base) | no disponible | multiples (incluye UD-IQ2_XXS) | MIT | Hugging Face (original) |
| zai-org/GLM-4.7-Flash | no disponible | no disponible | pesos originales | no disponible | Hugging Face (modelo base) |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Calidad degradada por cuantización: IQ2_XXS es una cuantización de 2 bits; aunque el uso de imatrix mitiga el daño, la pérdida de precisión frente a los pesos originales es significativa y puede afectar a razonamiento complejo, matemáticas y código.
- Artefacto de preservación, no un modelo nuevo: no aporta mejoras, ajustes ni correcciones respecto al original; cualquier problema del modelo base se hereda íntegramente.
- Información incompleta: la model card no documenta arquitectura, contexto, idiomas ni capacidades, lo que dificulta evaluar su idoneidad para producción sin consultar el repositorio original.
- Riesgo de alucinación: no cuantificado en la información disponible; es esperable el comportamiento habitual de los modelos de lenguaje, potencialmente agravado por la cuantización agresiva.
- Sesgos: no documentados en la información proporcionada.
- Licencia: MIT, permisiva para uso comercial y redistribución; sin embargo, conviene verificar la licencia del modelo base original, ya que esta instantánea solo redistribuye los pesos.
- Sin métricas de rendimiento publicadas: no hay benchmarks que permitan validar la calidad de esta cuantización concreta.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin garantía de mantenimiento por parte del autor.

## Enlaces

- Repositorio de esta instantánea: https://huggingface.co/vycecrash/glm47-flash-iq2-vyce
- Repositorio GGUF original (Unsloth): https://huggingface.co/unsloth/GLM-4.7-Flash-GGUF
- Modelo base (Zhipu AI / zai-org): https://huggingface.co/zai-org/GLM-4.7-Flash
