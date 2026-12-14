# Zipeng365/WISP

## Resumen

WISP (Wrist-Informed Space of Predictive Representations) es una familia de metodos de aprendizaje automatico para el reconocimiento de actividad humana (HAR) con dispositivos portatiles de muneca. Lo desarrolla ZipengWu y se distribuye como un repositorio de solo metodo sobre scikit-learn, con una interfaz de inferencia y entrenamiento que corre exclusivamente en CPU. No es un modelo de lenguaje: es un conjunto de estimadores para clasificacion de series temporales de sensores inerciales (acelerometro y giroscopio) de muneca.

El repositorio incluye la implementacion de los autores, un entorno CPU fijado, checkpoints de los metodos retenidos con un inventario explicito y un catalogo de recetas con resultados guardados. La version 0.4.0 anade WISP-Funnel, una busqueda conjunta rapida de tipo Random + Evolution, y convierte el conmutador HMM adaptativo en el decodificador por defecto de todos los estimadores WISP.

Su relevancia radica en la eficiencia: los autores reportan que WISP-Random alcanza 70,20 de macro-F1 en nueve conjuntos de datos primarios con un coste de modelo final de 0,311 core-horas, frente a las 34,15 de RDST ajustado o las 84,63 de MultiRocket, y sin necesidad de GPU. El repositorio ocupa 75,4 GB, principalmente por los checkpoints y datos retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia de metodos sobre scikit-learn (representaciones componibles de series temporales con decodificacion HMM opcional) |
| Parametros totales | no disponible (no es una red neuronal con parametros en el sentido habitual) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (ventanas de series temporales, no contexto de tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | mit-software-and-source-specific-checkpoint-terms (terminos especificos para checkpoints; ver docs/MODEL_USE.md) |
| Formato de pesos | checkpoints propios del metodo, cargables desde la interfaz scikit-learn; no disponible el formato exacto de serializacion |

## Arquitectura y entrenamiento

WISP no es un transformer ni un modelo generativo. Es una familia de metodos de extraccion de representaciones para series temporales de sensores de muneca, implementada sobre scikit-learn y ejecutable solo en CPU. La familia incluye variantes como WISP-Random (busqueda aleatoria de configuracion), WISP-Evolution (busqueda evolutiva), WISP-CIS (configuracion fija sin busqueda) y WISP-Funnel (busqueda conjunta Random + Evolution introducida en la 0.4.0). La decodificacion puede usar un suavizador HMM; desde la 0.4.0 el decodificador por defecto es adaptativo y decide sobre datos de validacion si se aplica HMM, mientras que `decoder="recipe"` reproduce exactamente los numeros del paper.

El entrenamiento se evalua sobre WristHARBench, un conjunto de datos de referencia con nueve conjuntos de datos primarios y diez streams de sensores. Los resultados del paper se reportan con tres semillas y todos los splits. No se dispone de informacion sobre el numero de tokens ni sobre composicion del dataset mas alla de la referencia a WristHARBench, ni sobre el uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Clasificacion de actividad humana a partir de series temporales de sensores de muneca (acelerometro y giroscopio).
- Extraccion de representaciones componibles reutilizables para tareas posteriores de series temporales.
- Busqueda automatica de configuracion mediante estrategias Random, Evolution, CIS y Funnel.
- Decodificacion con suavizado HMM y conmutador adaptativo basado en validacion.
- Interfaz compatible con scikit-learn: `WISPClassifier`, `WISPRepresentation`, `HMMSmoother`, `WISPSelect` y `WISPSearch`.
- Ejecucion exclusiva en CPU, sin dependencia de GPU.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Monitorizacion de actividad en wearables de muneca: clasificar actividades cotidianas (caminar, correr, sentarse) a partir de las senales del acelerometro y el giroscopio, con un coste de modelo final de 0,311 core-horas en el caso de WISP-Random.
- Investigacion en reconocimiento de actividad: usar WristHARBench y las recetas con resultados guardados para reproducir experimentos y comparar metodos de series temporales con una linea base Pareto-optima.
- Despliegue en dispositivos con recursos limitados: al ejecutarse solo en CPU y con un coste de inferencia bajo, es adecuado para entornos sin GPU o para procesamiento por lotes en servidores modestos.
- Deteccion de patrones de movimiento en estudios clinicos o de bienestar: analizar registros de sensores de muneca para segmentar y etiquetar episodios de actividad.
- Seleccion de representaciones para pipelines downstream: usar `WISPRepresentation` para generar caracteristicas que alimenten otros clasificadores de scikit-learn.
- Experimentacion con busqueda de hiperparametros: emplear `WISPSearch` con estrategia `funnel` para encontrar configuraciones rapidas en nuevos conjuntos de datos de sensores.

## Benchmarks y rendimiento

Los resultados reportados por los autores en la model card, sobre nueve conjuntos de datos primarios, todos los splits y tres semillas:

| Metrica | WISP-Random | WISP-Evolution | WISP-CIS | Mejor linea base |
|---|---|---|---|---|
| Macro-F1 | 70,20 | 69,59 | 66,14 | 67,07 (RDST ajustado) |
| Balanced accuracy | no disponible el valor exacto | no disponible | no disponible | no disponible |
| Accuracy | 77,28 | no disponible | no disponible | 74,93 |
| Worst-class F1 | 28,25 | no disponible | no disponible | 27,82 (MR-Hydra ajustado) |

| Metodo | Coste del modelo final (core-horas) |
|---|---|
| WISP-Random | 0,311 |
| WISP-CIS | 0,347 |
| WISP-Evolution | 0,712 |
| MiniRocket | 15,53 |
| RDST ajustado | 34,15 |
| MR-Hydra ajustado | 45,52 |
| MultiRocket | 84,63 |

Segun la model card, WISP-Random es Pareto-optimo en las ocho figuras (cuatro metricas frente a coste y frente a memoria) y domina a 14 de las 15 lineas base en coste y precision. Una hora de NVIDIA A100 equivale a 64 core-horas en su contabilidad.

## Requisitos de hardware

- Inferencia exclusivamente en CPU; no requiere GPU.
- Memoria: no se especifica un requisito de RAM en la informacion disponible; el repositorio ocupa 75,4 GB, principalmente por checkpoints y datos.
- GPU recomendadas: ninguna; el metodo no usa GPU.
- Cabe en cualquier equipo consumer con CPU convencional, sujeto a la RAM necesaria para cargar los checkpoints.
- Opciones de despliegue: entorno Python con scikit-learn y el paquete `wisp`; interfaz de linea de comandos `wisp`; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma directa; el coste del modelo final reportado es de 0,311 core-horas para WISP-Random en el protocolo del paper.

## Comparativa con modelos similares

| Modelo | Tipo | Coste del modelo final (core-horas) | Macro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WISP-Random | Metodo CPU sobre scikit-learn | 0,311 | 70,20 | Terminos especificos | Hugging Face |
| RDST ajustado | Linea base de series temporales | 34,15 | 67,07 | no disponible | no disponible |
| MR-Hydra ajustado | Linea base de series temporales | 45,52 | no disponible | no disponible | no disponible |
| MultiRocket | Linea base de series temporales | 84,63 | no disponible | no disponible | no disponible |
| Balanced-RF | Linea base | no disponible (Pareto-optimo en coste) | 22,3 puntos por debajo de WISP-Random | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- Disenado especificamente para sensores de muneca; su validez fuera de ese dominio (otros sensores o colocaciones) no esta documentada.
- Los resultados se limitan a WristHARBench y a los nueve conjuntos de datos primarios evaluados; la generalizacion a otros datasets requiere validacion propia.
- La licencia combina terminos MIT para el software y terminos especificos para los checkpoints; es imprescindible revisar docs/MODEL_USE.md antes de un uso comercial.
- El repositorio de 75,4 GB puede suponer un coste de almacenamiento y descarga considerable.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones idiomaticas, que no aplican a este tipo de modelo.
- El decodificador por defecto cambio en la 0.4.0 a adaptativo; para reproducir los numeros del paper hay que usar `decoder="recipe"` con `speed="exact"`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zipeng365/WISP
- Dataset de referencia WristHARBench: https://huggingface.co/datasets/Zipeng365/WristHARBench
- Paper: https://research.birmingham.ac.uk/en/publications/wisp-composable-representations-for-wrist-worn-activity-recogniti/
- Coleccion de representaciones de series temporales: https://huggingface.co/collections/Zipeng365/time-series-representation-and-downstream-applications-6b0daf1cbb0fc835366b09c7
- Pagina del autor: https://zipengwu.me/
- Terminos de uso del modelo: https://huggingface.co/Zipeng365/WISP/blob/main/docs/MODEL_USE.md
