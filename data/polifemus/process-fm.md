# Polifemus/process-fm

## Resumen

Process-FM es una familia de modelos fundacionales basados en transformer causal disenados especificamente para *predictive process monitoring* (monitorizacion predictiva de procesos). Dado el prefijo de un caso de un event log (actividades, recursos y marcas de tiempo), el modelo predice la siguiente actividad y el siguiente recurso. Lo desarrolla Polifemus y se distribuye bajo licencia MIT.

El repositorio contiene el checkpoint fundacional `fm-v6` (27,4M parametros, d_model 512, 8 capas), una suite de escalado (`sc5`, `sc27`, `sc80`, `sc300`) que va de 6,32M a 306,4M parametros, y dos ablaciones *real-only* sobre un vocabulario ampliado de 333 logs. Todos los modelos comparten un vocabulario global y el mismo `inference.py`; se diferencian en tamano y presupuesto de entrenamiento.

Su relevancia radica en que aplica el paradigma de modelo fundacional a un dominio tabular/secuencial tradicionalmente dominado por modelos especificos por log. El autor publica curvas de escalado, ablaciones de mezcla de datos y resultados de transferencia zero-shot y fine-tuning sobre BPIC 2015-1, lo que permite evaluar el efecto del tamano y de la composicion del corpus de forma controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (encoder pre-norm, positional embeddings aprendidos) |
| Parametros totales | 27,4M (fm-v6); suite: 6,32M / 27,36M / 88,19M / 306,4M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de 256 eventos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (libreria pytorch); repo de 2,9 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con encoder pre-norm, embeddings posicionales aprendidos y embeddings separados para actividad, recurso y log, combinados con 6 caracteristicas numericas. El objetivo es modelado causal del siguiente evento (siguiente actividad y siguiente recurso) sobre ventanas de 256 eventos. Se aplica `id_dropout=0.15` y `log_dropout=0.15`. El identificador de log es una entrada de condicionamiento, no una cabeza especifica de tarea.

El entrenamiento combina logs reales de corpus BPIC/process-mining con logs sinteticos generados por su *DFG mixer* (publicado como `Polifemus/event-log-mixer`). `fm-v6` se entreno sobre el corpus v3 (18 logs reales + 40 sinteticos, 58 logs, ~0,43B posiciones vistas); la suite de escalado usa el corpus v4 (18 reales + 300 sinteticos, 308 logs). Los puntos de escalado estan deliberadamente *under-budget* (0,22-0,42x el objetivo de 20 tokens por parametro; `sc300` usa 4,2 tokens por parametro), por lo que la curva mide el regimen infraentrenado, no el optimo de Chinchilla. Los logs reales originales no se redistribuyen.

## Capacidades

- Prediccion de la siguiente actividad en un caso de un event log.
- Prediccion del siguiente recurso asignado.
- Condicionamiento por identificador de log (log id) para adaptar el comportamiento al proceso concreto.
- Transferencia zero-shot a logs no vistos mediante el id `UNK`.
- Fine-tuning completo para adaptacion a un log nuevo.
- Prediccion top-k (por ejemplo `top_k=3`) con `inference.py`.
- Manejo de vocabulario global compartido entre checkpoints.
- No dispone de generacion de texto libre, vision, audio ni tool calling; es un modelo de clasificacion tabular/secuencial.

## Casos de uso

- Monitorizacion predictiva en tiempo real: dado el prefijo de un caso en curso, predecir la proxima actividad para detectar desviaciones del proceso esperado y alertar a operaciones.
- Enrutamiento de recursos: predecir el siguiente recurso que atendera el caso para anticipar carga de trabajo y balancear equipos en flujos tipo BPIC.
- Priorizacion de colas: usar la prediccion top-k de siguiente actividad para estimar el camino mas probable de un caso y priorizar los que requieren intervencion manual.
- Deteccion de anomalias de proceso: comparar la actividad realmente ejecutada con la predicha por el modelo; una discrepancia sistematica puede senalar un caso problematico.
- Investigacion en process mining: servir como linea base reproducible para estudiar escalado de modelos fundacionales en event logs, con checkpoints de 6M a 306M parametros y ablaciones de mezcla de datos.
- Simulacion y aumentacion de datos: emplear las predicciones del modelo para generar continuaciones plausibles de casos y aumentar datasets de entrenamiento de otros sistemas.
- Adaptacion a un proceso empresarial propio: hacer fine-tuning completo sobre el log de la organizacion (con el codigo del proyecto) para obtener un predictor especifico con contexto de 256 eventos.

