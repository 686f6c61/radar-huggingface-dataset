# SLT-AI/SLT-0.8B-A0.2B-MOE-safetensors

## Resumen

SLT-0.8B-A0.2B-MOE-safetensors es un checkpoint experimental de tipo Mixture-of-Experts (MoE) bilingüe ruso/inglés desarrollado por SLT-AI, con 802,6 millones de parámetros totales y aproximadamente 0,2B activos por token. Se construye sobre un MoE podado derivado de la familia Phi-3.5 y se distribuye en formato safetensors para su uso con `transformers`, orientado a investigación, evaluación y fine-tuning posterior más que a despliegue en producción.

El modelo corresponde a la "Ronda 5" (v5) de una línea de iteraciones que incluye preentrenamiento continuado (CPT) sobre unos 126M de tokens y un ajuste fino completo (FFT) de 4000 pasos sobre aproximadamente 175k filas empaquetadas en bloques de 1536 tokens. Su relevancia actual es limitada pero informativa: documenta un experimento de MoE de muy bajo coste computacional (~0,2B activos) en un contexto donde los MoE pequeños y los modelos bilingües de nicho despiertan interés para despliegue en hardware modesto.

El propio autor advierte de que no es apto para producción: el modelo cambia de idioma y produce Markdown, pero aún no comprende de forma fiable el significado de las preguntas y falla en hechos, aritmética, lógica y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo `PhimoeForCausalLM`, derivada de Phi-3.5 con poda |
| Parametros totales | 802.577.728 (~802,6M) |
| Parametros activos | ~0,2B por token |
| Longitud de contexto | 1536 tokens (longitud máxima de entrenamiento FFT; contextos mayores no probados) |
| Tipos de cuantizacion | No disponible en este repositorio (pesos en precisión completa); existen builds GGUF en el repositorio hermano SLT-AI/SLT-0.8B-A0.2B-MOE-GGUF |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato Transformers) |
| Tokenizer | Phi-3.5 de 32k tokens; `eos_token_id = 32000`, fin de turno `<|end|> = 32007` |
| Tamano del repositorio | 1,6 GB |
| Modelo base | SLT-AI/Phi-3.5-MoE-0.8B-A0.2B-Working-Smart-FT-GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con enrutamiento por token, implementado en la clase `PhimoeForCausalLM` de `transformers` y derivado de un Phi-3.5-MoE podado a 802,6M parámetros totales con ~0,2B activos. El linaje documentado es: `Phi-3.5-MoE-0.8B-A0.2B` (MoE podado) → Ronda 1 (v1) → Ronda 3 → Ronda 4 (v4) → Ronda 5 (v5, este checkpoint). La configuración emplea `rope_parameters` (LongRoPE), lo que puede generar avisos de claves no reconocidas según la versión de `transformers`.

El entrenamiento de la Ronda 5 combina preentrenamiento continuado (CPT) sobre ~126M de tokens (dataset `slt_08b_a02b_cpt_a100_max/best`) y ajuste fino completo (FFT) sin LoRA/PEFT sobre ~175k filas empaquetadas en bloques de 1536 tokens, con mezcla RU/EN, código y razonamiento. Se ejecutaron 4000 pasos (`checkpoint-4000`) con tasa de aprendizaje 2.5e-5 y schedule coseno, batch efectivo de 20 (4 × 5 de acumulación de gradiente), y la pérdida de entrenamiento se estancó en torno a 3.2. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto bilingüe ruso/inglés, con cambio de idioma según el prompt.
- Producción de estructura Markdown (encabezados, listas, negrita).
- Conversación multi-turno mediante plantilla de chat estilo Phi-3.5 con tokens `<|system|>`, `<|user|>`, `<|assistant|>` y terminador `<|end|>`.
- Velocidad de inferencia alta para su tamaño (~109 tok/s en GPU L4 según pruebas manuales del autor).
- Capacidad de razonamiento, matemáticas, hechos y código: **no fiable** en el estado actual (el autor lo declara explícitamente).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles.
- Modo "thinking": no disponible.

## Casos de uso

