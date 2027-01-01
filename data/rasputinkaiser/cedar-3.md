# RasputinKaiser/Cedar-3

## Resumen

Cedar-3 es un modelo de lenguaje experimental de menos de mil millones de parametros desarrollado por RasputinKaiser dentro del proyecto de investigacion Cedar. Se trata de un modelo base (no ajustado para instrucciones) entrenado desde cero con una arquitectura hibrida que combina estado recurrente geometrico (rotaciones de Cayley y binding de Clifford), capas de atencion local y global, expertos dispersos (MoE) y computacion repetida en dos pasadas. El objetivo del proyecto es medir cuanto modelado de lenguaje, razonamiento y retencion de estado puede caber en un modelo pequeno con menos capacidad almacenada.

El modelo tiene 908,50 millones de parametros totales y 409,64 millones activos en inferencia, con una anchura de 1.280 y un vocabulario de 32.768 tokens. El repositorio es una publicacion viva de preentrenamiento: los checkpoints cambian a medida que avanza el entrenamiento. En la instantanea del 30 de diciembre de 2026 el entrenamiento iba por el 55% del primer ciclo planificado (paso 8.360 de 15.200; 547,88 millones de tokens vistos de 996,15 millones planificados), con una perdida de entrenamiento muestreada de 3,590363.

