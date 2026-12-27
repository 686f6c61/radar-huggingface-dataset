# stdlogits/tga-algzoo

## Resumen

`stdlogits/tga-algzoo` es un repositorio de modelos de investigación publicado por el usuario stdlogits (20 de diciembre de 2026) que contiene gemelos de arquitectura *width-matched* de los 116 modelos del AlgZoo de ARC (Alignment Research Center), un conjunto de redes recurrentes y transformers diminutos entrenados sobre tareas algorítmicas sintéticas: `2nd_argmax`, `argmedian`, `median` y `longest_cycle`. Los gemelos reproducen la anchura de cada modelo original (`d_model = h`, `mlp_dim = 2h`) pero sustituyen la arquitectura original por dos diseños propios: Bilinear Triply Gated Attention (bTGA) e Hybrid, que combina un `bGDN` (Gated DeltaNet con eigenganancia negativa) en la capa 0 con bTGA causal sin codificación posicional en la capa 1.

El objetivo no es el rendimiento en tareas de lenguaje natural, sino servir como objeto de estudio para interpretabilidad mecanística y *estimation*: todos los pesos se publican junto con desensamblados legibles (`model.etaoin` y `simplified.etaoin`) y circuitos a nivel de unidad (`circuit.json`, `circuit.png`). La relevancia actual reside en que, según la model card, los gemelos igualan o superan al modelo de ARC en la mayoría de celdas (56/56 en `2nd_argmax`, 20/20 en `argmedian` y `longest_cycle`, 11/20 en `median`) viendo solo 12,3 millones de secuencias frente a los 2^30 del modelo original.

El repositorio ocupa 3,3 GB y contiene las cinco semillas de cada celda; no se publica pipeline de inferencia ni datos de idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de dos capas con atención triplemente gateada bilineal (bTGA) o híbrida (bGDN + bTGA causal NoPE), con routing residual Block AttnRes |
| Parámetros totales | Variable por celda: desde 168 parámetros (`h=2, n=2`) hasta rangos superiores no desglosados en la información disponible; 116 modelos en total |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 10 tokens según las celdas listadas (`n=2` a `n=10`); no se especifica un máximo global |
| Tipos de cuantización | No disponible (pesos publicados en precisión de entrenamiento; los `.etaoin` reconstruyen a float32) |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje natural; opera sobre secuencias sintéticas de enteros) |
| Licencia | MIT |
| Formato de pesos | Safetensors (PyTorch), más desensamblados `.etaoin` y ficheros `circuit.json` / `circuit.png` |

## Arquitectura y entrenamiento

Cada gemelo replica la anchura del modelo de ARC correspondiente (`d_model = h`, `mlp_dim = 2h`, `n_heads = 2` para `h` par y ≥ 4, 1 en caso contrario). La familia **Hybrid**, usada para las tareas RNN de ARC (`2nd_argmax`, `argmedian`, `median`), aplica bGDN en la capa 0 —convolución depthwise, SiLU, Q y K normalizados L2 y recurrencia Gated DeltaNet con eigenganancia negativa y matriz de routing `B_h`— y bTGA causal NoPE en la capa 1, con geometría de cabezas `2×H / 0.5×D` respecto a bTGA cuando `D_btga ≥ 8`. La familia **bTGA** (para `longest_cycle`) pasa Q y K por SiLU y RMSNorm antes de una matriz de routing bilineal por cabeza `B_h` que mezcla Q en K, y aplica una puerta sigmoide de salida sobre el valor de cada cabeza. Ambas usan routing residual Block AttnRes, escalado de rama `√(2/L)` con escalas aprendibles por subcapa, readouts escalados muP y *cooldown z-loss* de `1e-5`. Las no linealidades, normas y puertas son *channelwise*, lo que sitúa las unidades Q, K, OV, SwiGLU y los controles α/β de bGDN en una base privilegiada.

