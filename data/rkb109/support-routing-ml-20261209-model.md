# RKB109/support-routing-ml-20261209-model

## Resumen

El modelo `RKB109/support-routing-ml-20261209-model` es un prototipo pequeno y transparente publicado por el usuario RKB109 en Hugging Face, orientado a la clasificacion de texto para el enrutamiento de tickets de soporte. No es un transformer neuronal de gran escala: segun la model card, combina pesos de token por etiqueta con recuperacion de evidencia ponderada por IDF, es decir, un clasificador lineal ligero con un componente de recuperacion, sin llamadas a un LLM alojado. El pipeline declarado es `text-classification`, con etiquetas adicionales de `zero-shot-classification`, `sentence-similarity` y `summarization`.

El modelo se presenta explicitamente como una "baseline transparente" generada para demostraciones reproducibles de arquitectura, no como un sistema listo para produccion. El conjunto de evaluacion son 4 ejemplos sinteticos retenidos, con una precision reportada de 1, lo que no constituye evidencia estadistica significativa. Su interes es metodologico: expone el formato del modelo, el codigo de entrenamiento y la particion exacta del dataset para que otros puedan reproducir y comparar.

La relevancia de esta ficha es acotada: se trata de un artefacto educativo y de referencia, con licencia MIT, publicado en diciembre de 2026 y sin descargas ni interacciones registradas. Cualquier uso en produccion requeriria datos representativos, revision experta y una evaluacion a escala, tal como advierte el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal con pesos de token por etiqueta y recuperacion de evidencia ponderada por IDF (no es un transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card advierte que los tickets sinteticos no cubren todas las poblaciones ni idiomas) |
| Licencia | MIT |
| Formato de pesos | JSON propio del modelo (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card no es un transformer: se trata de un modelo basado en pesos de token por etiqueta combinados con recuperacion de evidencia ponderada por IDF. El modelo no invoca ningun LLM alojado en tiempo de inferencia. El repositorio de GitHub asociado incluye `train.py`, la particion exacta del dataset, el codigo de evaluacion y el formato JSON del modelo, lo que permite reproducir el entrenamiento de principio a fin.

Los datos de entrenamiento provienen del dataset `RKB109/support-routing-ml-20261209-dataset`, descrito como sintetico y pequeno. No se especifica el numero de tokens ni la composicion detallada del dataset. La evaluacion se realizo sobre 4 ejemplos sinteticos retenidos, con una precision reportada de 1. Las metricas previstas por el autor son `classification_accuracy`, `automation_coverage` y `escalation_precision`, aunque solo se reporta la primera. No se menciona uso de RLHF, DPO ni tecnicas de alineacion.

## Capacidades

- Clasificacion de texto por etiquetas, orientada al enrutamiento de tickets de soporte.
- Clasificacion zero-shot, segun las etiquetas del repositorio.
- Similitud entre frases (sentence-similarity), segun las etiquetas del repositorio.
- Resumen (summarization), segun las etiquetas del repositorio; no se detalla el mecanismo.
- Exposicion de confianza por prediccion y capacidad de diferir casos inciertos, segun la descripcion del problema que aborda.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte en un prototipo local: el modelo asigna etiquetas de cola o equipo a partir del texto del ticket y expone una confianza que permite derivar casos dudosos a revision humana.
- Baseline de comparacion en experimentos de clasificacion: sirve como referencia transparente y reproducible frente a la que medir clasificadores neuronales mas complejos en el mismo dataset.
- Ejemplos de CI y evaluacion: el repositorio incluye codigo de evaluacion y la particion exacta del dataset, lo que permite integrarlo en pipelines de pruebas automatizadas de clasificacion.
- Experimentacion educativa: util para ilustrar el funcionamiento de pesos de token por etiqueta y recuperacion IDF sin depender de infraestructura de GPU.
- Deteccion de casos que requieren escalado: la metrica prevista `escalation_precision` sugiere su uso para decidir que tickets no deben automatizarse y deben pasar a un agente humano.
- Prueba de concepto de clasificacion zero-shot: permite validar rapidamente un conjunto de etiquetas candidatas antes de invertir en un modelo entrenado a mayor escala.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| Accuracy | 1 | 4 ejemplos sinteticos retenidos |
| automation_coverage | no reportado | no disponible |
| escalation_precision | no reportado | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica cifra reportada, accuracy de 1 sobre 4 ejemplos, no es estadisticamente significativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por la naturaleza del modelo (pesos de token y recuperacion IDF, sin transformer), es previsible que se ejecute en CPU, aunque no se confirma en la informacion.
- GPU recomendadas: no disponible; no se documenta requisito de GPU.
- Cabe en GPU consumer: previsiblemente si, dado que no es un modelo neuronal de gran escala, aunque no se confirma.
- Opciones de despliegue: libreria `custom`; el repositorio de GitHub incluye el codigo de entrenamiento y el formato JSON del modelo. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El dataset es sintetico y muy pequeno; los tickets sinteticos no representan todas las poblaciones de usuarios ni todos los idiomas.
- La evaluacion se basa en solo 4 ejemplos retenidos, por lo que la accuracy de 1 no es evidencia de generalizacion.
- El autor advierte explicitamente de no usar el modelo para decisiones consecuentes sin datos representativos, revision experta y evaluacion a escala de produccion.
- No se documentan sesgos conocidos, pero el propio autor senala que los datos de produccion requeririan consentimiento y analisis de sesgo.
- Riesgo de alucinacion: no aplica en el sentido de generacion libre, aunque la recuperacion de evidencia ponderada por IDF puede producir asignaciones erroneas en textos fuera de distribucion.
- Limitaciones de idioma: no se declaran idiomas soportados.
- Licencia MIT: permite uso comercial, pero el modelo se presenta como prototipo y no como sistema listo para produccion.
- No se documentan requisitos de hardware ni opciones de despliegue estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RKB109/support-routing-ml-20261209-model
- Dataset: https://huggingface.co/datasets/RKB109/support-routing-ml-20261209-dataset
- Repositorio GitHub con `train.py`, particion del dataset, evaluacion y formato JSON: no disponible en la informacion proporcionada (la model card lo menciona sin enlace).
