# neorichi/minigolfo-moe128g-ns5-memoria-conjunta-interp-s101

## Resumen

minigolfo-moe128g-ns5-memoria-conjunta-interp-s101 es un checkpoint experimental de un modelo de lenguaje en espanol (y otras lenguas peninsulares) publicado por el usuario neorichi en Hugging Face. Se trata de un envio al proyecto Parámetro Minigolfo de Cervantes Labs, un marco cooperativo de entrenamiento de modelos pequenos desde cero orientado a lenguas ibericas. El modelo parte de la receta moe128-memoria-conjunta (mezcla de expertos con una memoria de conteos exactos de n-gramas) y aNa de un ajuste en el optimizador: Newton-Schulz de 5 iteraciones en lugar de 3.

Lo diferencial de este repositorio es la interpolacion del ultimo corte: los parametros entrenables de ck_100 se calculan como 0,8·W(ck_100) + 0,2·W(ck_075), una receta fijada antes de evaluar y que reduce el BPB ponderado del examen de 0,94292 a 0,94030 con mejoras en las cuatro lenguas evaluadas (es, ca, gl, eu). El modelo es un MoE de 128 expertos sobre la base alberti-v4, con 65,2 M de parametros activos, entrenado con 764.992.000 tokens y una ventana de contexto acotada por el tokenizador spanislm-16k-baseline.