## Benchmarks y rendimiento

Resultados publicados en la model card (val next-activity acc, BPIC 2015-1 zero-shot y fine-tuned):

| Modelo | Parametros | Val acc | BPIC 2015-1 zero-shot | FT test acc | FT top3 | FT macro-F1 |
|---|---:|---:|---:|---:|---:|---:|
| `fm-v6` | 27,4M | 0,7527 | 0,3480 | 0,4495 | 0,6436 | 0,205 |
| `scaling/sc5` | 6,32M | 0,6026 | 0,2977 | 0,3931 | 0,5642 | 0,163 |
| `scaling/sc27` | 27,36M | 0,6451 | 0,3068 | 0,4296 | 0,5865 | 0,1877 |
| `scaling/sc80` | 88,19M | 0,6563 | 0,3600 | 0,4336 | 0,6280 | 0,1861 |
| `scaling/sc300` | 306,4M | 0,6080* | 0,3090 | 0,4267 | 0,6064 | 0,1932 |
| `sc80-v5-rmix14` | 88,19M | 0,6158 | 0,3969 | 0,4695 | 0,6456 | 0,2096 |
| `real18cap` | 89,1M | 0,8133‡ | 0,3703 | 0,4418 | 0,5960 | 0,1909 |
| `real31cap` | 89,1M | 0,8291‡ | 0,3010 | 0,4457 | 0,6036 | 0,1892 |

Notas: `fm-v6` y los `sc*` usan corpus y vocabularios distintos y no son directamente comparables. El asterisco indica validacion sobre un conjunto sintetico-pesado no comparable con v4. El simbolo ‡ indica validacion sobre casos real-only retenidos, no comparable con las filas anteriores. `sc300` es un resultado negativo en la mezcla v5 por defecto; la mezcla de datos resulta una palanca mas fuerte que la escala.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 27,4M parametros en fp32 el peso ronda los 110 MB, y el checkpoint de 306,4M ronda 1,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; modelos de 6M a 306M parametros son viables en RTX 3060, RTX 4090, A100 o H100 sin problemas.
- Cabe en GPU consumer: si, en todas las gamas actuales.
- Opciones de despliegue: PyTorch con el `inference.py` incluido (`pip install torch numpy`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Process-FM (`fm-v6`) | 27,4M | 256 eventos | Transformer causal para next activity/resource | MIT | Hugging Face |
| Process-FM (`sc80`) | 88,19M | 256 eventos | Igual, mayor escala | MIT | Hugging Face |
| Process-FM (`sc300`) | 306,4M | 256 eventos | Igual, mayor escala (resultado negativo en v5) | MIT | Hugging Face |

No se dispone de informacion sobre modelos alternativos comparables de otros autores en la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio: no es un LLM de proposito general; no genera texto, no soporta tool calling ni vision.
- Riesgo de alucinacion en el sentido de predicciones de siguiente actividad/resource incorrectas, especialmente en logs no vistos o con distribuciones distintas.
- El rendimiento zero-shot en BPIC 2015-1 es bajo (0,3480 en `fm-v6`), lo que limita su uso sin fine-tuning en procesos nuevos.
- `fm-v6` y la suite `sc*` usan vocabularios y corpus distintos; no deben compararse directamente.
- Los puntos de escalado estan infraentrenados por diseno; no representan el rendimiento optimo alcanzable.
- `sc300` no supera a `sc80` en la mezcla por defecto; la mezcla de datos importa mas que la escala en este regimen.
- Las ablaciones `real-only-cap` usan un vocabulario ampliado y validacion no comparable con el resto.
- Los logs reales originales no se redistribuyen; solo se publican los sinteticos y el codigo.
- Licencia MIT permite uso comercial, pero conviene verificar las licencias de las fuentes de datos originales recogidas en `SOURCES.md`.
- Sin datos publicados sobre sesgos, idiomas ni cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Polifemus/process-fm
- Dataset del mixer: https://huggingface.co/datasets/Polifemus/event-log-mixer
- Fuentes de la ablacion real-only: `scaling/ablation/real-only-cap/SOURCES.md` (dentro del repositorio)
- Documentacion de escalado: `SCALING.md` (dentro del repositorio)
- README de la ablacion real-only: `scaling/ablation/real-only-cap/README.md` (dentro del repositorio)
