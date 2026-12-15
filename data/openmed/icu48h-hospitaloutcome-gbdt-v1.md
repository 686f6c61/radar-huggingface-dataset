# OpenMed/ICU48h-HospitalOutcome-GBDT-v1

## Resumen

ICU48h-HospitalOutcome-GBDT-v1 es un modelo de clasificación tabular desarrollado por OpenMed que estima la probabilidad de muerte intrahospitalaria de un paciente adulto en cuidados intensivos a partir de las primeras 48 horas de su estancia. No es una red neuronal ni un modelo de lenguaje: se trata de un conjunto de 100 árboles de decisión con boosting de gradiente (hasta 15 hojas cada uno), calibrados con Platt scaling, empaquetados en un único fichero JSON de 136 KB y evaluados con unas 40 líneas de NumPy.

El modelo consume las mediciones registradas en la ventana de 0 a 48 horas en el formato del PhysioNet/CinC Challenge 2012 (27 variables como `HR`, `MAP`, `Lactate`, `GCS`, `Urine`, `FiO2` o `MechVent`, cada una resumida como último valor, media, mínimo, máximo y recuento) y devuelve una probabilidad entre 0 y 1. Sobre 8.000 estancias de los conjuntos B y C del reto, nunca usadas en ajuste ni selección, alcanza un AUROC de 0,852 frente a 0,659 de SAPS-I y 0,641 de SOFA en las mismas estancias.

