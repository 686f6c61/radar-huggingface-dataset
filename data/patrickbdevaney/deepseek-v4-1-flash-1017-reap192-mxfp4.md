# patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-MXFP4

## Resumen

DeepSeek-V4.1-Flash-1017-REAP192-MXFP4 es un checkpoint derivado del modelo multimodal DeepSeek-V4.1-Flash-1017 en el que se han podado 192 de los 384 expertos enrutados de cada una de las 40 capas del decodificador, conservando exactamente 192 por capa. Lo publica el usuario patrickbdevaney como "master" bit-exacto del que se derivan otras builds (GGUF y Thor) del mismo linaje de poda REAP.

El modelo mantiene la arquitectura original `DeepseekV41ForCausalLM` con torre de visión (ViT de 32 capas) y aligner sin cambios, y conserva intactas las 3 capas de decodificación especulativa DSpark/MTP (128 expertos cada una). Los expertos enrutados supervivientes son copias exactas en MXFP4 del checkpoint base, mientras que el resto de la ruta densa (atención, compressor, indexer, experto compartido) permanece en FP8/BF16/F32 según el original.

Su relevancia es doble: por un lado reduce el tamaño de un modelo MoE de gran escala a 151,6 GiB en disco (frente a los 384 expertos originales), y por otro documenta de forma inusualmente transparente un fallo de su propia puerta de publicación preregistrada, lo que lo convierte en un caso de estudio sobre evaluación de modelos podados. No obstante, el autor advierte de que no se ha ejecutado ningún runtime de serving sobre este master y de que no cabe en dispositivos de 128 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DeepseekV41ForCausalLM` (`model_type: deepseek_v41`), MoE con torre de visión ViT de 32 capas y aligner |
| Parametros totales | 271,8 B en expertos enrutados (40 capas × 192 expertos), más ruta densa y capas DSpark/MTP no podadas; total completo no disponible |
| Parametros activos | 6 expertos enrutados por token más 1 experto compartido (el número de parámetros activos no se detalla) |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings`, YaRN ×16 sobre 65.536); no evaluado más allá de 8K |
| Tipos de cuantizacion | MXFP4 (E2M1 con escala E8M0 por cada 32) en expertos enrutados; FP8 E4M3 con escalas E8M0 en atención, compressor, indexer y experto compartido; BF16 en router, embedding y head; F32 en norms y hyper-connections |
| Idiomas soportados | No disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (46 shards, 162.750.843.576 bytes ≈ 151,6 GiB), más 2 shards Engram adicionales de 189,1 GiB |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal con 40 capas de decodificador y dimensión oculta 5120. Cada capa contiene 192 expertos enrutados (de los 384 originales), de los que se activan 6 por token, más un experto compartido. Incorpora además 3 capas de decodificación especulativa DSpark/MTP con 128 expertos cada una, que no han sido podadas, y tablas de embedding n-gram Engram en las capas 1 y 14, que tampoco se modifican pero no se incluyen en este repositorio.

La poda REAP elimina la mitad de los expertos enrutados por capa según un conjunto de retención (`reap_keepset.json`, sha256 `1ace9b33134a2ca74174952593682e94edbf3c3348b4ac505ff59597a05d49ec`). Los expertos conservados se copian byte a byte del checkpoint base, por lo que no hay recuantización de pesos: el router (`gate.weight`, `gate.bias`, `gate.bias_vl`) se recorta a los expertos supervivientes. No se dispone de datos sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada. Como referencia de fidelidad, frente al modelo sin podar y en modo teacher-forced sobre 185.565 tokens retenidos, la coincidencia top-1 es de 0,798.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline `image-text-to-text`, con torre de visión ViT de 32 capas y aligner).
- Procesamiento de imágenes junto a texto mediante el componente de visión y el aligner, sin cambios respecto al base.
- Decodificación especulativa mediante las 3 capas DSpark/MTP no podadas.
- Soporte de tool calling y decisiones de llamada a herramientas: el autor reporta métricas específicas de "tool-call decision-token kl32" sobre 2.122 llamadas retenidas, lo que indica capacidad de function calling.
- Ejecución de tareas de código y matemáticas: se reportan evaluaciones en KernelBench L1 y tareas de generación de código de formato largo.
- Capacidades multilingües: el autor menciona un dominio multilingüe en sus puertas de evaluación, pero no se detalla el conjunto de idiomas soportados.
- Modo de razonamiento con etiquetas think: no confirmado en la información disponible.

## Casos de uso

- Estudio e investigación de poda de expertos: el repositorio es el master bit-exacto desde el que se derivan las builds GGUF y Thor, por lo que sirve para analizar el efecto de REAP192 a precisión de fuente completa y para generar variantes propias.
- Derivación de cuantizaciones personalizadas: al conservar los expertos en MXFP4 y la ruta densa en FP8/BF16 sin recuantizar, es la referencia adecuada para producir builds GGUF, NVFP4 u otras con trazabilidad exacta respecto al original.
- Evaluación de fidelidad frente al modelo sin podar: con una coincidencia top-1 de 0,798 en teacher-forced sobre 185.565 tokens, permite medir la degradación introducida por la poda en tareas concretas antes de desplegar una build reducida.
- Servicio multimodal en hardware de gran capacidad: para entornos con más de 151,6 GiB de disco y VRAM suficiente (más los 189,1 GiB de tablas Engram), puede atender tareas de image-text-to-text con contexto largo de hasta 1.048.576 tokens, aunque no se ha validado más allá de 8K.
- Integración en pipelines de agentes con tool calling: las métricas de tool-call decision-token kl32 indican que el modelo conserva la capacidad de decidir llamadas a herramientas, apta para flujos multi-paso donde se requiera una build de referencia antes de cuantizar.
- Benchmarking de estrategias de retención de expertos: al existir un conjunto de retención documentado con hash y comparaciones frente a un keep-set aleatorio del mismo tamaño, es útil como línea base en experimentos de selección de expertos.
- Generación de código de formato largo: el autor reporta tasas de truncación (0,163 en la build U312 frente a 0,116 en esta familia), lo que permite usar el modelo para evaluar el compromiso entre fidelidad y bucles en generación de código extensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta métricas internas de fidelidad y de evaluación preregistrada:

