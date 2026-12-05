# RafaelBueno00/raio-x-fiscal-ncm-baseline

## Resumen

Raio-X Fiscal NCM baseline es un modelo de clasificación de texto jerárquica que traduce la descripción libre de un producto de una nota fiscal electrónica brasileña (NF-e) al código NCM (Nomenclatura Común del Mercosur, 8 dígitos, extensión del Sistema Armonizado). Lo desarrolla RafaelBueno00 y se publica como referencia reproducible de un sistema en producción. No es una red neuronal: es un pipeline clásico de TF-IDF más SVM lineal jerárquico, entrenado solo en CPU, que se ejecuta en la aplicación pública raiox.zemploo.com.br.

El problema que resuelve es fiscal y económico: un NCM incorrecto implica impuestos incorrectos (IPI, PIS/COFINS, ICMS-ST). La tarea es predecir una clase jerárquica a partir de texto corto, con abundantes abreviaturas y escrito por terceros, un formato idéntico al de la categorización de catálogos en marketplaces. El modelo se entrenó con 3,1 millones de ítems de NF-e de compras públicas federales brasileñas (Portal da Transparencia/CGU), con split temporal estricto y deduplicación por descripción normalizada.

El interés actual reside en que el autor midió una alternativa neuronal (fine-tuning de BERTimbau en GPU) y el baseline clásico la superó en generalización a descripciones nunca vistas (60,0% frente a 56,6% en NCM top-1). El repositorio ocupa 0,2 GB y la licencia es MIT, lo que facilita su reutilización y auditoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (palabra 1-2 gramas y char_wb 3-5 gramas) + LinearSVC jerárquico one-vs-rest con calibración por temperature scaling; lookup exacto en variante híbrida |
| Parametros totales | no disponible (modelo clásico; coeficientes SVM en `hier_svm.joblib`, 215 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de texto corto, descripción de producto) |
| Tipos de cuantizacion | no disponible (no aplica; pesos float32 en joblib) |
| Idiomas soportados | portugués (pt), variante de Brasil |
| Licencia | MIT |
| Formato de pesos | joblib (sklearn): `featurizer.joblib` 4 MB, `hier_svm.joblib` 215 MB, `lookup.joblib` 12 MB, `majority.joblib`, `metadata.json` |

## Arquitectura y entrenamiento

El pipeline tiene cinco piezas. Un featurizer TF-IDF combina n-gramas de palabra (1-2 gramas, 150 mil features) y de carácter `char_wb` (3-5 gramas, 250 mil features), en float32, con 400 mil dimensiones totales. Sobre esa representación se entrenan dos niveles de clasificadores LinearSVC one-vs-rest: uno de capítulo (96 clases de 2 dígitos) y otro de NCM con un sub-modelo por capítulo (95 sub-modelos, 6.583 clases en total). Las cabezas se podan a formato esparso reteniendo el 4,4% de los coeficientes, con una concordancia top-1 del 99,6% respecto a la versión densa. La probabilidad final se factoriza como P(ncm) = P(capítulo) × P(ncm | capítulo) y se calibra con temperature scaling ajustado en el mes de validación. La variante híbrida añade un lookup de descripción normalizada a NCM visto en entrenamiento y un clasificador mayoritario como piso.

Los datos de entrenamiento son 878.858 notas y 3.124.925 ítems de NF-e de compras del gobierno federal publicados por el Portal da Transparencia (CGU), de seis meses (2025-04 a 2025-09) y con 7.381 NCMs distintos. El split es temporal: entrenamiento 2025-04 a 2025-07, validación 2025-08 (solo calibración y umbral de auditoría) y test 2025-09. El entrenamiento colapsa a una fila por descripción normalizada (526.441 descripciones de 2,06 millones de ítems), con etiqueta igual al NCM más frecuente y peso log(1 + ocurrencias). El 3,6% de las descripciones de entrenamiento aparece con más de un NCM y concentra el 26% de los ítems; la etiqueta es el NCM declarado por el proveedor, no una verdad auditada. No se usó RLHF ni DPO. La jerarquía es la innovación clave de eficiencia: un modelo plano con 6.600 clases por 400 mil features requeriría unos 20 GB de coeficientes, mientras que la estructura jerárquica lo reduce a la suma de clases del capítulo por features presentes en ese capítulo.

