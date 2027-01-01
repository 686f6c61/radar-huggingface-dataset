# Uzhi-AI/Uzhi-Decide-9B-v4.0-BidirLoop

## Resumen

Uzhi-Decide-9B v4.0-BidirLoop es un modelo de decisión derivado por fine-tuning de Qwen/Qwen3.5-9B, desarrollado por Uzhi-AI y publicado bajo licencia Apache-2.0. Su propósito no es la generación de texto convencional, sino la emisión de decisiones tipadas con probabilidades calibradas (`choice`, `noul`, `score`) sobre un conjunto de entre 2 y 255 opciones, sin generar ningún token de salida y con latencias del orden de milisegundos. El modelo mantiene el pipeline declarado `text-generation` y la arquitectura multimodal `image-text-to-text` de su base, con idiomas inglés y chino.

Técnicamente, el autor describe una transformación de la arquitectura híbrida de 32 capas de Qwen3.5-9B en un codificador de decisión bidireccional de 44 capas efectivas, sin añadir tensores de pesos nuevos (`config.json` byte-idéntico). Las 8 capas de atención completa pasan a operar en modo bidireccional (`is_causal=False`), mientras que las 24 capas GatedDeltaNet mantienen recurrencia causal lineal. Además, se aplica un bucle con paso medio de Euler en tres bloques de 4 capas, de modo que la profundidad efectiva pasa de 32 a 44 capas sin coste de parámetros.

La relevancia del modelo radica en su enfoque: sustituye la decodificación autorregresiva por una lectura directamente proyectada mediante `lm_head` sobre 255 anclas de opción deterministas, lo que permite obtener decisiones calibradas con cero tokens generados. El autor reporta resultados en el benchmark JevBench Public-231 que igualan o superan a un modelo de 27B de la misma familia, con un ECE de 0.0236 en la variante `qtail`. El repositorio de pesos figura con un tamaño de 0.0 GB y sin descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer con 8 capas de atención completa bidireccional y 24 capas GatedDeltaNet (atención lineal causal); bucle de Euler con paso medio (44 capas efectivas sobre 32 físicas) |
| Parametros totales | 9B (heredados de Qwen/Qwen3.5-9B; el bucle no añade tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (límite de capacidad declarado; por encima se lanza `DecisionCapacityError`) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 en 4 shards safetensors) |
| Idiomas soportados | Inglés y chino (`en`, `zh`) |
| Licencia | Apache-2.0 (pesos del modelo y código de runtime) |
| Formato de pesos | safetensors (BF16, 4 shards), compatible con `transformers` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y conserva íntegramente sus 333 tensores de visión `model.visual.*` (verificados como bit-idénticos por SHA-256). Sobre esa base se interviene en el grafo de ejecución: las capas de atención completa en los índices `[3, 7, 11, 15, 19, 23, 27, 31]` se ejecutan con atención bidireccional no causal, permitiendo que todos los tokens del estado, la pregunta y la rúbrica de opciones se atiendan mutuamente en un único prefill. Las 24 capas restantes, de tipo GatedDeltaNet, mantienen la recurrencia lineal causal para escalar en O(N).

El plan de ejecución descrito en `uzhi_bidir_loop_config.json` repite tres bloques de cuatro capas (`[4..7]`, `[8..11]`, `[12..15]`) con dos pasadas de paso 0,5 (semipaso de Euler sobre el residual), mientras que `[0..3]` y `[16..31]` se ejecutan en una sola pasada con paso 1,0. El resultado son 44 capas efectivas: 4 + 2×(4+4+4) + 16 = 44, sin parámetros adicionales.

