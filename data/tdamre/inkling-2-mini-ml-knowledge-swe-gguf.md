# Tdamre/Inkling-2-Mini-ML-Knowledge-SWE-GGUF

## Resumen

Inkling 2 Mini ML-Knowledge-SWE-ZHA es una edición comunitaria de los pesos del modelo Inkling 2 Mini de Thinking Machines, publicada por el usuario Tdamre en Hugging Face. Se distribuye como un GGUF cuantizado en UD-Q4_K_XL de 17,63 GB por checkpoint, derivado de la cuantización de Unsloth (`unsloth/Inkling-2-Mini-GGUF`), y está pensado para servir con `llama.cpp` en hardware de consumo. El modelo base es un transformer con mezcla de expertos (MoE) de 26.070.390.272 parámetros totales, contexto declarado de 128K y licencia Apache 2.0.

La contribución del autor no es un reentrenamiento completo, sino una serie de ediciones quirúrgicas sobre los pesos: adaptación conjunta de las proyecciones `blk.23.ffn_down_exps` (rango 64, 8 grupos) y de 48 canales SiTU no lineales por experto en `blk.23.ffn_gate_up_exps`, junto con un DPO de sufijo anti-bucle y un router ZHA v2 en `Q8_0` rotado embebido en los metadatos del GGUF. El objetivo declarado es mejorar razonamiento científico de nivel graduado, reparación de repositorios y generación de código, además de eliminar bucles degenerativos en modo de razonamiento alto.

Es relevante ahora porque demuestra que se pueden obtener mejoras medibles en benchmarks de razonamiento y SWE mediante ediciones de pesos y cuantización del KV cache sobre un modelo abierto, sin acceso a los datos de entrenamiento originales, y manteniendo compatibilidad con `llama.cpp` estándar. La ficha se centra en la información publicada por el autor; los datos del modelo base no incluidos en la model card se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según tag `mixture-of-experts`; detalles de capas y atención no disponibles |
| Parametros totales | 26.070.390.272 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (131.072 tokens, según la model card y el tag `128k-context`) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (17,63 GB por checkpoint); KV cache en `Q8_0/Q8_0` rotado con ZHA v2; referencias a `Q5_0/Q5_0` en la versión v1 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF V3 (compatible con `llama.cpp` estándar) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos según los tags del repositorio; no se detallan en la información disponible el número de capas, la dimensión oculta, el número de expertos ni el mecanismo de atención. El contexto declarado es de 131.072 tokens. Los pesos distribuidos aquí son una cuantización UD-Q4_K_XL realizada por Unsloth sobre el checkpoint original de Thinking Machines, con un tamaño de 17,63 GB por archivo.

Las ediciones del autor se aplican sobre el checkpoint v1 Expert (`expert-shell32-1350-1.35`) y consisten en: adaptación conjunta de `blk.23.ffn_down_exps.weight` (rango 64, 8 grupos, `norm_ratio=0.112`) y de 48 canales SiTU no lineales por experto en `blk.23.ffn_gate_up_exps.weight` (`norm_ratio=0.173`), usando 75.850 posiciones de entrenamiento, 12.603 de desarrollo y 4.224 de DPO de sufijo anti-bucle a contexto de 4K. La fusión se realiza con escala dinámica `Q8_0` (coseno 0,9985–0,9993). Además se embebe un router ZHA v2 en `Q8_0` rotado (`version=2`, error de salida Rel L2 del 1,06 % frente a FP16). No se especifican en la información disponible el volumen total de tokens de preentrenamiento del modelo base ni la composición de su dataset.

## Capacidades

