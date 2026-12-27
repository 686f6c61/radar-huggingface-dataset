# victoria-lpt/pubmed-outcome-match-thresholds

## Resumen

`victoria-lpt/pubmed-outcome-match-thresholds` no es un modelo con pesos, sino un fichero de calibración (`outcome_thresholds.json`) asociado a `NeuML/pubmedbert-base-embeddings-8M`, un modelo estático Model2Vec obtenido al destilar PubMedBERT (unos 30 MB, ejecutable en CPU). El repositorio define dos umbrales de similitud coseno (`match` = 0,247 y `switch` = 0,058) que permiten decidir si el desenlace primario reportado en el artículo de un ensayo clínico coincide con el registrado en ClinicalTrials.gov.

El desarrollo corresponde a Victoria Lopatynska y forma parte de `pubmed-appraiser`, una herramienta que evalúa si un estudio de PubMed tiene evidencia suficiente para respaldar su propia conclusión. Su relevancia práctica reside en que ofrece una señal reproducible y ligera (sin GPU) para auditorías de integridad científica y revisiones de evidencia basadas en ensayos aleatorizados recientes (2015-2025).

El alcance es limitado y específico: idioma inglés, 242 ensayos aleatorizados usados para calibrar, y una advertencia explícita de que un umbral bajo no constituye prueba de *outcome switching*. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fichero de calibración de umbrales para un modelo estático Model2Vec (destilación de PubMedBERT); el repositorio no contiene pesos de red |
| Modelo base | `NeuML/pubmedbert-base-embeddings-8M` (cerca de 30 MB, solo CPU) |
| Parametros totales | No disponible (el repositorio no almacena pesos) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el modelo base es estático y se distribuye en formato compacto Model2Vec |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | No aplica: fichero JSON (`outcome_thresholds.json`); el modelo base subyacente es Model2Vec |
| Pipeline | `sentence-similarity` |
| Librería | `model2vec` |

## Arquitectura y entrenamiento

El fichero contiene dos umbrales de similitud coseno (`match` = 0,247, percentil 95 de similitud entre desenlaces no relacionados; `switch` = 0,058, mediana de pares no relacionados) calibrados sobre `NeuML/pubmedbert-base-embeddings-8M`. El modelo subyacente es estático: convierte texto en embeddings mediante una única proyección, sin atención por token. El proceso de inferencia aplica tres pasos previos: expansión de acrónimos mediante el algoritmo de Schwartz–Hearst usando las definiciones del propio artículo, eliminación de términos genéricos («change from baseline», «score», «week 12», etc.) y comparación de similitud coseno. Los umbrales se aprendieron tras ese preprocesado.

No hubo etiquetado manual. Las etiquetas se obtuvieron de los propios ensayos: 242 registros de PubMed etiquetados *Randomized Controlled Trial* con enlace a ClinicalTrials.gov (2015-2025), cuyo abstract indica un desenlace primario y cuyo registro también lo lista. Los pares positivos comparan el desenlace reportado con el registrado por el mismo ensayo; los pares aleatorios comparan el desenlace reportado con el desenlace registrado de otro ensayo elegido al azar. Los umbrales son cuantiles de las similitudes de esos pares aleatorios.

## Capacidades

- Decidir si dos desenlaces clínicos en inglés se consideran equivalentes mediante comparación de embeddings y umbrales calibrados.
- Expansión de acrónimos biomédicos a partir de las definiciones del artículo (implementada en la herramienta, no en el fichero).
- Eliminación de términos genéricos y variaciones de redacción antes de la comparación.
- Etiquetado en tres niveles implícito: coincidencia (`>= match`), coincidencia parcial (entre `switch` y `match`) y sin relación aparente (`< switch`).
- Integración como señal en flujos de auditoría de integridad científica y revisión de evidencia.
- Ejecución en CPU sin GPU, con huella de memoria muy reducida (modelo base de ~30 MB).
- No incluye generación de texto, razonamiento, visión, audio, tool calling ni capacidades de agente.

## Casos de uso

- Auditoría de integridad de ensayos clínicos: comparar el desenlace primario del abstract con el registro de ClinicalTrials.gov y obtener una señal cuantitativa de coincidencia; idóneo por su coste nulo en GPU y su reproducibilidad.
- Filtrado previo en revisiones sistemáticas: descartar artículos donde la descripción del desenlace diverge claramente del registro antes del cribado humano, reduciendo carga manual en corpus grandes.
- Extensión de navegador (`pubmed-appraiser`): mostrar al lector de PubMed una puntuación de coincidencia en tiempo real con inferencia local en CPU.
- Evaluación de calidad de extracción automática de desenlaces: servir como línea base para comparar extractores de desenlaces primarios en pipelines de minería biomédica.
- Control de calidad en registros de investigación: señalizar para revisión humana los ensayos con similitud baja entre desenlace reportado y registrado, que pueden indicar cambios posteriores o simplemente redacción distinta.
- Referencia para modelos ligeros de similitud de texto corto biomédico: reproducir el pipeline (expansión de acrónimos, limpieza y umbrales calibrados) en conjuntos propios.
- Estudios de evolución de desenlaces en cohortes históricas: aplicar los umbrales como criterio reproducible en análisis retrospectivos del mismo corpus de ClinicalTrials.gov.

