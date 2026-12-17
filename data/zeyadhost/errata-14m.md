# zeyadhost/errata-14m

## Resumen

Errata-14M es un modelo de generacion simbolica de musica para piano desarrollado por el usuario zeyadhost. No es un modelo de lenguaje: es un decodificador de 14 millones de parametros que recibe una partitura en formato MIDI ("score in") y produce una interpretacion expresiva en MIDI ("human-style performance out"), con variaciones de velocidad, duracion, timing y pedal. Su objetivo es resolver el problema de la "interpretacion expresiva": convertir una partitura mecanica en una ejecucion con matices humanos, condicionada por un vector de emocion de tres dimensiones y un prompt textual.

El checkpoint destacado es la version v4 "calibrated", que segun la model card obtiene la mejor puntuacion hasta la fecha en el split de test congelado ASAP, con un JSD medio de 0.08457 frente a un objetivo de release de 0.0887 y un MAE de velocidad de 12.230 frente a 13.0. El modelo se distribuye bajo licencia MIT, con pesos en formato PyTorch (`.pt`) y un repositorio de 0.2 GB. Existe tambien una variante reducida, Errata-1.3M, de 1.328.837 parametros, que se ejecuta en CPU en segundos.

Es relevante ahora porque propone una alternativa ligera y entrenable en una sola T4 a los modelos generativos de musica de gran escala, con una evaluacion cuantitativa explicita de la distancia expresiva frente a interpretaciones humanas de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Stage2CFMModel) con 18 features de partitura, 5 targets continuos, embedding de texto de 384 dimensiones y vector de emocion de 3 dimensiones |
| Parametros totales | 14.092.037 (backbone errata-14m.pt); la cabeza de articulacion suma 558.854 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de entrada; la model card se corta en "window") |
| Tipos de cuantizacion | No disponible (se menciona entrenamiento en fp16 con gradient scaling) |
| Idiomas soportados | Ingles (etiqueta `en`; prompts textuales) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), mas `articulation_head.pt` y `imperfection_params.json` |

Detalles arquitectonicos adicionales: `d_model` 384, `nhead` 6, `num_layers` 6, `dim_ff` 960, `dropout` 0.1. Configuracion de inferencia por defecto: `--cfg 1.60 --sigma0 1.0 --steps 12 --seed 42`.

## Arquitectura y entrenamiento

El modelo es un decoder transformer (`Stage2CFMModel`) que opera sobre representaciones simbolicas de partitura, no sobre audio. La entrada combina 18 features de partitura, un embedding de texto de 384 dimensiones (prompt de estilo) y un vector de emocion de 3 dimensiones; la salida son 5 targets continuos que describen la interpretacion (velocidad, duracion, intervalos, pedal, etc.). El backbone se entreno durante 30 epocas en una unica GPU T4 con fp16 y gradient scaling, sin perdidas NaN, y posteriormente se anadio una fila de perdida de duracion basada en sliced-Wasserstein (release `v3-14m-30ep-durationw`).

La version v4 incorpora una calibracion en dos etapas: un segundo "flow solve" que puntua y ordena las velocidades muestreadas, una expansion de tempo en torno a 0.45 segundos por pulso y una reduccion de lecturas residuales de pedal por debajo de CC64 32, manteniendo fijos los pesos del backbone y de articulacion. El coste es un mayor computo de inferencia. Ademas existe un canal opcional de "errores" (`imperfection_params.json`, post hoc y sin coste de GPU) que introduce 6.41 errores por cada 100 notas con un JSD de mezcla de tipos de 0.0080, y una cabeza de articulacion de segunda etapa que baja el JSD medio de 0.0942 a 0.0917.

## Capacidades

- Generacion de interpretaciones expresivas de piano a partir de una partitura MIDI.
- Control de expresividad condicionado por un vector de emocion de 3 dimensiones (cuadrantes de emocion).
- Condicionamiento por prompt textual (embedding de texto de 384 dimensiones) para guiar el estilo.
- Modelado de velocidad, duracion, intervalos inter-onset (IOI) y pedal (CC64).
- Canal opcional de imperfecciones para simular errores humanos en la ejecucion.
- Cabeza opcional de articulacion para refinar duraciones y articulaciones.
- Ejecucion en CPU en segundos en la variante de 1.3M; la de 14M requiere GPU o CPU con mayor coste.
- No soporta tool calling, agentes, vision, audio ni razonamiento multi-paso: es un modelo de dominio especifico para musica simbolica.

## Casos de uso

- Renderizado de partituras para produccion musical: dado un MIDI de partitura, generar una interpretacion con dinamica y pedal realistas para usar como guia de grabacion o como demo de librerias de piano.
- Acompanamiento de ensenanza musical: producir versiones expresivas de ejercicios para que estudiantes comparen su ejecucion con una referencia humana estilizada.
- Generacion de datasets de interpretacion: crear variaciones controladas (por cuadrante emocional y prompt) para entrenar o evaluar otros modelos de musica simbolica.
- Investigacion en interpretacion expresiva: usar el modelo como baseline reproducible con metricas publicadas (JSD, MAE de velocidad, correlaciones emparejadas) para comparar nuevas tecnicas.
- Prototipado rapido en CPU: la variante de 1.3M permite integrar generacion de interpretaciones en herramientas de escritorio o notebooks sin GPU.
- Simulacion de ejecuciones humanas con errores: activando el canal de imperfecciones se obtienen tomas con una tasa controlada de 6.41 errores por 100 notas, util para pruebas de robustez de sistemas de transcripcion o evaluacion.
- Demos interactivas: el modelo alimenta una demo publica en Hugging Face Spaces donde se sube una partitura y se obtiene una interpretacion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test congelado ASAP (109 interpretaciones de 26 piezas, condicion de cuadrante emocional tomado de la grabacion de referencia y primer prompt de ese cuadrante):

