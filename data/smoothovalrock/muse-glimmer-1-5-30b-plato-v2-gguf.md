# smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Plato-v2-GGUF es un ajuste fino (finetune) del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicado por el usuario smoothovalrock (Clifford Swartz) en formato GGUF para llama.cpp. El modelo parte de la variante INT4 del base y aplica entrenamiento consciente de cuantizacion (quantization-aware training) con un estimador directo (STE) sobre bloques `q4_K` de `gs=256`, de modo que el export a GGUF presenta, segun el autor, una deriva de cuantizacion nula (`0.0` de diferencia a nivel de logits). El pipeline declarado es `image-text-to-text`, con soporte de vision mediante un proyector `ViT-G/14` y decodificacion especulativa opcional con `DFlash-2`.

El objetivo del ajuste es reducir el consumo de tokens de razonamiento (el autor reporta un `-39.9%`, equivalente a `1.55x` de velocidad en tiempo de respuesta) y mejorar la tasa de acierto en tool calling paralelo (`2.28x`), manteniendo el modelo en un tamano de `14.6 GiB` que cabe en una GPU de `24 GB` junto con el drafter y el proyector de vision. El entrenamiento se realizo con doble profesor (`Amazon Ergo 1.1T` y `DeepSeek-V4.1-Flash-1214`) mediante CKA y `Dr. GRPO`.

Es relevante ahora porque combina tres piezas poco frecuentes en un GGUF de 30B: entrenamiento nativo en INT4 sin salto de cuantizacion posterior, decodificacion especulativa de bloques con aceptacion reportada del `66.7%` y vision integrada, todo empaquetado para inferencia de un solo clic con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (trunk de 30B + proyector de vision ViT-G/14 + drafter DFlash-2 opcional); detalles internos de capas no disponibles |
| Parametros totales | 30B (segun el nombre del modelo; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16K-32K KV cache mencionados en la guia de despliegue; longitud maxima oficial no disponible |
| Tipos de cuantizacion | INT4 nativo con bloques `q4_K` (block_q4_K, `gs=256`); no se listan otras variantes |
| Idiomas soportados | en (ingles) |
| Licencia | MITNC-1.0 (MIT + No Claude) para los deltas, cuantizacion, RL y evaluaciones; pesos base Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se construye sobre `meta-models/Muse-Glimmer-1.5-30B-INT4` y conserva la arquitectura del base (transformer multimodal con torre de vision `ViT-G/14`), anadiendo un drafter `DFlash-2` de 15 tokens por bloque para decodificacion especulativa. El ajuste se realizo en dos etapas: una fase `sft-cka` y una fase de RL con `Dr. GRPO`, ambas entrenadas a traves de un estimador directo exacto (`ste_gs256=True`, `sc=1`, `mn=1`) dentro de los embeddings, normas y cabeza de salida calibrados en INT4 del modelo base. Segun el autor, esto produce `98.295.808` bloques `block_q4_K` uniformes (`non_uniform = 0`) y `0.0` de diferencia a nivel de bits entre la politica entrenada en PyTorch y el fichero GGUF.

El entrenamiento utiliza dos profesores (`Amazon Ergo 1.1T` y `DeepSeek-V4.1-Flash-1214`) con destilacion guiada por CKA, y ancla explicitamente las cinco capas de tap del drafter `DFlash-2` (`[L1, L13, L25, L37, L49]`, con `98.33%` de bloqueo coseno). Se publican dos variantes: `Fast` (`lambda = 1.0`, prioriza ahorro de tokens) y `Balanced` (WiSE-FT con `lambda = 0.25`, prioriza rigor en casos limite). El numero de tokens de entrenamiento y la composicion del dataset no estan disponibles.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think), con reduccion reportada del `39.9%` en tokens de razonamiento.
- Generacion y edicion de codigo, con enfasis en tareas de ingenieria de software (SWE) y algoritmos competitivos.
- Capacidades multimodales de imagen a texto: comprension de imagenes mediante el proyector `ViT-G/14`.
- Tool calling y function calling, incluyendo despacho paralelo de herramientas (mejora reportada de `2.28x` en tasa de acierto con `ATEM`).
- Flujos agenticos y razonamiento multi-paso.
- Decodificacion especulativa con `DFlash-2` (aceptacion reportada del `66.7%`).
- Soporte unicamente en ingles.

## Casos de uso

