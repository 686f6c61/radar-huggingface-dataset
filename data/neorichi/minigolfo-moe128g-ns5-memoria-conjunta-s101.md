# neorichi/minigolfo-moe128g-ns5-memoria-conjunta-s101

## Resumen

minigolfo-moe128g-ns5-memoria-conjunta-s101 es un checkpoint de un modelo de lenguaje enmarcado en la iniciativa Parámetro Minigolfo de cervanteslabs, desarrollado por el autor neorichi. Se trata de un transformer con mezcla de expertos (MoE) de 128 expertos, entrenado desde cero sobre datos en espanol, catalan, gallego y euskera, que incorpora un mecanismo poco habitual: una memoria de conteos exactos de n-gramas (ordenes 3 a 7) mezclada con la salida de la red mediante una compuerta de 4.616 parametros entrenada de forma conjunta.

El modelo deriva de la receta moe128-memoria-conjunta (PR #267) y aplica como unico cambio un esquema Newton-Schulz de 5 iteraciones (4 mas 1 de pulido) en los expertos 3D, en lugar de las 3 iteraciones de la variante base. El entrenamiento consume 764.992.000 tokens, con un computo estimado de 2,99122e17 FLOPs segun la formula 6·N_act·D. Es relevante para la investigacion en modelos pequenos de lenguas ibericas, ya que combina una arquitectura MoE con memoria n-grama y publica metricas de bits por byte (BPB) por corte de computo en las cuatro lenguas, con mejoras consistentes frente a la PR #267.

El repositorio ocupa 25,1 GB e incluye cinco cortes de computo (ck_010, ck_025, ck_050, ck_075 y ck_100), cada uno con su propia tabla de conteos n-grama y codigo de modelado propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 128 expertos, con modulo de memoria de conteos exactos de n-gramas (ordenes 3 a 7) y compuerta de mezcla |
| Parametros totales | no disponible |
| Parametros activos | 65.168.926 (usado en el calculo de computo 6·N_act·D) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints publicados en FP32) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP32; EMA en ck_100), con tokenizador spanislm-16k-baseline y codigo modeling_w7ngj.py |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de 128 expertos entrenada desde cero sobre alberti-v4, con la receta moe128-memoria-conjunta publicada en la PR #267 de Parámetro Minigolfo. La innovacion principal es un modulo de memoria de conteos exactos de n-gramas de ordenes 3 a 7 construido sobre las filas ya vistas; esta memoria se mezcla con la salida de la red a traves de una compuerta de 4.616 parametros (`ng_g1`, `ng_g2`, `ng_gh`) que se entrena simultaneamente con la red. La funcion de perdida es 0,5·mezcla + 0,5·red sola. Los conteos se almacenan como bueffers enteros con prefijo `ng_*` en `model.safetensors`.

La unica diferencia respecto a la PR #267 es el cambio de la PR #251 (moe128g-ns5): Newton-Schulz de 5 iteraciones (4 mas 1 de pulido) en los expertos 3D en lugar de 3. El entrenamiento utiliza 764.992.000 tokens, con 500.000 filas distintas en orden y 264.992 repetidas, y un computo de 2,99122e17 FLOPs (2,89077e17 en la cuenta extendida). Los datos de examen no se emplean. La tabla de conteos crece por corte: filas 0-62.399 en ck_010, 0-187.199 en ck_025, 0-374.399 en ck_050 y 500.000 filas en ck_075 y ck_100. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en espanol, catalan, gallego y euskera, con tokenizador spanislm-16k-baseline.
- Modelado de lenguaje de lingue ibericas evaluado en tareas de bits por byte (`spanislm_bpb_heldout`).
- Mezcla de salida neuronal con memoria de conteos exactos de n-gramas de ordenes 3 a 7, que aporta predicciones de n-gramas locales.
- Publicacion por cortes de computo (ck_010, ck_025, ck_050, ck_075, ck_100) para analizar el escalado del entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito o capacidades especiales (vision, audio): no disponible.

## Casos de uso

- Investigacion en modelado de lenguas ibericas de bajos recursos: permita medir BPB en es, ca, gl y eu con un modelo de 65,2 M de parametros activos y comparar la contribucion de la memoria n-grama frente a la red sola.
- Estudio de mecanismos de memoria no parametrizada: la compuerta de 4.616 parametros que mezcla conteos de n-gramas con la red es un punto de partida para experimentos de hibridacion entre tablas de conteos y parametros, con la tabla de conversiones documentada en `memoria.json`.
- Reproduccion de experimentos: las instrucciones y comandos `lm_eval` permiten reproducir las metricas BPB por corte en condiciones identicas (FP32, `prefix_token_id=1`, lote 8).
- Evaluacion del efecto de Newton-Schulz en MoE 3D: el modelo sirve como control frente a la PR #267 con 3 iteraciones y 5 iteraciones, con la misma semilla 101 y mismos datos.
- Completado de texto y puntuacion de candido en corpus ibericos: con la memoria n-grama, el modelo puede utilizarse para estimar probabilidades de secuencias cortas en las cuatro lenguas.
- Docencia y formacion: el tamano reducido (65,2 M de parametros activos) y los cinco cortes permiten explicar el entrenamiento de redes MoE de forma progresiva sin grandes recursos.

