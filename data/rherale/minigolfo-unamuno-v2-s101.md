# RHerAle/minigolfo-unamuno-v2-s101

## Resumen
unamuno-v2 (semilla 101) es un modelo de lenguaje causal para generacion de texto en castellano, catalan, gallego y euskera, desarrollado por RHerAle como envio a la clasificacion Minigolfo del proyecto Paragolfo (cervanteslabs). Deriva de alberti-v4 (de @Iznardo) con una unica modificacion arquitectonica: los saltos U-Net y la mezcla `x0` se sustituyen por hiperconexiones mHC de 4 streams medidas por @DAG00DAG33 en la PR #190 del proyecto.

El modelo se ha entrenado con un presupuesto de computo acotado por la clasificacion: un maximo de 3 x 10^17 FLOPs y 500.000 filas distintas del dataset comun. Consta de 715.417.506 parametros totales, de los cuales 66.357.026 estan activos por token, lo que indica una arquitectura de mezcla de expertos (MoE). El resultado en el examen oficial es de 0,9530 de BPB ponderado, practicamente identico al de alberti-v4 (0,9534), lo que sugiere que las hiperconexiones mHC no aportan una mejora medible sobre esa base.

Su relevancia radica en que documenta una ablacion controlada (mHC frente a U-Net) dentro de un presupuesto de entrenamiento reproducible en una sola GPU de consumo (RTX 5090 de 32 GB, 4,59 horas), y en que publica los pesos intermedios con EMA de cada corte de entrenamiento, util para estudiar la dinamica de convergencia en modelos multilingues pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con mezcla de expertos (MoE) e hiperconexiones mHC de 4 streams, derivada de alberti-v4 |
| Parametros totales | 715.417.506 |
| Parametros activos | 66.357.026 por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors en precision de entrenamiento) |
| Idiomas soportados | castellano (es), catalan (ca), gallego (gl), euskera (eu) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carpetas por checkpoint: ck_010 a ck_100 con EMA y ck_100_raw sin EMA) |

## Arquitectura y entrenamiento
La base es alberti-v4, un transformer causal con mezcla de expertos. La unica diferencia frente a esa base es la sustitucion de los saltos U-Net y la mezcla `x0` por hiperconexiones mHC de 4 streams, una tecnica medida y propuesta por @DAG00DAG33 en la PR #190 de Paragolfo. La arquitectura original, el entrenador y la auditoria de FLOPs corresponden a @Iznardo y se publicaron bajo Apache-2.0, al igual que este envio.

El entrenamiento se realizo en 11.636 pasos de 64 filas de 1.000 tokens, lo que equivale a 744.704.000 tokens: 500.000 filas distintas y 244.704 repetidas. El computo total auditado es de 2,9673 x 10^17 FLOPs, completado en 4,59 horas sobre una unica RTX 5090 de 32 GB. El modelo publica checkpoints intermedios en pasos de entrenamiento (ck_010, ck_025, ck_050, ck_075, ck_100) con media movil exponencial (EMA) de los pesos, ademas de los pesos finales sin EMA (ck_100_raw). No se documenta el uso de RLHF, DPO ni otras fases de alineacion.

## Capacidades
- Generacion de texto autoregresiva en castellano, catalan, gallego y euskera.
- Modelado de lenguaje multilingue en el ambito iberico dentro de un presupuesto de computo reducido.
- Inferencia y evaluacion en bits por byte (BPB) sobre el examen oficial de Paragolfo.
- Capacidad de mezcla de expertos: 66,3 millones de parametros activos sobre 715,4 millones totales por token.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (etiquetas think).
- No se documenta ventana de contexto ni longitud maxima de generacion.

## Casos de uso
- Estudio de ablaciones arquitectonicas: el modelo permite comparar directamente mHC de 4 streams frente a los saltos U-Net de alberti-v4 manteniendo datos, presupuesto de FLOPs y evaluacion, gracias a que ambos publican BPB por idioma y por corte.
- Analisis de dinamica de entrenamiento: los checkpoints ck_010 a ck_100 con EMA permiten trazar la curva de convergencia por idioma (ES, CA, GL, EU) sin reentrenar.
- Investigacion en modelos MoE de bajo coste: con 66,3 millones de parametros activos y 715,4 millones totales, sirve como referencia reproducible para experimentos de enrutamiento y presupuesto de computo en una sola GPU.
- Evaluacion comparativa multilingue iberica: util para medir BPB por idioma y detectar el desbalance entre castellano (0,8701) y euskera (1,0801) en regimen de datos limitado.
- Prototipado de generacion de texto en las cuatro lenguas con licencia permisiva Apache-2.0, adecuado para entornos de investigacion donde no se requiere calidad de produccion.
- Reproduccion de resultados: el codigo del modelo (`modeling_w7.py`), los tests y la auditoria de FLOPs estan publicados en el repositorio de experimentos, lo que permite replicar el entrenamiento y verificar las medidas.
- Docencia y formacion: ejemplo didactico de implementacion de un transformer MoE con codigo propio cargado via `trust_remote_code=True` y presupuesto acotado.

