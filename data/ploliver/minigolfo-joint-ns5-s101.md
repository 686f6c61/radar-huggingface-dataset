# ploliver/minigolfo-joint-ns5-s101

## Resumen

`minigolfo-joint-ns5-s101` es un modelo de lenguaje causal entrenado desde cero por el usuario `ploliver` dentro del proyecto Parámetro Minigolfo, una iniciativa de modelos pequeños entrenados con un presupuesto de cómputo acotado (3 × 10¹⁷ FLOPs). Es un transformer de arquitectura MoE con 714.229.406 parámetros entrenables totales y 65.168.926 parámetros activos por token, con una ventana de contexto fija de 1.000 tokens y tokenizador `spanislm-16k-baseline`.

El experimento estudia si mantener un mínimo de dropout de 0,18 en la memoria léxica y en Engram al repetir datos reduce el BPB (bits por byte). Se entrenaron dos ramas desde el mismo estado en el paso 7.813 con la semilla 101, sobre las primeras 500.000 filas de `rubenfb23/parametro-golfo-train` más 264.992 filas repetidas (764.992.000 tokens objetivo en 11.953 pasos). La mejora reportada es de 0,366 mBPB sin interpolación ni frases y de 0,170 mBPB tras aplicar ambas técnicas, con intervalo de confianza del 95 % de 0,089 a 0,252 mBPB.

El modelo está orientado a las cuatro lenguas ibéricas del repositorio (español, catalán, gallego y euskera) y se distribuye en cinco cortes de checkpoint (`ck_010` a `ck_100`) en formato safetensors, con licencia Apache-2.0 y código propio (`modeling_joint_ns5.py`) que requiere `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE (NS-5), con memoria léxica, Engram y memoria de frases/reglas BPE (Baciyelmo v2); código propio en `modeling_joint_ns5.py` |
| Parametros totales | 714.229.406 entrenables (714.224.790 W7 + 4.616 compuerta `ng_*`); 1.851.408.231 elementos totales en safetensors del corte `ck_100`, incluyendo tablas y búferes no entrenables |
| Parametros activos | 65.168.926 por token (MoE-128×160 top-6 + experto compartido) |
| Longitud de contexto | 1.000 tokens (ventana fija) |
| Tipos de cuantizacion | No disponible (solo se documenta inferencia en FP32) |
| Idiomas soportados | Español (es), catalán (ca), gallego (gl), euskera (eu) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (dos ficheros por corte, con índice, `config.json` y tokenizador `spanislm-16k-baseline`) |

Otros datos técnicos relevantes del corte `ck_100`:

| Componente | Elementos |
|---|---:|
| Búferes persistentes W7 | 599.131 |
| Tablas de conteo `R` (órdenes 3 a 7) | 601.177.934 (no entrenables) |
| Búferes de frases y BPE (Baciyelmo v2) | 535.401.760 (no entrenables) |
| Total en safetensors | 1.851.408.231 |

## Arquitectura y entrenamiento

El modelo es un transformer causal con mezcla de expertos (MoE-128×160, top-6 más un experto compartido) que activa 65,17 M de parámetros por token sobre 714,23 M entrenables. Sobre la columna vertebral se integran varios mecanismos auxiliares: una memoria léxica, un módulo denominado Engram, una compuerta `ng_*` de 4.616 parámetros, tablas de conteo de n-gramas de órdenes 3 a 7 (`ng_ck/cb/cs/pk/pa`) y la memoria de frases y reglas BPE de Baciyelmo v2 (`br_index/edges/flags/bpe`). Las tablas y búferes no son entrenables y representan la mayor parte del tamaño del repositorio (34,5 GB).

El entrenamiento se realizó desde cero con la semilla 101 sobre las primeras 500.000 filas de `rubenfb23/parametro-golfo-train` más 264.992 filas repetidas, totalizando 764.992.000 tokens objetivo en 11.953 pasos. El cómputo declarado es de 299.122.244.374.226.370 FLOPs (máximo entre 6·N_act·D = 299,122e15 y la cuenta causal extendida con NS-5 de 289,077e15, más 2,143e9 operaciones de la interpolación 80/20 en `ck_100`), con un margen del 0,293 % por debajo de 3 × 10¹⁷. El hardware empleado fue 1 × NVIDIA H200 durante 2,2114 horas de GPU, con 96.092,6 tok/s y un pico de VRAM de 77,49 GB.

La innovación experimental es el mantenimiento de un mínimo de dropout de 0,18 en la memoria léxica y en Engram al repetir datos. Solo el corte `ck_100` aplica interpolación `0,80 · EMA_100 + 0,20 · EMA_075` en FP32 sobre los 714.224.790 pesos entrenables de W7, sin tocar los 4.616 pesos de `ng_*` ni las tablas. La calibración de prefijo está desactivada (`use_prefix_calibration=false`) porque no superó el umbral de cribado (+0,1515 mBPB frente a 0,20 mBPB). La evaluación se realiza con `eval_row_isolated=true`, evaluando cada fila por separado en FP32 sobre la ventana fija de 1.000 tokens.

## Capacidades

- Generación de texto causal en español, catalán, gallego y euskera, con ventana fija de 1.000 tokens.
- Modelado de lenguaje con memoria léxica, n-gramas (órdenes 3 a 7) y memoria de frases con reglas BPE (Baciyelmo v2), lo que favorece la coherencia local y la reutilización de fragmentos frecuentes.
- Razonamiento de alcance corto: el presupuesto de contexto (1.000 tokens) limita tareas de razonamiento encadenado largo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la ventana de 1.000 tokens y el tamaño del modelo lo hacen poco adecuado para flujos agénticos extensos.
- Capacidades multilingües: las cuatro lenguas ibéricas indicadas; no se declaran otros idiomas.
- Capacidades especiales: etiquetas think no mencionadas; visión y audio no disponibles.
- Evaluación reproducible con `lm_eval 0.4.13`, `transformers 4.57.6`, `prefix_token_id=1`, `dtype=float32`, `trust_remote_code=True` y sin `--limit`.

## Casos de uso

- Investigación sobre eficiencia de entrenamiento: el modelo es un caso reproducible (semilla, hashes por fichero en `SHA256SUMS.txt` y `manifest.json`, FLOPs declarados) para estudiar el efecto del dropout mínimo en memoria léxica y Engram al repetir datos, útil en líneas de trabajo sobre presupuestos de cómputo acotados.
- Evaluación comparativa de BPB en lenguas ibéricas: los cinco cortes oficiales (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`) permiten trazar curvas de aprendizaje por idioma con el examen v1.2-2026-12-28 sobre 600 documentos.
- Prototipado de modelos pequeños con MoE: la configuración MoE-128×160 top-6 con experto compartido sirve para experimentar con enrutado y parámetros activos reducidos (65,17 M) en entornos de investigación con una sola H200.
- Completado y modelado de texto en euskera, catalán y gallego: al estar entrenado sobre el dataset multilingüe de Parámetro Golfo, puede usarse para medir perplejidad y generar texto corto en lenguas con menos recursos, siempre dentro de la ventana de 1.000 tokens.
- Reproducción local y auditoría de código: el repositorio incluye `modeling_joint_ns5.py`, `LICENSE`, `NOTICE*`, `leaderboard/verificar.py` y tokenizador oficial, lo que facilita revisar el código antes de habilitar `trust_remote_code=True` en un entorno aislado.
- Investigación sobre memoria de frases y reglas BPE: el paquete Baciyelmo v2 (`fj-blanco/baciyelmo-v2@65001e7060dc4255c281f3dfadb1f6f6592c1c2c`) y las tablas de conteo n-grama pueden reutilizarse como referencia en estudios sobre cómo integrar conocimiento léxico explícito en transformers causales.
- Generación de texto con interpolación de pesos controlada: `ck_100` aplica una interpolación 80/20 en FP32 sobre W7, lo que permite estudiar el efecto de técnicas de EMA sobre el BPB final frente a las ramas sin interpolación.

