# RKB109/rag-evaluation-lab-20261217-model

## Resumen

RKB109/rag-evaluation-lab-20261217-model es un modelo prototipo de pequeno tamano publicado por el usuario RKB109 dentro del proyecto RAG Evaluation Lab. Su proposito no es competir con modelos de lenguaje generativos, sino servir como linea base transparente y reproducible para evaluar sistemas RAG: clasificacion de fallos, cobertura de citas y puertas de calidad en pipelines de integracion continua.

El modelo combina pesos de token por etiqueta con recuperacion de evidencia ponderada por IDF, un enfoque determinista que no invoca ningun LLM alojado. Se publica bajo licencia MIT, con un dataset sintetico asociado (RKB109/rag-evaluation-lab-20261217-dataset) y codigo de entrenamiento y evaluacion en un repositorio GitHub enlazado.

Su relevancia es metodologica: ofrece un arnes de evaluacion estable para equipos que despliegan RAG y necesitan un conjunto de regresion y una taxonomia de fallos antes de escalar a modelos mayores. El modelo es deliberadamente minimo y no apto para decisiones con consecuencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de pesos de token por etiqueta combinado con recuperacion de evidencia ponderada por IDF (no es un transformer generativo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | JSON del modelo (segun la model card; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card describe un diseno hibrido entre un clasificador de texto basado en pesos de token por etiqueta y un componente de recuperacion de evidencia ponderada por IDF. No se trata de una red neuronal profunda ni de un transformer: el modelo asigna pesos a tokens para cada etiqueta y puntua la evidencia recuperada segun su frecuencia inversa en documento. Esta combinacion permite clasificar, responder preguntas, ordenar texto y resumir dentro del mismo arnes de evaluacion.

El entrenamiento se realizo sobre datos sinteticos generados por el propio autor (RKB109/rag-evaluation-lab-20261217-dataset). No se documenta el numero de tokens, la composicion del dataset, ni si hubo etapas de RLHF o DPO; al no ser un modelo generativo, estas tecnicas no aplican en el sentido habitual. La model card indica que el repositorio GitHub incluye `train.py`, la particion exacta del dataset, el codigo de evaluacion y el formato JSON del modelo, lo que permite reproducir el pipeline completo. La innovacion tecnica destacable es la transparencia y reproducibilidad del arnes, no una arquitectura novedosa.

## Capacidades

- Clasificacion de texto (`text-classification`), tarea principal declarada en el pipeline de Hugging Face.
- Respuesta a preguntas (`question-answering`) sobre evidencia recuperada.
- Ordenacion de texto (`text-ranking`), util para reordenar pasajes candidatos en un pipeline RAG.
- Resumen (`summarization`) dentro del mismo arnes de evaluacion.
- Evaluacion de sistemas RAG: la model card menciona metricas previstas como `failure_class_accuracy`, `citation_coverage` y `release_gate_pass_rate`.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles; la model card no especifica idiomas.

## Casos de uso

- Arnes de regresion para pipelines RAG: el modelo actua como linea base fija contra la que comparar cambios en el recuperador o en el generador, gracias a su naturaleza determinista y a la particion de datos reproducible incluida en el repositorio.
- Integracion continua y puertas de calidad: las metricas `release_gate_pass_rate` y `citation_coverage` permiten bloquear despliegues cuando la cobertura de citas o la clasificacion de fallos cae por debajo de un umbral definido por el equipo.
- Taxonomia de fallos en recuperacion: el clasificador de texto puede etiquetar ejemplos de fallo (recuperacion vacia, cita incorrecta, respuesta no fundamentada) para construir un conjunto de regresion etiquetado.
- Ordenacion de pasajes candidatos: el componente de `text-ranking` con ponderacion IDF puede usarse para reordenar los fragmentos devueltos por un recuperador denso antes de pasarlos al generador.
- Experimentacion educativa: el modelo y su codigo sirven para ensenar como se construye un arnes de evaluacion reproducible sin depender de APIs de LLM alojados.
- Comparativa local de lineas base: equipos que evaluan modelos mayores pueden usar este prototipo como referencia minima de rendimiento y coste cero en inferencia.
- Prototipado de arquitectura: la model card lo orienta explicitamente a demostraciones de arquitectura y comparaciones locales de linea base.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Ejemplos sinteticos de hold-out | 4 |
| Accuracy | 0.75 |
| Metricas previstas (no reportadas) | failure_class_accuracy, citation_coverage, release_gate_pass_rate |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento es la accuracy de 0.75 sobre 4 ejemplos sinteticos de hold-out, una muestra demasiado pequena para extraer conclusiones estadisticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es un artefacto JSON de pesos por etiqueta, por lo que su huella en memoria es minima y cabe en CPU.
- GPU recomendadas: no aplica; no se requiere GPU para la inferencia descrita.
- Cabe en GPU consumer: si, en cualquier GPU consumer o incluso en CPU, dado que no es un modelo neuronal profundo.
- Opciones de despliegue: la libreria declarada es `custom`, por lo que no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El despliegue se realiza mediante el codigo del repositorio GitHub enlazado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria (lineas base deterministas para evaluacion RAG con pesos de token e IDF). Los modelos generativos de proposito general no son alternativas equivalentes, ya que este artefacto no genera texto libre sino que puntua y clasifica dentro de un arnes de evaluacion.

## Limitaciones y advertencias

- Los casos sinteticos validan el arnes, no un sistema RAG de produccion; los equipos deben anadir ejemplos representativos de su dominio.
- El dataset es sintetico y pequeno (4 ejemplos de hold-out), por lo que la accuracy de 0.75 no es extrapolable.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las puntuaciones pueden ser enganosas fuera de la distribucion sintetica de entrenamiento.
- Sesgos conocidos: no disponibles; al ser datos sinteticos, no se documenta analisis de sesgo.
- Limitaciones de contexto o idioma: no disponibles; la model card no especifica ventana de contexto ni idiomas soportados.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; no obstante, la model card advierte explicitamente de no usar el modelo para decisiones con consecuencias sin datos representativos, revision experta y evaluacion de grado produccion.
- Caveat de produccion: el modelo no invoca ningun LLM alojado y su arquitectura no es un transformer; no debe confundirse con un modelo de lenguaje generativo.

## Enlaces

- Hugging Face: https://huggingface.co/RKB109/rag-evaluation-lab-20261217-model
- Dataset asociado: https://huggingface.co/datasets/RKB109/rag-evaluation-lab-20261217-dataset
- Repositorio GitHub: mencionado en la model card (`train.py`, particion del dataset, codigo de evaluacion y formato JSON), pero la URL no aparece en la informacion proporcionada.
