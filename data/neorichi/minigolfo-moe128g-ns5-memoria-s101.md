# neorichi/minigolfo-moe128g-ns5-memoria-s101

## Resumen

minigolfo-moe128g-ns5-memoria-s101 es un checkpoint de un envio a la competicion Parámetro Minigolfo, desarrollado por el usuario neorichi sobre el repositorio cervanteslabs/parametro-golfo. Combina dos piezas ya publicadas: una red de tipo MoE denominada moe128g-ns5 (derivada a su vez de alberti-v4) y un mecanismo de memoria de n-gramas que mezcla conteos exactos de ordenes 3 a 7 con la salida de la red mediante una compuerta de 4.744 parametros. El objetivo es mejorar la modelizacion del lenguaje en lenguas ibericas (castellano, catalan, gallego y euskera) sin reentrenar la red.

El modelo se distribuye en cinco carpetas correspondientes a distintos cortes de computo (ck_010, ck_025, ck_050, ck_075 y ck_100), cada una con su propio codigo de modelado (modeling_w7ng.py) y el tokenizador spanislm-16k-baseline. Los pesos se almacenan en FP32 en safetensors, junto con las tablas de conteo como buffers enteros y los parametros de la compuerta. La licencia es Apache-2.0 y el repositorio ocupa 25,1 GB.

Su relevancia radica en que demuestra una via de mejora de modelos de lenguaje pequenos y multilingues mediante memoria no parametrica de n-gramas, con un coste computacional adicional minimo (1,46e13 FLOPs para el ajuste de la compuerta frente a 2,99e17 FLOPs de la red) y una ganancia medible en BPB en las cuatro lenguas evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (red moe128g-ns5, derivada de alberti-v4) con modulo de memoria de n-gramas y compuerta |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE; la compuerta de memoria anade 4.744 parametros) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP32), con buffers enteros ng_* y compuerta ng_g1, ng_g2, ng_gh |

## Arquitectura y entrenamiento

La red base es moe128g-ns5, un modelo de mezcla de expertos derivado de alberti-v4 (Iznardo/parametro-golfo, Apache-2.0), cuyos pesos se mantienen sin cambios respecto a la PR #251. Sobre esa red se anade un modulo de memoria que almacena conteos exactos de n-gramas de ordenes 3 a 7 calculados sobre las filas de entrenamiento vistas por cada corte. La salida de la red y la distribucion de n-gramas se combinan mediante una compuerta de 4.744 parametros, ajustada con 2.050 filas de ajuste que son filas de entrenamiento ya vistas y excluidas de las tablas de conteo.

El computo total declarado es de 2,99411e17 FLOPs: 2,99101e17 de la red, 2,95541e14 de las pasadas sin gradiente sobre las filas de ajuste y 1,45878e13 del ajuste de la compuerta. Las tablas de n-gramas solo emplean operaciones enteras. Se declaran 767.042.000 tokens como repetidos. El codigo de modelado (modeling_w7ng.py) concatena el modeling_w7.py de la red con el codigo de la memoria, y requiere cargarse con trust_remote_code=True. Las tablas de cada corte son identicas byte a byte a las de la PR #246 (Pablosc528/minigolfo-moe128-memoria-s101, revision e735b77), ya que dependen unicamente de las filas de entrenamiento.

## Capacidades

- Generacion de texto y modelizacion del lenguaje en castellano, catalan, gallego y euskera.
- Modelado de n-gramas exactos (ordenes 3 a 7) integrado en la prediccion, lo que refuerza la coherencia local en secuencias frecuentes.
- Evaluacion mediante perplejidad/BPB con el tokenizador oficial spanislm-16k-baseline.
- Soporte de multiples cortes de computo (ck_010 a ck_100) para analizar el efecto del entrenamiento y del ajuste de la compuerta.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Evaluacion comparativa de modelos de lenguaje en lenguas ibericas: el modelo permite medir BPB en es, ca, gl y eu con la tarea spanislm_bpb_heldout, sirviendo como referencia reproducible para experimentos de modelizacion en estas lenguas.
- Investigacion sobre memoria no parametrica en LLM: el modulo de n-gramas con compuerta de 4.744 parametros es un caso de estudio concreto para analizar como la memoria exacta de n-gramas complementa a una red neuronal sin reentrenarla.
- Desarrollo de modelos pequenos para entornos con recursos limitados: al partir de una red de tipo MoE y anadir memoria con coste computacional minimo, es adecuado para experimentos academicos con presupuesto de computo reducido.
- Generacion de texto asistida en catalan, gallego y euskera: las cuatro lenguas estan cubiertas en el entrenamiento y evaluacion, por lo que el modelo puede emplearse en tareas de continuacion y puntuacion de texto en estos idiomas.
- Analisis de la contribucion de la memoria por corte: las cinco carpetas permiten estudiar la evolucion del BPB con el computo y aislar el efecto de la compuerta frente a la red sin memoria (comparativa incluida en la model card).
- Reproduccion de experimentos de la competicion Parámetro Minigolfo: los scripts y recetas son copias exactas de las PR #246 y #251, lo que facilita replicar y auditar los resultados en un entorno de investigacion.