- Asistentes de codigo en IDE y CLI: el modelo cabe en `14.6 GiB` y reduce el consumo de tokens de razonamiento, por lo que encaja en flujos interactivos donde la latencia percibida importa; la variante `Fast` esta pensada para este escenario.
- Agentes de resolucion de incidencias en repositorios: el autor audita el base sobre 16 repositorios Docker reales de `deepswe-mini` con `56.25%` de resolucion, lo que lo hace adecuado para tareas de parcheo de codigo con tool calling.
- Automatizacion de pipelines CI/CD con llamadas a herramientas: el soporte de tool calling paralelo permite orquestar varias acciones (lectura de ficheros, ejecucion de tests, consultas) en un solo turno.
- Analisis de capturas y diagramas tecnicos: el pipeline `image-text-to-text` con `ViT-G/14` permite extraer informacion de imagenes en flujos de documentacion o soporte.
- Despliegue en estaciones de trabajo con GPU consumer de 24 GB: la guia del autor indica `~21.0 GiB` de VRAM con trunk, drafter, proyector y KV cache de 16K-32K cargados simultaneamente.
- Aceleracion de inferencia en Mac o CPU: al ser GGUF para llama.cpp, el modelo puede ejecutarse en Apple Silicon o CPU, y el ahorro de tokens se traduce directamente en tiempo de respuesta menor.
- Evaluacion de tecnicas de cuantizacion consciente de entrenamiento: el export sin deriva de cuantizacion lo convierte en una referencia practica para investigacion sobre INT4 nativo.

## Benchmarks y rendimiento

| Benchmark | Resultado reportado | Notas |
|---|---|---|
| deepswe-mini (16 repos Docker) | 56.25% (9/16 resueltos, 622/771 F2P, 79.948/79.948 P2P) | Auditoria del modelo base INT4, no del finetune |
| Hard Algorithms (variante Balanced) | 10/10 (100%) | Suite de algoritmos dificiles |
| Tokens de razonamiento (variante Fast) | 12.635 -> 7.593 (-39.9%) | Algoritmos competitivos |
| Aceptacion de draft DFlash-2 | 66.7% | Tool calling en politica |
| Tool calling paralelo (ATEM) | 29.2% (v1) -> 66.7% (v2) | Tasa de acierto |

Comparaciones citadas por el autor en deepswe-mini: `Claude Opus 4.8 (max)` 55.0%, `Muse Spark 1.2 816B (xhigh)` 54.69%, `GPT-5.6-Luna (xhigh)` 54.69%, `Qwen3.8-Max 2.4T (xhigh)` 45.31%. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: `~21.0 GiB` con trunk, drafter `DFlash-2`, proyector `ViT-G/14` y KV cache de 16K-32K; `~16.2 GiB` en modo solo texto sin vision ni drafter.
- GPU recomendadas: cualquier GPU con `24 GB` de VRAM o mas (el autor menciona compatibilidad CUDA y ROCm, con kernel W4A8 para `gfx1100`).
- Cabe en GPU consumer: si, en tarjetas de 24 GB como la RTX 4090; el modelo esta disenado explicitamente para ese perfil.
- Opciones de despliegue: llama.cpp (formato nativo), con soporte de `--model-draft` para el drafter DFlash-2; endpoints compatibles segun los tags del repo.
- Latencia y throughput: el autor cita `40 tok/s` en portatil, `85 tok/s` en Mac Studio y `200+ tok/s` en GPU de escritorio, con una mejora de `1.55x` en tiempo de respuesta por el ahorro de tokens; el drafter aporta `2x-3.5x` en decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Plato-v2 (este) | 30B | 16K-32K (KV) | MITNC-1.0 (deltas) / Apache-2.0 (base) | GGUF en HF | Vision, tool calling, drafter DFlash-2 |
| Muse-Glimmer-1.5-30B-INT4 (base) | 30B | no disponible | Apache-2.0 | HF | Sin el ajuste de tokens ni el drafter |
| Muse-Glimmer-1.5-30B-Plato-v2-Heretic | 30B | no disponible | MITNC-1.0 | GGUF en HF | Variante sin censura (KL 0.0073) |
| Qwen3.8-Max 2.4T | 2.4T | no disponible | no disponible | no disponible | Comparado en deepswe-mini (45.31%) |

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion multilingue publicada.
- Los benchmarks de deepswe-mini corresponden al modelo base INT4 auditado, no al finetune Plato v2; las mejoras del finetune se reportan sobre suites propias (Hard Algorithms, ATEM) sin comparacion externa independiente.
- La licencia MITNC-1.0 incluye una clausula "No Claude" que restringe el uso con productos de Anthropic; conviene revisar el texto completo antes de uso comercial.
- Los pesos base son Apache-2.0, pero los deltas y el trabajo de cuantizacion tienen licencia distinta; hay que cumplir ambas.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir VRAM.
- El modelo depende de kernels y rutas de llama.cpp especificas (INT4 `q4_K`, drafter DFlash-2); otras herramientas de inferencia pueden no soportar todas las capacidades.
- No se detallan sesgos conocidos ni datos de entrenamiento, lo que limita la evaluacion de riesgos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Variante sin censura: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF
- Coleccion: https://huggingface.co/collections/smoothovalrock/plato-muse-glimmer-15-native-int4-and-heretic-ggufs-6b2750599166be37cabc2400
- Codigo y kernel W4A8: https://github.com/Clifford-Swartz/platos-key
- Dataset de evaluacion: https://huggingface.co/datasets/LocalLLaMA/deepswe-mini
