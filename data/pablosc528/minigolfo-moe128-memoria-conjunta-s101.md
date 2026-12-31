# Pablosc528/minigolfo-moe128-memoria-conjunta-s101

## Resumen

`minigolfo-moe128-memoria-conjunta-s101` es un modelo de lenguaje en castellano (con catalán, gallego y euskera) publicado por Pablosc528 dentro del proyecto Parámetro MiniGolfo (`cervanteslabs/parametro-golfo`). Parte de la red `moe128-sobre-alberti-v4` de Neorichi (PR #212), que a su vez deriva de `alberti-v4` de Iznardo (PR #193), y se ha entrenado desde cero con la receta y semilla (101) del autor original.

La innovación principal es que la red aprende junto a una memoria de conteos exactos de n-gramas (órdenes 3 a 7) construida sobre las filas de entrenamiento ya vistas. La salida del modelo es una mezcla de la distribución de la red y las tablas de conteo, ponderada por una compuerta entrenable de 4.616 parámetros. La pérdida combina al 50 % la NLL de la mezcla y al 50 % la NLL de la red sola, para evitar que la red delegue su capacidad en la memoria.

Con 764.992.000 tokens de entrenamiento y 2,99 × 10¹⁷ FLOPs, el modelo alcanza un BPB ponderado de 0,9429 en el examen v1.2 (frente a 0,94848 de `moe128` y 0,94564 de `moe128-memoria`), lo que supone una mejora del 0,59 % respecto a la red base. El repositorio ocupa 25,1 GB en safetensors y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (moe128) con memoria externa de n-gramas y compuerta de mezcla |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card indica cargar en float32) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con buffers `ng_*` de tablas de conteo) |

## Arquitectura y entrenamiento