## Capacidades

- Clasificación de texto de descripciones de producto a NCM de 8 dígitos, con salida top-k y confianza calibrada.
- Clasificación jerárquica: capítulo (2 dígitos) y NCM completo (8 dígitos) de forma conjunta y coherente.
- Memorización exacta de descripciones vistas en entrenamiento mediante lookup, combinada con el clasificador en la variante híbrida.
- Auditoría fiscal: detección de desacuerdos con confianza alta (≥ 0,99) para revisión manual.
- Funcionamiento solo en CPU, sin GPU, con artefactos de tamaño moderado (0,2 GB de repositorio).
- Capacidades multilingües: no disponibles; el modelo está entrenado y evaluado únicamente en portugués de Brasil.
- Tool calling, agentes, razonamiento multi-paso, visión y audio: no disponibles; no es un modelo generativo.

## Casos de uso

- Validación de NCM en la emisión de NF-e: el modelo recibe la descripción libre del ítem y devuelve el NCM sugerido con top-5 y confianza, permitiendo al emisor contrastar con el código declarado antes de cerrar la nota y evitar impuestos mal calculados.
- Auditoría fiscal automatizada: con el umbral de confianza ≥ 0,99, se generan alertas de desacuerdo entre descripción y NCM declarado; en el mes de test se produjeron 3.580 alertas, de las que una inspección manual de 60 confirmó 50 (83%), lo que lo hace útil como filtro previo a revisión humana.
- Categorización de catálogo en marketplace: la tarea de asignar una categoría jerárquica a partir de un título corto y ruidoso es la misma que la de NCM; el pipeline sirve como referencia de coste bajo y latencia mínima para catálogos de cientos de miles de SKUs.
- Enriquecimiento de datos fiscales históricos: procesar lotes de ítems de NF-e sin NCM fiable y proponer un código con probabilidad calibrada, priorizando los casos de alta confianza y derivando el resto a revisión.
- Detección de fraude y anomalías tributarias: el desacuerdo sistemático entre descripción y NCM en un proveedor concreto puede señalar subfacturación o clasificación interesada; el modelo aporta la señal de desacuerdo con su confianza.
- Sistema de sugerencia en interfaz de facturación: integrado como servicio CPU, devuelve top-5 de NCM en milisegundos por ítem, sin necesidad de GPU ni de infraestructura de inferencia neuronal.
- Referencia de baseline en proyectos de clasificación jerárquica: el autor documenta que un BERTimbau fine-tuneado no superó a este pipeline en descripciones nunca vistas, por lo que sirve como punto de comparación obligatorio antes de invertir en modelos neuronales.

## Benchmarks y rendimiento

Resultados declarados por el autor en el mes de test 2025-09 (547.718 ítems; 126.723 descripciones nunca vistas y únicas). No verificados de forma independiente.

| Tarea | Modelo | Todos los ítems: top-1 / top-5 | Nunca vistas, únicas: top-1 / top-5 | F1 macro (nunca vistas) |
|---|---|---:|---:|---:|
| Capítulo | Clase mayoritaria | 7,6% / 30,7% | 5,4% / 27,8% | 0,1% |
| Capítulo | Lookup exacto | 65,3% / 73,8% | 5,4% / 27,8% | 0,1% |
| Capítulo | TF-IDF + LinearSVC | 89,0% / 96,0% | 79,7% / 92,4% | 60,3% |
| NCM (8 dígitos) | Clase mayoritaria | 5,8% / 18,1% | 4,2% / 13,5% | 0,0% |
| NCM (8 dígitos) | Lookup exacto | 60,0% / 64,1% | 4,2% / 13,5% | 0,0% |
| NCM (8 dígitos) | TF-IDF + LinearSVC jerárquico | 77,3% / 87,7% | 60,0% / 76,1% | 26,5% |
| NCM (8 dígitos) | Híbrido lookup → SVM | 78,7% / 87,8% | 60,0% / 76,1% | 26,5% |

Datos adicionales: F1 ponderado en descripciones nunca vistas del 57,7%; entre ítems de test con descripción ya vista en entrenamiento, el NCM declarado coincide con el de entrenamiento solo en el 86,5%, lo que indica ruido de etiqueta. El autor reporta que el fine-tuning de BERTimbau (3 épocas, 62 minutos en T4) obtuvo 56,6% en NCM top-1, 76,6% en top-5 y 19,4% de F1 macro en descripciones nunca vistas, por debajo del baseline.

