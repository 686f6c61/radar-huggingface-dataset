# RKB109/hybrid-semantic-search-20261215-model

## Resumen

El modelo `RKB109/hybrid-semantic-search-20261215-model` es un prototipo ligero de busqueda semantica hibrida publicado por el usuario RKB109 en Hugging Face. Combina pesos de tokens por etiqueta con recuperacion de evidencia ponderada por IDF, y se presenta como una linea base transparente y reproducible para tareas de recuperacion y ranking de texto. No es una red neuronal entrenada con descenso de gradiente en el sentido habitual, sino un artefacto basado en reglas y estadisticas lexicas empaquetado con una libreria personalizada (`custom`).

El modelo se publica bajo licencia MIT y esta orientado a prototipado de arquitectura, ejemplos de evaluacion en CI y experimentacion educativa. Su relevancia es limitada pero concreta: sirve como referencia reproducible cuando no se dispone de APIs de embeddings, cuando estas son costosas o cuando existen restricciones de privacidad que impiden enviar datos a servicios externos. El repositorio incluye un dataset sintetico propio (`RKB109/hybrid-semantic-search-20261215-dataset`) y un repositorio de GitHub con el codigo de entrenamiento y evaluacion.

No se dispone de informacion sobre arquitectura neuronal, numero de parametros, longitud de contexto ni idiomas soportados; la model card describe un sistema lexico de pesos por etiqueta e IDF, no un transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Baseline lexico hibrido: pesos de tokens por etiqueta combinados con recuperacion de evidencia ponderada por IDF; no es un transformer |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (la model card menciona un formato JSON propio del modelo, sin especificar safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card describe el sistema como un baseline lexico que combina dos componentes: pesos de tokens asociados a cada etiqueta y recuperacion de evidencia ponderada por IDF (frecuencia inversa de documento). No se menciona el uso de transformers, atencion, capas recurrentes ni modelos de espacio de estados. El artefacto se distribuye con `library_name: custom`, lo que indica que requiere codigo propio para cargarse y ejecutarse.

El entrenamiento se realizo sobre un dataset sintetico y pequeno vinculado al repositorio (`RKB109/hybrid-semantic-search-20261215-dataset`). La evaluacion reportada se hizo sobre 4 ejemplos sinteticos retenidos, con una precision de 1. No se documentan numero de tokens de entrenamiento, composicion del dataset, ni tecnicas de ajuste como RLHF o DPO. La model card indica que el repositorio de GitHub asociado contiene `train.py`, la particion exacta del dataset, el codigo de evaluacion y el formato JSON del modelo, lo que permite reproducir el procedimiento.

## Capacidades

- Recuperacion de texto y ranking de documentos mediante coincidencia lexica ponderada por IDF.
- Calculo de similitud entre frases (`sentence-similarity`) dentro de los limites del enfoque lexico.
- Extraccion de caracteristicas textuales (`feature-extraction`) a partir de pesos de tokens.
- Respuesta a preguntas (`question-answering`) en el sentido de recuperar evidencia textual relevante, no de generar respuestas.
- Funcionamiento completamente local y determinista, sin llamadas a APIs de modelos alojados.
- Reproducibilidad verificable mediante el codigo y el dataset publicados.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Prototipado de arquitectura de busqueda: el modelo permite validar el diseno de un pipeline de recuperacion hibrida (lexico + IDF) antes de invertir en embeddings neuronales o servicios gestionados, gracias a que su comportamiento es determinista y auditable.
- Evaluacion en pipelines de CI: al ser ligero y reproducible, puede integrarse en tests automatizados que verifiquen que el sistema de recuperacion devuelve resultados esperados sobre un conjunto fijo de consultas sinteticas.
- Linea base local para comparaciones: sirve como referencia cuantitativa (recall@3, MRR, precision de recuperacion) frente a la que medir la mejora de modelos de embeddings de dominio en una organizacion.
- Escenarios con restricciones de privacidad: cuando no se pueden enviar documentos a APIs de embeddings externas, este baseline permite ofrecer una busqueda funcional sin salida de datos.
- Experimentacion educativa: util para explicar en cursos y talleres como funcionan la ponderacion por IDF y los pesos por etiqueta sin requerir infraestructura de GPU.
- Busqueda documental interna de bajo coste: en conjuntos pequenos y vocabulario controlado, puede ofrecer recuperacion basica de evidencia sin coste de inferencia neuronal.
- Deteccion rapida de regresiones: al ser completamente determinista, cualquier cambio en el pipeline de recuperacion produce diferencias reproducibles que facilitan el diagnostico.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los siguientes:

| Metrica | Valor | Notas |
|---|---|---|
| Ejemplos sinteticos retenidos | 4 | Conjunto de evaluacion muy pequeno |
| Accuracy | 1 | Sobre los 4 ejemplos retenidos |
| retrieval_accuracy | No disponible como valor numerico | Metrica prevista, sin resultado publicado |
| recall_at_3 | No disponible como valor numerico | Metrica prevista, sin resultado publicado |
| mean_reciprocal_rank | No disponible como valor numerico | Metrica prevista, sin resultado publicado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB, BEIR) en la informacion disponible. La precision de 1 sobre 4 ejemplos no es estadisticamente significativa y no debe interpretarse como rendimiento en produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un baseline lexico sin parametros neuronales documentados, es previsible que funcione en CPU, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible; no se documenta dependencia de GPU.
- Cabe en GPU consumer: no disponible como dato confirmado; por la naturaleza del artefacto es plausible, pero no esta verificado en la model card.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; la libreria es `custom` y requiere el codigo del repositorio de GitHub asociado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (baselines lexicos hibridos con pesos por etiqueta e IDF). Como referencia conceptual, los sistemas de recuperacion lexica clasicos (BM25, TF-IDF) cubren un rol similar, pero no se dispone de datos de comparacion directa con este artefacto.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RKB109/hybrid-semantic-search-20261215-model | No disponible | No disponible | Accuracy 1 sobre 4 ejemplos sinteticos | MIT | Hugging Face |
| BM25 / TF-IDF clasicos | No aplica | No aplica | No disponible en esta ficha | Variable | Implementaciones abiertas |
| Modelos de embeddings neuronales | No disponible | No disponible | No disponible en esta ficha | Variable | Hugging Face y APIs |