El entrenamiento es de 6.000 pasos con lotes de 2.048 secuencias (12,3 millones de secuencias por gemelo, sin igualar datos con ARC), repetido con 5 semillas por celda. La tarea `median` se evalúa por RMSE; el resto por accuracy. No hay RLHF ni DPO. La simplificación mecanística (`simplify.py`) aplica poda ordenada por RelP, *snapping*, fusión de cabezas/unidades, reformulación canónica de slots, limpieza en el espacio nulo aguas abajo, esparsificación de pesos y poda `d -> k` de anchura mínima, con fidelidad calibrada a KL medio ≤ 0,05 nats (cola del 1% peor ≤ 1,0 nats) o 1 − RMSE/sd ≥ 98,5% en tareas escalares.

## Capacidades

- Ejecución de tareas algorítmicas sintéticas sobre secuencias cortas de enteros: `2nd_argmax`, `argmedian`, `median` y `longest_cycle`.
- Cómputo secuencial con recurrencia (bGDN) en la capa 0, lo que le permite operar con estado recurrente sobre longitudes variables dentro de las ventanas de entrenamiento.
- Soporte nativo de análisis de interpretabilidad mecanística: pesos reconstruibles, desensamblados con comentarios de escritores/lectores por slot, circuitos `k -> q -> ov -> mlp` trazados con atribución RelP de una pasada estilo `neuron-lens`.
- Routing residual configurable (Block AttnRes sobre `(blocks B K)`) y puertas channelwise que facilitan la identificación de unidades.
- Atención bilineal Q→K por cabeza (`B_h`) y puerta sigmoide de salida por cabeza en bTGA.
- No soporta generación de texto, tool calling, agentes, multilingüismo, visión ni audio; la model card no declara ninguna de esas capacidades.

## Casos de uso

- Investigación en interpretabilidad mecanística: cargar un gemelo junto con su `simplified.etaoin` y estudiar cómo se resuelve `2nd_argmax` en la base privilegiada de unidades Q/K/OV/MLP, comparando el circuito extraído con el del modelo de ARC equivalente.
- Validación de técnicas de poda y esparsificación: usar `simplify.py` sobre las 5 semillas por celda y medir cuántas unidades simplificadas quedan frente a las crudas (por ejemplo, 3 de 20 en `2nd_argmax` con `h=2, n=2`, 20 de 20 en `h=2, n=5`).
- Evaluación de arquitecturas lineales/híbridas en tareas de memoria de secuencia: comparar bTGA frente a bGDN puro en `longest_cycle` con las mismas anchuras y presupuesto de datos.
- Estudio de escalado de anchura y longitud en razonamiento algorítmico: reproducir la degradación observada en `2nd_argmax` al pasar de `n=2` a `n=10` (de 100,0% a 26,9% con `h=2`) y analizar dónde se rompe el circuito.
- Auditoría de bases privilegiadas en redes con gating: aprovechar que las puertas y normas son channelwise para verificar empíricamente hipótesis sobre representaciones alineadas con neuronas.
- Extensión de la «censura algorítmica» (`algorithmic census`): añadir nuevas tareas o anchuras y publicar gemelos con el mismo formato de listados `.etaoin` y circuitos JSON para comparación cruzada.
- Referencia de bajo coste para experimentos de *model estimation*: los gemelos de 168–184 parámetros permiten ejecutar barridos exhaustivos de semillas y simplificaciones en CPU en segundos.

## Benchmarks y rendimiento

Resultados declarados en la model card (accuracy; RMSE en `median`), de la mejor semilla del gemelo frente al modelo de ARC:

| Tarea | Arquitectura | Celdas | Gemelo ≥ ARC | Unidades simplificadas medias (de crudas) |
|---|---|---:|---:|---:|
| `2nd_argmax` | híbrida | 56 | 56 / 56 | 77% |
| `argmedian` | híbrida | 20 | 20 / 20 | 80% |
| `median` | híbrida | 20 | 11 / 20 | 79% |
| `longest_cycle` | bTGA | 20 | 20 / 20 | 85% |

Desglose parcial de `2nd_argmax` (mejor semilla del gemelo frente a ARC):