## Requisitos de hardware

- Inferencia solo en CPU; no requiere GPU.
- VRAM estimada: 0 GB (no aplica). Memoria RAM estimada: los artefactos suman unos 230 MB en disco; en memoria, el featurizer y los SVM esparsos requieren del orden de 0,5 a 1 GB, aunque no se ha publicado una medición exacta.
- GPU recomendadas: ninguna. Cualquier CPU moderna sirve; para lotes grandes conviene más núcleos que frecuencia.
- Cabe en cualquier ordenador de consumo, incluidos portátiles modestos y contenedores pequeños.
- Opciones de despliegue: carga directa con scikit-learn y joblib en un servicio Python (Flask, FastAPI, BentoML); no es compatible con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no publicados. Por la naturaleza del pipeline (TF-IDF disperso más LinearSVC), se espera latencia de milisegundos por ítem en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto | NCM top-1 (nunca vistas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Raio-X Fiscal NCM baseline | TF-IDF + SVM jerárquico | no disponible (clásico) | no aplica | 60,0% | MIT | Hugging Face, GitHub, Kaggle |
| BERTimbau fine-tune (mismo autor) | Transformer encoder | no disponible en la información | no disponible | 56,6% | no disponible | Kaggle (notebook) |
| Modelos NCM comerciales (Soluciona, etc.) | no disponible | no disponible | no disponible | no disponible | propietaria | servicios de pago |
| Clasificadores genéricos de texto (p. ej. TF-IDF + regresión logística) | Clásico plano | no disponible | no aplica | no disponible | variable | genéricos |

La comparación directa con alternativas comerciales de clasificación NCM no está disponible en la información proporcionada. El dato más relevante es la comparación interna con BERTimbau, donde el baseline clásico gana en generalización.

## Limitaciones y advertencias

- Ruido de etiqueta: la etiqueta de entrenamiento es el NCM declarado por el proveedor, no una verdad auditada; el 3,6% de las descripciones tiene más de un NCM y concentra el 26% de los ítems, y entre descripciones repetidas el NCM coincide solo en el 86,5% de los casos.
- F1 macro bajo (26,5% en descripciones nunca vistas): la cola larga de NCMs raros se predice mal, aunque el F1 ponderado sea del 57,7%; no es adecuado para clases minoritarias sin revisión humana.
- Generalización limitada a descripciones nuevas: el top-1 cae del 78,7% (todos los ítems) al 60,0% (nunca vistas), y el top-5 al 76,1%; un 40% de las descripciones nuevas no recibe el NCM correcto en primera posición.
- Dominio restringido: entrenado con compras públicas federales brasileñas; puede degradarse en sectores, regiones o jergas poco representadas en ese corpus.
- Idioma único: solo portugués de Brasil; no soporta otros idiomas ni descripciones en inglés o español.
- Sin capacidades generativas: no explica sus predicciones ni razona; solo devuelve clases y probabilidades calibradas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsa confianza: la calibración se ajustó en un único mes de validación y puede desviarse en distribuciones distintas.
- Licencia MIT: permite uso comercial y modificación con atribución; conviene conservar el aviso de copyright. El dataset subyacente procede de datos abiertos del Portal da Transparencia, con CNPJs de fabricante enmascarados en la versión publicada.
- Advertencia de producción: el propio autor indica que el modelo es un baseline de fase 1 y que la fase 2 neuronal no lo superó; cualquier despliegue debería acompañarse de revisión humana en los casos de baja confianza.

## Enlaces

- Hugging Face: https://huggingface.co/RafaelBueno00/raio-x-fiscal-ncm-baseline
- Repositorio GitHub: https://github.com/Bueno-00/raio-x-fiscal
- Aplicación pública: https://raiox.zemploo.com.br
- Notebook en Kaggle: https://www.kaggle.com/code/rafabueno/raio-x-fiscal-ncm-baseline
- Dataset en Kaggle: https://www.kaggle.com/datasets/rafabueno/nfe-ncm-brasil-raio-x-fiscal
- Portal da Transparencia (CGU), fuente de datos: no disponible en la información proporcionada