- Investigación sobre MoE de bajo coste: el checkpoint sirve como banco de pruebas para estudiar enrutamiento, poda y CPT/FFT en modelos de ~0,2B activos, con pesos en precisión completa listos para análisis y ablaciones.
- Fine-tuning posterior controlado: al incluir configuración, tokenizer y `chat_template.jinja`, se puede partir de este checkpoint para nuevas rondas de FFT sobre datasets más limpios, tal como planea el autor.
- Evaluación comparativa de tokenización cirílica: útil para medir el impacto del tokenizer Phi-3.5 de 32k en ruso (que fragmenta el cirílico en muchos subtokens) frente a tokenizers alternativos.
- Conversión y cuantización propia: los pesos safetensors permiten generar builds GGUF personalizados y comparar cuantizaciones frente al repositorio hermano GGUF.
- Generación de texto estructurado en Markdown para prototipos internos: en entornos de laboratorio y sin requisitos de corrección factual, el modelo produce encabezados y listas de forma consistente.
- Base para experimentos de destilación o inicialización de modelos bilingües pequeños: su tamaño reducido (~1,6 GB en el repo) facilita iteraciones rápidas en GPUs de gama media.
- Docencia y demostraciones de arquitecturas MoE: el modelo ilustra el flujo completo CPT + FFT + conversión a GGUF con documentación detallada de hiperparámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que no hay evaluación automatizada más allá de pruebas manuales de humo (`checkpoint-4000`, sin system prompt), en las que se observó cambio RU/EN, salida en Markdown y ~109 tok/s en una GPU L4, junto con fallos en hechos, aritmética, lógica, código Python y formato estricto, además de bucles degenerados (secuencias largas de ceros o fragmentos de barras).

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16): aproximadamente 1,6 GB de pesos más overhead de activaciones y KV cache; en la práctica, cabe holgadamente en GPUs de 8 GB o menos.
- GPU recomendadas: cualquier GPU con ≥8 GB de VRAM; el autor reporta ~109 tok/s en NVIDIA L4. GPUs de datacenter (A100, H100) no son necesarias para este tamaño.
- Compatibilidad con GPU de consumo: sí, cabe en RTX 3060/4060 (8 GB) y superiores; también en GPUs integradas con suficiente memoria compartida mediante cuantización.
- Opciones de despliegue: `transformers` (formato nativo de este repo); para llama.cpp, Ollama o LM Studio se debe usar el repositorio hermano SLT-AI/SLT-0.8B-A0.2B-MOE-GGUF. vLLM y TGI no están documentados para este checkpoint.
- Latencia y throughput: ~109 tok/s en L4 según pruebas manuales del autor; no hay más datos publicados.
- Nota de generación: incluir `eos_token_id=[32007, 32000]` para detener la generación al final del turno (`<|end|>` = 32007, EOS = 32000).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| SLT-0.8B-A0.2B-MOE (este) | 802,6M | ~0,2B | 1536 | MIT | Experimental, no apto para producción |
| Phi-3.5-mini | ~3,8B | denso | 128k | MIT | Producción, ampliamente evaluado |
| Qwen2.5-0.5B | ~0,5B | denso | 32k | Apache 2.0 | Producción, benchmarks públicos |
| SmolLM2-360M | ~0,36B | denso | 8k | Apache 2.0 | Producción, benchmarks públicos |

La comparativa es orientativa: los tres modelos alternativos son densos, con benchmarks públicos y soporte de producción, mientras que este checkpoint es un MoE experimental sin evaluación automatizada. No hay datos de benchmarks disponibles para comparar rendimiento numéricamente.

## Limitaciones y advertencias

- Checkpoint experimental: el autor declara explícitamente que no es apto para producción.
- Semántica débil: no comprende de forma fiable el significado de las preguntas; falla en hechos, aritmética, lógica, código Python y seguimiento estricto de instrucciones.
- Bucles degenerados: puede generar secuencias largas de ceros o fragmentos de barras aleatorias.
- Contexto limitado: entrenado con secuencias de hasta 1536 tokens; contextos mayores no se han probado.
- Tokenización cirílica ineficiente: el tokenizer Phi-3.5 de 32k fragmenta el cirílico en muchos subtokens, alargando el ruso en contexto y dificultando el aprendizaje.
- Tokens de parada: es imprescindible incluir `32007` (`<|end|>`) junto a `32000` (EOS) en `eos_token_id` o stop strings para evitar que la generación continúe tras el turno.
- Avisos de `rope_parameters`: la configuración usa LongRoPE; según la versión de `transformers` pueden aparecer avisos por claves no reconocidas. No editar manualmente los campos de rope.
- Sin ajuste de seguridad ni evaluación automatizada: no hay safety tuning ni benchmarks formales.
- Licencia MIT: permite uso comercial, pero el estado experimental del modelo desaconseja su uso en producción pese a la permisividad de la licencia.
- Sesgos: no documentados por el autor; al ser un modelo bilingüe RU/EN entrenado con datos no descritos en detalle, no se puede descartar sesgo de dominio o de idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLT-AI/SLT-0.8B-A0.2B-MOE-safetensors
- Repositorio GGUF hermano: https://huggingface.co/SLT-AI/SLT-0.8B-A0.2B-MOE-GGUF
- Modelo base: https://huggingface.co/SLT-AI/Phi-3.5-MoE-0.8B-A0.2B-Working-Smart-FT-GGUF
- Documentación de Phi-3.5 (referencia de arquitectura y tokenizer): https://huggingface.co/microsoft/Phi-3.5-mini-instruct
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
