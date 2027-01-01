# pidsmaker/leaderboard

## Resumen

PIDSMaker leaderboard es un repositorio de modelos y artefactos publicado por el proyecto PIDSMaker (grupo de investigacion UBC Provenance), orientado a la deteccion de intrusiones mediante grafos de procedencia. No es un modelo de lenguaje generativo, sino una coleccion empaquetada de pesos, configuraciones resueltas, comandos de ejecucion, metricas y distribuciones de puntuacion de los mejores sistemas de deteccion evaluados en su leaderboard para cada conjunto de datos.

El repositorio se organiza por versiones del leaderboard (`v1` y `v2`), donde cada version mantiene inmutables sus resultados una vez completada y agrupa los modelos por conjunto de datos y por sistema. La libreria asociada es `pidsmaker`, especifica del proyecto, por lo que no se puede consumir como un modelo estandar de transformers. El material permite reproducir el pipeline de deteccion y auditar las metricas reportadas.

Su relevancia actual reside en la trazabilidad reproducible de resultados en seguridad: proporciona no solo pesos, sino tambien la configuracion y los comandos necesarios para volver a ejecutar cada sistema, lo que facilita la comparacion entre enfoques de deteccion basados en grafos de procedencia. El tamano total del repositorio es de 178,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (coleccion de modelos de deteccion de intrusiones sobre grafos de procedencia, multiples sistemas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (pesos de modelos de la libreria `pidsmaker`, sin formato estandar confirmado) |

## Arquitectura y entrenamiento

La informacion disponible indica que el repositorio recopila, para cada version del leaderboard y para cada conjunto de datos, la mejor configuracion de cada sistema evaluado, junto con sus pesos, configuracion resuelta, comando de ejecucion, metricas y distribucion de puntuaciones. No se especifica la arquitectura interna de cada sistema, ni el volumen o composicion de los datos de entrenamiento, ni si se emplearon tecnicas de ajuste como RLHF o DPO.

Las innovaciones que si documenta la model card son de caracter operativo: versionado inmutable de resultados (cada version del leaderboard tiene su propia carpeta y sus resultados no cambian), y una interfaz estandar para descargar un modelo concreto por conjunto de datos y sistema mediante `hf download`. Los modelos se distribuyen dentro de un unico repositorio de gran tamano, lo que exige descargas selectivas.

## Capacidades

- Deteccion de intrusiones sobre datos de grafos de procedencia (etiquetas `intrusion-detection` y `provenance-graph`).
- Evaluacion comparativa entre sistemas y conjuntos de datos mediante un leaderboard versionado.
- Descarga selectiva de pesos, configuracion y comandos por conjunto de datos y sistema.
- Auditoria de resultados: cada version expone metricas y distribuciones de puntuacion congeladas.
- Reproducibilidad de pipelines mediante la configuracion resuelta y el comando incluidos.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Generacion de texto, vision, audio o codigo: no disponible (no es un modelo de lenguaje generativo).

## Casos de uso

- Investigacion en seguridad mediante grafos de procedencia: descargar la mejor configuracion de un sistema para un conjunto de datos concreto y reproducir sus metricas contra las reportadas en el leaderboard.
- Comparativa de metodos de deteccion: extraer con `hf download` las carpetas `v2/<dataset>/<system>/*` de varios sistemas sobre el mismo conjunto de datos para analizar sus distribuciones de puntuacion.
- Desarrollo de sistemas propios de deteccion de intrusos: usar los pesos y configuraciones resueltas como linea base al evaluar un nuevo enfoque con la misma metodologia.
- Auditoria academica de resultados: al no cambiar las versiones completadas, los revisores pueden verificar cifras pasadas accediendo a la carpeta de la version correspondiente (`v1/` o `v2/`).
- Evaluacion de umbrales de deteccion: analizar las distribuciones de puntuacion para calibrar umbrales en despliegues de monitorizacion de trazas de procedencia.
- Entornos de investigacion con presupuesto limitado de almacenamiento: descargar solo el subconjunto `v2/<dataset>/<system>` necesario en lugar del repositorio completo de 178,5 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el repositorio incluye metricas y distribuciones de puntuacion por modelo, pero no se detallan en la informacion proporcionada los valores concretos ni las tablas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del sistema y del conjunto de datos seleccionados, no especificados).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el repositorio completo ocupa 178,5 GB, por lo que se recomienda descarga selectiva por conjunto de datos y sistema.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el unico mecanismo documentado es `hf download` y la libreria `pidsmaker`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni resultados de otros sistemas fuera del propio leaderboard PIDSMaker.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde instrucciones y no soporta tool calling ni razonamiento generico; su uso esta restringido a deteccion de intrusiones sobre grafos de procedencia.
- Licencia no disponible: no se puede confirmar si se permite el uso comercial ni las condiciones de redistribucion de los pesos.
- No se especifican los parametros, la arquitectura ni el contexto de los sistemas incluidos, lo que dificulta estimar costes de despliegue sin consultar la configuracion de cada carpeta.
- Requisitos de hardware desconocidos: no hay datos publicados de VRAM, latencia ni throughput.
- Los resultados de cada version del leaderboard son inmutables, por lo que el repositorio no reflejara mejoras sobre versiones anteriores; hay que consultar `v2/` para los datos mas recientes.
- El tamano del repositorio (178,5 GB) hace inviable la descarga completa en muchos entornos; es necesario filtrar por conjunto de datos y sistema.
- Sesgos y riesgo de alucinacion: no aplica en el sentido habitual al no ser un modelo generativo, pero no se documentan sesgos ni tasas de falsos positivos en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pidsmaker/leaderboard
- Leaderboard PIDSMaker: https://ubc-provenance.github.io/PIDSMaker/guide/leaderboard/
- Carpeta de la version v2: https://huggingface.co/pidsmaker/leaderboard/tree/main/v2
- Carpeta de la version v1: https://huggingface.co/pidsmaker/leaderboard/tree/main/v1
