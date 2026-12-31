# PieBoxx/Qwen4-35B-A3B-SubBit-Lattice-24D

## Resumen

Qwen4-35B-A3B-SubBit-Lattice-24D es un conjunto de checkpoints cuantizados de forma experimental del modelo Qwen4-35B-A3B (arquitectura MoE con 40 capas principales, 256 expertos enrutados por capa y 34.000 millones de parametros no-embedding). Lo publica el autor independiente PieBoxx (Ethan Louderback) bajo licencia Apache 2.0, y se apoya en el repositorio base `unsloth/Qwen4-35B-A3B-GGUF` para embeddings, `lm_head` y la tabla de n-gramas PLE.

El objetivo del proyecto es demostrar que es viable comprimir un MoE de 35B a regimenes sub-bit (0,93 BPW) y cercanos a 1 bit (1,18-1,27 BPW) mediante reticulos algebraicos de 24 dimensiones (reticulo de Leech y codigos de Golay), con recuperacion posterior por "delta" entrenado con PV-tuning y KL end-to-end, todo producido en una unica GPU de consumo (RTX 3060 de 12 GB). El resultado pesa entre 3,96 y 5,40 GB empaquetado, frente a unos 38 GB de la referencia Q8.

Es relevante ahora porque plantea una alternativa tecnica a cuantizaciones GGUF convencionales para ejecutar modelos MoE grandes en hardware limitado, con metricas de perplexidad en WikiText-2 y generacion greedy reproducible, aunque con degradacion medible frente a 8 bits y un formato propietario que no es compatible con `AutoModelForCausalLM` ni con GGUF estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (40 capas principales, 256 expertos enrutados por capa) |
| Parametros totales | 34,00B no-embedding (35B nominales); el resto no disponible |
| Parametros activos | 3B (segun la denominacion A3B del modelo base) |
| Longitud de contexto | no disponible (evaluado con `n_ctx=512` en WikiText-2) |
| Tipos de cuantizacion | Sub-bit con reticulo algebraico 24D: Leech ($\Lambda_{24}$, 0,9313 BPW), Golay2 (1,1803 BPW) y Golay3 selectivo en top-48 expertos (1,2715 BPW); VP-Gamma, SD-PV y KL end-to-end |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoints PyTorch `.pt` bit-exactos (indices 18-bit Leech / 24-bit Golay2 almacenados en `int32` sin empaquetar) + deltas separados; requiere el GGUF `UD-Q8_K_XL` para embeddings, `lm_head` y PLE |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de Qwen con 40 capas principales y 256 expertos enrutados por capa, de 34.000 millones de parametros no-embedding. Sobre esa arquitectura, el proyecto aplica una cuantizacion vectorial de 24 dimensiones: los pesos se mapean a puntos del reticulado de Leech ($\Lambda_{24}$) o a codificaciones Golay de 2 y 3 etapas, con un factor de escalado "VP-Gamma" para preservar la varianza de cada grupo. Los checkpoints base se generan sin backpropagation; despues se aplican deltas correctivos.

La recuperacion se realiza con tres tecnicas combinadas: PV-tuning discreto bajo region de confianza (418.653 permutaciones exactas sobre los 196.560 vectores del Leech-24 en la variante 0,93 BPW, y 936.852 en la variante Hot-48 Golay3), 40 pasos de KL end-to-end con prompts diversos, y en el caso de 1,27 BPW la promocion de solo los 48 expertos mas "calientes" por capa (18,75 %) a Golay3 de 3 etapas con precision de bits. El autor no documenta el dataset de entrenamiento original del modelo base ni el proceso de RLHF/DPO, y no se dispone de informacion sobre decodificacion especulativa ni attention lineal.

## Capacidades

- Generacion de texto autoregresiva en modo greedy determinista con `temp=0` y `repeat_penalty=1.0`; la variante 1,18 BPW obtiene 5/5 salidas "loop-free" en las pruebas del autor.
- Razonamiento multi-paso con aritmetica LaTeX exacta en la variante Hot-48 Golay3.
- Explicaciones precisas de estructuras de datos con coste declarado `O(1)`, segun los ejemplos del autor.
- Generacion de codigo Python limpio (caso documentado: `binary_search`).
- Recuerdo historico literal (caso documentado: transcripcion del Apolo 11).
- No hay evidencia publicada de tool calling, function calling, uso como agente, capacidades multimodales ni soporte multilingue en la informacion disponible.
- No se documenta un modo de pensamiento ni etiquetas think en la model card.

## Casos de uso

- Investigacion en cuantizacion extrema: reproducir el pipeline de reticulos 24D sobre Qwen4-35B-A3B para medir curvas tasa-distorsion (el repo incluye `qwen4_35b_rd_curve.json`) y comparar con Q8 o Strata Compact.
- Ejecucion de un MoE de 35B en una GPU de consumo: con 3,96-5,40 GB de pesos empaquetados y un pico de VRAM inferior a 4 GB en la evaluacion PyTorch de WikiText-2, es posible desplegar el modelo en tarjetas de 12 GB como la RTX 3060 del autor.
- Pruebas de generacion determinista: el modo greedy con `temp=0` y `repeat_penalty=1.0` sirve para validar reproducibilidad bit a bit en pipelines de evaluacion.
- Evaluacion de perplexidad controlada: el script `experiments/qwen4_e2e_recover.py --mode parity` permite reproducir las cifras de WikiText-2 sobre los mismos 16 fragmentos de test con `n_ctx=512`.
- Experimentos de recuperacion por deltas ligeros: los deltas de 243 MB y 307 MB permiten cuantificar cuanto recupera un ajuste de region de confianza respecto a un checkpoint base sin backprop.
- Integracion con `llama.cpp` como puente de streaming: el script `experiments/eval_qwen4_subbit.py` usa el GGUF Q8 unicamente para embeddings, `lm_head` y PLE, lo que permite mantener ese backbone en disco y servir los pesos cuantizados en memoria.

