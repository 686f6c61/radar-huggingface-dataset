# RHerAle/minigolfo-alberti-v4-mhc4-s101

## Resumen

`minigolfo-alberti-v4-mhc4-s101` es un modelo de lenguaje de tipo denso (no MoE) publicado por RHerAle dentro de la clasificación Minigolfo del proyecto Parámetro golfo, orientado a texto en castellano, catalán, gallego y euskera. Se trata de una variante de `alberti-v4` (de @Iznardo) en la que se sustituyen los saltos U-Net y la mezcla `x0` por hiperconexiones mHC de 4 streams, una técnica medida previamente por @DAG00DAG33 en la PR #190 del mismo repositorio.

El modelo tiene 715.417.506 parámetros totales y 66.357.026 activos por token, y se entrenó con un presupuesto de 2,9673 × 10¹⁷ FLOPs sobre 744.704.000 tokens (500.000 filas distintas y 244.704 repetidas del dataset común de Parámetro golfo). Su interés principal es experimental: el propio autor lo publica como resultado negativo, ya que la sustitución por mHC no mejora de forma medible a `alberti-v4` (0,9530 frente a 0,9534 de BPB ponderado) y además ralentiza el entrenamiento un 22 %.

No es un modelo pensado para producción: es un envío de ablación que documenta el efecto de mHC sobre una base concreta, con pesos en FP32 sin cuantizar y un repositorio de 17,2 GB que incluye varios checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con hiperconexiones mHC de 4 streams (sustituyen saltos U-Net y mezcla `x0` de alberti-v4) |
| Parametros totales | 715.417.506 |
| Parametros activos | 66.357.026 por token (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32, sin cuantizacion) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con tokenizador oficial y codigo `modeling_w7.py`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso derivado de `alberti-v4`, con un único cambio respecto a la base: los saltos U-Net y la mezcla `x0` se reemplazan por hiperconexiones mHC de 4 streams, según la medición publicada por @DAG00DAG33 en la PR #190 de Parámetro golfo. La arquitectura, el entrenador y la auditoría de FLOPs son de @Iznardo. El modelo declara 715.417.506 parámetros totales y 66.357.026 activos por token.

El entrenamiento comprende 11.636 pasos de 64 filas de 1.000 tokens, lo que suma 744.704.000 tokens (500.000 filas distintas y 244.704 repetidas), con un coste de 2,9673 × 10¹⁷ FLOPs y una duración de 4,59 horas en una única RTX 5090 de 32 GB. No se menciona uso de RLHF ni DPO. El repositorio incluye checkpoints `ck_010` a `ck_100` con media móvil exponencial (EMA) de los pesos, que es lo que se evalúa, además de `ck_100_raw` con los pesos finales sin EMA.

## Capacidades

- Generacion de texto autoregresiva en castellano, catalan, gallego y euskera.
- Modelado de lenguaje y evaluacion mediante bits por byte (BPB) en el examen oficial de Parámetro golfo.
- Capacidad de continuacion de texto y tareas basicas de generacion, condicionada por el presupuesto de entrenamiento (3 × 10¹⁷ FLOPs y 500.000 filas distintas).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- El modelo requiere `trust_remote_code=True` por incluir codigo propio (`modeling_w7.py`).

## Casos de uso

- Ablacion reproducible de hiperconexiones mHC: el modelo sirve como referencia experimental para comparar el efecto de mHC frente a saltos U-Net y mezcla `x0` sobre una base fija (`alberti-v4`), con presupuesto de FLOPs auditado.
- Investigacion sobre eficiencia de entrenamiento en lenguas minoritarias: permite estudiar el coste (22 % mas lento) y el beneficio nulo de mHC en un regimen de 3 × 10¹⁷ FLOPs.
- Evaluacion de BPB en es, ca, gl y eu: util para validar pipelines de evaluacion del examen oficial de Parámetro golfo con los checkpoints `ck_010` a `ck_100`.
- Estudio de dinamica de EMA: el repositorio separa checkpoints con EMA y `ck_100_raw`, lo que permite analizar el efecto de la media movil en el rendimiento final.
- Reproduccion de un entrenamiento completo en hardware de consumo: el run cabe en una RTX 5090 de 32 GB en 4,59 horas, lo que facilita replicar el experimento.
- Base para experimentos derivados: al estar bajo Apache-2.0 y con codigo incluido, puede usarse como punto de partida para probar otras variantes de hiperconexiones o de mezcla de streams.
- Generacion de texto en las cuatro lenguas cooficiales: uso basico de continuacion de texto, aunque sin garantias de calidad propias de un modelo de produccion.