## Benchmarks y rendimiento

Resultados del examen v1.2-2026-12-28 (600 documentos), medidos con `lm_eval 0.4.13`, `transformers 4.57.6`, `prefix_token_id=1`, `dtype=float32`, `trust_remote_code=True`, ventana de 1.000 tokens y sin `--limit`. Las métricas son BPB por idioma y BPB ponderado:

| Corte | Paso | ES | CA | GL | EU | BPB ponderado |
|---|---:|---:|---:|---:|---:|---:|
| `ck_010` | 1.195 | 1,055499 | 1,178202 | 1,230495 | 1,341508 | 1,172240 |
| `ck_025` | 2.988 | 0,946047 | 1,043970 | 1,100896 | 1,194106 | 1,046213 |
| `ck_050` | 5.976 | 0,897095 | 0,983152 | 1,039057 | 1,122484 | 0,987777 |
| `ck_075` | 8.964 | 0,872328 | 0,950267 | 1,006223 | 1,083738 | 0,956977 |
| `ck_100` | 11.953 | 0,858208 | 0,930352 | 0,986911 | 1,061140 | 0,938964 |

Datos adicionales de rendimiento:

| Metrica | Valor |
|---|---|
| THardware | 1 × NVIDIA H200 |
| Tiempo de GPU | 2,2114 h |
| Throughput de entrenamiento | 96.092,6 tok/s |
| Pico de VRAM en entrenamiento | 77,49 GB |
| FLOPs declarados | 299.122.244.374.226.370 (margen 0,293 % bajo 3 × 10¹⁷) |
| Mejora reportada por dropout mínimo | 0,366 mBPB sin interpolación ni frases; 0,170 mBPB tras ambas técnicas; IC 95 % [0,089; 0,252] mBPB |
| Variación entre semillas | No medida (queda pendiente) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: el pico de entrenamiento documentado es de 77,49 GB en una H200; el repo pesa 34,5 GB en safetensors, de los cuales 1.851.408.231 elementos corresponden al corte `ck_100`. No se documentan cuantizaciones (GGUF, 4-bit, 8-bit), por lo que la VRAM de inferencia cuantizada no está disponible.
- GPU recomendadas: NVIDIA H200 (única GPU documentada en entrenamiento). Para inferencia en FP32 sobre el corte `ck_100` es razonable esperar requisitos de decenas de GB, pero no se especifica una GPU mínima validada.
- Consumer GPU: no disponible. Con 1.851.408.231 elementos totales y FP32 como único dtype documentado, no cabe en GPUs de consumo con VRAM convencional (24 GB) sin cuantización, que no se ofrece.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `dtype=torch.float32` (único flujo documentado). Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput de inferencia: no disponibles. El throughput documentado (96.092,6 tok/s) corresponde a entrenamiento en H200, no a inferencia.