La salida se obtiene mediante 255 anclas de opción deterministas (`A..Z, AA..JT`) definidas en `option_anchors_255.json` y proyectadas con pesos recortados de `lm_head`, con temperatura cruda T = 1,00 y cero tokens autorregresivos. El autor indica que no se entrenó ni calibró sobre el split público (`public_split_trained = false`, `public_split_calibrated = false`) y que se verificó un cortafuegos de contaminación de dos etapas con 0 fugas de JevBench, 0 de Decision Index y 0 de repositorios de suites de benchmark. También se reporta una fusión WiSE-FT (soup) con alpha = 0,70 y paridad exacta de argmax 16/16 entre ejecución en memoria y en disco (`inmem_vs_disk_max_logit_diff = 0.0`). No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Decisión tipada con salida estructurada en tres modalidades: `choice` (selección entre opciones), `noul` y `score`, con probabilidades calibradas.
- Clasificación y enrutamiento sobre entre 2 y 255 opciones (K = 2..255) mediante anclas de un solo token.
- Razonamiento multi-paso y evaluación de rúbricas, evidenciado en las familias `multi_hop`, `tradeoff` y `long_policy` del benchmark reportado.
- Manejo de casos adversarios y trampas lógicas: 6/6 en `adversarial` y 8/8 en `trap` sobre Hard-111.
- Decisión con restricciones de política larga: 14/19 en `long_policy` sobre Hard-111.
- Capacidad multimodal heredada de Qwen3.5-9B (333 tensores visuales preservados), aunque el autor indica que el servicio de decisión es solo texto (`disk_visual_keys_loaded = 0`).
- Multilingüe limitado a inglés y chino.
- Errores deterministas de capacidad (`DecisionCapacityError`, HTTP 422) ante secuencias de más de 32.768 tokens o más de 255 opciones, sin truncamiento silencioso.
- No se declara soporte de tool calling, function calling ni modo de razonamiento con etiquetas think en la información disponible.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo puede elegir entre decenas de intenciones o departamentos (hasta 255 opciones) en una sola pasada de prefill, con latencia p50 reportada de 139,9 ms en la variante `qtail` y sin generar texto, lo que reduce coste y variabilidad.
- Moderación y clasificación de riesgo: la salida `score` con probabilidades calibradas (ECE de 0.0236 en Public-231) permite fijar umbrales operativos estables para decidir si un contenido requiere revisión humana.
- Enrutamiento de agentes y selección de herramientas: la capacidad de escoger entre K opciones con anclas deterministas encaja en pipelines de agentes donde hay que seleccionar una herramienta o una siguiente acción sin coste de decodificación.
- Evaluación automática de respuestas con rúbrica: la modalidad `score` y el buen rendimiento en `judge_hard` (12/17) permiten puntuar respuestas generadas por otros modelos frente a criterios explícitos.
- Sistemas de recomendación y ranking de candidatos: ordenar o seleccionar entre un conjunto cerrado de ítems (hasta 255) en el mismo prefill, con la ventaja de que la decisión y su probabilidad salen en la misma llamada.
- Filtrado previo en pipelines RAG: descartar documentos o pasajes irrelevantes antes de invocar un modelo generativo, usando `noul` como señal de rechazo y reduciendo el contexto enviado al generador.
- Control de acceso y verificación de políticas: decidir si una petición cumple una política larga (familia `long_policy`, 14/19) aprovechando la ventana de 32.768 tokens y la atención bidireccional sobre la rúbrica completa.
- Despliegue en entornos con presupuesto de latencia estricto: al no emitir tokens, el coste de salida es nulo y la latencia queda dominada por el prefill, adecuado para servicios síncronos de alta concurrencia.

## Benchmarks y rendimiento

Resultados reportados por el autor en JevBench Public-231 (split `easy`, `original`, `hard`), con BS=1 sin padding, 0 tokens de salida y temperatura cruda T = 1,00:

| Modelo (0 tokens de salida) | Pub-231 | Brier | ECE | Hard-111 | HardCC | Eq3Hard | HardECE | Latencia p50 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Uzhi-Decide-9B v2.4-Soup | 190/231 (82.2%) | 0.2673 | 0.0686 | 72/111 (64.9%) | 47.07 | 38.84 | 0.1800 | no disponible |
| Raw Qwen3.5-9B | 194/231 (84.0%) | 0.2244 | 0.0366 | 78/111 (70.3%) | 55.21 | 40.52 | 0.0828 | no disponible |
| Qwen3.8-27B (3× tamaño) | 198/231 (85.7%) | 0.1912 | 0.0371 | 82/111 (73.9%) | 60.64 | 39.81 | 0.0539 | no disponible |
| v4.0-BidirLoop (1x) | 197/231 (85.3%) | 0.1886 | 0.0425 | 78/111 (70.3%) | 55.21 | 40.52 | 0.0866 | 115.4 ms |
| v4.0-BidirLoop (qtail) | 201/231 (87.0%) | 0.1875 | 0.0236 | 82/111 (73.9%) | 60.64 | 50.93 | 0.0703 | 139.9 ms |
| v4.0-BidirLoop (qtail+revnoul) | 200/231 (86.6%) | 0.1853 | 0.0368 | 81/111 (73.0%) | 59.29 | 49.18 | 0.0846 | 144.9 ms |

Desglose de Hard-111 para `v4.0-BidirLoop (qtail)` por familia:

| Familia | Aciertos |
|---|---:|
| adversarial | 6/6 (100.0%) |
| routing_hard | 5/5 (100.0%) |
| trap | 8/8 (100.0%) |
| tradeoff | 5/6 (83.3%) |
| multi_hop | 15/18 (83.3%) |
| probability | 8/10 (80.0%) |
| long_policy | 14/19 (73.7%) |
| ambiguous | 5/7 (71.4%) |
| judge_hard | 12/17 (70.6%) |
| temporal_numeric | 4/15 (26.7%) |