Su relevancia actual es de investigacion: explora arquitecturas hibridas recurrentes-geometricas con MoE en la franja sub-millar y publica metricas de compresion (BPB) por dominio en lugar de exactitud de tareas. No es un modelo listo para produccion ni una alternativa a modelos instructivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas recurrentes con estado de Cayley, 4 capas de atencion de ventana local, 4 capas de atencion global; MoE con 16 expertos enrutados + 1 compartido (top-2); 2 pasadas de computacion repetida |
| Parametros totales | 908.495.714 |
| Parametros activos | 413.043.554 en entrenamiento; 409.642.594 en inferencia |
| Longitud de contexto | 4.096 tokens en entrenamiento; ventana local de 512 tokens |
| Tipos de cuantizacion | No disponible (solo se mencionan pesos safetensors y evaluacion en FP32) |
| Idiomas soportados | Ingles (segun etiqueta `language: en` de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

Datos adicionales de arquitectura: anchura 1.280, vocabulario de 32.768 tokens, profundidad fisica de 32 capas, 20 cabezas de consulta y 5 cabezas KV (GQA), 64 aplicaciones efectivas de capa por las dos pasadas (no 64 capas parametrizadas independientes), salida mediante lectura BTFE, cabeza auxiliar de prediccion multi-token y limite de logits. Optimizacion con actualizaciones matriciales estilo Muon y grupos de parametros AdamW, con kernels Triton personalizados.

## Arquitectura y entrenamiento

La arquitectura es hibrida, no un modelo libre de atencion. Combina 24 capas recurrentes con estado geometrico (rotaciones de Cayley, binding de Clifford, lectura geometrica y cambios de estado con compuertas), 4 capas de atencion local con ventana de 512 tokens y 4 capas de atencion global. El bloque MoE usa 16 expertos enrutados mas 1 compartido con seleccion top-2. La computacion repetida aplica dos pasadas entrenadas sobre los mismos pesos. El autor advierte que, aunque las rotaciones pueden preservar normas en la sub-operacion reversible ideal, la red completa tiene escrituras, compuertas y limites de precision numerica, por lo que la preservacion de normas no garantiza recuerdo perfecto. Ademas, al reutilizar pesos en dos pasadas, el numero de parametros activos no equivale a los FLOPs por token.

El entrenamiento se realiza desde cero, sin partir de un modelo preexistente. En la instantanea del 30 de diciembre de 2026 se llevaban 8.360 pasos de 15.200 planificados y 547.880.960 exposiciones de tokens de 996.147.200 previstas, sobre una NVIDIA RTX PRO 6000 Blackwell de 96 GB con un rendimiento del entrenador de 5.245,6 tokens/s. El coeficiente de variacion de carga del router era 0,079786, con 0 expertos muertos y deriva nula de expertos y router bloqueados. El autor indica explicitamente que el equilibrio del router y la ausencia de deriva son mediciones de esos mecanismos y no evidencia de especializacion de expertos ni de aprendizaje continuo extremo a extremo. No se informa del uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles como modelo base de preentrenamiento, sin ajuste instructivo.
- Modelado de lenguaje con retencion de estado recurrente mediante estado geometrico de Cayley.
- Atencion hibrida local (512 tokens) y global sobre un contexto de entrenamiento de 4.096 tokens.
- Mezcla de expertos con enrutamiento top-2 sobre 16 expertos enrutados y 1 compartido.
- Cabeza auxiliar de prediccion multi-token (MTP), que la evaluacion Q2 desactiva ("no early exit or MTP-think").
- Prediccion de siguientes tokens con limite de logits.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso guiado, vision, audio ni modo think con etiquetas think.
- Capacidades multilingues: solo ingles etiquetado; no hay datos de otros idiomas.

## Casos de uso

- Investigacion de arquitecturas hibridas: servir como referencia reproducible (pasos, recibos de checkpoint, hashes) para estudiar el equilibrio entre estado recurrente, atencion y MoE en modelos sub-mil millones.
- Experimentos de compresion de lenguaje: la evaluacion por BPB sobre un panel congelado de cuatro dominios (Python, matematicas, prosa y JSON/CLI) permite medir eficiencia de modelado por byte de manera controlada.
- Estudio de enrutamiento MoE: las metricas publicas de coeficiente de variacion del router y expertos muertos permiten analizar estabilidad del enrutamiento durante el preentrenamiento.
- Linea base para modelos pequenos entrenados desde cero: sus checkpoints intermedios (2,5%, 10%, 25% y 50% del entrenamiento) sirven para comparar curvas de aprendizaje frente a otros disenos.
- Exploracion de memoria geometrica: el uso de rotaciones de Cayley y binding de Clifford como mecanismo de estado es un objeto de estudio para retencion de informacion a largo plazo sin atencion completa.
- Prototipado academico de inferencia en CPU: la evaluacion Q2 se hizo como recarga en frio en CPU en FP32 con R=2, lo que muestra que el modelo puede cargarse y evaluarse en hardware sin GPU.
- Evaluacion de computacion repetida: las dos pasadas entrenadas con pesos compartidos permiten estudiar el compromiso entre FLOPs por token y calidad en modelos pequenos.

## Benchmarks y rendimiento

Los unicos datos publicados son metricas de compresion BPB (bits por byte UTF-8, menor es mejor) sobre un panel congelado de 48 pasajes y cuatro dominios, con 28.313 bytes en total. Son metricas de compresion con teacher forcing, no exactitud de tareas.

| Checkpoint | Tokens | BPB global | BPB byte-complete | Python | Math | Prose | JSON/CLI |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2,5% (380) | 24,90M | 2,26139 | 2,28775 | 2,05787 | 2,17832 | 2,02329 | 3,27897 |
| 10% (1.520) | 99,61M | 1,57356 | 1,59464 | 1,17586 | 1,56273 | 1,62972 | 2,35294 |
| Q1 25% (3.800) | 249,04M | 1,42804 | 1,44917 | 0,99465 | 1,43317 | 1,53787 | 2,16059 |
| Q2 50% (7.600) | 498,07M | 1,33762 | 1,36233 | 0,89419 | 1,31114 | 1,49076 | 2,05554 |

La evaluacion Q2 es una recarga independiente en frio en CPU en FP32 con los pesos publicos, R=2 fijo y sin early exit ni MTP-think. La perdida global de sufijo de Q2 es un 6,3% inferior a la de Q1. El intervalo preregistrado de Q1 era 1,1996–1,4582 y el resultado quedo dentro; la puntuacion independiente de Q2 supera el objetivo superior preregistrado de 1,3117 pero queda por debajo del umbral de aborto de 1,3917 (no es una prueba oficial de aceptacion en GPU). En Python se baja de un bit por byte, pero la exactitud de ejecucion no esta establecida.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tarea en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada. Como referencia aritmetica, 908,50 millones de parametros en FP16 suponen en torno a 1,8 GB de pesos solo; en FP32, unos 3,6 GB. A eso hay que sumar el estado recurrente, las cachés KV y los buffers del forward en dos pasadas.
- GPU de entrenamiento observada: NVIDIA RTX PRO 6000 Blackwell de 96 GB, con 5.245,6 tokens/s de rendimiento del entrenador.
- Evaluacion verificada: el checkpoint Q2 se evaluo mediante recarga en frio en CPU en FP32, por lo que el modelo puede ejecutarse sin GPU.
- GPU recomendadas: no disponibles en la informacion proporcionada. No se publican pruebas en A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: no confirmado por el autor. Por el numero de parametros del modelo cabe en GPU de consumo con pesos en FP16 o BF16, pero los requisitos reales de memoria no estan medidos ni documentados.
- Opciones de despliegue: no disponible. La model card solo menciona PyTorch, safetensors y kernels Triton personalizados; no indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en inferencia. Solo se publica el throughput de entrenamiento de 5.245,6 tokens/s.

## Comparativa con modelos similares

No se proporcionan en la informacion disponible modelos comparables concretos ni sus datos (parametros, contexto, rendimiento o licencia) para construir una tabla de comparacion fidedigna. La model card indica que el objetivo del proyecto es acercarse a lineas base de modelos pequenos con menos capacidad almacenada, pero no las nombra ni aporta cifras comparativas.

| Aspecto | Cedar-3 | Alternativas comparables |
|---|---|---|
| Parametros totales / activos | 908,50M / 409,64M | no disponible |
| Longitud de contexto | 4.096 tokens (entrenamiento) | no disponible |
| Rendimiento | BPB 1,33762 en panel propio de 28.313 bytes | no disponible |
| Licencia | Apache 2.0 | no disponible |
| Disponibilidad | Checkpoints publicos en HF, en evolucion | no disponible |

## Limitaciones y advertencias

- Es una publicacion viva de preentrenamiento: los checkpoints cambian y el modelo no es un modelo instructivo terminado.
- Modelo base sin ajuste de instrucciones: no se documenta alineacion, RLHF ni DPO, y no se garantiza seguimiento de instrucciones.
- Solo se etiqueta ingles; el comportamiento multilingue no esta documentado.
- Las metricas publicadas son BPB de compresion con teacher forcing, no exactitud de tareas; no hay resultados de MMLU, HumanEval ni GSM8K.
- En Python el BPB baja de un bit por byte, pero la exactitud de ejecucion de codigo no esta establecida.
- El equilibrio del router y la ausencia de deriva no demuestran especializacion de expertos ni aprendizaje continuo extremo a extremo, segun el propio autor.
- La preservacion de normas en las rotaciones de Cayley no garantiza recuerdo perfecto: hay escrituras, compuertas y limites de precision numerica.
- El numero de parametros activos no equivale a los FLOPs por token por la reutilizacion de pesos en las dos pasadas.
- La puntuacion independiente de Q2 supera el objetivo superior preregistrado de 1,3117 y no constituye una prueba oficial de aceptacion en GPU.
- El entrenamiento solo alcanzo el 55% de su primer ciclo planificado en la ultima instantanea; la perdida de entrenamiento muestreada es 3,590363.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios; no se documentan restricciones adicionales en la model card.
- El checkpoint evaluado publicamente (Q2, paso 7.600, 498,07M tokens) es anterior a la instantanea de entrenamiento mas reciente (paso 8.360, 547,88M tokens).
- Tamanio del repositorio de 269,7 GB: incluye multiples checkpoints y artefactos; la descarga completa no es necesaria para usar un unico checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RasputinKaiser/Cedar-3
- Recibo del paso 8.360 (fijado): https://huggingface.co/RasputinKaiser/Cedar-3/blob/8f6397dfe76079a88dacae207d0535413253a070/cedar3_flagship_v3/flagship_v3_920m_moe_gqa5_cayley/snapshots/cedar3_v3_920m_moe_gqa5_step008360.receipt.json
- Directorio de reanudacion actual: https://huggingface.co/RasputinKaiser/Cedar-3/tree/main/cedar3_flagship_v3/flagship_v3_920m_moe_gqa5_cayley/latest_resume
- Actualizacion de entrenamiento Q2: https://x.com/RasputinKaiser/status/2138397944478933418
- Recibo BPB en frio Q1: cedar3_flagship_v3/flagship_v3_920m_moe_gqa5_cayley/quarters/Q1_25pct_step003800/cedar3_v3_920m_moe_gqa5_step003800.cold_bpb.json
- Recibo byte-complete Q1: cedar3_flagship_v3/flagship_v3_920m_moe_gqa5_cayley/quarters/Q1_25pct_step003800/cedar3_v3_920m_moe_gqa5_step003800.byte_complete_bpb.json
- Recibo del checkpoint Q2 (fijado): https://huggingface.co/RasputinKaiser/Cedar-3/blob/2dd14d8e12f537754311622ded2b847581d7cad4/cedar3_flagship_v3/flagship_v3_920m_moe_gqa5_cayley/snapshots/cedar3_v3_920m_moe_gqa5_step007600.receipt.json
- Resumen de evaluacion agregada Q2 en CPU: evaluations/cedar3-q2-cpu-summary.json
