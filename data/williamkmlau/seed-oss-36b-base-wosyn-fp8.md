# williamkmlau/Seed-OSS-36B-Base-woSyn-FP8

## Resumen

`williamkmlau/Seed-OSS-36B-Base-woSyn-FP8` es una cuantización en FP8 dinámico del modelo base `ByteDance-Seed/Seed-OSS-36B-Base-woSyn`, publicado por un tercero (williamkmlau) y no por el equipo original de ByteDance. El modelo subyacente es un transformer denso de 36.151.104.512 parámetros (unos 36,15 mil millones) entrenado por ByteDance Seed, en su variante "woSyn", es decir, sin los datos sintéticos que incorporan otras versiones de la familia Seed-OSS.

El checkpoint aplica el esquema `FP8_DYNAMIC` de `compressed-tensors` con pesos en FP8 E4M3 y activaciones FP8 dinámicas, sin necesidad de conjunto de calibración, y mantiene en BF16 la cabeza de salida (`lm_head`), los embeddings, las capas de normalización y todos los ficheros auxiliares del tokenizador y de configuración. Esta técnica reduce la huella de pesos desde el tamaño original a 37,751 GB repartidos en 8 shards, una cifra en línea con un modelo denso de 36B en precisión reducida.

Es relevante porque permite desplegar un modelo de 36B en GPUs con menos memoria que las exigidas por BF16 y porque el formato `compressed-tensors` FP8 es detectado automáticamente por vLLM (versión 0.16.0 o superior), lo que facilita la puesta en producción con kernels Cutlass FP8. El modelo está orientado a generación de texto conversacional y hereda la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Seed-OSS, campo `architectures` de tipo `seed_oss`; detalle de capas no disponible) |
| Parametros totales | 36.151.104.512 (36,15B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 8192`) |
| Tipos de cuantizacion | FP8 dinámico (`compressed-tensors` `FP8_DYNAMIC`): pesos FP8 E4M3 + activaciones FP8 dinámicas; `lm_head`, `embed_tokens` y layer norms en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (8 shards, 37,751 GB / 35,159 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 36,15B parámetros perteneciente a la familia Seed-OSS de ByteDance Seed; la info disponible solo identifica la arquitectura como `seed_oss` y no detalla número de capas, dimensión de atención ni mecanismos internos. La variante "woSyn" corresponde a un modelo base sin datos sintéticos en su entrenamiento, lo que lo diferencia de otras versiones de la familia.

Sobre el checkpoint cuantizado, el proceso aplica `QuantizationModifier(targets="Linear", scheme="FP8_DYNAMIC", ignore=["lm_head"])` con `llmcompressor==0.11.0` y `compressed-tensors==0.16.0` sobre `transformers==4.57.6`, partiendo del commit `ec5915c05e19d2b6faaf5cd215048dbc04f60d98` del modelo base. La cuantización es de solo pesos y activaciones, sin conjunto de calibración, y preserva sin tocar la cabeza de salida, los embeddings, las capas de normalización, el `generation_config.json`, el tokenizador, el `chat_template.jinja` y `eos_token_id=2`. No hay datos en la información proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni procesos de RLHF o DPO; al ser un modelo base, no se le aplica alineación de instrucciones.

## Capacidades

- Generación de texto autoregresiva en modo base, sin fine-tuning de instrucciones ni plantilla de chat activa (el modelo base no incluye `chat_template` propio; el checkpoint preserva el del modelo fuente).
- Procesamiento de secuencias conversacionales: el pipeline es `text-generation` con la etiqueta `conversational`, aunque las capacidades conversacionales reales dependen del modelo base, no de la cuantización.
- Razonamiento y matemáticas: capacidades heredadas del modelo base Seed-OSS-36B; no se dispone de evaluaciones publicadas en la información disponible.
- Generación de código: no hay evidencia en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el campo `languages` no está rellenado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Optimización de inferencia: pesos FP8 que permiten menor huella de memoria y, con vLLM >= 0.16.0, auto-detección de `compressed-tensors` y kernel `CutlassFP8ScaledMMLinearKernel`.

## Casos de uso

- Generación de texto en producción con restricciones de memoria: el formato FP8 reduce los pesos a 37,751 GB, lo que permite servir un modelo de 36B en GPUs que no podrían alojar la versión BF16 (≈72 GB). Basta con desplegar con vLLM y dejar que detecte el esquema `compressed-tensors`.
- Fine-tuning periférico o adaptación con LoRA: al ser un modelo base sin alineación, sirve como punto de partida para fine-tuning supervisado en dominios específicos; la cuantización FP8 del checkpoint es útil para inferencia, pero para entrenamiento se recomienda partir del modelo base original en BF16.
- Servicio con prefix caching para cargas con prompts repetidos: la configuración de vLLM sugerida (`--enable-prefix-caching --gpu-memory-utilization 0.95`) permite reutilizar prefijos comunes en aplicaciones de Q&A sobre documentos o plantillas de prompt largas.
- Inferencia en entornos con GPU consumer o de gama media: un modelo de 36B en FP8 requiere alrededor de 40 GB de VRAM (pesos de 37,751 GB más overhead de KV cache), de modo que encaja en una RTX 4090 de 48 GB, en una A6000/A40 de 48 GB o en dos GPU de 24 GB repartiendo el modelo.
- Evaluación de la familia Seed-OSS para selección de modelos: este checkpoint cuantizado es una referencia para comparar la pérdida de precisión de FP8 frente al baseline BF16 en tareas de generación de texto, sin necesitar la variante con datos sintéticos.
- Despliegue con `endpoints_compatible`: la etiqueta indica compatibilidad con infraestructuras de endpoints estándar basadas en la API de Hugging Face, lo que facilita su integración en plataformas gestionadas que consuman modelos `compressed-tensors`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM aproximada para inferencia en FP8: pesan 37,751 GB los pesos; con overhead de búfer y una ventana de KV cache dependiente de la longitud de contexto, conviene prever al menos 40-44 GB para longitudes de 8K o similares (la config recomendada usa `--gpu-memory-utilization 0.95`).
- GPU recomendadas: una GPU de 48 GB (A6000, A40, L40S o RTX 4090 de 48 GB) permite servirlo en una sola tarjeta; H100 (80 GB) y A100 (80 GB) dejan margen amplio para longitudes de contexto mayores y concurrencia.
- Cabe en consumer GPU: sí, en una RTX 4090 de 48 GB; en GPUs de 24 GB requiere tensor parallel entre dos tarjetas.
- Opciones de despliegue: vLLM >= 0.16.0 (recomendado y probado en la config del autor, con `--dtype bfloat16 --max-model-len 8192 --enable-prefix-caching`); llama.cpp/Ollama no soportan directamente `compressed-tensors` FP8, por lo que habría que convertir a GGUF partiendo del modelo base original o de una cuantización derivada; TGI no está documentado en la información disponible.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas en la información proporcionada.
- Nota: la etiqueta `llm-compressor` y la versión de toolchain sugerida (`llmcompressor==0.11.0`, `compressed-tensors==0.16.0`, `transformers==4.57.6`) deben respetarse para evitar incompatibilidades al cargar el checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| williamkmlau/Seed-OSS-36B-Base-woSyn-FP8 (este) | 36,15B | No disponible | FP8 `compressed-tensors`, 37,751 GB | Apache 2.0 | Hub, repo privado/tercero, 0 descargas |
| ByteDance-Seed/Seed-OSS-36B-Base-woSyn (base) | 36,15B | No disponible en la informacion | Pesos originales (BF16 por defecto en el modelo base) | Apache 2.0 | Hub oficial de ByteDance-Seed |
| Variantes de Seed-OSS-36B con datos sinteticos (referencia de familia) | 36,15B | No disponible en la informacion | Original / cuantizaciones comunitarias | Apache 2.0 | Hub oficial |
| Modelos densos de ~35B en FP8 (categoria general; sin datos concretos en la informacion) | ~30-40B | No disponible | FP8 | Variable | Variable |

La comparativa detallada con benchmarks no está disponible porque la información proporcionada no incluye datos de evaluación del modelo base ni de este checkpoint.

## Limitaciones y advertencias

- Es un checkpoint de terceros (`williamkmlau`), con 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia de validación comunitaria; para producción conviene verificar la calidad del checkpoint frente al baseline en BF16.
- Modelo base sin alineación de instrucciones: espera completions de texto, no prompts conversacionales; el `eos_token_id=2` es específico y hay que respetarlo para evitar bucles de generación.
- La cuantización FP8 puede introducir degradación de calidad frente a BF16, especialmente en tareas sensibles a precisión numérica (razonamiento matemático, código, extracción estructurada); no hay benchmarks publicados que la cuantifiquen.
- La variante "woSyn" excluye datos sintéticos del entrenamiento; cualquier comparación con la versión con datos sintéticos debe tener en cuenta esa diferencia.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor del checkpoint no ofrece garantías ni soporte; el modelo base conserva su propia atribución.
- Idiomas no declarados: el campo de idiomas está vacío, por lo que no hay garantías de cobertura multilingüe.
- El contexto no está documentado; el ejemplo de despliegue fija `--max-model-len 8192`, por lo que usar ventanas mayores requiere validar estabilidad y costo de memoria.
- `lm_head` y `embed_tokens` se mantienen en BF16, así que la demanda de memoria no es exactamente la de un FP8 puro.
- Riesgo de alucinación: inherente a cualquier modelo base generativo; sin benchmarks ni evaluación, debe tratarse con cautela en aplicaciones factuales.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/williamkmlau/Seed-OSS-36B-Base-woSyn-FP8
- Modelo base: https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Base-woSyn
- Repositorio `compressed-tensors` (formato de cuantización): https://github.com/vllm-project/compressed-tensors
- Herramienta `llm-compressor`: https://github.com/vllm-project/llm-compressor
- vLLM (motor de inferencia recomendado): https://github.com/vllm-project/vllm
- No se han encontrado papers, blogs o demos adicionales en la información proporcionada.