La red base es `moe128-sobre-alberti-v4` (PR #212) sobre `alberti-v4` (PR #193): una arquitectura Mixture of Experts con 128 expertos, entrenada desde cero con la semilla 101. Sobre esa red se añade un mecanismo de memoria conjunta: tablas de conteos exactos de n-gramas de órdenes 3 a 7 que se construyen a partir de las filas de entrenamiento que la red ya ha visto.

El entrenamiento se organiza en dos vueltas y tramos de 62.400 filas. En la primera vuelta cada tramo entrena con las tablas de las filas anteriores (el primer tramo va sin memoria). En la segunda vuelta cada tramo usa las tablas de todas las filas excepto las suyas. La distribución final se calcula como `p = p_red · (w0 + Σ w_c (1 − S_c/B_c)) + Σ w_c · A_c(v)/B_c`, que suma 1 por construcción y solo consulta `ids[..t]`. Una compuerta de 4.616 parámetros, entrenada junto con la red, pondera los rasgos de las tablas y el estado final normalizado de la red.

El cómputo total es de 2,99122 × 10¹⁷ FLOPs (6 · N_act · D, incluyendo compuerta y mezcla), con 764.992.000 tokens procesados y 264.992 filas repetidas, sobre 1 GPU B200 durante 1,06 h. El examen de evaluación no se emplea en el entrenamiento.

## Capacidades

- Generación de texto en castellano, catalán, gallego y euskera.
- Modelado de lenguaje con memoria explícita de n-gramas de órdenes 3 a 7, útil para capturar secuencias exactas vistas durante el entrenamiento.
- Mezcla ponderada y aprendida entre la distribución neuronal y las tablas de conteo, con `p_red` de respaldo.
- Carga mediante `trust_remote_code=True` y `dtype=float32`; el módulo `modeling_w7ngj.py` extiende `modeling_w7.py` con `ng_joint_addon.py`.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de investigación sobre memorización de n-gramas frente a memorización en pesos: el modelo permite comparar directamente `moe128` con y sin memoria conjunta usando los checkpoints ck_010 a ck_100 y el examen v1.2.
- Puntuación de perplejidad (BPB) en lenguas ibéricas: el checkpoint final reporta BPB por idioma (ES 0,8610, CA 0,9344, GL 0,9914, EU 1,0669), lo que lo hace adecuado como referencia en evaluaciones comparativas por idioma.
- Estudio de ablaciones de contexto de memoria: el código y los archivos `memoria.json` documentan qué filas entran en cada corte, lo que permite reproducir experimentos de memoria por tramos.
- Generación de texto asistida en aplicaciones para el ámbito lingüístico peninsular: el modelo cubre las cuatro lenguas oficiales del Estado con una única red y un único pipeline (aunque requiere código remoto y float32).
- Prototipado de mecanismos híbridos red + tabla: la compuerta de 4.616 parámetros y la fórmula de mezcla sirven como base experimental para otros grupos de investigación que quieran combinar modelos neuronales con memorias de conteos exactos.
- Auditoría de cómputo y receta de entrenamiento: el autor publicado cifras de FLOPs, tokens, filas repetidas y tiempo en B200, útil para calibrar estimaciones de coste de entrenamientos similares.

## Benchmarks y rendimiento

Resultados del examen v1.2 (BPB ponderado y por idioma) en los distintos cortes:

| Corte | Tablas (filas de entreno ya vistas) | BPB ponderado | ES | CA | GL | EU |
|---|---|---|---|---|---|---|
| ck_010 | 0–62.399 | 1,1764 | 1,0582 | 1,1814 | 1,2356 | 1,3485 |
| ck_025 | 0–187.199 | 1,0489 | 0,9477 | 1,0465 | 1,1030 | 1,1994 |
| ck_050 | 0–374.399 | 0,9903 | 0,8984 | 0,9855 | 1,0420 | 1,1275 |
| ck_075 | 0–499.999 | 0,9595 | 0,8741 | 0,9529 | 1,0085 | 1,0877 |
| ck_100 | 0–499.999 | 0,9429 | 0,8610 | 0,9344 | 0,9914 | 1,0669 |

Comparación con la línea base:

| Modelo | BPB ponderado | Diferencia vs moe128 |
|---|---|---|
| moe128 | 0,94848 | — |
| moe128-memoria (PR #246, memoria a posteriori) | 0,94564 | −0,29 % |
| minigolfo-moe128-memoria-conjunta-s101 (ck_100) | 0,94292 | −0,59 % |

Otros benchmarks (MMLU, HumanEval, GSM8K): no disponibles en la información proporcionada.

## Requisitos de hardware

- El repositorio ocupa 25,1 GB en safetensors, lo que sugiere un modelo grande en float32; la model card indica cargar en `dtype=float32`.
- La memoria exacta de VRAM para inferencia no está indicada; por el tamaño del repositorio, no cabe en GPU de consumo (RTX 4090 24 GB) en esa precisión.
- GPU recomendadas: el checkpoint se entrenó en 1 × B200. Alternativas de ese orden (H100 80 GB, B200) son las esperables para cargar el repositorio en float32.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el autor indica carga con `trust_remote_code=True` y `dtype=float32`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | BPB ponderado | Licencia | Notas |
|---|---|---|---|---|
| minigolfo-moe128-memoria-conjunta-s101 | MoE 128 + memoria n-gramas | 0,9429 | Apache-2.0 | Memoria conjunta durante el entrenamiento; checkpoint final ck_100 |
| moe128 (PR #212) | MoE 128 | 0,94848 | no disponible | Red base sin memoria |
| moe128-memoria (PR #246) | MoE 128 + memoria posterior | 0,94564 | no disponible | Memoria añadida a posteriori sobre los pesos de moe128 |
| alberti-v4 (PR #193) | Transformer | no disponible | no disponible | Base de la que deriva moe128 en PR #212 |

## Limitaciones y advertencias

- El modelo requiere cargar con `trust_remote_code=True`, lo que implica ejecutar código Python del repositorio (`modeling_w7ngj.py` y `ng_joint_addon.py`).
- La inferencia debe hacerse en `dtype=float32` según la model card; no se han publicado recetas de cuantización.
- El tokenizador y la validación de la ventana de contexto no están documentados (longitud de contexto no disponible).
- El repositorio pesa 25,1 GB y los archivos safetensors incluyen las tablas de conteo `ng_*`; para producción hay que tener en cuenta ese tamaño adicional.
- La memoria se basa en conteos de n-gramas de filas de entrenamiento ya vistas; no forma parte de la red en sí y el comportamiento fuera de distribución depende del corte de memoria seleccionado.
- Sesgos conocidos y riesgo de alucinación: no disponibles.
- La licencia Apache-2.0 se acompaña de un archivo `NOTICE` que hay que revisar antes de uso comercial.
- Los resultados reportados son BPB en un examen propio del autor (v1.2); no se han publicado MMLU, HumanEval, GSM8K ni evaluaciones externas.

## Enlaces

- Hugging Face: https://huggingface.co/Pablosc528/minigolfo-moe128-memoria-conjunta-s101
- Repositorio de código: https://github.com/pablosanchezcontento-afk/parametro-golfo (rama `moe128-memoria-conjunta`, carpeta `experimentos/moe128-memoria-conjunta`)
- Referencia base: `cervanteslabs/parametro-golfo`
- PR #193 (alberti-v4 de Iznardo), PR #212 (moe128-sobre-alberti-v4 de Neorichi) y PR #246 (moe128-memoria): mencionados en la model card del autor.