Su relevancia es metodologica: documenta de forma reproducible como pequeñas intervenciones en el entrenamiento (Newton-Schulz mas profundo, interpolacion de cortes por EMA, memoria de n-gramas con compuerta entrenable) producen mejoras medibles en lenguas de bajos recursos, todo con licencia Apache-2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de 128 expertos sobre base alberti-v4, con memoria de conteos exactos de n-gramas (ordenes 3 a 7) integrada por compuerta |
| Parametros totales | no disponible (65.168.926 parametros activos) |
| Parametros activos | 65.168.926 |
| Longitud de contexto | no disponible (tokenizador spanislm-16k-baseline, vocabulario de 16k) |
| Tipos de cuantizacion | no disponible oficial; los pesos se publican en FP32 |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP32) + búferes enteros para la memoria, `modeling_w7ngj.py` con `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (128 expertos) construido sobre la base alberti-v4, con 65.168.926 parametros activos. Sobre esa red se anade una memoria de conteos exactos de n-gramas de ordenes 3 a 7 calculada sobre las filas ya vistas, mezclada con la salida de la red mediante una compuerta de 4.616 parametros (`ng_g1`, `ng_g2`, `ng_gh`) que se entrena de forma conjunta. La funcion de perdida es 0,5·mezcla + 0,5·red sola. Las tablas de conteos se almacenan como búferes enteros (`ng_*`) y crecen por corte: filas 0–62.399 en ck_010, hasta las 500.000 filas en ck_075 y ck_100.

El entrenamiento usa 764.992.000 tokens (500.000 filas distintas en orden y 264.992 repetidas) con semilla 101. El computo se estima en 6·N_act·D = 6 × 65.168.926 × 764.992.000 = 2,99122e17 FLOPs (cuenta extendida: 2,89077e17). La unica modificacion respecto a moe128-memoria-conjunta (PR #267) es el uso de Newton-Schulz de 5 iteraciones (4 + 1 de pulido) en los expertos 3D en lugar de 3 (PR #251). Sobre ese resultado se aplica la interpolacion 0,8/0,2 entre las EMA de ck_100 y ck_075 en los parametros entrenables; los búferes (tablas de n-gramas, sesgos del router y tablas morfologicas) se copian de ck_100. La interpolacion no entrena nada: unas 2,1e9 FLOPs, despreciables.

## Capacidades

- Generacion de texto autoregresiva en espanol, catalan, gallego y euskera, con evaluacion especifica por lengua mediante BPB.
- Modelado de lenguaje de baja perplejidad gracias a la memoria de n-gramas de ordenes 3 a 7, especialmente efectiva en regimenes de pocos datos.
- Mejora demostrada en las cuatro lenguas en los cinco cortes respecto a la receta base PR #267.
- Carga directa con la libreria `transformers` usando `trust_remote_code=True` y el tokenizador oficial `spanislm-16k-baseline`.
- Soporte de evaluacion con `lm-eval` 0.4.13 (tarea `spanislm_bpb_heldout`, lote 8, FP32, `prefix_token_id=1`).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion en modelado de lenguas ibericas: el repositorio permite reproducir la receta y comparar cortes (ck_010 a ck_100) para estudiar el efecto de la interpolacion de EMA y de la memoria de n-gramas en metricas de BPB.
- Evaluacion de lenguas de bajos recursos: sirve para establecer lineas base para espanol, catalan, gallego y euskera en tareas de modelado de lenguaje con `lm_eval`.
- Modelos de lenguaje para autocompletado o completado de texto en aplicaciones locales en euskera o gallego, donde no existen alternativas open source ajustadas y de licencia permisiva.
- Experimentos de destilacion o inicializacion: al publicar cinco cortes de computo con búferes commensurables, se puede reiniciar el entrenamiento desde un checkpoint intermedio y ajustar a dominios especificos.
- Estudio del efecto de optimizadores (Newton-Schulz 3 vs 5) en MoE de 128 expertos con 65 M de parametros activos: entorno controlado para reproducir resultados de la PR #251 frente a la #267.
- Validacion de pipelines de evaluacion: el repo publica `interpolacion.json` con SHA-256 de los cortes de partida y del resultado, util para auditoria de integridad en pipelines de ML.

## Benchmarks y rendimiento

BPB del examen v1.2 (lm-eval 0.4.13, FP32, `prefix_token_id=1`, lote 8):

| Corte | ES | CA | GL | EU | Ponderado | PR #267 | Δ (mBPB) | Mejora en las 4 lenguas |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| ck_010 | 1,0578 | 1,1812 | 1,2347 | 1,3478 | 1,1758 | 1,17636 | −0,5 | si |
| ck_025 | 0,9463 | 1,0455 | 1,1020 | 1,1974 | 1,0475 | 1,04886 | −1,3 | si |
| ck_050 | 0,8974 | 0,9840 | 1,0408 | 1,1260 | 0,9891 | 0,99033 | −1,2 | si |
| ck_075 | 0,8729 | 0,9513 | 1,0070 | 1,0866 | 0,9581 | 0,95946 | −1,3 | si |
| ck_100 (sin interpolar) | 0,8600 | 0,9326 | 0,9898 | 1,0655 | 0,9416 | 0,94292 | −1,4 | si |
| **ck_100 interpolado (este repo)** | 0,8589 | 0,9314 | 0,9882 | 1,0641 | **0,9403** | 0,94292 | −2,6 | si |

Valores exactos de ck_100 interpolado: ES 0,858868; CA 0,931441; GL 0,988202; EU 1,064102; ponderado 0,940296. Supone una mejora de −1,25 mBPB respecto a ck_100 sin interpolar. Las comprobaciones de la PR #267 (`comprueba_ngj.py`) y la prueba de la PR #149 pasan en el corte interpolado.

## Requisitos de hardware

- VRAM estimada: los pesos se publican en FP32, aprox. 25,1 GB de repositorio completo; un solo corte ocupa una fraccion del total (no disponible el desglose exacto por corte). En FP32 el modelo activo de 65 M de parametros requiere una GPU con al menos 4–8 GB de memoria para inferencia con lote pequeno, aunque el repositorio completo (tablas de n-gramas incluidas) ocupa mas.
- GPU recomendadas: segun el desglose de parametros, compatible con GPUs consumer como RTX 3060 (12 GB) o RTX 4090 (24 GB) en FP32; para el modelo completo con tablas, se recomienda una GPU con 24 GB o mas (RTX 4090, A40, A100 40 GB).
- Cabe en GPU consumer: si, en tarjetas con 12 GB o superiores, siempre que se cargue un corte concreto y no el repositorio completo.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (unica via documentada en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles. La evaluacion se hace en FP32, lote 8, con `lm-lav` 0.4.13.

## Comparativa con modelos similares

| Modelo | Parametros activos | Contexto | Evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minigolfo-moe128g-ns5-memoria-conjunta-interp-s101 | 65,2 M | no disponible | BPB ponderado 0,9403 en 4 lenguas | Apache-2.0 | Hugging Face (este repo) |
| minigolfo-moe128g-ns5-s101 (neorichi) | 65,2 M | no disponible | Receta base PR #251 | Apache-2.0 | Hugging Face |
| Pablosc528/minigolfo-moe128-memoria-conjunta-s101 | 65,2 M | no disponible | BPB ponderado 0,94292 | Apache-2.0 | Hugging Face |
| neorichi/minigolfo-moe128g-ns5-memoria-conjunta-s101 | 65,2 M | no disponible | Sin interpolar, BPB ponderado 0,9416 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de robustez frente a alucinacion, solo BPB. El modelo se entrena desde cero con 765 M de tokens, un volumen bajo para generacion abierta.
- Sesgos: el dataset de entrenamiento no se detalla en la informacion disponible; no se reportan evaluaciones de sesgo ni de toxicidad.
- Cobertura idiomatica: solo espanol, catalan, gallego y euskera; el euskera presenta los peores resultados (BPB 1,0641 en ck_100). No se documenta soporte multilingue fuera de estas lenguas.
- Contexto: no se especifica la longitud maxima de contexto. El tokenizador es `spanislm-16k-baseline`, con 16k entradas.
- Licencia: Apache-2.0 permite uso comercial, pero el codigo de modelado (`modeling_w7ngj.py`) requiere `trust_remote_code=True` y debe auditase antes de llevarse a produccion.
- Repo robusto pero pesado: 25,1 GB totales en el repositorio completo; no se recomienda descargar todo el repo si solo se necesita un corte.
- Modelo de investigacion sin publicacion revisada por pares; el rendimiento en tareas generativas (no solo modelado de lenguaje) no esta documentado.
- Almacenamiento: los búferes de memoria (`ng_*`) son enteros y crecen con el corte; su carga en memoria debe contemplarse en el presupuesto de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/neorichi/minigolfo-moe128g-ns5-memoria-conjunta-interp-s101
- Repo de origen (sin interpolar): https://huggingface.co/neorichi/minigolfo-moe128g-ns5-memoria-conjunta-s101
- Corte base de memoria conjunta: https://huggingface.co/Pablosc528/minigolfo-moe128-memoria-conjunta-s101
- Repo con NS5: https://huggingface.co/neorichi/minigolfo-moe128g-ns5-s101
- Proyecto Parámetro Golfo: https://github.com/cervanteslabs/parametro-golfo
- PR #267 (receta moe128-memoria-conjunta): https://github.com/cervanteslabs/parametro-golfo/pull/267
- PR #251 (moe128g-ns5): https://github.com/cervanteslabs/parametro-golfo/pull/251
- PR #253/#254 (interpolacion de cortes, Baciyelmo): https://github.com/cervanteslabs/parametro-golfo/pull/253
- PR #273/#274 (receta 0,8/0,2, apilado-ns5): https://github.com/cervanteslabs/parametro-golfo/pull/273
- PR #149 (prueba de regresion): https://github.com/cervanteslabs/parametro-golfo/pull/149
- Codigo de este experimento: https://github.com/Neorichi/parametro-golfo/tree/77cc7275608b443e018fab69db3aa5880618a6d5/experimentos/moe128g-ns5-memoria-conjunta
- Codigo base moe128-memoria-conjunta: https://github.com/pablosanchezcontento-afk/parametro-golfo/tree/c3fd58b42604005d4b19198d71dbe009dbf0238c/experimentos/moe128-memoria-conjunta
- Base alberti-v4: https://github.com/Iznardo/parametro-golfo/tree/f2c477a5346bbe77d010d7d870e1c80c0052278c/experimentos/alberti-v4
