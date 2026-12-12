# pavelslab-nyu/Chess-Pretrain-Models

## Resumen

Chess-Pretrain-Models es una familia de modelos de lenguaje de tipo base (pretrained, sin ajuste fino supervisado) especializados en ajedrez, publicada por el grupo de investigacion pavelslab-nyu. No se trata de un unico modelo, sino de una coleccion de 60 y tantas variantes organizadas en subcarpetas con el patron `model_{tamano}_{tokens_pretraining}`, donde el tamano se expresa en millones de parametros (de 5m a 680m) y los tokens de preentrenamiento en miles de millones (de 0,13B a 53B). El objetivo declarado es servir de base para un estudio de asignacion optima de computo (compute-allocation study) en el dominio del ajedrez, es decir, determinar como repartir un presupuesto fijo de FLOPs entre parametros y tokens de entrenamiento.

El modelo esta etiquetado con `qwen3`, lo que sugiere que la arquitectura subyacente deriva de la familia Qwen3, aunque la model card no detalla la arquitectura interna. Los modelos se distribuyen en formato safetensors y requieren `transformers` con `trust_remote_code=True` debido a un tokenizador personalizado (`tokenizer.py`). El repositorio completo ocupa 44,2 GB, coherente con la suma de decenas de variantes de pequeno tamano.

La relevancia actual es fundamentalmente metodologica y de investigacion: ofrece una curva empirica de rendimiento frente a tokens de preentrenamiento para distintos tamanos, con metricas pass@1 y pass@16 sobre un benchmark de ajedrez multi-turno (familia test_B0). No esta pensado como modelo de produccion generalista, sino como material reproducible para estudiar leyes de escalado en un dominio acotado y verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivada de Qwen3 (segun tag `qwen3`); detalles internos no disponibles |
| Parametros totales | Familia de variantes: 5m, 10m, 20m, 32m, 50m, 100m, 200m, 410m y 680m |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | no disponible; el dominio es notacion algebraica de ajedrez |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna. El tag `qwen3` y la libreria `transformers` apuntan a un transformer decoder-only con tokenizador propio adaptado a la notacion de ajedrez (PGN/notacion algebraica), lo que obliga a usar `trust_remote_code=True`. Cada variante se entrena desde cero con un presupuesto de tokens que oscila entre 0,13B y 53B, y el nombre de la subcarpeta codifica ambos ejes (parametros y tokens) con dos cifras significativas.

El entrenamiento es exclusivamente de preentrenamiento sobre secuencias de partidas de ajedrez; no hay indicios de RLHF, DPO ni ajuste supervisado en este repositorio. Los modelos con ajuste SFT y modo "thinking" se publican por separado en `Chess-SFT-Models`. La innovacion principal no es arquitectonica sino experimental: la matriz completa de tamanos y presupuestos de tokens permite trazar curvas de escalado en un dominio con metrica objetiva (pass@k sobre continuaciones de partidas), algo poco habitual fuera del texto general.

## Capacidades

- Continuacion de partidas de ajedrez a partir de una secuencia de jugadas en notacion algebraica (por ejemplo, `1. d4 Nf6 2. c4 g6`).
- Generacion de movimientos legales y plausibles en contextos multi-turno, evaluada con pass@1 y pass@16 sobre la familia test_B0.
- Modelado de secuencias de notacion PGN mediante tokenizador especializado.
- No dispone de modo thinking ni de etiquetas think (eso corresponde a los modelos SFT).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni multilingueismo general.
- Capacidad de razonamiento limitada al dominio del ajedrez; no es un modelo de proposito general.

## Casos de uso

- Estudio de leyes de escalado: comparar pass@1 frente a tokens de preentrenamiento para cada tamano (por ejemplo, 20m pasa de 5,8% con 0,53B a 13,7% con 53B) y ajustar curvas de asignacion optima de computo.
- Punto de partida para ajuste fino: usar una variante como `model_680m_6.4B` como inicializacion para SFT o RL sobre ajedrez, aprovechando que ya modela notacion y estructura de partidas.
- Generacion de movimientos en entornos de bajo recursos: las variantes de 5m a 50m caben en CPU o GPUs muy modestas, utiles para demos educativas de ajedrez por IA.
- Investigacion en tokenizadores de dominio: el `tokenizer.py` personalizado sirve para estudiar como la tokenizacion especifica de notacion ajedrez afecta al rendimiento frente a tokenizadores genericos.
- Benchmarking reproducible: el conjunto de variantes permite replicar experimentos de scaling en un dominio verificable, con metricas pass@k bien definidas.
- Analisis de saturacion de datos: las curvas muestran rendimientos decrecientes (por ejemplo, 100m pasa de 17,4% a 17,8% entre 20B y 40B), utiles para estudiar cuellos de botella de capacidad frente a datos.
- Base para destilacion: emplear las variantes grandes (410m, 680m) como profesores para destilar en las pequenas y medir la ganancia en la curva.

