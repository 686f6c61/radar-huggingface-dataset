# Xylolabs/Qwen2.5-14B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-NVFP4 es una cuantización NVFP4 (4 bits de peso) del modelo Qwen/Qwen2.5-14B-Instruct, publicada por Xylolabs sobre la revisión `cf98f3b3bb` del modelo original. Emplea el formato ModelOpt `W4A16_NVFP4`: los pesos lineales se almacenan en 4 bits con escalas NVFP4 mientras que `embed_tokens`, `lm_head` y las capas de normalización permanecen en BF16. El resultado pesa 10,548 GB repartidos en tres shards, frente a los aproximadamente 28 GB que ocuparía el modelo en BF16.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue con una huella de memoria un 62% menor que BF16 manteniendo una fidelidad medida frente al original: divergencia KL media de 0,04863, acuerdo top-1 del 92,42% y una perplejidad en WikiText-2 de 6,4 frente a 5,6 en BF16 (un 14% superior), mientras que en texto held-out la diferencia se reduce al 1% (8,6 frente a 8,6). El autor documenta que la pérdida extra se concentra en los pasajes que BF16 predice mejor: en las ocho ventanas de menor perplejidad (3,8 de media) esta cuantización alcanza 4,7, y en las otras ocho 8,7 frente a 8,3.

