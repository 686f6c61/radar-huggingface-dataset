# tacman1123/storysniffer

## Resumen

StorySniffer es un modelo de clasificación binaria que predice si una URL conduce a una noticia periodística. No es un modelo de lenguaje ni una red neuronal profunda: se trata de dos pipelines de scikit-learn entrenados por Ben Welsh y distribuidos en este repositorio de Hugging Face como espejo comunitario de la versión 1.0.9 del paquete PyPI. El modelo recibe una URL y, opcionalmente, el texto del enlace o titular, y devuelve una decisión booleana sobre si el enlace apunta a una historia.

El problema que resuelve es concreto y recurrente en ingeniería de datos periodísticos: separar enlaces a noticias de enlaces a portadas, secciones, etiquetas, formularios de suscripción o páginas institucionales durante el rastreo de medios. El modelo se entrena con enlaces etiquetados procedentes mayoritariamente de portadas de medios en inglés.

La relevancia actual es la de una herramienta ligera y determinista para pipelines de extracción web: dos artefactos de pocos kilobytes, sin GPU, con licencia MIT y resultados reproducibles. No debe confundirse con un modelo generativo: su ámbito es la clasificación tabular de características extraídas de la ruta y del texto del enlace.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipelines de scikit-learn (clasificadores sobre características tabulares de ruta y texto) |
| Parámetros totales | No disponible (modelos clásicos de scikit-learn, no redes neuronales) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada: una URL y texto opcional del enlace) |
| Tipos de cuantización | No aplica |
| Idiomas soportados | Inglés (entrenamiento con enlaces de medios mayoritariamente en inglés) |
| Licencia | MIT |
| Formato de pesos | `.skops` (serialización segura de scikit-learn) |

## Arquitectura y entrenamiento

El modelo consiste en dos pipelines de scikit-learn serializados con skops: `path-only-model.skops`, que clasifica usando únicamente características de la ruta de la URL, y `path-and-text-model.skops`, que añade características del texto del enlace o titular. Los pipelines aceptan características tabulares y producen la predicción estadística; la lógica de selección de modelo, limpieza de texto, filtros de URL y reglas de anulación final reside en el wrapper upstream del paquete `storysniffer`, no en los artefactos distribuidos aquí.

El entrenamiento se documenta en el cuaderno `train.ipynb` del repositorio upstream y utiliza enlaces etiquetados procedentes mayoritariamente de portadas de medios en inglés. El cuaderno reporta una precisión del 93 % usando solo la ruta y del 94 % usando ruta y texto sobre una partición de test de 937 ejemplos. No se documentan en la información disponible detalles sobre composición exacta del dataset, número de ejemplos de entrenamiento ni técnicas de regularización o ajuste de hiperparámetros.

## Capacidades

- Clasificación binaria de URLs: determina si un enlace apunta a una noticia.
- Modo ruta: predicción usando solo la estructura y el path de la URL.
- Modo ruta y texto: predicción que incorpora el texto del enlace o el titular.
- Integración con el wrapper upstream `storysniffer`, que aplica filtros de URL, limpieza de texto, selección de modelo y reglas de anulación.
- Inferencia local en CPU sin dependencias de GPU.
- Reproducibilidad mediante verificación de hashes SHA-256 de los artefactos.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.

## Casos de uso

- Rastreo de medios y agregación de noticias: filtrar enlaces candidatos durante el crawling de portadas para quedarse solo con URLs que apuntan a historias y descartar secciones, etiquetas y páginas institucionales.
- Construcción de corpus periodísticos: clasificar grandes volúmenes de enlaces extraídos de archivos web antes de descargar y procesar el contenido, reduciendo peticiones innecesarias.
- Monitorización de medios en tiempo real: procesar flujos de enlaces de RSS o redes sociales y decidir qué URLs merecen extracción completa.
- Deduplicación y limpieza de datasets: eliminar enlaces que no son noticias de colecciones existentes antes de tareas de análisis o entrenamiento.
- Enriquecimiento de pipelines ETL: añadir una columna booleana `is_story` a tablas de enlaces con bajo coste computacional y sin GPU.
- Investigación en periodismo computacional: reproducir el comportamiento del clasificador con artefactos verificados por hash para experimentos auditables.
- Filtrado previo en sistemas de archivado web: decidir qué capturas priorizar en una colección centrada en noticias.

## Benchmarks y rendimiento

| Modelo | Características de entrada | Precisión en test (937 ejemplos) |
|---|---|---|
| StorySniffer (path-only) | Ruta de la URL | 93 % |
| StorySniffer (path-and-text) | Ruta de la URL y texto | 94 % |

No se han publicado en la información disponible resultados comparativos con otros modelos ni métricas adicionales (precisión, recall, F1) sobre la partición de test.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer: los artefactos son de tamaño muy reducido (repo de 0,0 GB) y el coste de inferencia es el de un pipeline de scikit-learn.
- Despliegue: instalación de `storysniffer==1.0.9`, `scikit-learn==1.7.2` y `huggingface_hub`; carga de los `.skops` mediante `snapshot_download` y uso del wrapper upstream.
- Latencia y throughput: no disponibles de forma explícita; por la naturaleza del modelo, la latencia por predicción es de milisegundos en CPU y el throughput depende del número de núcleos disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| StorySniffer 1.0.9 | Pipelines scikit-learn | URL y texto opcional | MIT | PyPI y este espejo en Hugging Face |
| Clasificadores heurísticos basados en reglas de URL | Reglas manuales | URL | Variable | Implementación propia |
| Modelos de clasificación de texto genéricos (p. ej. transformers pequeños ajustados) | Red neuronal | Texto | Variable | Hugging Face |

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Entrenado con enlaces de medios mayoritariamente en inglés; su idoneidad para otros idiomas requiere evaluación separada.
- No validado para bloques OCR, colecciones históricas ni dominios distintos de portadas de noticias.
- Los pipelines por sí solos solo aportan la predicción estadística; para reproducir el comportamiento del paquete hay que usar el wrapper upstream, que aplica filtros y reglas de anulación.
- Riesgo de falsos positivos y negativos en URLs ambiguas o en medios con estructuras de ruta atípicas.
- No es un modelo generativo: no produce texto ni razona; cualquier expectativa de ese tipo es un error de uso.
- Licencia MIT permite uso comercial, pero conviene conservar la atribución a los titulares de derechos del proyecto upstream indicada en LICENSE.
- La fecha de creación del repositorio (2026-12-12) y el contador de descargas a cero indican un espejo reciente; verificar el commit SHA antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tacman1123/storysniffer
- Proyecto upstream en GitHub: https://github.com/palewire/storysniffer
- Documentación upstream: https://palewi.re/docs/storysniffer/index.html
- Cuaderno de entrenamiento: https://github.com/palewire/storysniffer/blob/main/_notebooks/train.ipynb
- Release en PyPI: https://pypi.org/project/storysniffer/1.0.9/