## Benchmarks y rendimiento

Evaluación sobre los mismos 242 ensayos usados en la calibración:

| Metrica | Valor |
|---|---|
| AUC, pares verdaderos frente a pares aleatorios | 0,974 (0,97) |
| Pares verdaderos en o por encima de `match` | 89 % |
| Pares aleatorios en o por encima de `match` | 5,4 % |
| Pares verdaderos por debajo de `switch` | 1,2 % |

Nota: el AUC es independiente de los umbrales; las tres tasas restantes se miden sobre los mismos pares usados para elegirlos, por lo que son *in-sample*. El propio autor advierte que distinguir el desenlace de un ensayo del de otro al azar es mucho más sencillo que detectar un *outcome switch* real: sobre 59 conmutaciones confirmadas por expertos, la regla basada solo en similitud baja no acertó ninguna. Las conmutaciones se marcan mediante una comprobación estructural distinta (el desenlace reportado se parece más a un desenlace secundario registrado que a cualquier primario registrado), que acierta el 79 % de los casos con una precisión del 46 % sobre 218 ensayos verificados por expertos.

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo base ocupa aproximadamente 30 MB y no requiere GPU.
- VRAM: no aplica; consumo en CPU del orden de cientos de MB incluyendo Python y dependencias.
- GPU recomendadas: ninguna necesaria.
- Compatible con hardware doméstico y con ejecución en entornos sin acelerador.
- Opciones de despliegue: `model2vec` (`StaticModel.from_pretrained`), `huggingface_hub` para descargar el JSON, y las utilidades del repositorio `pubmed-appraiser` (`uv sync`, `uv run pubmed-appraiser download-models`).
- Latencia: la codificación de pares de frases cortas y la similitud coseno son operaciones triviales en CPU; no se publican cifras concretas de latencia ni throughput.
- No dispone de integración directa con vLLM, TGI, llama.cpp ni Ollama por tratarse de un fichero de calibración y un modelo estático.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `victoria-lpt/pubmed-outcome-match-thresholds` | Umbrales calibrados sobre modelo estático | N/A (30 MB base) | No disponible | AUC 0,974 en 242 ensayos | MIT | Hugging Face |
| `NeuML/pubmedbert-base-embeddings-8M` | Embedding estático Model2Vec (8M) | ~8M | No disponible | No disponible en la información | No disponible en la información | Hugging Face (base) |
| PubMedBERT embebido estándar | Embedding contextual | ~110M | No disponible | No disponible | No disponible en la información | Hugging Face |

Alternativa comparable en tarea: cualquier codificador de similitud biomédica de dominio público puede usarse como sustituto, pero los umbrales solo son válidos para el modelo para el que se calibraron. No se proporcionan resultados de benchmarks de los modelos de comparación en la información disponible.

## Limitaciones y advertencias

- Calibrado únicamente con 242 ensayos aleatorizados recientes con desenlace primario en el abstract y enlace a ClinicalTrials.gov; no se probaron otros registros, ensayos antiguos ni estudios no aleatorizados.
- El desenlace reportado se extrae automáticamente del abstract y puede corresponder a una frase incorrecta.
- ClinicalTrials.gov no ofrece historial de versiones, de modo que solo se usa el registro actual y no se detectan cambios posteriores al inicio del ensayo.
- El umbral bajo de similitud no demuestra un *outcome switch*: un «partial match» puede reflejar redacción distinta, un desenlace compuesto o un punto temporal diferente.
- No apto para decisiones clínicas ni como prueba de notificación errónea.
- Solo inglés.
- Los umbrales están vinculados al modelo `NeuML/pubmedbert-base-embeddings-8M`; si se cambia el modelo, hay que recalibrar (`pubmed-appraiser calibrate-outcomes`).
- Riesgo de sesgo por la composición del corpus de calibración: estudios aleatorizados recientes con registro público pueden no representar otros contextos.
- El repositorio no contiene pesos; sin el modelo base no hay inferencia.

## Enlaces

- [Ficha en Hugging Face](https://huggingface.co/victoria-lpt/pubmed-outcome-match-thresholds)
- [Modelo base NeuML/pubmedbert-base-embeddings-8M](https://huggingface.co/NeuML/pubmedbert-base-embeddings-8M)
- [Demo Space en Hugging Face](https://huggingface.co/spaces/victoria-lpt/pubmed-appraiser)
- [Repositorio GitHub: pubmed-appraiser](https://github.com/victoria-lpt/pubmed-appraiser)
- [Extensión Chrome: pubmed-appraiser](https://chromewebstore.google.com/detail/pubmed-appraiser/pknfbbcojkoknmnpmkmapdonjdnkflcl)
