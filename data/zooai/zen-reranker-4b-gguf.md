# zooai/zen-reranker-4B-GGUF

## Resumen
Zen Reranker 4B GGUF (ID `zooai/zen-reranker-4B-GGUF`) es un modelo de reranking basado en cross-encoder publicado bajo el paraguas de Zen LM, co-desarrollado por Hanzo AI y la Zoo Labs Foundation (501(c)(3)). Esta es la edicion Zoo Labs Foundation, una distribucion derivada mediante fine-tune del maestro canonico `zenlm/zen-reranker-4B-GGUF`, orientada a investigacion colectiva y evolucion federada en zoo.network.

El modelo resuelve el problema de scoring de relevancia de alta precision en pipelines de recuperacion (RAG, busqueda documental), puntuando pares consulta-documento en lugar de generar texto. Se empaqueta en formato GGUF y su etiqueta de pipeline es `text-classification`, lo que lo orienta a inferencia local y despliegue con runtimes compatibles con GGUF.

Con aproximadamente 4.410 millones de parametros y licencia Apache-2.0, es relevante porque ofrece un reranker de 4B abierto y redistribuible que puede integrarse en fases de reordenamiento dentro de sistemas de recuperacion sin depender de APIs cerradas. El contexto, la arquitectura interna y los datos de entrenamiento no se detallan en la informacion disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder (familia de modelos zen; arquitectura interna no disponible) |
| Parametros totales | 4.410.057.216 (aprox. 4,41B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en formato GGUF de 2,7 GB; niveles concretos no indicados) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo se describe como un cross-encoder de reranking para scoring de recuperacion y pipelines RAG. Es un fine-tune del maestro `zenlm/zen-reranker-4B-GGUF` (`base_model_relation: finetune`), distribuido en formato GGUF con un tamano de repositorio de 2,7 GB. No se proporciona informacion sobre el numero de capas, dimensiones internas, mecanismo de atencion ni innovaciones tecnicas especificas.

Tampoco se detallan los datos de entrenamiento (numero de tokens, composicion del dataset ni si hubo RLHF, DPO u optimizacion por pares), ni la funcion de perdida empleada para el scoring de pares consulta-documento. Toda esta informacion debe considerarse no disponible en la fuente.

## Capacidades
- Reranking de pares consulta-documento mediante scoring de relevancia (cross-encoder).
- Clasificacion de texto dentro de pipelines de recuperacion y reordenamiento en RAG.
- Integral en la suite Zen LM y la coleccion Zen Reranker para busqueda y relevancia.
- Soporte multilingue limitado a ingles (`en`) y chino (`zh`).
- El modelo base esta marcado como `conversational` en los metadatos del Hub, aunque su tarea declarada es `text-classification`.
- Capacidades de generacion de texto, tool calling, agentes, vision, audio o modo de razonamiento: no disponibles / no declaradas.

## Casos de uso
- Reordenamiento en pipelines RAG: dado un conjunto de candidatos recuperados por un buscador vectorial o BM25, el modelo puntua cada par consulta-documento para reordenar los fragmentos por relevancia antes de pasarlos al generador. Es adecuado porque un cross-encoder captura interacciones consulta-documento que un bi-encoder aproxima peor.
- Busqueda documental corporativa: integrado como etapa final de reordenamiento tras una recuperacion inicial, mejora la precision de los resultados mostrados al usuario en intranets o bases de conocimiento internas.
- Recuperacion en sistemas de preguntas y respuestas: puntuar respuestas candidatas o pasajes de soporte para seleccionar los mas relevantes en un sistema QA extractivo.
- Reranking de resultados de busqueda para sitios bilingues (ingles-chino): aprovechar el soporte `en` y `zh` para reordenar resultados en entornos con contenido en ambos idiomas.
- Inferencia local y en entornos sin API: al distribuirs en GGUF, puede ejecutarse con runtimes compatibles en infraestructura propia, adecuado para despliegues con requisitos de privacidad que no pueden enviar consultas a servicios externos.
- Evaluacion de relevancia en investigacion: usar el score del modelo como señal para anotar o evaluar conjuntos de pares consulta-documento en tareas de recuperacion de informacion, dentro del marco de investigacion abierta de Zoo Labs Foundation.
- Etapa de filtrado en pipelines de extraccion de conocimiento: descartar candidatos de baja relevancia antes de alimentar un modelo generativo de mayor coste computacional, reduciendo el contexto enviado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, un modelo de 4,41B parametros en GGUF puede ocupar desde aproximadamente la mitad de su peso en cuantizaciones bajas hasta el tamano completo; el repositorio pesa 2,7 GB, pero no se indican los niveles de cuantizacion concretos incluidos.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible de forma explicita; un modelo de ~4,4B en GGUF es, en general, ejecutable en GPU de consumo con VRAM suficiente, pero el fabricante no lo especifica ni da cuantizaciones concretas.
- Opciones de despliegue: la model card documenta el uso mediante `hanzo.sh` y `hanzo-engine serve -m zooai/zen-reranker-4B-GGUF --port 36900`. El formato GGUF es compatible con runtimes de inferencia GGUF habituales (llama.cpp, Ollama, entre otros), aunque no se listan oficialmente en la tarjeta.
- Latencia y throughput estimados: no disponible. El caso de uso indicado en la tarjeta emplea el puerto 36900 para el servicio.

## Comparativa con modelos similares
Los metadatos del Hub solo identifican el maestro canonico `zenlm/zen-reranker-4B-GGUF`, del que este modelo es un fine-tune. No se dispone de informacion de modelos comparables externos en las fuentes proporcionadas.

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| zooai/zen-reranker-4B-GGUF | ~4,41B | no disponible | GGUF | Apache-2.0 | no disponible |
| zenlm/zen-reranker-4B-GGUF (maestro) | no disponible | no disponible | GGUF | no disponible en la fuente | no disponible |
| Otras alternativas de reranking | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: el modelo es de scoring/clasificacion, no de generacion libre, pero no se documentan evaluaciones de calibracion de scores ni tasas de error.
- Cobertura de idiomas: solo se declaran `en` y `zh`; no hay garantia de buen rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion de avisos; deben revisarse `LICENSE` y `NOTICE` del repositorio.
- Longitud de contexto no documentada: limita saber cuantos tokens puede abarcar un par consulta-documento, lo que afecta al truncado de pasajes largos.
- Niveles de cuantizacion no especificados: el repositorio indica formato GGUF y 2,7 GB, pero no que cuantizaciones concretas contiene.
- Modelo derivado: esta edicion es un fine-tune de Zoo Labs Foundation sobre el maestro; su comportamiento puede diferir del canonico y no se documentan diferencias de rendimiento.
- Despliegue: la tarjeta documenta exclusivamente `hanzo-engine serve`, lo que puede implicar dependencia de tooling especifico para el uso previsto por el autor.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; falta de validacion comunitaria y de informes independientes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zooai/zen-reranker-4B-GGUF
- Modelo maestro: https://huggingface.co/zenlm/zen-reranker-4B-GGUF
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- Coleccion Zen Reranker (busqueda y relevancia): https://huggingface.co/collections/zenlm/zen-reranker-search-relevance
- Script de instalacion Hanzo: https://hanzo.sh
- LinkedIn de la CEO (Antje Worring): https://www.linkedin.com/in/antje-worring/
- LinkedIn del Founding CTO (Zach Kelling): https://www.linkedin.com/in/zeekay/
