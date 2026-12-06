# teyfikoz/travelpurpose-city-model

## Resumen

TravelPurpose City Classifier v1.0.0 es un modelo de clasificación multi-etiqueta que asigna propósitos de viaje (negocios, ocio, cultural, médico, religioso, estudiante y visita a familiares o amigos) a nombres de ciudades. Lo desarrolla el usuario teyfikoz y se publica bajo licencia MIT en Hugging Face. No es un modelo de lenguaje generativo: es un clasificador supervisado que combina vectorización TF-IDF de n-gramas de caracteres con un modelo de gradient boosting (GBM).

El modelo resuelve un problema acotado y de nicho: dado el nombre de una ciudad, estimar la distribución de motivos de viaje asociados a ella. Es relevante para pipelines de análisis de demanda turística, segmentación de mercados de viaje o enriquecimiento de datos de reservas, donde se necesita una etiqueta rápida y ligera sin recurrir a un LLM.

El repositorio tiene un tamaño declarado de 0.0 GB, lo que sugiere un artefacto muy pequeño (probablemente pesos ONNX y vocabulario TF-IDF). La métrica publicada es un Macro F1 de 0.3495, un valor bajo que condiciona seriamente su uso en producción sin validación adicional. El modelo solo declara soporte para inglés y no cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF de n-gramas de caracteres + gradient boosting (GBM) |
| Parametros totales | no disponible (no es una red neuronal con parametros declarados) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (entrada: nombre de ciudad) |
| Tipos de cuantizacion | no disponible (exportacion ONNX) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | ONNX (segun tag del repositorio) |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un modelo neuronal profundo. Se trata de un pipeline clasico de machine learning: vectorizacion TF-IDF sobre n-gramas de caracteres del nombre de la ciudad, seguida de un clasificador de gradient boosting con salida multi-etiqueta (las siete categorias BUSINESS, LEISURE, CULTURAL, MEDICAL, RELIGIOUS, STUDENT y VFR). El uso de n-gramas de caracteres permite capturar patrones morfologicos y subcadenas en toponimos, lo que aporta robustez ante variantes ortograficas y nombres compuestos.

No se dispone de informacion sobre el volumen del corpus de entrenamiento, la composicion del dataset, el numero de tokens ni si se aplicaron tecnicas de calibracion o ajuste fino. Tampoco se documenta el proceso de generacion de etiquetas (si son anotaciones humanas, derivadas de estadisticas turisticas o heuristicas). La unica metrica publicada es un Macro F1 de 0.3495, que indica un rendimiento modesto y probablemente un desequilibrio acusado entre clases.

## Capacidades

- Clasificacion multi-etiqueta de nombres de ciudades en siete categorias de proposito de viaje.
- Salida con puntuaciones de probabilidad por categoria (por ejemplo, RELIGIOUS: 0.95, LEISURE: 0.4).
- Procesamiento de texto corto (toponimos), con tolerancia a variaciones ortograficas gracias a los n-gramas de caracteres.
- Inferencia via ONNX, lo que permite despliegue en entornos ligeros y multiplataforma.
- Integracion mediante la libreria `travelpurpose` (`CityClassifierLoader`).
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Segmentacion de demanda turistica: dado un listado de ciudades de origen o destino, el modelo asigna distribuciones de proposito de viaje para agregar metricas por region y orientar campanas de marketing.
- Enriquecimiento de datasets de reservas: procesar en lote nombres de ciudades en un pipeline ETL y anadir columnas con la probabilidad de cada proposito de viaje para analitica posterior.
- Priorizacion de inventario hotelero: usar la etiqueta dominante de cada ciudad para ajustar la oferta (por ejemplo, servicios para viajeros de negocios frente a turismo cultural).
- Filtrado previo en sistemas de recomendacion: como primera capa barata que descarta o prioriza ciudades segun el perfil del usuario antes de invocar modelos mas costosos.
- Analisis de rutas aereas: clasificar pares origen-destino por proposito estimado para estudios de estacionalidad y planificacion de capacidad.
- Prototipado rapido en entornos con recursos limitados: al ser un artefacto ONNX pequeno, puede ejecutarse en CPU y en dispositivos edge sin GPU, lo que facilita pruebas de concepto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro F1 | 0.3495 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es un LLM generativo y no aplica ese tipo de evaluaciones.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo es un clasificador TF-IDF + GBM exportado a ONNX y cabe en memoria RAM convencional (artefacto de tamano despreciable, repo de 0.0 GB).
- GPU recomendadas: no aplica; ejecucion en CPU es suficiente.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integracion via la libreria `travelpurpose`, y contenedores ligeros para servicios de inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del modelo se espera latencia de milisegundos en CPU, pero no se confirma con datos publicados.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de clasificacion de proposito de viaje por ciudad. Como referencia generica, un LLM con prompting zero-shot podria realizar la misma tarea, pero no se dispone de datos de rendimiento comparables ni de una evaluacion sobre el mismo conjunto de datos.

## Limitaciones y advertencias

- Macro F1 de 0.3495: rendimiento bajo que sugiere alta confusion entre categorias y posible desequilibrio de clases; no recomendable para decisiones automatizadas sin validacion en el dominio objetivo.
- Entrada limitada al nombre de la ciudad: no utiliza contexto adicional (pais, temporada, perfil del viajero), lo que restringe la precision.
- Solo idioma ingles declarado; los toponimos en otros idiomas pueden degradar el rendimiento.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de asignaciones erroneas con alta confianza.
- Sesgos potenciales derivados del dataset de entrenamiento no documentado: la asociacion de ciudades con propositos puede reflejar estereotipos o sesgos geograficos.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 0 descargas y 0 likes, sin validacion por parte de la comunidad.
- No hay documentacion sobre el proceso de anotacion ni sobre la distribucion de clases, lo que dificulta evaluar su robustez.

## Enlaces

- Hugging Face: https://huggingface.co/teyfikoz/travelpurpose-city-model