| Medida | Duration-W1 + head | Calibrated 14M |
|---|---:|---:|
| Mean JSD | 0.09169 | 0.08457 |
| Velocity MAE | 14.114 | 12.230 |
| Velocity JSD | 0.04334 | 0.03699 |
| Duration JSD | 0.08586 | 0.08120 |
| IOI JSD | 0.08483 | 0.07754 |
| Pedal JSD | 0.15274 | 0.14255 |
| Active depth JSD | 0.14604 | 0.14291 |
| Dwell JSD | 0.28562 | 0.28395 |
| Pedal interval IoU | 0.6291 | 0.6326 |
| Matched velocity r | 0.3360 | 0.5193 |
| Matched duration r | 0.6254 | 0.6214 |
| Matched IOI r | 0.8532 | 0.8520 |

Objetivos de release citados: JSD medio 0.0887 y MAE de velocidad 13.0. La cabeza de articulacion por si sola lleva el JSD medio de 0.0942 a 0.0917 y el JSD de duracion de 0.0964 a 0.0859. No se han publicado resultados de benchmarks para calidad score-only ni free-text.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 14M de parametros en fp16 el peso ocupa aproximadamente 28 MB, por lo que la huella es minima y el cuello de botella es el computo del segundo flow solve.
- GPU de entrenamiento documentada: una unica NVIDIA T4 durante 30 epocas en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es mas que suficiente; tambien cabe en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: si, con amplio margen; la variante de 1.3M corre en CPU en segundos.
- Opciones de despliegue: script `infer.py` del repositorio de GitHub con checkpoint `.pt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de musica simbolica).
- Latencia y throughput: no disponibles; la model card solo indica que el segundo flow solve anade computo y que la variante de 1.3M tarda segundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Errata-14M (v4 calibrated) | 14.092.037 | No disponible | Mean JSD 0.08457, Velocity MAE 12.230 en ASAP congelado | MIT | Hugging Face + GitHub |
| Errata-1.3M | 1.328.837 | No disponible | No disponible en la informacion proporcionada | MIT | Hugging Face |
| Otros modelos de interpretacion expresiva | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa interna disponible es entre el backbone de 14M y la variante de 1.3M; no se han identificado en la informacion proporcionada modelos externos comparables con metricas publicadas en el mismo benchmark.

## Limitaciones y advertencias

- Solo se ha medido la distancia expresiva en la version v4; la calidad score-only y free-text no esta evaluada.
- Las correlaciones emparejadas de timing (duracion e IOI) disminuyeron respecto a la version anterior.
- Los JSD de duracion e IOI siguen siendo mas del doble que las referencias humanas emparejadas; Dwell permanece por encima de 0.2394.
- El MAE de velocidad supero 13 en 32 tomas.
- La escucha ciega tiene cero votos: no hay validacion perceptual humana.
- El segundo flow solve anade coste computacional y fija el orden relativo de los acentos para una condicion dada.
- Se detecto y corrigio un error en la validacion del barrido de pedal que cambio 43 de 48 puntuaciones de prueba; hay que usar los scripts corregidos del commit indicado.
- Varias variantes fueron rechazadas en validacion (regresion de score y emocion, escalado de acordes/ataques, ODE medio, calibracion de velocidad ajustada en entrenamiento, expansion de valores de pedal activo).
- El modelo esta orientado exclusivamente a piano y musica simbolica; no procesa audio ni texto libre como un LLM.
- La licencia MIT permite uso comercial, pero el modelo no incluye garantias de calidad perceptual.
- El prompt textual esta limitado a un embedding de 384 dimensiones y el idioma declarado es ingles.

## Enlaces

- Hugging Face: https://huggingface.co/zeyadhost/errata-14m
- Checkpoint calibrado: https://huggingface.co/zeyadhost/errata-14m/resolve/main/errata-14m-calibrated.pt
- Variante reducida: https://huggingface.co/zeyadhost/errata-1.3m
- Repositorio GitHub: https://github.com/zeyadhost/errata-piano
- Scripts corregidos de validacion: https://github.com/zeyadhost/errata-piano/tree/00c8883d911467426be5587d3e53887a9575ca4c
- Informe de calibracion: https://github.com/zeyadhost/errata-piano/blob/00c8883d911467426be5587d3e53887a9575ca4c/outputs/calibration_report.md
- Mediciones congeladas: https://github.com/zeyadhost/errata-piano/blob/v4-14m-calibrated/outputs/calibration_frozen.json
- Release v4: https://github.com/zeyadhost/errata-piano/releases/tag/v4-14m-calibrated
- Listening pack: https://github.com/zeyadhost/errata-piano/tree/main/outputs/listening-pack
- Demo interactiva: https://zeyadhost-errata-demo.static.hf.space/