- Generación de texto conversacional y razonamiento de múltiples pasos, con modos de esfuerzo configurables (`effort="low"` / 0,2 y `xhigh` / 0,99).
- Razonamiento científico y matemático de nivel graduado: evaluado en GPQA Diamond y MATH-500.
- Generación y ejecución de código Python, incluida la escritura de kernels Triton fusionados verificados en GPU.
- Reparación de repositorios y tareas de ingeniería de software (SWE): resolución de bugs históricos sobre tests retenidos.
- Soporte de contexto largo de 128K tokens con recuperación multi-aguja (dual-needle) al 100 % según el autor.
- Cuantización del KV cache (`Q8_0/Q8_0` rotado) para servir contexto completo en una sola GPU de 24 GB.
- Capacidades multilingües: limitadas al inglés según el campo `language` del repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Reparación automática de repositorios: el modelo puede localizar y corregir bugs en bases de código existentes; el autor reporta 21/82 tests históricos resueltos, lo que lo hace adecuado para pipelines de mantenimiento asistido con revisión humana.
- Generación de kernels GPU: permite escribir kernels Triton fusionados y verificarlos en GPU (4/10 en modo greedy según el autor), útil para prototipado de operadores personalizados en equipos de ML.
- Razonamiento científico asistido: con 136/198 en GPQA Diamond, sirve para responder preguntas de nivel graduado en física, química y biología dentro de herramientas de estudio o investigación exploratoria.
- Servicio de contexto largo en una sola RTX 4090: con 128K tokens completos en 22,8–22,9 GiB de VRAM y sin offload a CPU, es viable para analizar repositorios completos, expedientes o documentación extensa en estaciones de trabajo con GPU de consumo.
- Asistente de código en IDE o CI/CD: al ser un GGUF compatible con `llama.cpp`, puede integrarse en flujos locales de autocompletado, revisión de parches y generación de tests sin depender de APIs externas.
- Evaluación de matemáticas y lógica: con modos de esfuerzo alto y el runtime v2 sin bucles, es adecuado para resolver problemas de MATH-500 y suites de estrés de razonamiento con presupuesto de tokens acotado (690,2 tokens medios en L3 frente a 1.228,9 de la v1).
- Despliegue air-gapped: la licencia Apache 2.0 y el formato GGUF permiten ejecución totalmente local en entornos sin conectividad, por ejemplo en laboratorios con requisitos de confidencialidad.

## Benchmarks y rendimiento

| Benchmark | Upstream Base | v1 Expert | v2.0 (recomendado) |
|---|---|---|---|
| GPQA Diamond (198 preguntas) | 129/198 (65,15 %) | 124/198 (62,63 %) | 136/198 (68,69 %) |
| Reparaciones históricas de repositorio (82 tests) | no disponible | 17/82 | 21/82 |
| Cumulative (v1) en reparaciones | no disponible | 20/82 | 21/82 |
| TriviaQA-320 | igualado (con 61 abstenciones calibradas) | 151/320 (+3 sobre Cumulative) | 154/320 |
| MBPP-128 (`q8_0/q8_0`) | no disponible | 93/128 | 93/128 |
| Kernels Triton fusionados verificados en GPU (greedy) | no disponible | 4/10 | 4/10 |
| Suite de estrés 20 runs (`xhigh`, 4096 tokens) | no disponible | 7/20 (10/20 `NO_ANS`, 1/20 bucle) | 10/20 (0/20 bucles, 0/20 `NO_ANS`) |
| MATH-500 L3 (25 problemas estratificados) | no disponible | 1/5 (3/25 bucles, 1.228,9 tokens medios) | 3/5 (0/25 bucles, 690,2 tokens medios) |

Rendimiento de decodificación medido en una RTX 4090 (24 GB) con KV `Q8_0/Q8_0` rotado y ZHA v2: 50,35–51,95 t/s a 128K (+20,5 % a +24,4 % frente a v1) y 63,27–63,91 t/s a 8K (+20,6 % a +21,8 %). Pico de VRAM a 128K: 22,8–22,9 GiB, sin offload a CPU. Error de cuantización del KV: 0,406 % Rel L2 frente a 3,285 % de v1 (`Q5_0/Q5_0`); KL de atención 0,00016 frente a 0,01027.

## Requisitos de hardware

- VRAM estimada: 17,63 GB de pesos en UD-Q4_K_XL más KV cache; con KV `Q8_0/Q8_0` a 128K el pico medido es de 22,8–22,9 GiB en una RTX 4090.
- GPU recomendadas: RTX 4090 (24 GB) validada por el autor para contexto completo de 128K; A100 y H100 no han sido reportadas en la información disponible, aunque por capacidad de VRAM son compatibles.
- Cabe en GPU de consumo: sí, en RTX 4090 de 24 GB con contexto completo; en GPUs de 16 GB requeriría reducir contexto o cuantizar más el KV cache (no documentado por el autor).
- Opciones de despliegue: `llama.cpp` estándar (GGUF V3), con el launcher `Start-Inkling-v2.ps1` incluido; vLLM, Ollama y TGI no están documentados en la información disponible.
- Latencia y throughput: 50,35–51,95 t/s a 128K y 63,27–63,91 t/s a 8K en RTX 4090; reducción de tokens de 1,82× en la suite de estrés y 1,78× en MATH-500 L3 con el runtime v2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA Diamond | Reparaciones SWE | Licencia | Formato |
|---|---|---|---|---|---|---|
| Inkling 2 Mini ML-Knowledge-SWE-ZHA v2.0 | 26,07 B (MoE) | 128K | 68,69 % | 21/82 | Apache 2.0 | GGUF |
| Inkling 2 Mini (upstream base, cuantizado Unsloth) | 26,07 B (MoE) | 128K | 65,15 % | no disponible | Apache 2.0 | GGUF |
| Inkling 2 Mini v1 Expert | 26,07 B (MoE) | 128K | 62,63 % | 17/82 | Apache 2.0 | GGUF |
| Inkling 2 Mini v1 Cumulative | 26,07 B (MoE) | 128K | no disponible | 20/82 | Apache 2.0 | GGUF |

