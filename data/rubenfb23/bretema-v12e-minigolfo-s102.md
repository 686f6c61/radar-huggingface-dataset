# rubenfb23/bretema-v12e-minigolfo-s102

## Resumen

Brétema v12e (identificador `rubenfb23/bretema-v12e-minigolfo-s102`) es un modelo de lenguaje derivado de Iberia Marea F de FranciscoAndreo, publicado por el usuario rubenfb23. Se trata de una variante de arquitectura de mezcla de expertos (mixture-of-experts) que el autor denomina "Minigolfo", orientada al procesamiento de las cuatro lenguas oficiales del Estado (español, catalán, gallego y euskera). El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors con código personalizado (`trust_remote_code=True`).

El punto clave es que no se ha entrenado desde cero ni se ha ajustado de nuevo: es un "lector de inferencia", es decir, una reconfiguración de cómo se leen y combinan los pesos del modelo base Iberia Marea F. Los cuatro primeros cortes (checkpoints parciales) se redistribuyen sin cambios y solo en el checkpoint `ck_100` se modifican los tensores de los cortes 75 y 100. El entrenamiento original del que deriva utilizó las primeras 500.000 filas de un dataset interno y repitió las primeras 245.536.

La relevancia actual reside en que representa trabajo experimental sobre arquitecturas MoE y estrategias de combinación de expertos, no un modelo de producción con benchmarks publicados. Con un tamaño de repositorio de 46,3 GB y cero descargas en el momento de la consulta, es un artefacto de investigación con documentación de reproducción disponible en GitHub pero sin evaluación comparativa pública.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (mixture-of-experts), librería transformers con código personalizado (`minigolfo`) |
| Parametros totales | no disponible (tamaño de repo 46,3 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluación usa `max_length=1000`) |
| Tipos de cuantizacion | no disponible; se recomienda `dtype=float32` en la carga |
| Idiomas soportados | español (es), catalán (ca), gallego (gl), euskera (eu) |
| Licencia | Apache 2.0 (con avisos NOTICE para material derivado) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es de mezcla de expertos con una innovación concreta sobre el modelo base Iberia Marea F: se añade una selección gradual de doce expertos a la combinación de cinco y cuatro rutas implementada por Greg3001 en el repositorio parametro-golfo. La nueva ruta de expertos pesa el 30 % de la predicción del último corte. Cada ventana de inferencia se procesa en diez pasadas.

No hubo entrenamiento nuevo. Los cuatro primeros cortes se redistribuyen sin cambios y solo en `ck_100` se conservan los tensores de los cortes 75 y 100 con una lectura distinta. El entrenamiento original usó las primeras 500.000 filas del dataset `rubenfb23/parametro-golfo-train` en orden y repitió las primeras 245.536 filas. No se documentan detalles de RLHF, DPO ni composición del dataset.

## Capacidades

- Generación de texto y procesamiento autoregresivo en las cuatro lenguas oficiales del Estado.
- Arquitectura de mezcla de expertos con combinación de rutas configurable.
- Evaluación compatible con `prefix_token_id=1`, `max_length=1000` y lote de tamaño 1.
- Carga mediante `transformers` 4.57.6 con `trust_remote_code=True` y `dtype=float32`.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags).
- No se documentan capacidades de tool calling, function calling, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Reproducción de investigación sobre MoE: sirve como artefacto para replicar la configuración de lectura de cortes y la combinación de expertos descrita en el repositorio de GitHub, con instrucciones concretas de versión de transformers y tipo de dato.
- Experimentación con combinación de rutas de expertos: permite probar cómo afecta ponderar al 30 % una ruta de doce expertos frente a la combinación base de cinco y cuatro rutas.
- Análisis académico de modelos multilingües del Estado: al cubrir es, ca, gl y eu, es útil como objeto de estudio para evaluar cobertura lingüística sin necesidad de entrenamiento nuevo.
- Inferencia en entornos controlados de lote pequeño: la configuración de evaluación (lote 1, `max_length=1000`) encaja en experimentos de bajo volumen con una única secuencia por paso.
- Benchmarking interno de lectores de checkpoint: el caso de redistribuir tensores de cortes 75 y 100 en `ck_100` sirve para validar herramientas propias de conversión o lectura de pesos parciales.
- Validación de pipelines de carga segura: el requisito de descargar la carpeta completa y revisar el código antes de cargar sin red lo convierte en caso de prueba para procedimientos de despliegue con `trust_remote_code`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 46,3 GB en safetensors y la carga recomendada es en `dtype=float32`, lo que implica un requisito de memoria en el orden de esos 46 GB más overhead si los pesos son de esa magnitud.
- GPU recomendadas: no disponible; el tamaño y la instrucción de float32 descartan GPUs de consumo como RTX 4090 (24 GB) en configuración completa.
- Cabe en consumer GPU: no disponible; con el dato de 46,3 GB de repo, no cabe en una GPU de consumo estándar en precisión completa.
- Opciones de despliegue: `transformers` 4.57.6 con `trust_remote_code=True` y `dtype=float32`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluación usa lote 1 y diez pasadas por ventana, lo que sugiere coste de inferencia elevado pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Brétema v12e | no disponible (repo 46,3 GB) | no disponible (eval. 1000) | sin benchmarks | Apache 2.0 | HF, 0 descargas |
| Iberia Marea F (base) | no disponible | no disponible | sin benchmarks | no disponible en la información | HF |
| No disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay benchmarks publicados: no se puede confirmar calidad de generación, razonamiento ni código.
- Riesgo de alucinación no evaluado; sin datos de evaluación no es recomendable para uso en producción.
- Cero descargas y cero likes en el momento de la consulta: sin validación por la comunidad.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; debe revisarse antes de cargar.
- No se recomienda cargar sin red sin haber descargado la carpeta completa y auditado el código.
- Licencia Apache 2.0, pero con avisos NOTICE para el material derivado; es necesario revisar los NOTICE antes de redistribuir.
- El modelo es una reconfiguración de lectura del modelo base: el comportamiento puede divergir del modelo original sin que haya métricas que lo documenten.
- Arquitectura y tamaño exactos no documentados en la información disponible; el dimensionamiento de hardware no puede hacerse con seguridad.
- Cobertura lingüística limitada a es, ca, gl y eu según la model card; no se documentan otras lenguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rubenfb23/bretema-v12e-minigolfo-s102
- Modelo base (rama): https://huggingface.co/FranJAndreo/iberia-marea-rutas-foco-plus-f-s102/tree/b435358c420ada878e314948208da28d922bf8e0
- Repositorio de código y reproducción: https://github.com/cervanteslabs/parametro-golfo/tree/5cbafffb864374e29ad7be7f33ba1aacd126d4bb/experimentos/bretema-v12e
- Pull request de referencia (combinación de rutas): https://github.com/cervanteslabs/parametro-golfo/pull/329
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
