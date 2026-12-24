# recursci/AstroWM

## Resumen

AstroWM es un modelo de "world modeling" recursivo orientado a la predicción de series temporales astronómicas, en concreto a la previsión de flujo de transitorios astronómicos (eventos como supernovas o estrellas variables detectadas por surveys). Lo desarrolla el equipo recursci (Jingyi Liu, Ge-Peng Ji, Yulian Wu, Chong-Chong He, Salman Khan, Fahad Shahbaz Khan y Rao Muhammad Anwer) y se publica bajo licencia Apache 2.0 junto con el paper arXiv:2612.24370.

El modelo resuelve el problema de predecir la evolución futura de la curva de luz de un transitorio a partir de observaciones pasadas, bajo condiciones variables de tiempo transcurrido y configuración de observación. Su innovación principal es un bucle recursivo de actualización y predicción con memoria acotada que se reconfigura al llegar nuevas observaciones, mediante un búfer a corto plazo y una consolidación a largo plazo guiada por sorpresa y con olvido sensible al tiempo.

Es relevante ahora porque plantea un enfoque de modelado generativo del mundo físico para astronomía observacional, con un benchmark propio de cuatro tareas y checkpoints públicos liberados en diciembre de 2026. La información disponible no indica el número de parámetros ni la longitud de contexto del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo recursivo de actualizacion-prediccion (world model) con memoria reconfigurable a corto y largo plazo; detalles internos (transformer, SSM u otro) no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo numerico de series temporales, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints de PyTorch (formato exacto de fichero no disponible) |

## Arquitectura y entrenamiento

AstroWM se construye sobre un bucle recursivo de actualizacion y prediccion. El bucle esta condicionado por accion: recibe el tiempo transcurrido y la configuracion de observacion, de modo que puede consultarse sobre cualquier instante futuro bajo cualquier setup observacional. La memoria se mantiene acotada mediante un búfer de corto plazo que guarda los registros recientes y una consolidacion de largo plazo que resume el pasado con una politica de escritura guiada por sorpresa y una politica de olvido sensible al tiempo.

El entrenamiento incorpora dos mecanismos de autoconsistencia de la dinamica: la prediccion del siguiente salto (next-hop prediction), que alinea el estado predicho con el estado actualizado por la siguiente observacion, y la invarianza multi-salto (multi-hop invariance), que obliga a que una previsión directa y una previsión compuesta partiendo del mismo estado coincidan en el mismo instante futuro. Segun la model card, el optimizador empleado en el preentrenamiento es Muon. Los datos provienen del flujo de alertas de Zwicky Transient Facility (ZTF) distribuido por ALeRCE, de la muestra de transitorios del Bright Transient Survey y de imagenes y catalogos de galaxias anfitrionas de Pan-STARRS1. No se indica el numero de tokens ni el volumen exacto del dataset.

## Capacidades

- Prediccion de flujo futuro de transitorios astronomicos (curvas de luz) a partir de observaciones historicas.
- Condicionamiento por tiempo transcurrido y configuracion de observacion, permitiendo consultas sobre cualquier instante futuro y cualquier setup.
- Memoria acotada con actualizacion incremental al recibir nuevas observaciones.
- Razonamiento multi-salto con autoconsistencia entre previsiones directas y compuestas.
- Evaluacion en un benchmark propio de cuatro tareas de forecasting de transitorios.
- Modelo numerico de series temporales: no dispone de capacidades linguisticas, de generacion de texto, tool calling, agentes ni vision.
- Capacidades multilingues: no aplica (modelo no linguistico).

## Casos de uso