| Celda | Twin params | Gemelo (mejor semilla) | Rango entre semillas | ARC |
|---|---:|---:|---|---:|
| `h2_n2` | 168 | 100,0% (seed 2) | 99,7%–100,0% | 100,0% |
| `h2_n3` | 170 | 99,9% (seed 4) | 99,2%–99,9% | 41,0% |
| `h2_n4` | 172 | 73,1% (seed 2) | 47,6%–73,1% | 32,8% |
| `h2_n5` | 174 | 62,6% (seed 1) | 38,7%–62,6% | 30,6% |
| `h2_n6` | 176 | 46,7% (seed 4) | 32,1%–46,7% | 26,9% |
| `h2_n8` | 180 | 32,1% (seed 3) | 24,4%–32,1% | 21,4% |
| `h2_n10` | 184 | 26,9% (seed 2) | 22,9%–26,9% | 20,2% |
| `h3_n2` | 317 | 100,0% (seed 1) | 100,0%–100,0% | 100,0% |
| `h3_n3` | 320 | 100,0% (seed 1) | 99,8%–100,0% | 90,8% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: despreciable. Los modelos individuales van desde 168 parámetros hasta, como máximo, decenas o centenares de miles en las celdas de mayor anchura (no detalladas); caben en CPU o en cualquier GPU con pocos MB.
- GPU recomendadas: ninguna específica; trabajo iterativo de las 580 combinaciones (116 modelos × 5 semillas) más cómodo en GPU de gama media o en CPU multiproceso.
- Cabe en cualquier GPU consumer (incluso integradas) y en Raspberry Pi.
- Despliegue: PyTorch nativo con safetensors; no se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de investigación de estas dimensiones). El código está en `stdlogits/tga-algzoo-experiment`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `stdlogits/tga-algzoo` (gemelos bTGA / híbridos) | 168 a ~10^5 según celda | Hasta 10 tokens (según celda) | Iguala o supera a ARC en 107/116 celdas | MIT | Hugging Face + GitHub |
| AlgZoo de ARC (ReLU RNN y transformers attention-only) | ~10^2 a ~10^5 (los 116 originales) | Igual al gemelo por celda | Referencia base; menor precisión en varias celdas | No disponible en la información | Repositorio GitHub de ARC |
| Modelos etiquetados «interpretability» en HF con safetensors | No disponible | No disponible | No disponible | Variable | Hugging Face |

La tabla anterior se apoya solo en los datos de la model card; no se han identificado comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- No son modelos de lenguaje: no generan texto natural, no procesan instrucciones y no tienen capacidades multilingües ni de visión. La entrada son secuencias sintéticas de enteros.
- Los gemelos no están igualados en datos con ARC: ven 12,3 millones de secuencias frente a 2^30 del original, por lo que la comparativa de rendimiento no es «igual a igual» y depende de la lectura de las gráficas de ARC (números redondeados tal como aparecen en sus etiquetas).
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: código y pesos de investigación, sin garantía de estabilidad de API ni de mantenimiento.
- No hay pipeline declarado ni receta de inferencia documentada en la model card consultada; habrá que acudir al repositorio de GitHub para reproducir evaluación.
- Existen casos de infraajuste acusado con la longitud: en `h=2`, `2nd_argmax` cae de 100,0% (`n=2`) a 26,9% (`n=10`).
- La tarea `median` solo iguala o supera a ARC en 11 de 20 celdas y se evalúa por RMSE, por lo que las cifras no son directamente comparables con las de accuracy.
- Riesgo de alucinación: no aplica en el sentido convencional (no hay generación abierta), pero sí pueden existir artefactos y circuitos espurios; la fidelidad de la simplificación se garantiza solo en los inputs de calibración (KL medio ≤ 0,05 nats, cola del 1% ≤ 1,0 nats).
- Licencia MIT: sin restricciones conocidas para uso comercial, aunque la utilidad comercial de los modelos es esencialmente nula fuera de investigación. Se aplica la licencia de los modelos de ARC originales, no indicada en la información disponible.
- Los idiomas figuran como «no disponibles» en los metadatos; la ausencia de soporte multilingüe debe considerarse implícita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdlogits/tga-algzoo
- Repositorio de código y documentación: https://github.com/stdlogits/tga-algzoo-experiment
- Documentación del formato etaoin: https://github.com/stdlogits/tga-algzoo-experiment/blob/main/docs/etaoin.md
- AlgZoo de ARC (modelos originales): https://github.com/alignment-research-center/alg-zoo
- Figuras y desglose de celdas: rutas relativas dentro del repositorio (`2nd_argmax/h2_n2`, `figures/zoo_vs_arc.png`)
