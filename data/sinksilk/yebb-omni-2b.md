# sinksilk/Yebb-Omni-2B

## Resumen

Yebb-Omni-2B es un modelo fundacional multimodal de 2.009.500.160 parámetros desarrollado por el usuario sinksilk y publicado bajo licencia Apache 2.0. Se presenta como el primer lanzamiento público de una familia "Yebb" construida desde cero en aproximadamente dos meses sobre 48 NPU Huawei Ascend 910B3, sin GPUs NVIDIA, cubriendo desde la curación de datos hasta el preentrenamiento, la extensión de contexto a 128K, el SFT multimodal y el RL verificable con GRPO.

El modelo combina un backbone híbrido local/global de 26 bloques Transformer (18 capas de atención local en chunks de 4.096 tokens y 8 capas de atención global completa) con GQA 20Q/4KV, QK-Norm y un mecanismo de puerta sigmoide por cabeza. Incorpora un módulo desacoplado denominado OmniBridge de 21,9M de parámetros con proyectores de visión, audio y una cabeza de clic para GUI grounding, además de torres de percepción opcionales y "stripped" (visión de 331M y audio de 186M).

Su relevancia actual radica en la eficiencia de tokens: con unos 140.000 millones de tokens de preentrenamiento (menos del 2% de los presupuestos industriales típicos de 7T–36T), el autor reporta resultados superiores a Qwen1.5-1.8B-Chat, Qwen1.5-4B-Chat y UI-TARS-2B-SFT en todos los benchmarks de matemáticas y código evaluados, y mejoras notables en MATH-500 frente a Qwen2-VL-2B y Qwen2.5-Omni-3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido local/global (26 bloques: 18 capas de atención local en chunks de 4.096 tokens + 8 capas de atención global en índices 0, 3, 7, 11, 15, 19, 23, 25), GQA 20Q/4KV con head_dim=128, QK-Norm, puerta sigmoide por cabeza, Value Anchor en capa 1 |
| Parametros totales | 2.009.500.160 (backbone) + 21.905.408 (OmniBridge); torres de percepción opcionales: visión 331,4M y audio 186,4M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131K máximo (base 32K con YaRN 4x, theta=1e6); evaluación needle-in-a-haystack hasta 130K |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Inglés (en) y chino (zh); vocabulario BPE bilingüe propio de 65.536 tokens |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16); towers opcionales en `vision_tower.safetensors` y `audio_tower.safetensors` |

## Arquitectura y entrenamiento

El backbone es un Transformer de 26 capas con dimensión oculta D=2560 y FFN=7168, sin sesgos, con embeddings atados (tied embeddings). La atención combina 18 capas locales que operan sobre chunks de 4.096 tokens y 8 capas globales de atención completa, con QK-Norm y una puerta sigmoide por cabeza que modula la salida. Las capas globales incorporan un Value Anchor residual en la capa 1. La codificación posicional usa 3D M-RoPE con 24/20/20 pares para t/h/w y extensión YaRN 4x con theta=1.000.000 para alcanzar 131K tokens.

El entrenamiento se realizó desde cero sobre unos 140.000 millones de tokens con un vocabulario BPE bilingüe propio de 65.536 tokens (eficiencia reportada de 0,41 tok/char en chino). El pipeline cubre preentrenamiento, extensión de contexto a 128K, SFT multimodal y RL verificable con GRPO en "active-zone". El módulo OmniBridge (21,9M parámetros) desacopla tres componentes: proyector visual (9,4M), proyector de audio (7,3M) y cabeza de clic GUI (5,1M, con pérdida de caja en intervalo 0..1000). Las torres de percepción se distribuyen por separado y "stripped" de pesos de terceros. En infraestructura, el autor reporta 53,05% de MFU sostenido, 602,7K tok/s activos (623,7K con varlen packing), p95/p50=1,017, 36,3 GB de HBM pico y reanudación atómica con 48 shards en FP32+AdamW.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Razonamiento matemático con formato de respuesta en caja (`\boxed{}`) y resolución paso a paso.
- Generación de código y proxy de tareas tipo SWE (estructura de archivos, símbolos y diffs).
- Contexto largo nativo de hasta 131K tokens con recuperación tipo needle-in-a-haystack (119/120 reportado).
- Capacidades multimodales modulares mediante OmniBridge: proyección visual y de audio con torres opcionales.
- GUI grounding: predicción de clics en intervalo 0..1000 mediante `predict_click_from_hidden(...)`.
- Inyección de embeddings multimedia mediante `inject_media_embeds(...)`.
- RL verificable (GRPO) aplicado al entrenamiento, con anclaje en las 8 capas globales para preservar el rendimiento en contexto largo.
- Compatible con `transformers` y con endpoints (tag `endpoints_compatible`), requiriendo `trust_remote_code=True`.

## Casos de uso

- Atención al cliente bilingüe (inglés/chino): el modelo gestiona conversaciones multi-turno con hasta 131K tokens de contexto, lo que permite mantener historiales extensos y documentación de referencia sin truncar.
- Resolución de problemas matemáticos en pipelines educativos: el formato de respuesta en caja y el entrenamiento con RL verificable lo hacen adecuado para generar soluciones paso a paso evaluables automáticamente.
- Generación de código en producción: soporta generación de funciones y diffs estructurados, integrable en pipelines de revisión o asistentes de IDE para repositorios pequeños o medianos.
- Agentes GUI y automatización de escritorio: la cabeza de clic con salida en intervalo 0..1000 permite mapear predicciones a coordenadas de pantalla para tareas de grounding de interfaz.
- Procesamiento de documentos largos con recuperación: la ventana de 131K y el rendimiento needle-in-a-haystack reportado (119/120) lo hacen apto para resumen y QA sobre contratos, informes o manuales extensos.
- Análisis multimodal ligero en entornos con recursos limitados: con torres de visión y audio opcionales y un backbone de 2B, se puede desplegar en una sola GPU consumer para tareas de descripción de imágenes o transcripción asistida.
- Evaluación e investigación en eficiencia de entrenamiento: su escala de 140B tokens y su entrenamiento íntegro en Ascend 910B3 lo convierten en referencia para estudios de reproducibilidad y eficiencia de tokens.