## Benchmarks y rendimiento

Resultados de BPB (bits por byte, mas bajo es mejor) en el examen oficial de Parámetro golfo:

| Corte | ES | CA | GL | EU | Ponderado |
|---|---:|---:|---:|---:|---:|
| `ck_010` | 1,0642 | 1,1869 | 1,2414 | 1,3578 | 1,1829 |
| `ck_025` | 0,9575 | 1,0576 | 1,1153 | 1,2149 | 1,0606 |
| `ck_050` | 0,9091 | 0,9955 | 1,0524 | 1,1426 | 1,0017 |
| `ck_075` | 0,8844 | 0,9634 | 1,0207 | 1,1030 | 0,9712 |
| `ck_100` | 0,8701 | 0,9432 | 1,0017 | 1,0801 | 0,9530 |

El ponderado se calcula como 0,4 · ES + 0,2 · (CA + GL + EU). Frente a `alberti-v4` (0,9534 de BPB ponderado), la diferencia es de 0,4 mBPB a favor de esta variante, dentro del ruido entre semillas. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 715.417.506 parametros en FP32, los pesos ocupan aproximadamente 2,86 GB, a los que hay que sumar activaciones y cache KV.
- GPU recomendadas: el entrenamiento se realizo en una RTX 5090 de 32 GB; para inferencia cabe en GPUs de consumo con al menos 4-6 GB de VRAM en FP32, aunque no se documentan medidas.
- Cabe en GPU de consumo: si, segun el tamano de pesos en FP32; no se aportan datos de cuantizacion ni de VRAM medida.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y descarga selectiva del checkpoint mediante `snapshot_download` con `allow_patterns=["ck_100/*"]`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPB ponderado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `minigolfo-alberti-v4-mhc4-s101` | 715.417.506 totales / 66.357.026 activos | no disponible | 0,9530 | Apache-2.0 | Hugging Face (RHerAle) |
| `alberti-v4` | no disponible | no disponible | 0,9534 | Apache-2.0 | GitHub (Parámetro golfo, PR #193) |
| Otros envios Minigolfo | no disponible | no disponible | no disponible | Apache-2.0 (segun el proyecto) | GitHub (Parámetro golfo) |

La unica comparacion documentada es frente a `alberti-v4`, con una diferencia de 0,4 mBPB dentro del ruido entre semillas. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Resultado negativo declarado por el autor: mHC no aporta mejora medible sobre `alberti-v4` y aumenta el tiempo de entrenamiento un 22 %.
- Presupuesto de entrenamiento muy limitado (3 × 10¹⁷ FLOPs, 500.000 filas distintas), por lo que la calidad de generacion no es comparable a la de modelos de produccion.
- Riesgo de alucinacion y de texto incoherente inherente a un modelo de este tamano y presupuesto; no se han publicado evaluaciones de seguridad ni de fidelidad.
- Longitud de contexto no documentada, lo que impide planificar usos con ventanas largas.
- Pesos en FP32 sin cuantizacion publicada, lo que limita el despliegue eficiente en entornos con poca memoria.
- Requiere `trust_remote_code=True` y ejecucion de codigo propio (`modeling_w7.py`); el autor recomienda leerlo antes de ejecutarlo.
- Licencia Apache-2.0: permite uso comercial, pero no se ofrecen garantias ni soporte.
- Sesgos conocidos: no disponible.
- El repositorio ocupa 17,2 GB por incluir varios checkpoints; conviene descargar solo `ck_100/*`.

## Enlaces

- Hugging Face: https://huggingface.co/RHerAle/minigolfo-alberti-v4-mhc4-s101
- Proyecto Parámetro golfo: https://github.com/cervanteslabs/parametro-golfo
- PR de `alberti-v4` (Iznardo): https://github.com/cervanteslabs/parametro-golfo/pull/193
- PR #190 (medicion de mHC, DAG00DAG33): https://github.com/cervanteslabs/parametro-golfo/pull/190
- Codigo, tests, ablacion y medidas: https://github.com/RHerAle/parametro-golfo/tree/f473fa1cf09d4e36ed10cff968021dbe31514a53/experimentos/alberti-v4-mhc4