## Benchmarks y rendimiento

BPB del examen v1.2 (lm-eval 0.4.13, FP32, `prefix_token_id=1`, lote 8):

| Corte | ES | CA | GL | EU | Ponderado | PR #267 | Delta (mBPB) | Mejora en las 4 lenguas |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| ck_010 | 1,0578 | 1,1812 | 1,2347 | 1,3478 | 1,1758 | 1,17636 | -0,5 | si |
| ck_025 | 0,9463 | 1,0455 | 1,1020 | 1,1974 | 1,0475 | 1,04886 | -1,3 | si |
| ck_050 | 0,8974 | 0,9840 | 1,0408 | 1,1260 | 0,9891 | 0,99033 | -1,2 | si |
| ck_075 | 0,8729 | 0,9513 | 1,0070 | 1,0866 | 0,9581 | 0,95946 | -1,3 | si |
| ck_100 | 0,8600 | 0,9326 | 0,9898 | 1,0655 | **0,9416** | 0,94292 | -1,4 | si |

ck_100 = 0,941551 (ES 0,859954, CA 0,932607, GL 0,989757, EU 1,065484). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tarea en la informacion disponible. Las comprobaciones de la PR #267 (`comprueba_ngj.py`) y la prueba de la PR #149 pasan en ck_100.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: no disponible de forma explicita; el repositorio completo ocupa 25,1 GB repartido en cinco cortes, con un peso por corte considerablemente menor.
- GPU recomendadas concretas: no disponible (no se indican A100, H100, RTX 4090 ni otras).
- Compatibilidad con GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True` y ejecucion de evaluacion con lm-eval 0.4.13. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPB ponderado (ck_100 / equivalente) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minigolfo-moe128g-ns5-memoria-conjunta-s101 | 65,2 M activos (no se indica total) | no disponible | 0,9416 | Apache-2.0 | Hugging Face (repo 25,1 GB, 0 descargas) |
| minigolfo-moe128g-ns5-s101 | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Pablosc528/minigolfo-moe128-memoria-conjunta-s101 (PR #267) | no disponible | no disponible | 0,94292 | Apache-2.0 | Hugging Face |

No se dispone de datos de modelos comparables fuera de la iniciativa Parámetro Minigolfo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el modelo se entrena sobre corpus de cuatro lenguas ibericas sin que se detalle su composicion ni filtrado.
- Riesgo de alucinacion: no cuantificado; el modelo se evalua unicamente con BPB y no con tareas generativas o de fidelidad.
- Limitaciones de contexto: no se indica la ventana de contexto; el tokenizador oficial es spanislm-16k-baseline.
- Licencia: Apache-2.0, sin restricciones adicionales conocidas para uso comercial; las tablas y el codigo derivan de contribuciones tambien Apache-2.0.
- Requiere `trust_remote_code=True` y el codigo `modeling_w7ngj.py` de la PR #267; no es cargable con `transformers` estandar sin ese codigo.
- Checkpoints publicados en FP32 (EMA en ck_100); no se ofrecen versiones cuantizadas.
- El modelo es una instantanea de investigacion con 0 descargas y 0 likes; no se han verificado pipelines de produccion ni pruebas de robustez.
- El calculo de computo depende de 65.168.926 parametros activos declarados por el autor; los parametros totales no se publican.

## Enlaces

- Hugging Face: https://huggingface.co/neorichi/minigolfo-moe128g-ns5-memoria-conjunta-s101
- Receta base moe128-memoria-conjunta (PR #267): https://github.com/cervanteslabs/parametro-golfo/pull/267
- PR #251 (moe128g-ns5): https://huggingface.co/neorichi/minigolfo-moe128g-ns5-s101
- Tablas de referencia PR #267: https://huggingface.co/Pablosc528/minigolfo-moe128-memoria-conjunta-s101 (revision `b5e2094`)
- Codigo del experimento: https://github.com/Neorichi/parametro-golfo/tree/77cc7275608b443e018fab69db3aa5880618a6d5/experimentos/moe128g-ns5-memoria-conjunta
- Derivacion pablosanchezcontento-afk: https://github.com/pablosanchezcontento-afk/parametro-golfo/tree/c3fd58b42604005d4b19198d71dbe009dbf0238c/experimentos/moe128-memoria-conjunta
- Base alberti-v4: https://github.com/Iznardo/parametro-golfo/tree/f2c477a5346bbe77d010d7d870e1c80c0052278c/experimentos/alberti-v4
- Iniciativa Parámetro GOLFO (cervanteslabs): https://github.com/cervanteslabs/parametro-golfo