| Metrica | Valor |
|---|---|
| Coincidencia top-1 teacher-forced frente al modelo sin podar (185.565 tokens retenidos) | 0,798 |
| L1 kl32 de la build Thor A192 de esta familia (69 filas retenidas) | 0,764 |
| Tool-call decision-token kl32 (2.122 llamadas retenidas) | 0,1469 |
| Tasa de aprobación en tareas libres, pool de dominios (1.922 ítems) | 0,407 |
| Guard | 0,744 |
| Truncación en generación de código largo | 0,116 |
| KernelBench L1 | 0,32 |

Como comparación interna, la build U312-Thor del mismo autor obtiene L1 kl32 0,490, tool-call kl32 0,0649, tasa de aprobación 0,460, guard 0,816, truncación 0,163 y KernelBench L1 0,18.

## Requisitos de hardware

- Disco: 151,6 GiB para los 46 shards safetensors, más 189,1 GiB adicionales si se añaden las tablas Engram del modelo base (unos 340 GiB en total).
- VRAM para inferencia: no disponible; el autor indica que el master no cabe en un dispositivo de 128 GB y que no se ha ejecutado ningún runtime de serving sobre él.
- GPU recomendadas: no especificadas para este master. Las builds derivadas están orientadas a Jetson AGX Thor de 128 GB (build Thor) y a llama.cpp (build GGUF). El repositorio incluye recetas investigadas, no probadas, para DGX Spark, RTX 50/40/30, configuraciones multi-GPU, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct, Intel Arc y CPU.
- Cabe en GPU de consumo: no en su forma actual; las builds cuantizadas derivadas (GGUF de 85,6 GiB, Thor de 106,9 GiB) reducen el requisito, pero siguen por encima de GPUs de consumo típicas.
- Opciones de despliegue: transformers para carga del checkpoint; las builds derivadas usan un servidor CUDA puro (Thor) y una rama de llama.cpp (`deepseek-v4.1-reap-thor`) para GGUF. No se ha validado vLLM, TGI ni Ollama sobre este master.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| REAP192-MXFP4 (este) | 271,8 B en expertos enrutados (192/384 por capa) | 1.048.576 (no evaluado >8K) | Top-1 0,798 frente al base; L1 kl32 0,764 | MIT | Hugging Face, 152 descargas |
| REAP192-Thor | Mismos expertos podados, cuantizados Q2_K/Q3_K (2,83 bpw) | 1.048.576 | Mismas métricas de familia (L1 kl32 0,764) | MIT | Hugging Face, 106,9 GiB, recomendado para Thor |
| REAP192-GGUF | Mismos expertos podados, I-quant (2,46 bpw) | 1.048.576 | No disponible | MIT | Hugging Face, 85,6 GiB, rama llama.cpp |
| DeepSeek-V4.1-Flash-1017 (base) | 384 expertos enrutados por capa | 1.048.576 | Referencia sin podar | MIT | Hugging Face, `deepseek-ai` |

Las tres builds REAP192 comparten conjunto de retención y arquitectura; difieren en precisión y runtime. El modelo base sin podar es el término de comparación natural, pero no se dispone de sus métricas de benchmarks públicas en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint falló su puerta de publicación preregistrada: no superó a un keep-set aleatorio del mismo tamaño en kl32 por un margen significativo. El propietario enmendó la regla el 2026-10-24, después de ver el resultado, para excluir el dominio multilingüe; el checkpoint pasa bajo esa enmienda y se publicó con ella.
- No se ha ejecutado ningún runtime de serving sobre este master y no cabe en dispositivos de 128 GB.
- El contexto declarado es de 1.048.576 tokens, pero no se ha evaluado más allá de 8K tokens.
- Las tablas Engram de las capas 1 y 14 no están incluidas y son necesarias para el funcionamiento completo (añaden 189,1 GiB).
- La poda reduce la fidelidad: coincidencia top-1 de 0,798 frente al modelo sin podar en teacher-forced, con degradación esperable en tareas sensibles a los expertos eliminados.
- La build U312-Thor del mismo autor supera a esta familia en fidelidad y tasa de aprobación, aunque empeora en truncación de código largo y KernelBench L1; conviene evaluar cuál usar según la tarea.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Restricciones de licencia: MIT heredada del base, sin restricciones comerciales conocidas; el archivo LICENSE se copia sin cambios.
- No hay repack NVFP4 de este master; el autor indica que solo habría diferido en una ganancia de "heal" que fue rechazada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-MXFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Build Thor recomendada para Thor: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-Thor
- Build GGUF: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-GGUF
- Build U312-Thor: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-Thor
- Dataset de puntuaciones U312: https://huggingface.co/datasets/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-eval-scores
- Repositorio de trabajo y documento S10: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/blob/main/docs/S10_WRITEUP.md
- Recetas de portabilidad: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/tree/main/PORTING
- Servidor CUDA puro: https://github.com/patrickbdevaney/deepseek-v4.1-flash-cuda-server
- Rama de llama.cpp: https://github.com/patrickbdevaney/llama.cpp/tree/deepseek-v4.1-reap-thor
- Papers referenciados en los tags: arXiv:2510.13999 y arXiv:2609.18916