En cuanto al modelo base, Qwen2.5-14B-Instruct es un transformer decoder-only de 14.000 millones de parámetros con ventana de contexto nativa de 32.768 tokens y licencia Apache 2.0, orientado a generación de texto conversacional. La cuantización NVFP4 está pensada para hardware NVIDIA Blackwell y Hopper con soporte de FP4 y se sirve con vLLM usando `--quantization modelopt_fp4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizacion NVFP4 W4A16 con ModelOpt sobre Qwen2.5-14B-Instruct |
| Parametros totales | 14B (modelo base); pesos cuantizados de 10,548 GB en 3 shards |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | NVFP4 (W4A16) con ModelOpt; `embed_tokens`, `lm_head` y layer norms en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada (heredados del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards), libreria transformers, compatible con text-generation-inference y endpoints |

Otros metadatos: ID del repositorio `Xylolabs/Qwen2.5-14B-Instruct-NVFP4`, autor Xylolabs, pipeline `text-generation`, 447 descargas y 0 likes en el momento de la consulta, tamano del repo 10,5 GB, creado el 13-12-2026 y actualizado el 23-12-2026.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-14B-Instruct: un transformer decoder-only denso con atención por causalidad, normalización RMSNorm y embeddings ligados o separados según el diseño de la familia Qwen2. No se ha realizado entrenamiento adicional por parte de Xylolabs; el proceso aplicado es únicamente de cuantización post-entrenamiento (PTQ) en formato NVFP4 con ModelOpt (`W4A16_NVFP4`), dejando en precisión BF16 las capas de embedding, la cabeza de salida y las normalizaciones para limitar la degradación.

El detalle técnico relevante es cómo se aplican las escalas: la release actual (22-12-2026) unifica en una sola escala las capas que vLLM fusiona (`qkv_proj`, `gate_up_proj`), de modo que las escalas usadas en inferencia coinciden con las que emplea el motor de vLLM. Los benchmarks de fidelidad publicados se calcularon con esas escalas aplicadas por vLLM, sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas held-out de 512 tokens. El modelo base se entrenó con datos multilingües y con un pipeline de post-entrenamiento que incluye instrucción conversacional, si bien la repositorio no detalla composición de datos, número de tokens, ni fases de RLHF o DPO.

No se reporta en la informacion disponible si el modelo base incorpora decodificación especulativa, atención lineal u otras innovaciones más allá de las propias de Qwen2.5.

## Capacidades

- Generación de texto conversacional multi-turno por herencia del modelo base Qwen2.5-14B-Instruct.
- Razonamiento y generación de código, capacidades presentes en Qwen2.5-Instruct aunque no verificadas específicamente en esta cuantización.
- Matematicas y resolucion de problemas, heredadas del modelo base.
- Soporte de tool calling y function calling del modelo base: no documentado en la repositorio; se asume el de Qwen2.5-Instruct.
- Modo thinking: no documentado; Qwen2.5-Instruct no incorpora modo de razonamiento con etiquetas think, por lo que se asume ausente salvo indicación contraria.
- Multilingue: idiomas exactos no disponibles en la información proporcionada; el modelo base cubre múltiples idiomas.
- Compatible con text-generation-inference y endpoints de Hugging Face.
- Cuantización optimizada para inferencia en GPUs NVIDIA Blackwell y Hopper con kernels FP4 en vLLM (`modelopt_fp4`).

## Casos de uso

- Atención al cliente automatizada: con 32.768 tokens de contexto, el modelo sostiene conversaciones largas y recuperación de información de histórico sin truncar; la cuantización NVFP4 reduce el espacio de memoria a 10,5 GB, permitiendo instancias más densas por GPU.
- Generación de código en producción: hereda las capacidades de código de Qwen2.5-14B-Instruct; su tamaño permite desplegar el servicio en una única GPU H200 o B200 con margen para concurrencia, integrándolo como backend de completado en pipelines de CI/CD o asistentes internos.
- Asistentes de razonamiento y resumen documental: el contexto de 32k acepta informes, contratos o PDFs convertidos a texto y permite resúmenes y preguntas y respuestas sobre ellos con una calidad cercana al BF16 (1% de perplejidad extra en texto held-out).
- Clasificación y enrutado de consultas: como modelo de tamaño medio, puede actuar como enrutador de tareas antes de invocar modelos mayores, con latencia baja y coste de memoria reducido.
- Prototipado y evaluación en entornos con VRAM limitada: permite ejecutar un 14B en una tarjeta con 16-24 GB cuantizada frente a los ~28 GB del BF16, útil para experimentación en laboratorios.
- Traducción y generación multilingüe: aunque la lista de idiomas no está documentada en la repositorio, el modelo base multilingüe de Qwen2.5 admite redacción en español y otros idiomas con el matiz de que la cuantización introduce mayor deriva en pasajes de baja perplejidad.
- Evaluación offline de fidelidad de cuantizaciones: el autor publica scripts y datos de KL y acuerdo top-1 (BENCHMARKS.md, accuracy-by-size.csv), lo que hace útil el modelo como referencia de cómo se comporta NVFP4 frente a BF16 en tareas concretas.

## Benchmarks y rendimiento

Los datos publicados provienen de la model card y comparan la cuantización con la versión BF16 de Qwen/Qwen2.5-14B-Instruct en NVIDIA H200.

| Metrica | NVFP4 (W4A16) | BF16 | Diferencia |
|---|---:|---:|---:|
| Tamano | 10,55 GB | ~28 GB | -62% |
| WikiText-2 KL | 0,05941 | - | - |
| Chat KL | 0,06635 | - | - |
| Held-out KL | 0,02012 | - | - |
| KL media | 0,04863 | - | - |
| Acuerdo top-1 | 92,42% | - | - |
| Respuestas exactas | 7/7 | 7/7 | 0 |
| Perplejidad WikiText-2 | 6,4 | 5,6 | +14% |
| Perplejidad held-out | 8,6 | 8,6 | +1% |
| Perplejidad en 8 ventanas de menor PPL | 4,7 | 3,8 | +24% |
| Perplejidad en otras 8 ventanas | 8,7 | 8,3 | +5% |

Las métricas se calcularon sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens, con las escalas de pesos que aplica vLLM. La perplejidad se midió en H200 con los pesos only (sin escalado adicional). No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: los pesos ocupan 10,548 GB en disco; el consumo real en ejecución debe sumar KV cache y overhead del motor. Con 32k tokens de contexto y batch moderado, la VRAM efectiva rondará los 14-18 GB, aunque el dato no está documentado por el autor.
- GPU compatibles: el formato NVFP4 requiere kernels FP4; el autor lo ejecuta en NVIDIA H200 (Hopper). Se espera soporte en Blackwell (B200, RTX 50) por sus unidades FP4 nativas; GPUs más antiguas (A100, RTX 4090, L40) no soportan NVFP4 de forma nativa y no están documentadas en la repositorio.
- Cabe en consumer GPU: el peso de 10,5 GB cabe en tarjetas de 16 GB o más solo si el backend soporta NVFP4; en tarjetas Ampere o Ada probablemente no se pueda usar este checkpoint y convendría GGUF o AWQ.
- Despliegue: vLLM 0.35.0 con `vllm serve Xylolabs/Qwen2.5-14B-Instruct-NVFP4 --quantization modelopt_fp4 --max-model-len 32768`; también figura soporte de TGI y endpoints por los tags, sin documentación específica.
- Latencia y throughput: no disponibles; el autor indica que el comando de vLLM arranca en una NVIDIA H200 pero no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Rendimiento frente a BF16 |
|---|---|---|---:|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-NVFP4 | 14B | 32.768 | NVFP4 W4A16, 10,55 GB | Apache 2.0 | KL media 0,04863; top-1 92,42%; PPL WikiText-2 +14% |
| Qwen/Qwen2.5-14B-Instruct (BF16) | 14B | 32.768 | BF16, ~28 GB | Apache 2.0 | Referencia; PPL WikiText-2 5,6; held-out 8,6 |
| Otras cuantizaciones de Qwen2.5-14B (AWQ, GPTQ, GGUF) | 14B | 32.768 | 4-8 bits segun metodo | Apache 2.0 (heredada) | No disponible en la informacion proporcionada |

La comparativa frente a GPTQ o AWQ no puede hacerse con datos numéricos de esta búsqueda. La ventaja diferencial de esta versión es el soporte nativo de FP4 en Hopper y Blackwell, con la fidelidad medida frente a BF16 detallada en BENCHMARKS.md.

## Limitaciones y advertencias

- La cuantización degrada especialmente los pasajes de menor perplejidad del modelo original (4,7 frente a 3,8 en BF16), por lo que tareas que dependan de predicciones muy precisas del modelo completo pueden notar la diferencia.
- La perplejidad en WikiText-2 es un 14% superior a BF16; en dominios cercanos al entrenamiento (held-out) la diferencia baja al 1%, pero conviene validar sobre datos propios.
- Requiere hardware con soporte NVFP4 (Hopper/Blackwell) y un vLLM reciente (documentado con 0.35.0 y `--quantization modelopt_fp4`); no se garantiza ejecución correcta en versiones antiguas ni en backends como llama.cpp u Ollama.
- No se documentan sesgos específicos; el modelo base Qwen2.5 arrastra los sesgos de sus datos de entrenamiento, no evaluados aquí.
- Riesgo de alucinación: propio de los modelos de 14B con instrucción, no mitigado por la cuantización; la repo no incluye evaluaciones de alucinación.
- La lista de idiomas no está disponible en la información proporcionada; en caso de necesitar idiomas distintos al inglés o chino, comprobar el comportamiento del modelo base.
- Licencia Apache 2.0 de la cuantización y del modelo base; se recomienda conservar el aviso NOTICE y citar la revisión `cf98f3b3bbb457ad9e2bb7baf9a0125b6b88caa8`.
- Los pesos se actualizaron el 22-12-2026 unificando escalas; cualquier caché previa de la versión antigua conviene invalidarla.
- El autor indica que los números de fidelidad dependen de aplicar las escalas correctas en vLLM; usar otra ruta de inferencia puede dar resultados distintos a los publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Guía de ejecución del model zoo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio de Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- License: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-NVFP4/blob/main/NOTICE