## Benchmarks y rendimiento
Los resultados publicados corresponden al examen oficial en bits por byte (BPB; mas bajo es mejor), con ponderado 0,4 x ES + 0,2 x (CA + GL + EU).

| Corte | ES | CA | GL | EU | Ponderado |
|---|---:|---:|---:|---:|---:|
| `ck_010` | 1,0642 | 1,1869 | 1,2414 | 1,3578 | 1,1829 |
| `ck_025` | 0,9575 | 1,0576 | 1,1153 | 1,2149 | 1,0606 |
| `ck_050` | 0,9091 | 0,9955 | 1,0524 | 1,1426 | 1,0017 |
| `ck_075` | 0,8844 | 0,9634 | 1,0207 | 1,1030 | 0,9712 |
| **`ck_100`** | **0,8701** | **0,9432** | **1,0017** | **1,0801** | **0,9530** |

Comparacion indicada por el autor frente a la base alberti-v4:

| Modelo | BPB ponderado | Diferencia |
|---|---:|---:|
| alberti-v4 | 0,9534 | referencia |
| unamuno-v2 (s101) | 0,9530 | -0,4 mBPB |

El autor senala que esos 0,4 mBPB estan dentro del ruido entre semillas y que las hiperconexiones mHC hacen el entrenamiento un 22 % mas lento. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia: no disponible de forma explicita. Con 715,4 millones de parametros totales y pesos en precision de entrenamiento (safetensors), la estimacion orientativa ronda los 1,5-3 GB en FP16/BF16, sin contar la sobrecarga del runtime; el autor no publica cifras de VRAM de inferencia.
- GPU de entrenamiento: una unica RTX 5090 de 32 GB, con 4,59 horas para 11.636 pasos y 2,9673 x 10^17 FLOPs.
- GPU recomendadas: el modelo cabe con holgura en cualquier GPU de consumo de gama media o alta (RTX 4090, RTX 5090, RTX 3090, etc.). No se publican pruebas en A100, H100 ni otras aceleradoras de datacenter.
- Capacidad en GPU de consumo: si, segun el propio entrenamiento realizado en RTX 5090 de 32 GB.
- Opciones de despliegue: transformadores de Hugging Face con `trust_remote_code=True` (el modelo incluye `modeling_w7.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ni se han publicado pesos GGUF.
- Latencia y throughput: no disponibles. El autor solo reporta el tiempo de entrenamiento y su comparacion relativa (22 % mas lento que alberti-v4 con mHC).

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | BPB ponderado | Licencia |
|---|---:|---:|---|---:|---|
| unamuno-v2 (s101) | 715.417.506 | 66.357.026 | no disponible | 0,9530 | Apache-2.0 |
| alberti-v4 | 715.417.506 (misma base) | 66.357.026 (misma base) | no disponible | 0,9534 | Apache-2.0 |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria (MoE multilingue iberico de presupuesto acotado) con cifras publicadas.

## Limitaciones y advertencias
- El propio autor descarta mejora medible frente a alberti-v4: la diferencia de 0,4 mBPB esta dentro del ruido entre semillas, y mHC penaliza el tiempo de entrenamiento un 22 %.
- Riesgo de alucinacion: no evaluado en la informacion disponible; se trata de un modelo de lenguaje causal entrenado con datos limitados (500.000 filas distintas).
- Desbalance entre idiomas: el BPB degrada de forma marcada en euskera (1,0801) y gallego (1,0017) frente a castellano (0,8701), lo que anticipa menor calidad relativa en esas lenguas.
- Longitud de contexto no documentada: las filas de entrenamiento son de 1.000 tokens, lo que sugiere ventanas cortas, pero el limite de contexto no se publica.
- Codigo propio obligatorio: el modelo requiere `trust_remote_code=True` para cargar `modeling_w7.py`; el autor recomienda revisar el codigo antes de ejecutarlo.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, siempre que se incluya el aviso de licencia y las licencias de las dependencias heredadas de alberti-v4.
- Ausencia de fases de alineacion documentadas (sin RLHF ni DPO), por lo que el comportamiento en tareas abiertas no esta calibrado.
- Uso en produccion: el modelo se publica como envio de clasificacion con fines de investigacion y comparativa; no hay benchmarks de tareas de generacion abierta, latencia ni throughput.
- Huella del repositorio: 17,2 GB, debido a la multiplicidad de checkpoints en safetensors; no es necesario descargar el conjunto completo para evaluar un unico corte.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/RHerAle/minigolfo-unamuno-v2-s101
- Proyecto Paragolfo: https://github.com/cervanteslabs/parametro-golfo
- PR de alberti-v4: https://github.com/cervanteslabs/parametro-golfo/pull/193
- PR #190 de mHC: https://github.com/cervanteslabs/parametro-golfo/pull/190
- Codigo, tests y ablacion de unamuno-v2: https://github.com/RHerAle/parametro-golfo/tree/97dc3e223b4c867fe746db3c06a2eecddbe38497/experimentos/unamuno-v2