El autor señala que la variante `qtail` (`qtail_repeat=True`, `qtail_max_tokens=4096`, `temperature=1.0`) supera a Qwen3.8-27B en precisión, Brier, ECE y Eq3Hard, y mejora sobre v2.4-Soup en +11 tareas, +13.57 en HardCC y -0.0450 de ECE. También indica que el cuello de botella en aritmética serial `temporal_numeric` (4/15) es compartido con Qwen3.8-27B. Los datos proceden exclusivamente del informe del autor; no se han encontrado evaluaciones independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de 9B parámetros en BF16, el peso ocupa aproximadamente 18 GB, más la caché KV y las activaciones. La cuantización no se documenta en la model card.
- GPU recomendadas: no disponibles en la información proporcionada. Un modelo de 9B en BF16 no cabe en GPUs de consumo de 16 GB o menos sin cuantizar; en GPUs de 24 GB el margen es ajustado. No hay datos del autor sobre esta dimensión.
- Cabe en GPU de consumo: no determinado; depende de cuantización no disponible.
- Opciones de despliegue: el autor menciona compatibilidad con `transformers` y endpoints, y advierte del uso de un engine propio (`Uzhi-AI/uzhi-decide`, v0.5.0) con los ficheros `uzhi_bidir_loop.py`, `uzhi_bidir_loop_config.json` y `option_anchors_255.json`. Para el modelo companion v4.0 no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible. Los modelos companion (v2.4-Soup, Uzhi-Decide-4B) sí se describen como engines sobre vLLM estándar.
- Latencia y throughput: latencia p50 reportada de 115,4 ms (`1x`), 139,9 ms (`qtail`) y 144,9 ms (`qtail+revnoul`) con BS=1 y 0 tokens de salida. El throughput no está disponible.

## Comparativa con modelos similares

| Modelo | Parám. | Contexto | Pub-231 | Brier / ECE | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| Uzhi-Decide-9B v4.0-BidirLoop (qtail) | 9B | 32.768 | 201/231 (87.0%) | 0.1875 / 0.0236 | Apache-2.0 | Hugging Face, 0 descargas |
| Uzhi-Decide-9B v2.4-Soup | 9B | no disponible | 190/231 (82.2%) | 0.2673 / 0.0686 | no disponible en la ficha | Hugging Face (companion) |
| Uzhi-Decide-4B | 4B | no disponible | no disponible | no disponible | no disponible en la ficha | Hugging Face (companion) |
| Raw Qwen3.5-9B (base) | 9B | no disponible | 194/231 (84.0%) | 0.2244 / 0.0366 | no disponible en la ficha | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | 198/231 (85.7%) | 0.1912 / 0.0371 | no disponible en la ficha | no disponible |

Los datos de esta comparativa provienen del informe del propio autor. No se dispone de resultados de terceros ni de otros modelos de decisión calibrada comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo ni evaluación de sesgo demográfico en la información disponible.
- Alucinación: la modalidad de decisión por anclas reduce la generación libre, pero el fallo se manifiesta como elección incorrecta de opción; el rendimiento en `ambiguous` (5/7) y `temporal_numeric` (4/15) muestra margen de error relevante en esos dominios.
- Aritmética serial: la capacidad `temporal_numeric` es el punto débil declarado (26,7%), compartido con modelos de mayor tamaño.
- Contexto e idioma: la ventana está limitada a 32.768 tokens y se lanzará `DecisionCapacityError` (HTTP 422) por encima; más de 255 opciones también provoca error. Los idiomas soportados son únicamente inglés y chino, sin constancia de evaluación en castellano.
- Capacidad multimodal: aunque los tensores visuales se conservan, el servicio de decisión descrito es solo texto (`disk_visual_keys_loaded = 0`); no se ha verificado el comportamiento con entradas de imagen.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia de la base Qwen3.5-9B, no detallada en la información disponible.
- Despliegue: el engine v4.0 requiere código propio (`uzhi_bidir_loop.py` y configuración asociada); la compatibilidad con servidores estándar como vLLM, llama.cpp u Ollama no está declarada, a diferencia de los modelos companion.
- Madurez: el repositorio muestra 0 descargas y 0 likes, con tamaño de repo de 0.0 GB, y todos los datos de rendimiento son autoinformados por el autor sin validación externa en la información disponible.
- No se especifican datos de entrenamiento (tokens, dataset, RLHF/DPO), lo que dificulta auditar posibles sesgos o contaminaciones más allá del cortafuegos declarado por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/Uzhi-AI/Uzhi-Decide-9B-v4.0-BidirLoop
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del engine: https://github.com/Uzhi-AI/uzhi-decide (v0.5.0, commit `e62004aa053162627476260620fd95d2f9674288`)
- Modelo companion 9B (v2.4-Soup): https://huggingface.co/Uzhi-AI/Uzhi-Decide-9B
- Modelo companion 4B: https://huggingface.co/Uzhi-AI/Uzhi-Decide-4B
- No se han encontrado en la información disponible papers, blogs, demos ni enlaces al benchmark JevBench.
