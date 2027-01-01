# SLM-Quant/Krit-Decider-GGUF

## Resumen

Krit-Decider GGUF es la versión cuantizada en formato GGUF del modelo SupraLabs/Krit-Decider, publicada por SLM-Quant. Se trata de un modelo de 173.444.864 parámetros (aproximadamente 173 millones) orientado a tareas de decisión, aunque la información disponible no detalla el pipeline ni las capacidades específicas del modelo base. La relevancia de esta publicación radica en que permite ejecutar el modelo en hardware de consumo gracias a las cuantizaciones Q4_K_M, Q5_K_M y Q8_0, con pesos de entre 110 MB y 177 MB.

El modelo se distribuye bajo licencia Apache 2.0 y es compatible con endpoints de despliegue estándar. Al ser una cuantización del modelo base SupraLabs/Krit-Decider, hereda las características del original, si bien los detalles de arquitectura, datos de entrenamiento y rendimiento no están disponibles en la información proporcionada.

La publicación es reciente (creada el 1 de enero de 2027) y no registra descargas ni likes, por lo que se trata de un lanzamiento incipiente sin validación comunitaria conocida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: SupraLabs/Krit-Decider) |
| Parámetros totales | 173.444.864 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también disponibles los pesos originales en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no especifica la arquitectura del modelo base SupraLabs/Krit-Decider (no se indica si es transformer, MoE, SSM o híbrida). El único dato estructural es el número total de parámetros, 173.444.864, correspondiente a un modelo de tamaño pequeño-medio (aproximadamente 173 millones).

Respecto a la cuantización, la model card detalla la composición de tipos de tensor de cada fichero:

| Fichero | Tamaño | Tipos de tensor |
|---|---|---|
| Krit-Decider-Q4_K_M.gguf | 110,50 MB | Q6_K: 9, F32: 65, Q4_K: 89, Q8_0: 8, Q5_0: 8 |
| Krit-Decider-Q5_K_M.gguf | 125,10 MB | Q6_K: 9, F32: 65, Q5_K: 89, Q8_0: 8, Q5_1: 8 |
| Krit-Decider-Q8_0.gguf | 176,92 MB | Q8_0: 114, F32: 65 |

La conversión se realizó con el pre-tokenizer `smollm` de llama.cpp mediante una copia parcheada del conversor. La model card advierte que los IDs de token coincidieron con Hugging Face en las entradas de prueba, pero que esto no constituye una garantía para todas las entradas posibles, lo que supone una caveat importante para producción. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- No se documentan capacidades específicas en la información disponible (la model card no describe tareas de generación, razonamiento, código o matemáticas).
- No se indica soporte de tool calling ni function calling.
- No se indica soporte para agentes o razonamiento multi-paso.
- No se especifican capacidades multilingües; el campo de idiomas del Hub figura como no disponible.
- El nombre del modelo ("Decider") sugiere un uso orientado a tareas de decisión, pero no hay confirmación documentada de ello.
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Clasificación y decisión ligera en local: por su tamaño (173 M de parámetros) y las cuantizaciones de 110-177 MB, el modelo puede ejecutarse en portátiles y dispositivos con poca memoria para tareas de decisión o clasificación de baja latencia, aunque las capacidades concretas no están documentadas.
- Prototipado rápido con llama.cpp: los ficheros GGUF permiten probar el modelo en local con llama.cpp u Ollama sin necesidad de GPU dedicada, adecuado para experimentación inicial.
- Despliegue en entornos con memoria restringida: la versión Q4_K_M (110 MB) permite integrar el modelo en contenedores pequeños o servicios edge donde el presupuesto de memoria es limitado.
- Evaluación comparativa de cuantizaciones: disponer de tres niveles (Q4_K_M, Q5_K_M, Q8_0) facilita medir el compromiso entre calidad y tamaño antes de elegir una versión para producción.
- Pipelines de CI/CD para validación de modelos: el tamaño reducido permite incluir el modelo en pruebas automatizadas de inferencia sin requerir infraestructura GPU.
- Servicio de inferencia compatible con endpoints: la etiqueta `endpoints_compatible` indica que puede desplegarse en plataformas de inferencia gestionada, útil para pruebas de integración tempranas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2-0,5 GB según la cuantización (Q4_K_M 110 MB, Q5_K_M 125 MB, Q8_0 177 MB), más el overhead de contexto y runtime.
- GPU recomendadas: no se especifican; por el tamaño del modelo, cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superiores) es sobrada, e incluso CPU es viable.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer y también en CPU.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; la etiqueta `endpoints_compatible` sugiere soporte en plataformas de endpoints gestionados. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas (contexto, idiomas) del modelo base, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoría.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Krit-Decider GGUF (este) | 173.444.864 | no disponible | Apache 2.0 | GGUF en Hugging Face |
| SupraLabs/Krit-Decider (base) | 173.444.864 | no disponible | Apache 2.0 (según la cuantización) | Pesos originales en Hugging Face |
| Alternativas de ~170 M | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay documentación sobre sesgos del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; al no haber benchmarks ni evaluación de calidad, el riesgo es desconocido.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados, lo que impide garantizar su comportamiento en tareas multilingües o de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base SupraLabs/Krit-Decider antes de producción.
- Caveat de tokenización: la conversión usó una copia parcheada del conversor de llama.cpp con pre-tokenizer `smollm`; los IDs de token solo se validaron en entradas de prueba, no para todas las entradas posibles. Esto puede provocar discrepancias de tokenización respecto al modelo original en casos no probados.
- Sin validación comunitaria: 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en producción.
- Capacidades no documentadas: no se especifica qué tareas sabe hacer el modelo, por lo que su idoneidad para casos de uso concretos debe verificarse empíricamente.

## Enlaces

- Hugging Face (cuantización GGUF): https://huggingface.co/SLM-Quant/Krit-Decider-GGUF
- Modelo base: https://huggingface.co/SupraLabs/Krit-Decider
