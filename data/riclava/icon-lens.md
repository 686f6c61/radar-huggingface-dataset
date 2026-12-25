# riclava/icon-lens

## Resumen

IconLens v1.0.0 es un modelo de visión por computador para la localización e identificación de iconos en capturas de pantalla de escritorio y móvil. Lo desarrolla riclava (proyecto castorworks) y se distribuye en formato ONNX a través de Hugging Face, con un repositorio de 1,4 GB que incluye detector, codificador y el índice de referencia necesario para la búsqueda. El modelo devuelve, para cada icono detectado, su nombre, candidatos alternativos, centro y caja delimitadora.

La propuesta cubre 14 librerías de iconos, 23.486 nombres y 1.552.796 vectores de referencia. Resuelve un problema concreto de automatización de interfaces: localizar elementos gráficos y asignarles una etiqueta semántica sin depender de coordenadas fijas ni de selectores del DOM, algo útil en pruebas de UI, scraping visual y agentes que operan sobre escritorio. El pipeline declarado en Hugging Face es `object-detection`.

El proyecto incluye código fuente, scripts de entrenamiento y recursos de post-entrenamiento (un paquete de 674 MB), así que es reproducible más allá de la inferencia. La licencia AGPL-3.0 y la ausencia de métricas formales de benchmarks publicadas son los dos factores que más condicionan su evaluación para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos + codificador de características con recuperación por índice vectorial (detector.onnx y encoder.onnx); arquitectura interna no detallada |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión) |
| Tipos de cuantizacion | ONNX como formato de despliegue; no se documentan variantes cuantizadas |
| Idiomas soportados | No disponible (etiquetas de iconos en 23.486 nombres; sin declaración de idiomas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (detector.onnx, encoder.onnx), features.npz, index.npz, ranking.json, manifest.json |

## Arquitectura y entrenamiento

IconLens se estructura en dos etapas: un detector ONNX localiza regiones candidatas en la captura y un codificador ONNX genera representaciones que se comparan contra un índice de 1.552.796 vectores de referencia. La búsqueda se resuelve con `features.npz` e `index.npz`, y el reordenado final lo controla `ranking.json`. El resultado por icono incluye nombre, candidatos, centro y bbox.

El repositorio publica recursos de post-entrenamiento (paquete `iconlens-post-training-v1.0.0.zip`, 674 MB) con scripts y configuración, ejecutables mediante `python scripts/run.py setup_training` en un entorno con dependencias de Studio. No se detallan en la información disponible el número de tokens o imágenes de entrenamiento, la composición del dataset, la cobertura de las 14 librerías ni técnicas de ajuste como RLHF o DPO. El proyecto cita terceros con sus propias condiciones en `ATTRIBUTION.md`.

## Capacidades

- Detección de iconos en capturas de pantalla de escritorio y de móvil.
- Reconocimiento semántico: asignación de nombre al icono entre 23.486 etiquetas de 14 librerías.
- Salida estructurada por icono: nombre, lista de candidatos, centro y caja delimitadora.
- Búsqueda por similitud sobre un índice de 1.552.796 vectores de referencia con reordenado configurable.
- Ejecución en GPU NVIDIA (CUDA) con retroceso automático a CPU.
- Inferencia autónoma: descarga y verificación del modelo en el primer uso, con fallback al repositorio de GitHub.
- Integración mediante SDK de Python (`pip install "git+https://github.com/castorworks/icon-lens.git@sdk-v1.0.0"`) compatible con Python 3.11–3.13.

## Casos de uso

- Pruebas automatizadas de interfaz: localizar un botón o icono por nombre en una captura y verificar su presencia, posición o tamaño, lo que permite escribir aserciones robustas frente a cambios de layout sin depender de selectores del DOM.
- Agentes que operan sobre escritorio: el agente toma una captura, obtiene centro y bbox de cada icono y convierte esa salida en coordenadas de clic, con etiqueta semántica para decidir la acción.
- Migración y auditoría de interfaces: detectar qué iconos de una librería se usan en las pantallas de una aplicación para planificar una sustitución o un rediseño de set.
- Extracción de información de capturas: recuperar de forma tabular los iconos presentes en documentos de soporte o informes con capturas de pantalla.
- Accesibilidad y descripción automática: generar texto alternativo describiendo los iconos relevantes de una captura para lectores de pantalla.
- Análisis de cumplimiento de diseño: comprobar en lote que las capturas de una app emplean los iconos de la librería aprobada, usando los candidatos devueltos para detectar desviaciones.
- Indexado y búsqueda visual de archivos: procesar una colección de capturas y construir un índice consultable por nombre de icono.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica un baseline interno en `baseline.json`, que conviene leer como referencia de regresión y no como evaluación general:

| Conjunto de evaluación | Objetivos | Correctamente localizados y nombrados | Falsos positivos | Falsos negativos |
|---|---|---|---|---|
| 7 capturas sintéticas de depuración | 262 | 253 | 4 | 9 |
| Dos lotes de renderizado entre librerías | 560 | 519 | No disponible | No disponible |

El propio autor advierte de que estos resultados solo sirven de referencia para regresión y que las capturas reales de aplicación requieren validación independiente.

## Requisitos de hardware

- Tamaño del repositorio: 1,4 GB; el paquete de post-entrenamiento añade 674 MB.
- VRAM estimada para inferencia: no disponible en la documentación; el despliegue es en dos ONNX (detector y codificador) más el índice de 1.552.796 vectores, que consume memoria adicional al cargarse.
- GPU recomendadas: no se especifican modelos. La inferencia prioriza CUDA de NVIDIA y usa CPU como fallback.
- GPU de consumo: sin datos de VRAM declarados no puede confirmarse el ajuste, pero la ejecución en CPU está soportada explícitamente.
- Opciones de despliegue: SDK de Python con ejecución CUDA/CPU; los artefactos ONNX permiten su uso con runtimes ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos comparativos publicados en la información disponible. Como categoría alternativa se citan los detectores genéricos con recuperación por incrustaciones y los modelos de grounding visual, pero el autor no ofrece comparativas contra ellos, y sin parámetros ni benchmarks no es posible establecer una tabla de comparación rigurosa.

| Aspecto | IconLens v1.0.0 | Alternativas de la categoría |
|---|---|---|
| Parámetros | No disponible | No disponible |
| Cobertura de nombres | 23.486 etiquetas, 14 librerías | No disponible |
| Índice de referencia | 1.552.796 vectores | No disponible |
| Formato | ONNX | No disponible |
| Licencia | AGPL-3.0 | No disponible |
| Datos comparativos | No disponibles | No disponibles |

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft en red. Si se integra en un servicio expuesto a terceros, debe revisarse la compatibilidad con la política comercial antes de usarlo en producción.
- Restricciones de terceros: los recursos de terceros siguen sus propios términos (véase `ATTRIBUTION.md`), no solo la AGPL del proyecto.
- Riesgo de alucinación: el modelo puede devolver un nombre y candidatos aunque la región detectada no sea un icono o pertenezca a una librería fuera de las 14 cubiertas; el baseline registra 4 falsos positivos sobre 262 objetivos.
- Dominio limitado: está entrenado y evaluado sobre capturas de escritorio y móvil; las capturas reales de aplicación necesitan validación independiente según el propio autor.
- Métricas incompletas: no se publican falsos positivos ni negativos en el segundo lote de evaluación, ni datos de precisión, recall o mAP.
- Falta de documentación de parámetros, cuantizaciones y latencias, lo que dificulta estimar costes de despliegue.
- Adopción nula: 0 descargas y 0 likes en Hugging Face, sin historial público de uso que respalde la madurez del modelo.
- Idiomas soportados no declarados; las etiquetas se expresan en los nombres de las 14 librerías, sin garantía de cobertura multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/riclava/icon-lens
- Código fuente, scripts de entrenamiento y configuración: https://github.com/castorworks/icon-lens
- SDK de Python (tag sdk-v1.0.0): https://github.com/castorworks/icon-lens.git
- Paquete de post-entrenamiento (674 MB): https://huggingface.co/riclava/icon-lens/resolve/main/post-training/v1.0.0/iconlens-post-training-v1.0.0.zip?download=true
- Documentación de post-entrenamiento: post-training/v1.0.0/README.md (en el repositorio)
- Manifiesto de ficheros y SHA-256: manifest.json (en el repositorio)
- Resultados de referencia: baseline.json (en el repositorio)
- Licencia: LICENSE (AGPL-3.0, en el repositorio)
- Declaración de terceros: ATTRIBUTION.md (en el repositorio)