- Planificacion de seguimiento telescopico: dado el historial de observaciones de un transitorio, AstroWM puede predecir su flujo en instantes futuros y ayudar a decidir cuando programar nuevas exposiciones con mayor probabilidad de detectar el evento.
- Alertas tempranas de transitorios: el condicionamiento por tiempo y configuracion permite estimar la evolucion esperada de una alerta recien recibida y priorizar eventos con comportamiento anómalo frente a la prediccion.
- Clasificacion asistida por prevision: las curvas de luz predichas a distintos horizontes temporales pueden alimentar clasificadores de tipo de transitorio (por ejemplo, supernovas frente a variables) cuando la observacion real es escasa.
- Simulacion de escenarios observacionales: al condicionar por configuracion de observacion, el modelo permite evaluar como cambiaria la prediccion bajo distintas estrategias de muestreo o filtros antes de comprometer tiempo de telescopio.
- Investigacion sobre world models fisicos: sirve como banco de pruebas para estudiar memoria reconfigurable, autoconsistencia multi-salto y politicas de olvido en series temporales no estacionarias.
- Benchmark y reproduccion cientifica: el proyecto publica splits oficiales y guias para reproducir las metricas de los baselines, lo que lo hace util como referencia metodologica en articulos de forecasting astronomico.
- Deteccion de derivas o fallos en pipelines de datos: comparar la prediccion recursiva con la observacion real entrante permite señalar observaciones atipicas o caidas de calidad en el flujo de alertas.

## Benchmarks y rendimiento

La model card indica que el paper establece un benchmark de forecasting de transitorios con cuatro tareas y publica tablas (preentrenamiento del world model con prediccion de flujo futuro sobre todos los transitorios de test y tres subconjuntos por magnitud de pico, ademas de tablas de pico, ventana y color). Todas las metricas se presentan con "menor es mejor". Los valores numericos concretos no estan disponibles en el texto extraido, ya que las tablas se incluyen como imagenes.

No se han publicado resultados numericos de benchmarks en la informacion textual disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el numero de parametros ni el formato de pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el proyecto proporciona guias de instalacion, inferencia, evaluacion y entrenamiento en el repositorio de GitHub y en la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI, lo que es coherente con un modelo numerico de series temporales en PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AstroWM | no disponible | no disponible | Benchmark propio de 4 tareas; valores no disponibles en texto | Apache 2.0 | Checkpoints publicos en Hugging Face y GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena con alertas de ZTF y la muestra del Bright Transient Survey, por lo que su comportamiento puede degradarse fuera de ese dominio observacional o con transitorios de surveys distintos.
- Riesgo de alucinacion: en un modelo generativo de dinamica fisica, las previsiones a horizontes largos pueden divergir de la realidad sin aviso; la consolidacion de memoria con olvido sensible al tiempo puede descartar informacion relevante de eventos con evolucion lenta.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni el numero de observaciones maximas manejables; el modelo no procesa texto ni lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; conviene revisar las condiciones de uso de los datos subyacentes (ZTF, ALeRCE, Pan-STARRS1) para aplicaciones en produccion.
- Caveat para produccion: no hay datos publicados de parametros, latencia ni requisitos de hardware en la informacion disponible, por lo que el dimensionamiento de infraestructura requiere consultar el repositorio y el paper antes de desplegar.
- El repositorio de Hugging Face indica un tamano de 0.0 GB en el momento de la consulta y el modelo registra 0 descargas, lo que sugiere una publicacion muy reciente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/recursci/AstroWM
- Paper (arXiv): https://arxiv.org/abs/2612.24370
- Pagina del proyecto: https://www.recursci.com/astrowm
- Repositorio GitHub: https://github.com/recursci/AstroWM
- Guia de datos y pesos: https://huggingface.co/recursci/AstroWM/blob/main/doc/guideline-for-data.md
- Guia de uso de AstroWM: https://huggingface.co/recursci/AstroWM/blob/main/doc/guideline-for-AstroWM.md
- Guia del benchmark: https://huggingface.co/recursci/AstroWM/blob/main/doc/guideline-for-benchmark.md
- Video del proyecto: https://www.recursci.com/astrowm/#film
- Video en GitHub: https://github.com/user-attachments/assets/45d6a67b-56b3-45c9-bdc8-e14e7eb52a3d
- Figura teaser: https://huggingface.co/recursci/AstroWM/resolve/main/cache/examples/teaser_figure.mp4
- Animacion de la arquitectura: https://huggingface.co/recursci/AstroWM/resolve/main/cache/examples/architecture.mp4
- Zwicky Transient Facility: https://www.ztf.caltech.edu/
- Bright Transient Survey: https://sites.astro.caltech.edu/ztf/bts/
- ALeRCE: https://alerce.science/
- Pan-STARRS1: https://outerspace.stsci.edu/display/PANSTARRS/
- Optimizador Muon: https://github.com/KellerJordan/Muon