## Benchmarks y rendimiento

BPB del examen v1.2 (lm-eval 0.4.13, FP32, prefix_token_id=1):

| Corte | ES | CA | GL | EU | Ponderado | Sin memoria |
|---|---:|---:|---:|---:|---:|---:|
| ck_010 | 1,0579 | 1,1827 | 1,2365 | 1,3488 | 1,1768 | 1,1797 |
| ck_025 | 0,9475 | 1,0465 | 1,1028 | 1,1995 | 1,0488 | 1,0521 |
| ck_050 | 0,8980 | 0,9848 | 1,0420 | 1,1268 | 0,9899 | 0,9944 |
| ck_075 | 0,8747 | 0,9531 | 1,0095 | 1,0887 | 0,9602 | 0,9641 |
| ck_100 | 0,8619 | 0,9345 | 0,9916 | 1,0672 | 0,9434 | 0,9462 |

La ganancia de la memoria frente a la red sin memoria es consistente en todos los cortes, con una mejora ponderada de 0,0028 BPB en ck_100 (0,9462 a 0,9434). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 25,1 GB en total, repartido en cinco carpetas con pesos FP32, por lo que cada corte individual requiere previsiblemente varios GB de VRAM en FP32.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; los pesos en FP32 y el requisito de trust_remote_code=True dificultan una estimacion sin datos de tamano por corte.
- Opciones de despliegue: carga mediante Hugging Face con trust_remote_code=True y dtype float32; evaluacion con lm_eval (comando documentado en la model card). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPB ponderado (es/ca/gl/eu) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minigolfo-moe128g-ns5-memoria-s101 (ck_100) | no disponible (MoE + compuerta de 4.744) | no disponible | 0,9434 | Apache-2.0 | Hugging Face (neorichi) |
| minigolfo-moe128g-ns5-s101 (red sin memoria) | no disponible | no disponible | 0,9462 | Apache-2.0 | Hugging Face (neorichi) |
| minigolfo-moe128-memoria-s101 (PR #246) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (Pablosc528) |

La comparativa se limita a los modelos de la misma familia presentes en la informacion proporcionada; no se dispone de datos de modelos externos comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo se entrena con filas de un corpus no detallado en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un modelo de modelizacion del lenguaje sin ajuste instructivo documentado, no se recomienda su uso directo como asistente conversacional.
- Limitaciones de contexto e idioma: solo se declaran es, ca, gl y eu; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el codigo requiere trust_remote_code=True, lo que implica ejecutar codigo del repositorio y debe auditarse antes de desplegar en produccion.
- Caveats para produccion: los pesos estan en FP32 y el repositorio pesa 25,1 GB; las tablas de n-gramas son buffers enteros que dependen de las filas de entrenamiento y deben cargarse junto con los pesos. No hay pipeline declarado ni datos de latencia.

## Enlaces

- Hugging Face: https://huggingface.co/neorichi/minigolfo-moe128g-ns5-memoria-s101
- Red base (moe128g-ns5): https://huggingface.co/neorichi/minigolfo-moe128g-ns5-s101
- Repositorio de la competicion: https://github.com/cervanteslabs/parametro-golfo
- PR de la memoria (#246): https://github.com/cervanteslabs/parametro-golfo/pull/246
- Codigo del envio: https://github.com/Neorichi/parametro-golfo/tree/6504bb7bf5acb03fb6b56a3034adf439470ed3aa/experimentos/moe128g-ns5-memoria
- Codigo original de la memoria: https://github.com/pablosanchezcontento-afk/parametro-golfo/tree/470b76d5b4dd680d07c7fe70141c25b0c4a49f0d/experimentos/moe128-memoria
- Red alberti-v4: https://github.com/Iznardo/parametro-golfo/tree/f2c477a5346bbe77d010d7d870e1c80c0052278c/experimentos/alberti-v4
- Checkpoint de referencia de la PR #246: https://huggingface.co/Pablosc528/minigolfo-moe128-memoria-s101