No se dispone en la información proporcionada de comparaciones con modelos de otros desarrolladores de tamaño o categoría similares.

## Limitaciones y advertencias

- Solo soporta inglés según el campo `language` del repositorio; no se declaran capacidades multilingües.
- Riesgo de alucinación inherente a modelos generativos; el autor reporta 61 abstenciones calibradas en TriviaQA, pero no se documentan tasas de alucinación fuera de ese benchmark.
- Riesgo de bucles degenerativos en modos de razonamiento alto: mitigado con el runtime v2 y el DPO de sufijo, pero los resultados del autor muestran 0/20 bucles solo con esa combinación concreta.
- Las mejoras dependen de ediciones sobre una única capa (`blk.23`), lo que puede producir comportamiento desigual fuera de los dominios evaluados (GPQA, SWE, MBPP, TriviaQA, MATH-500).
- Los benchmarks son autoinformados por el autor, con muestras pequeñas (198 preguntas en GPQA, 82 tests, 20 runs de estrés) y sin revisión independiente.
- El contexto de 128K solo se ha validado en RTX 4090 con KV `Q8_0/Q8_0`; otros hardware y configuraciones de KV no están documentados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y la cuantización de Unsloth deben verificarse por separado; no se detallan restricciones adicionales del modelo original de Thinking Machines.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- El repositorio ocupa 105,8 GB e incluye múltiples checkpoints; es necesario seleccionar el archivo v2.0 recomendado y verificar los checksums SHA-256.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tdamre/Inkling-2-Mini-ML-Knowledge-SWE-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantización de origen: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Checkpoint v2.0 recomendado: https://huggingface.co/Tdamre/Inkling-2-Mini-ML-Knowledge-SWE-GGUF/blob/main/Inkling-2-Mini-UD-Q4_K_XL-ML-Knowledge-SWE-ZHA-v2.0.gguf
- Checkpoint Cumulative (v1): https://huggingface.co/Tdamre/Inkling-2-Mini-ML-Knowledge-SWE-GGUF/blob/main/Inkling-2-Mini-UD-Q4_K_XL-ML-Knowledge-SWE-ZHA.gguf
- Checkpoint Expert (v1): https://huggingface.co/Tdamre/Inkling-2-Mini-ML-Knowledge-SWE-GGUF/blob/main/Inkling-2-Mini-UD-Q4_K_XL-ML-Knowledge-SWE-ZHA-expert-shell32-1350-1.35.gguf
- Checksums SHA-256: https://huggingface.co/Tdamre/Inkling-2-Mini-ML-Knowledge-SWE-GGUF/blob/main/SHA256SUMS
- Launcher v2.0: https://huggingface.co/Tdamre/Inkling-2-Mini-ML-Knowledge-SWE-GGUF/blob/main/Start-Inkling-v2.ps1
- Informe completo v2.0: https://huggingface.co/Tdamre/Inkling-2-Mini-ML-Knowledge-SWE-GGUF/blob/main/RESULTS_V2.md
- Resultados GPQA Diamond (JSON): https://huggingface.co/Tdamre/Inkling-2-Mini-ML-Knowledge-SWE-GGUF/blob/main/evals/gpqa-diamond-comparison.json
- Benchmark 128K v2 (JSON): https://huggingface.co/Tdamre/Inkling-2-Mini-ML-Knowledge-SWE-GGUF/blob/main/evals/phase8-v2-128k-bench.json
- Licencia: https://huggingface.co/Tdamre/Inkling-2-Mini-ML-Knowledge-SWE-GGUF/blob/main/LICENSE