## Benchmarks y rendimiento

| Modelo | Params | Tokens preentrenamiento | GSM8K | MATH-500 | HumanEval | MBPP | BigCodeBench | SWE Proxy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen1.5-1.8B-Chat | 1,8B | ~3T | 22,0 | 4,8 | 17,1 | 19,8 | 1,7 | 3,3 |
| Qwen1.5-4B-Chat | 4,0B | ~3T | 41,6 | 7,6 | 34,1 | 39,7 | 10,0 | 15,0 |
| UI-TARS-2B-SFT | 2,0B | ~7T | 43,3 | 13,0 | 27,4 | 32,3 | 4,0 | 4,0 |
| Qwen2-VL-2B | 2,2B | ~7T | 62,3 | 18,6 | 36,0 | 45,5 | 8,7 | 12,3 |
| Qwen2.5-Omni-3B | 3,0B | ~18T | 45,6 | 24,4 | 64,6 | 65,4 | 22,7 | 34,0 |
| Yebb-Omni-2B | 2,0B | ~0,14T | 46,3 | 36,6 | 42,7 | 48,3 | 13,7 | 20,7 |

Notas del autor: los tokens de preentrenamiento son aproximados según cifras públicas; BigCodeBench se evaluó en sandbox local offline (algunos paquetes de terceros no disponibles); el SWE Proxy es un proxy estructurado de archivos/símbolos/diff sobre SWE-bench Lite, no tasa de ejecución en Docker.

Resultados adicionales reportados en needle-in-a-haystack: 119/120 global (standard_chat 59/60, novel_heldout 60/60, 20/20 a 130K). La model card menciona también un resumen alineado con MiniCPM de 12 benchmarks (Text-6 Mean, VL-OC-6 Mean), pero los valores completos no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,1 GB solo para pesos del backbone (2,01B × 2 bytes), más overhead de activaciones y KV cache; con contexto de 131K la KV cache crece de forma significativa y conviene cuantizar o limitar la ventana.
- Torres de percepción opcionales: visión 331,4M BF16 (~0,66 GB) y audio 186,4M BF16 (~0,37 GB).
- GPU recomendadas: el modelo se entrenó en Ascend 910B3 (48 NPU, 36,3 GB HBM pico), pero para inferencia cabe holgadamente en GPUs consumer como RTX 4090 (24 GB) o incluso RTX 3090/4080 en BF16 para contexto moderado.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (ruta oficial documentada); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible, y el código personalizado (`custom_code`) puede complicar su soporte en esos motores.
- Latencia y throughput: no se publican cifras de inferencia; el autor reporta 602,7K tok/s activos de entrenamiento (623,7K con varlen packing) y 349,9 s para una evaluación completa de 17 benchmarks sobre 48 NPUs, datos de entrenamiento/evaluación y no de producción.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Licencia | Disponibilidad | Puntos fuertes |
|---|---:|---|---|---|---|
| Yebb-Omni-2B | 2,0B | 131K | Apache 2.0 | Hugging Face (transformers) | Eficiencia de tokens, contexto largo, multimodal modular, MATH-500 36,6 |
| Qwen2-VL-2B | 2,2B | 32K (nativo) | Apache 2.0 | Hugging Face | GSM8K 62,3 superior; ecosistema maduro |
| Qwen2.5-Omni-3B | 3,0B | 32K (nativo) | Apache 2.0 | Hugging Face | HumanEval 64,6 y MBPP 65,4 superiores; mayor presupuesto de entrenamiento |
| UI-TARS-2B-SFT | 2,0B | no disponible | no disponible | Hugging Face | Especializado en GUI; superado en todos los benchmarks reportados por Yebb-Omni-2B |

El modelo destaca en MATH-500 (+18,0 pp sobre Qwen2-VL-2B y +12,2 pp sobre Qwen2.5-Omni-3B) y en contexto largo (131K frente a los 32K nativos de los Qwen comparados), mientras queda por detrás de Qwen2.5-Omni-3B en HumanEval, MBPP, BigCodeBench y SWE Proxy, y de Qwen2-VL-2B en GSM8K.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se reporta cobertura de castellano ni de otras lenguas.
- Riesgo de alucinación no cuantificado; no se publican evaluaciones de factualidad ni de calibración.
- Sesgos no documentados: la model card no incluye análisis de sesgos ni de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el código personalizado (`custom_code`) y las torres opcionales tienen avisos propios (`NOTICE`) que conviene revisar antes de producción.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; debe auditarse en entornos sensibles.
- El soporte en motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI) no está documentado y puede requerir trabajo adicional por el código personalizado.
- El SWE Proxy no es una tasa de ejecución real en Docker; los resultados de BigCodeBench se obtuvieron en sandbox offline con paquetes faltantes, lo que limita la comparabilidad.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; se trata de un lanzamiento reciente sin validación independiente de la comunidad.
- La ventana de 131K exige gestión cuidadosa de la KV cache; en GPUs consumer con contexto completo puede haber problemas de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/sinksilk/Yebb-Omni-2B
- Repositorio de código: no disponible
- Paper: no disponible
- Blog o demo: no disponible