## Limitaciones y advertencias

- El dataset de entrenamiento y evaluacion es sintetico y muy pequeno (4 ejemplos retenidos), por lo que la precision reportada de 1 no es representativa.
- La model card advierte explicitamente de que el baseline lexico debe sustituirse o compararse con embeddings de dominio a escala.
- No debe usarse para decisiones consecuentes sin datos representativos, revision experta y evaluacion de grado produccion.
- No se documentan sesgos conocidos, pero un enfoque lexico hereda los sesgos del vocabulario y del dataset sintetico utilizado.
- No se especifican idiomas soportados; el comportamiento multilingue no esta garantizado.
- No se documenta longitud de contexto ni formato de pesos estandar, lo que dificulta su integracion con herramientas de despliegue habituales.
- La licencia MIT permite uso comercial, pero la ausencia de evaluacion robusta desaconseja su uso en produccion sin validacion previa.
- El modelo no genera texto ni responde preguntas de forma generativa; las tareas de question-answering se limitan a recuperacion de evidencia.

## Enlaces

- Hugging Face: https://huggingface.co/RKB109/hybrid-semantic-search-20261215-model
- Dataset asociado: https://huggingface.co/datasets/RKB109/hybrid-semantic-search-20261215-dataset
- Repositorio de GitHub con `train.py`, particion del dataset, codigo de evaluacion y formato JSON: mencionado en la model card, sin URL concreta disponible en la informacion proporcionada.