## Benchmarks y rendimiento

Resultados de pass@k sobre el benchmark de ajedrez multi-turno (familia test_B0), modelos base de preentrenamiento. Se reproduce una seleccion representativa de la tabla de la model card:

| Modelo | Parametros | Tokens preentrenamiento | pass@1 | pass@16 |
|---|---|---|---|---|
| model_5m_2.1B | 5m | 2,1B | 6,4% | 29,3% |
| model_20m_16B | 20m | 16B | 12,3% | 38,2% |
| model_50m_41B | 50m | 41B | 16,1% | 41,5% |
| model_100m_40B | 100m | 40B | 17,8% | 41,7% |
| model_200m_40B | 200m | 40B | 19,9% | 42,9% |
| model_410m_26B | 410m | 26B | 20,5% | 43,5% |
| model_680m_6.4B | 680m | 6,4B | 17,4% | 41,2% |

No se han publicado resultados de benchmarks en la informacion disponible para tareas fuera del ajedrez (MMLU, HumanEval, GSM8K u otras). Las celdas marcadas con guion en la model card (por ejemplo, `model_50m_9.2B` y `model_200m_1.1B`) no tienen metrica reportada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2 MB por cada millon de parametros, es decir, unos 10 MB para 5m, 1,4 GB para 680m. En fp32, el doble.
- Las variantes de 5m a 100m caben holgadamente en cualquier GPU consumer (RTX 3060, 4060, 4090) e incluso en CPU.
- La variante mayor, 680m, requiere menos de 2 GB en fp16, por lo que cabe en GPUs integradas y en cualquier GPU dedicada moderna.
- Despliegue recomendado: `transformers` con `trust_remote_code=True`; es necesario descargar la subcarpeta con `snapshot_download` y cargar desde ruta local, porque el loader de codigo remoto ignora `subfolder=`.
- vLLM, llama.cpp, Ollama y TGI no estan documentados para estos modelos; la compatibilidad no esta garantizada por el tokenizador personalizado.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, la inferencia en GPU es de milisegundos por token en las variantes pequenas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chess-Pretrain-Models (680m) | 680m | no disponible | pass@1 17,4% (6,4B tokens) | MIT | Hugging Face |
| Chess-SFT-Models (pavelslab-nyu) | misma familia | no disponible | ajustado con SFT y modo thinking | MIT | Hugging Face |
| Maia Chess (maia-1100 a 1900) | ~20m-60m | tablero | prediccion de jugadas humanas por nivel | no disponible | GitHub / Lichess |
| Leela Chess Zero | redes grandes | tablero | fuerza de juego de nivel GM | GPL / open | lczero.org |

La comparacion directa es limitada: Maia y Leela se evaluan por fuerza de juego (Elo) y no por pass@k sobre continuaciones, mientras que esta familia es un experimento de scaling, no un motor de ajedrez. No hay datos de benchmarks cruzados con esos sistemas en la informacion disponible.

## Limitaciones y advertencias

- Son modelos base sin ajuste de instrucciones: no siguen ordenes ni responden a prompts conversacionales; solo continuan secuencias de notacion.
- Los pass@1 absolutos son bajos (maximo 20,5% en la tabla), por lo que no son adecuados como motor de ajedrez autonomo.
- Riesgo de alucinacion alto: pueden generar jugadas ilegales o secuencias incoherentes, especialmente las variantes pequenas.
- Longitud de contexto no documentada; el rendimiento en partidas largas puede degradarse.
- El tokenizador personalizado exige `trust_remote_code=True`, lo que implica ejecutar codigo del autor y anade riesgo de seguridad en produccion.
- La carga por subcarpeta requiere descarga local; el flujo estandar de `from_pretrained` con `subfolder` no funciona.
- Licencia MIT permite uso comercial, pero al ser modelos de investigacion sin garantias, no se recomienda su despliegue en produccion sin validacion.
- Sesgos: el corpus de entrenamiento no esta descrito, por lo que se desconoce su cobertura de aperturas, estilos de juego y niveles de habilidad.
- Idiomas: no se documenta soporte multilingue; el dominio es notacion de ajedrez, principalmente en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pavelslab-nyu/Chess-Pretrain-Models
- Modelos SFT relacionados: https://huggingface.co/pavelslab-nyu/Chess-SFT-Models
- Paper referenciado (arXiv:2607.16097): https://arxiv.org/abs/2607.16097
