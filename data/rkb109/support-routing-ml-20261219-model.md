# RKB109/support-routing-ml-20261219-model

## Resumen

`RKB109/support-routing-ml-20261219-model` es un prototipo pequeno y transparente de clasificacion de texto orientado al enrutamiento de tickets de soporte. Lo publica el usuario RKB109 en Hugging Face con licencia MIT y lo describe como una linea base reproducible que expone su nivel de confianza y delega los casos inciertos, en lugar de forzar una asignacion.

El modelo no es un transformer generativo ni una red neuronal profunda: segun la model card, combina pesos de token por etiqueta con recuperacion de evidencia ponderada por IDF. Se genero para demostraciones reproducibles de arquitectura y no invoca ningun LLM alojado. Se entreno sobre un dataset sintetico propio, `RKB109/support-routing-ml-20261219-dataset`, y se evaluo sobre 4 ejemplos sinteticos retenidos con una accuracy reportada de 1.

Su relevancia es metodologica mas que de rendimiento: sirve como referencia minima, auditable y local para comparar sistemas de enrutamiento y para ilustrar metricas de cobertura de automatizacion y precision de escalado antes de invertir en modelos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de bolsa de palabras con pesos de token por etiqueta y recuperacion de evidencia ponderada por IDF (no es un transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato JSON propio, sin cuantizacion documentada) |
| Idiomas soportados | no disponible (la model card advierte que los tickets sinteticos no cubren todas las poblaciones ni idiomas) |
| Licencia | MIT |
| Formato de pesos | JSON propio del modelo, documentado en el repositorio de GitHub enlazado |

## Arquitectura y entrenamiento

La arquitectura es un clasificador lineal ligero sobre representaciones de texto: asigna pesos por token a cada etiqueta y combina esa senal con recuperacion de evidencia ponderada por IDF. No hay capas de atencion, ni embeddings preentrenados, ni decodificacion autoregresiva; la inferencia es determinista y local, sin llamadas a servicios externos.

El entrenamiento se realizo sobre un dataset sintetico generado por el propio autor (`RKB109/support-routing-ml-20261219-dataset`). No se documentan el numero de tokens, la composicion del dataset, ni si hubo tecnicas de ajuste como RLHF o DPO. El repositorio de GitHub asociado incluye `train.py`, la particion exacta del dataset, el codigo de evaluacion y el formato JSON del modelo, lo que permite reproducir el entrenamiento de extremo a extremo.

## Capacidades

- Clasificacion de texto con etiquetas definidas por el usuario (`text-classification`).
- Clasificacion zero-shot declarada en los tags del repositorio (`zero-shot-classification`).
- Similitud entre frases (`sentence-similarity`) mediante la representacion de evidencia.
- Resumen (`summarization`) como tarea declarada en la cobertura de tareas de Hugging Face.
- Exposicion de confianza por prediccion y delegacion de casos inciertos, segun la descripcion del autor.
- Inferencia local sin dependencia de un LLM alojado.
- No se documentan capacidades de generacion de texto libre, razonamiento multi-paso, tool calling, agentes, vision ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo asigna cada ticket a una cola o equipo a partir de pesos por token y evidencia IDF, y puede abstenerse cuando la confianza es baja para que un humano lo revise.
- Linea base en pipelines de evaluacion: al ser determinista y local, sirve como referencia contra la que medir clasificadores mas complejos en pruebas de CI.
- Prototipado de arquitectura: permite validar el diseno de etiquetas, el esquema de confianza y las metricas de cobertura de automatizacion antes de entrenar un modelo mayor.
- Experimentacion educativa: el codigo de entrenamiento y el formato JSON abierto facilitan explicar como funciona un clasificador por pesos de token a estudiantes.
- Comparacion local de modelos: al no requerir GPU ni servicios externos, se puede ejecutar en cualquier maquina para contrastar resultados con otros enfoques.
- Filtrado previo de escalado: usando la senal de confianza, se puede construir una regla de derivacion a agentes humanos en funcion de un umbral de precision de escalado.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Accuracy | 1 | Sobre 4 ejemplos sinteticos retenidos |
| Ejemplos de evaluacion | 4 | Dataset sintetico del autor |
| Metricas previstas | classification_accuracy, automation_coverage, escalation_precision | Solo se reporta accuracy en la model card |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por la naturaleza del modelo (pesos JSON y recuperacion IDF) no requiere GPU.
- GPU recomendadas: no aplica; la inferencia es CPU-only.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada.
- Opciones de despliegue: carga directa del JSON con el codigo del repositorio de GitHub; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RKB109/support-routing-ml-20261219-model | no disponible | no disponible | Pesos por token + evidencia IDF | MIT | Hugging Face y GitHub del autor |
| Clasificadores lineales tipo TF-IDF + regresion logistica | no disponible | no disponible | Bolsa de palabras clasica | Variable | Implementaciones abiertas multiples |
| Modelos de sentence-transformers para similitud | Millones a cientos de millones | 512 tokens tipicos | Transformer con embeddings | Variable | Hugging Face |

No se dispone de comparativas cuantitativas publicadas frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El dataset de entrenamiento y evaluacion es sintetico y muy pequeno (4 ejemplos retenidos); la accuracy de 1 no es representativa de datos reales.
- Los tickets sinteticos no cubren todas las poblaciones de usuarios ni idiomas, segun la propia model card.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas con confianza alta en dominios no vistos.
- La model card advierte explicitamente de no usar el modelo para decisiones consecuentes sin datos representativos, revision experta y evaluacion de grado produccion.
- Para uso en produccion se requiere analisis de sesgo y consentimiento en los datos de entrenamiento reales.
- La licencia MIT permite uso comercial, pero el modelo no esta validado para ello.
- No se documentan idiomas soportados ni longitud de contexto maxima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RKB109/support-routing-ml-20261219-model
- Dataset asociado: https://huggingface.co/datasets/RKB109/support-routing-ml-20261219-dataset
- Repositorio de GitHub con `train.py`, particion del dataset, evaluacion y formato JSON: enlazado desde la model card (URL no disponible en la informacion proporcionada)
- Resultado de busqueda web relevante: no se encontraron enlaces relacionados con el modelo; la busqueda devolvio unicamente una pagina de soporte de Google Chrome sin relacion con el proyecto.
