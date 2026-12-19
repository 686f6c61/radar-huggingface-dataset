# unl-reset/muse-ratio-news-vila-lr1e-4-s42

## Resumen

`unl-reset/muse-ratio-news-vila-lr1e-4-s42` es un checkpoint experimental de tipo "unlearning" (olvido selectivo) construido sobre el modelo base `muse-bench/MUSE-news_target` y afinado con el conjunto de datos `muse-bench/MUSE-News`. Lo publica el usuario `unl-reset` en Hugging Face dentro del ecosistema del benchmark MUSE (Machine Unlearning Six-way Evaluation), orientado a medir la capacidad de eliminar conocimiento concreto de un modelo sin degradar su rendimiento general.

El modelo tiene 6.738.415.616 parámetros (aproximadamente 6,7 mil millones) y se distribuye en formato `safetensors` con arquitectura Llama, licencia `llama2`. El checkpoint corresponde a un experimento concreto: ratio "vila", learning rate 1e-4, semilla 42, entrenado durante 8 épocas, con el umbral de retención ("retain threshold") **no satisfecho** y seleccionado retrospectivamente sobre el propio benchmark, sin split de validación independiente.

Su relevancia es metodológica más que de producto: sirve como punto de referencia reproducible para investigaciones sobre machine unlearning en modelos de lenguaje, y su model card advierte explícitamente de que no garantiza el borrado de ningún dato específico. No es un modelo pensado para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tag `llama` del Hub) |
| Parametros totales | 6.738.415.616 (~6,7 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama2 |
| Formato de pesos | safetensors (tamaño del repo: 13,5 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Llama, con 6.738.415.616 parámetros totales según los metadatos del Hub. El modelo parte de `muse-bench/MUSE-news_target` (etiquetado como `base_model:finetune`), es decir, un checkpoint ya ajustado dentro del benchmark MUSE-News, y sobre él se aplica un procedimiento de unlearning identificado como "vila" con ratio asociado, learning rate 1e-4, semilla 42 y 8 épocas de entrenamiento sobre el dataset `muse-bench/MUSE-News`.

La model card indica que el umbral de retención no se satisfizo y que la selección del checkpoint se hizo retrospectivamente sobre el benchmark, sin validación independiente. Esto implica que el procedimiento de ajuste no está documentado en detalle (no se especifica la función de pérdida, la composición exacta del dataset ni si hubo etapas de RLHF/DPO) y que las métricas reportadas por el autor no deben interpretarse como generalización fuera del propio conjunto de evaluación. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva estándar de un modelo Llama de ~6,7 B.
- Capacidad de razonamiento, código y matemáticas: no documentada de forma específica en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- El propósito declarado del checkpoint es servir como sujeto de evaluación en tareas de machine unlearning sobre el benchmark MUSE-News.

## Casos de uso

- Investigación en machine unlearning: el checkpoint actúa como sujeto experimental para medir cuánto conocimiento del dataset MUSE-News se ha eliminado y cuánto rendimiento general se conserva, comparándolo con el modelo base `muse-bench/MUSE-news_target`.
- Reproducibilidad de experimentos: al fijar learning rate (1e-4), semilla (42) y número de épocas (8), permite replicar el procedimiento "vila" y contrastar resultados con otras configuraciones del mismo benchmark.
- Estudio de degradación por olvido: sirve para analizar la relación entre tasa de olvido y pérdida de capacidades generales, dado que el umbral de retención no se cumplió en este checkpoint.
- Evaluación de metodologías de selección de checkpoints: al haberse seleccionado retrospectivamente sobre el benchmark sin split de validación, es un caso de estudio útil sobre sesgo de selección en evaluación de unlearning.
- Análisis de licencias y trazabilidad en modelos derivados: permite estudiar cómo se propagan las restricciones de la licencia Llama 2 a checkpoints derivados de modelos base de terceros.
- Docencia y formación: ejemplo práctico de cómo se documenta (y qué se omite en) una model card de un experimento de unlearning, incluyendo las advertencias del autor sobre garantías de borrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que el umbral de retención no se satisfizo y que la selección se realizó retrospectivamente sobre el benchmark, sin cifras concretas de MMLU, HumanEval, GSM8K ni métricas específicas de MUSE.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 13,5 GB solo de pesos, más overhead de activaciones y caché KV (en torno a 14-16 GB en la práctica para contextos moderados).
- VRAM estimada en cuantización de 8 bits: ~7 GB; en 4 bits: ~4 GB (estimaciones teóricas a partir del número de parámetros; no hay cuantizaciones publicadas por el autor).
- GPU recomendadas: A100 40 GB, H100, L40S o A10G para fp16; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) para fp16; RTX 4080/4070 Ti (16 GB) o inferiores solo con cuantización.
- Cabe en GPU consumer: sí, en tarjetas de 16 GB o más en fp16, y en tarjetas de 8 GB con cuantización de 4 bits.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); vLLM, llama.cpp u Ollama serían viables por arquitectura Llama, aunque no están documentados por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `unl-reset/muse-ratio-news-vila-lr1e-4-s42` | ~6,7 B | no disponible | no disponible (umbral de retención no satisfecho) | llama2 | Hugging Face, 0 descargas, 0 likes |
| `muse-bench/MUSE-news_target` (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado como base) |
| Llama 2 7B (referencia de familia) | ~6,7 B | 4.096 tokens (estándar de la familia) | benchmarks públicos de Llama 2 | llama2 | Hugging Face, ampliamente disponible |

La comparación con Llama 2 7B se ofrece solo como referencia de tamaño y licencia; no hay datos de rendimiento publicados para este checkpoint que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el modelo experimental **no garantiza el borrado de ningún dato específico**.
- El umbral de retención no se satisfizo ("Retain threshold satisfied: False"), lo que sugiere que el procedimiento no alcanzó el objetivo de preservar capacidades generales tras el olvido.
- Selección retrospectiva sobre el benchmark y ausencia de split de validación independiente: riesgo alto de sobreajuste a la métrica de evaluación y de resultados no generalizables.
- Sesgos conocidos: no documentados; al derivar de un modelo Llama, hereda los sesgos típicos de su modelo base, pero no hay análisis publicado.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas soportados: no disponibles; no hay garantía de comportamiento multilingüe.
- Restricciones de licencia: licencia `llama2`, que impone condiciones de uso comercial, atribución y política de uso aceptable de Meta; cualquier uso en producción debe revisarse contra esos términos.
- Caveat para producción: no es un modelo apto para despliegue productivo; su finalidad es experimental y de investigación en unlearning.
- No se documentan cuantizaciones oficiales, longitud de contexto ni datos de entrenamiento detallados (composición del dataset, número de tokens, etapas de alineación).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unl-reset/muse-ratio-news-vila-lr1e-4-s42
- Modelo base: https://huggingface.co/muse-bench/MUSE-news_target
- Dataset: https://huggingface.co/datasets/muse-bench/MUSE-News
- Organización MUSE en Hugging Face: https://huggingface.co/muse-bench