## Benchmarks y rendimiento

Perplexidad en WikiText-2 Test (16 fragmentos, `n_ctx=512`, 4.096 tokens puntuados, sin fuga de test):

| Modelo / variante | BPW | Tamano empaquetado | PPL 8-ch | PPL 16-ch |
|---|---:|---:|---:|---:|
| UD-Q8_K_XL (referencia) | ~8,94 | ~38,0 GB | 7,27 | 8,07 |
| Strata Compact (referencia) | ~3,53 | ~15,0 GB | 7,71 | 8,62 |
| Base All-Golay2 + VP-Gamma | 1,1788 | 5,01 GB | 16,36 | 18,72 |
| All-Golay2 + delta SD-PV/KL | 1,1803 | 5,02 GB | 10,13 | 11,21 |
| Hot-48 Golay3 + delta | 1,2715 | 5,40 GB | 9,13 | 10,31 |
| Base All-Leech + VP-Gamma | 0,9298 | 3,95 GB | 24,66 | 28,70 |
| All-Leech + delta SD-PV/KL | 0,9313 | 3,96 GB | 12,01 | 13,36 |

Relacion de perplexidad frente a 8 bits (16-ch): 1,28x en 1,27 BPW, 1,39x en 1,18 BPW y 1,65x en 0,93 BPW. Tamanos relativos: 9,6x mas pequeno que 8 bits en la variante 0,93 BPW, 7,6x en 1,18 BPW, 7,0x en 1,27 BPW y 2,78x mas pequeno que Strata Compact. No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el propio autor reporta un pico inferior a 4 GB en la evaluacion PyTorch de 16 fragmentos; el ejemplo de puente `llama.cpp` usa `--moe-cache-mib 3500`.
- GPU de referencia: una unica NVIDIA RTX 3060 de 12 GB para generar los checkpoints y ejecutar la evaluacion.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080/4090); el requisito real depende de la cache MoE configurada y del GGUF Q8 mapeado en memoria.
- Opciones de despliegue: PyTorch con la libreria `subbit-lattice-quant` del autor (`experiments/qwen4_e2e_recover.py --mode parity`) y un puente bit-exacto con `llama.cpp` (`experiments/eval_qwen4_subbit.py`, `--lazy-mode auto`). No hay soporte de vLLM, TGI ni Ollama documentado.
- Latencia y throughput: no disponibles. Existe un JSON de comparativas de generacion greedy (`qwen4_greedy_gen_compare.json`) con transcripciones, pero no se reportan tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WT2 16-ch | Licencia | Formato / disponibilidad |
|---|---|---|---|---:|---|
| Qwen4-35B-A3B SubBit Lattice 24D (1,27 BPW) | 35B totales / 3B activos | no disponible | 10,31 | Apache-2.0 | `.pt` + delta, libreria propia |
| Qwen4-35B-A3B UD-Q8_K_XL | 35B / 3B activos | no disponible | 8,07 | Apache-2.0 | GGUF estandar |
| Qwen4-35B-A3B Strata Compact (~3,53 BPW) | 35B / 3B activos | no disponible | 8,62 | no disponible | formato propietario, ~15 GB |

La comparativa se limita a las referencias que el propio autor incluye en su model card; no hay datos de terceros ni de otros modelos MoE de tamanos distintas familias en la informacion disponible.

## Limitaciones y advertencias

- Degradacion de calidad medible: la mejor variante (1,27 BPW) multiplica por 1,28 la perplexidad de Q8 en 16 chunks, con un empeoramiento del 27,7 % en PPL absoluta.
- Formato no estandar: los checkpoints son `.pt` bit-exactos con indices sin empaquetar en `int32` (de 7,0 y 6,9 GB en disco frente a 5,01 y 3,95 GB empaquetados) y requieren la libreria `subbit-lattice-quant` y el GGUF `UD-Q8_K_XL` de ~38 GB como soporte; no funcionan con `AutoModelForCausalLM`, vLLM, TGI ni Ollama.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion; las pruebas de generacion se limitan a cinco prompts greedy.
- Sesgos: no hay informacion sobre sesgos del modelo base ni del proceso de cuantizacion.
- Idiomas: la model card no declara idiomas soportados; las evaluaciones son exclusivamente en ingles (WikiText-2).
- Longitud de contexto: no se documenta; las evaluaciones se hicieron con `n_ctx=512`, por lo que el comportamiento en contextos largos no esta verificado.
- Reproducibilidad: los checkpoints se generaron en una sola RTX 3060 y el repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta, sin validacion independiente.
- Licencia: Apache-2.0 en el repo, pero el modelo base es de Qwen y no se detallan condiciones adicionales del upstream en la informacion disponible.
- Uso comercial: la licencia Apache-2.0 lo permitiria, aunque la ausencia de pruebas de calidad fuera de WikiText-2 desaconseja produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PieBoxx/Qwen4-35B-A3B-SubBit-Lattice-24D
- Repositorio de codigo: https://github.com/Elouderb/subbit-lattice-quant
- Paper (Zenodo, DOI 10.5281/zenodo.25819128): https://doi.org/10.5281/zenodo.25819128
- ORCID del autor: https://orcid.org/0009-0003-2902-7856
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
