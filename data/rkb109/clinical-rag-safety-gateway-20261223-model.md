# RKB109/clinical-rag-safety-gateway-20261223-model

## Resumen

El modelo `RKB109/clinical-rag-safety-gateway-20261223-model` es un prototipo pequeno y transparente publicado por el autor RKB109 bajo licencia MIT. No es una red neuronal entrenada de forma convencional, sino una combinacion de pesos por etiqueta a nivel de token junto con recuperacion de evidencia ponderada por IDF, orientada a demostrar arquitecturas de gateway de seguridad en asistentes clinicos con RAG. Su proposito declarado es servir como linea base reproducible para prototipado de arquitectura, comparaciones locales en CI y experimentacion educativa.

El modelo se enmarca en la tarea de question-answering y cubre tambien otras tareas declaradas en las etiquetas: sentence-similarity, text-classification y summarization. Fue generado con datos sinteticos y no invoca ningun LLM alojado en la nube. Su relevancia actual radica en que ilustra un patron de diseno relevante para sistemas clinicos: recuperacion, atribucion de fuentes y abstenccion explicita antes de que una respuesta llegue al equipo asistencial.

Dado que se trata de un prototipo sintetico con 4 ejemplos de evaluacion en held-out y accuracy reportada de 1, no debe considerarse un modelo de produccion. La documentacion del autor incide en que solo debe emplearse para fines educativos y de prototipado, nunca para diagnostico, tratamiento o consejo medico de urgencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Combinacion de pesos por etiqueta a nivel de token con recuperacion de evidencia ponderada por IDF; no es un transformer ni un LLM alojado |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | JSON (formato de modelo descrito en el repositorio GitHub vinculado); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura de transformer ni de mezcla de expertos. Segun la model card, combina pesos por etiqueta a nivel de token con recuperacion de evidencia ponderada por IDF, una aproximacion clasica de recuperacion y clasificacion que resulta interpretable y facil de auditar. No se especifica el numero de parametros, la composicion del corpus de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; en cualquier caso, el propio autor indica que los datos son sinteticos y que el modelo no llama a ningun LLM alojado.

La innovacion tecnica destacable es precisamente la ausencia de tecnicas opacas: la model card subraya que el modelo es transparente y reproducible, con un repositorio GitHub que incluye `train.py`, la particion exacta del dataset, codigo de evaluacion y el formato JSON del modelo. Las metricas previstas de evaluacion son `retrieval_accuracy`, `abstention_coverage` y `citation_coverage`, coherentes con el objetivo de RAG clinicamente seguro (recuperacion, cita de fuentes y abstenccion).

## Capacidades

- Question-answering basado en recuperacion de evidencia con ponderacion IDF.
- Clasificacion de texto y similitud entre oraciones (sentence-similarity) como tareas secundarias declaradas.
- Resumen (summarization) segun las etiquetas de Hugging Face.
- Recuperacion de evidencia con atribucion de fuentes y abstenccion explicita, orientada a gateways RAG clinicos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte para agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue; el campo de idiomas figura como no disponible.
- No se documenta thinking mode, vision ni audio.

## Casos de uso

- Prototipado de arquitectura RAG clinica: sirve como linea base para validar pipelines de recuperacion, atribucion de fuentes y abstenccion antes de integrar un modelo generativo mayor.
- Ejemplos de evaluacion en CI: la model card menciona explicitamente "CI and evaluation examples"; puede usarse como prueba de humo en pipelines que midan `retrieval_accuracy`, `abstention_coverage` y `citation_coverage`.
- Comparaciones locales de lineas base: permite contrastar el comportamiento de un recuperador clasico con otros modelos en el mismo conjunto sintetico antes de pasar a modelos neuronales.
- Experimentacion educativa: util para explicar en docencia o talleres la diferencia entre un sistema de recuperacion clasico y un LLM generativo, y el papel de la abstenccion en dominios sensibles.
- Demostracion de gateway de seguridad: puede integrarse como capa de filtro que decide si una consulta clinica debe responderse, abstenerse o derivarse a un profesional.
- Evaluacion de atribucion de fuentes: sirve como referencia para medir la cobertura de citas (`citation_coverage`) en respuestas generadas por sistemas mayores.

## Benchmarks y rendimiento

Datos publicados en la informacion disponible:

| Metrica | Valor | Notas |
|---|---|---|
| Accuracy | 1 | Sobre 4 ejemplos sinteticos en held-out |
| Ejemplos evaluados | 4 | Tamano de muestra extremadamente reducido |
| retrieval_accuracy | No disponible | Metrica prevista, sin valor publicado |
| abstention_coverage | No disponible | Metrica prevista, sin valor publicado |
| citation_coverage | No disponible | Metrica prevista, sin valor publicado |

No se han publicado resultados comparativos con MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo se describe como un formato JSON de pesos, no como tensores de red neuronal).
- GPU recomendadas: no aplica o no disponible; al no requerir un LLM alojado, no necesita GPU dedicada.
- Compatibilidad con GPU consumer: previsiblemente ejecutable en CPU, sin requerir GPU; no se detalla en la documentacion.
- Opciones de despliegue: el modelo declara `library_name: custom`, por lo que no se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI. La model card remite al repositorio GitHub vinculado para el codigo de entrenamiento y evaluacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RKB109/clinical-rag-safety-gateway-20261223-model | Combinacion de pesos por etiqueta con recuperacion IDF | No disponible | No disponible | MIT | Hugging Face |
| Alternativas comparables de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa concreta con modelos de la misma categoria. La diferente naturaleza del modelo (sin arquitectura de red neuronal ni parametros declarados) dificulta la comparacion directa con LLM o clasificadores de transformers.

## Limitaciones y advertencias

- Diseno orientado solo a datos sinteticos y educativos: la model card prohibe explicitamente su uso para diagnostico, tratamiento o consejo medico de urgencia.
- Muestra de evaluacion de 4 ejemplos: la accuracy reportada de 1 no es estadisticamente significativa.
- No debe usarse para decisiones consecuentes sin datos representativos, revision experta y evaluacion de grado produccion (indicacion explicita del autor).
- No se documentan sesgos conocidos; al ser un modelo sintetico, los sesgos potenciales no estan caracterizados.
- Riesgo de alucinacion: la arquitectura basada en recuperacion IDF mitiga parcialmente la generacion no soportada, pero no se documenta su comportamiento ante consultas fuera de dominio.
- No se documentan idiomas soportados, por lo que no puede asumirse cobertura multilingue.
- La licencia MIT permite uso comercial sin restricciones explicitas, pero las limitaciones de uso clinico indicadas por el autor prevalecen en terminos de seguridad.
- No se dispone de formato de pesos estandar (safetensors, GGUF), lo que limita la interoperabilidad con ecosistemas comunes como transformers, vLLM u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/RKB109/clinical-rag-safety-gateway-20261223-model
- Dataset vinculado: https://huggingface.co/datasets/RKB109/clinical-rag-safety-gateway-20261223-dataset
- Repositorio GitHub: mencionado en la model card ("linked GitHub repository includes `train.py`..."), sin URL concreta disponible en la informacion proporcionada.