## Comparativa con modelos similares

No se han documentado comparativas con otros modelos en la información proporcionada. Los datos que permiten situar el modelo son internos al proyecto (cinco cortes del mismo modelo y ramas con y sin dropout mínimo/interpolación):

| Modelo / corte | Parametros entrenables | Activos | Contexto | BPB ponderado | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| `minigolfo-joint-ns5-s101` `ck_100` | 714.229.406 | 65.168.926 | 1.000 | 0,938964 | Apache-2.0 | Hugging Face (`ploliver/minigolfo-joint-ns5-s101`) |
| `minigolfo-joint-ns5-s101` `ck_075` | 714.229.406 | 65.168.926 | 1.000 | 0,956977 | Apache-2.0 | mismo repo, subcarpeta `ck_075` |
| `minigolfo-joint-ns5-s101` `ck_050` | 714.229.406 | 65.168.926 | 1.000 | 0,987777 | Apache-2.0 | mismo repo, subcarpeta `ck_050` |
| Modelos equivalentes de terceros | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Ventana de contexto fija de 1.000 tokens: inviable para documentos largos, conversaciones multi-turno extensas o tareas agénticas de múltiples pasos.
- `trust_remote_code=True` obligatorio: el modelo carga código propio (`modeling_joint_ns5.py`); la model card recomienda revisarlo antes de activarlo.
- Solo se documenta inferencia en FP32: no hay pesos cuantizados publicados, lo que limita el despliegue en hardware sin decenas de GB de VRAM.
- Tamaño del repositorio elevado (34,5 GB) por las tablas de conteo `R` (601.177.934 elementos) y los búferes de Baciyelmo v2 (535.401.760 elementos), no entrenables.
- Riesgo de alucinación: el modelo es un causal LM pequeño entrenado sobre 500.000 filas con repetición de 264.992 filas (764,99 M tokens objetivo); no se documentan evaluaciones de factualidad ni de seguimiento de instrucciones.
- Idiomas limitados a es, ca, gl, eu; el rendimiento en euskera es el más bajo de los cuatro (1,061140 BPB en `ck_100` frente a 0,858208 en español).
- Variación entre semillas sin medir: la model card indica explícitamente que queda por medir, y las mejoras de 0,366/0,170 mBPB se reportan con una única semilla (101) y un intervalo de confianza del 95 % de [0,089; 0,252] mBPB por remuestreo emparejado de documentos.
- Calibración de prefijo desactivada (`use_prefix_calibration=false`) por no superar el umbral de cribado (+0,1515 mBPB < 0,20 mBPB).
- Licencia Apache-2.0: permisiva para uso comercial, pero los avisos `NOTICE*` y las atribuciones a bases e ideas de otros usuarios (`#193`, `#212`, `#246`, `#251`, `#253`, `#264`, `#265`, `#267`, `#268`, `#273`, `#274`, `#275`, `#276`) deben conservarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ploliver/minigolfo-joint-ns5-s101
- Proyecto Parámetro Minigolfo (repositorio): https://github.com/cervanteslabs/parametro-golfo
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train (revisión `afaac338583a34e7437504a26f2bfb12f7424285`)
- Memoria de frases y reglas BPE Baciyelmo v2: https://huggingface.co/fj-blanco/baciyelmo-v2 (revisión `65001e7060dc4255c281f3dfadb1f6f6592c1c2c`)
- Tokenizador oficial: `spanislm-16k-baseline` (incluido en el repositorio, subcarpeta de cada corte)
- Ficheros de integridad: `SHA256SUMS.txt`, `manifest.json` y `leaderboard/verificar.py` en el repositorio
- Paper, blog, demo: no disponible