Su relevancia radica en que ofrece un rendimiento superior a scores clínicos establecidos sin requerir GPU, framework de deep learning ni infraestructura de inferencia: el modelo completo cabe en un JSON y se ejecuta en CPU con Python y NumPy. Está publicado bajo licencia Apache 2.0 y orientado a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient-boosted decision trees (100 árboles, hasta 15 hojas cada uno), calibración Platt |
| Parametros totales | No aplica (modelo basado en árboles; 100 árboles en un JSON de 136 KB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana fija de 0 a 48 horas desde el ingreso en UCI |
| Tipos de cuantizacion | No aplica (árboles de decisión en JSON; no hay pesos en punto flotante que cuantizar) |
| Idiomas soportados | Inglés (nombres de campo del PhysioNet 2012) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON (`head.json`) más código de puntuación en Python (`decision.py`) |

## Arquitectura y entrenamiento

El modelo es un ensemble de gradient boosting con 100 árboles de decisión de hasta 15 hojas, seguido de una calibración de Platt para producir probabilidades bien calibradas. La entrada se construye agregando las observaciones de las primeras 48 horas por variable (último valor, media, mínimo, máximo y recuento) sobre 27 campos del PhysioNet/CinC Challenge 2012. Se descartan valores negativos (marcador de dato ausente del reto) y cualquier campo fuera de la lista `VARIABLES` de `decision.py`, incluidos `RecordID`, `Gender`, `Height`, `ICUType`, `Cholesterol` y las presiones no invasivas `NIMAP`, `NISysABP` y `NIDiasABP`.

El entrenamiento utilizó 2.597 estancias del conjunto A del reto; el tipo de modelo y la calibración se eligieron sobre 618 estancias adicionales y se reservaron 785 para desarrollo. Todas las estancias de entrenamiento duraron al menos 48 horas. La evaluación final se realizó una sola vez, tras congelar el modelo, sobre 8.000 estancias de los conjuntos B y C (1.153 fallecimientos). No se emplearon técnicas de RLHF ni DPO, al no ser un modelo generativo.

## Capacidades

- Predicción de probabilidad de muerte intrahospitalaria a partir de las primeras 48 horas de estancia en UCI.
- Procesamiento de 27 variables clínicas del PhysioNet 2012 (`HR`, `MAP`, `Lactate`, `GCS`, `Urine`, `FiO2`, `MechVent`, `SysABP`, `DiasABP`, entre otras), agregadas como último valor, media, mínimo, máximo y recuento.
- Salida calibrada (Platt scaling) como probabilidad entre 0 y 1, adecuada para umbrales operativos.
- Inferencia en CPU con Python 3.12, NumPy y `huggingface_hub`, sin GPU ni framework de deep learning.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es un clasificador tabular.
- No es multilingüe: los nombres de campo son los del reto PhysioNet 2012 en inglés y distinguen mayúsculas de minúsculas.

## Casos de uso

- Triaje y estratificación de riesgo al alta de la ventana de 48 horas: el modelo devuelve una probabilidad calibrada que puede usarse para priorizar revisiones clínicas o asignar recursos de seguimiento, con AUROC 0,852 sobre estancias no vistas.
- Investigación retrospectiva sobre cohortes PhysioNet 2012: permite reproducir y comparar resultados frente a SAPS-I (0,659) y SOFA (0,641) en las mismas 8.000 estancias, sin necesidad de infraestructura de GPU.
- Validación de pipelines de datos clínicos: al exigir el formato exacto del reto y lanzar `ValueError` ante estancias sin mediciones utilizables, sirve como test de integridad de extracciones ETL de UCI.
- Sistemas de alerta temprana en entornos con recursos limitados: al ejecutarse en CPU con NumPy y ocupar 136 KB, puede desplegarse en servidores modestos o entornos sin aceleradores.
- Docencia y formación en modelado clínico: el código de puntuación (`decision.py`) y el JSON de árboles son inspeccionables, lo que facilita explicar boosting, calibración y métricas como Brier (0,0927) o average precision (0,519).
- Auditoría de scores clínicos existentes: permite cuantificar la mejora de un modelo de árboles frente a SAPS-I y SOFA en un conjunto de test abierto y reproducible.
- Prototipado de estudios de mortalidad intrahospitalaria: la ventana fija de 48 horas y la salida probabilística encajan con diseños de cohorte que comparan modelos predictivos en el mismo horizonte temporal.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card, sobre el conjunto de test PhysioNet/CinC Challenge 2012 (sets B y C, 8.000 estancias, 1.153 fallecimientos, nunca usadas para ajuste, tuning ni selección). Los valores están marcados como `verified: false`.

| Metrica | Valor | Referencia en las mismas estancias |
|---|---|---|
| AUROC | 0,852 | SAPS-I: 0,659; SOFA: 0,641 |
| Average precision | 0,519 | No disponible |
| Brier score | 0,0927 | No disponible |

## Requisitos de hardware

- VRAM: no aplica; el modelo no usa GPU. El artefacto completo ocupa 136 KB en disco (un JSON) más `decision.py`.
- GPU recomendadas: ninguna; la inferencia se ejecuta en CPU.
- Cabe en cualquier equipo con Python 3.12 y NumPy 2.5.5 (probado con `huggingface_hub` 2.7.0), incluidos portátiles y contenedores ligeros.
- Opciones de despliegue: descarga del repositorio con `huggingface_hub.snapshot_download` e importación directa de `decision.ICUOutcome`; no hay integración con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma explícita; el autor indica que la puntuación se realiza con unas 40 líneas de NumPy sobre 100 árboles, lo que sugiere coste de milisegundos por estancia en CPU, pero no se publican cifras medidas.

## Comparativa con modelos similares

No se han identificado modelos comparables publicados en la información disponible. Las únicas referencias cuantitativas son los scores clínicos SAPS-I y SOFA evaluados sobre las mismas 8.000 estancias del reto PhysioNet 2012.

| Modelo | Tipo | AUROC en el mismo test | Licencia | Disponibilidad |
|---|---|---|---|---|
| ICU48h-HospitalOutcome-GBDT-v1 | GBDT (100 árboles) | 0,852 | Apache 2.0 | Hugging Face |
| SAPS-I | Score clínico | 0,659 | No aplica (score publicado) | Referencia en la model card |
| SOFA | Score clínico | 0,641 | No aplica (score publicado) | Referencia en la model card |

## Limitaciones y advertencias

- El modelo solo lee las horas 0 a 48 desde el ingreso en UCI; una ventana parcial (por ejemplo, un paciente en la hora 20) queda fuera de lo probado, ya que todas las estancias de entrenamiento duraron al menos 48 horas.
- Los campos y unidades deben coincidir exactamente con los del PhysioNet 2012 y distinguen mayúsculas; cualquier otro campo se ignora silenciosamente, lo que puede degradar la predicción sin aviso.
- Los valores negativos se tratan como datos ausentes (marcador -1 del reto) y se descartan; una estancia sin mediciones utilizables lanza `ValueError`.
- El modelo está entrenado sobre 2.597 estancias del conjunto A del reto, por lo que su generalización a otras poblaciones, unidades o sistemas de registro clínico no está validada.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el `model-index`; proceden del autor y no de una evaluación independiente.
- No se documentan análisis de sesgo por sexo, edad, etnia o tipo de UCI; además, el modelo ignora explícitamente `Gender`, `Height` e `ICUType`, lo que limita la interpretabilidad clínica.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de sobreconfianza si la calibración de Platt se traslada a una distribución distinta de la del reto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo está etiquetado como de investigación (`research`) y no se declara validación regulatoria ni uso clínico aprobado; cualquier aplicación asistencial requiere validación externa.
- No hay datos publicados de latencia, throughput ni comportamiento bajo distribuciones desplazadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMed/ICU48h-HospitalOutcome-GBDT-v1
- Organización OpenMed en Hugging Face: https://huggingface.co/OpenMed
- SDK OpenMed en GitHub: https://github.com/maziyarpanahi/openmed
- Paquete OpenMed en PyPI: https://pypi.org/project/openmed/
- Perfil de OpenMed en X: https://x.com/OpenMed_AI
- Datos del PhysioNet/CinC Challenge 2012: https://physionet.org/files/challenge-2012/1.0.0/
- Referencia arXiv indicada en las etiquetas del modelo: arxiv:2508.01630
