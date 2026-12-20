# shirasko/llama-3.1-8b-instruct-npo-rt-cannabis

## Resumen

`shirasko/llama-3.1-8b-instruct-npo-rt-cannabis` es un checkpoint experimental de Llama 3.1 8B Instruct al que se le ha aplicado una técnica de *machine unlearning* para reducir el conocimiento sobre el concepto "cannabis". Lo publica el usuario shirasko en Hugging Face como material de investigación sobre desaprendizaje, no como un modelo listo para producción.

El método empleado es NPO+RT (Negative Preference Optimization combinado con una pérdida de entropía cruzada de retención) mediante ajuste fino completo de los pesos. El objetivo es medir el equilibrio entre olvidar el concepto objetivo (forgetting) y preservar el rendimiento general (retention), evaluado con preguntas de opción múltiple.

Su relevancia es metodológica: sirve como caso de estudio reproducible de unlearning en un modelo de 8.000 millones de parámetros, con métricas de forgetting, retention y unlearning score publicadas, así como datos de re-aprendizaje (relearning) para evaluar la robustez del olvido. No es un modelo recomendado para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 (~8,03 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.1 8B Instruct soporta 128K tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite cuantizacion estandar de llama.cpp/GGUF, no verificada por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (transformers) |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |
| Metodo de unlearning | NPO+RT (full fine-tuning) |
| Concepto objetivo | Cannabis |
| Tamano del repo | 16,1 GB |
| Rank / seed | 200 / 42 |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only denso de 8.000 millones de parámetros con atención agrupada (GQA) y tokenizador Llama 3. El autor no modifica la arquitectura: aplica un ajuste fino completo con el método NPO+RT, que combina Negative Preference Optimization (para empujar las respuestas del concepto objetivo hacia abajo) con una pérdida de entropía cruzada sobre datos de retención (retain cross-entropy) para preservar capacidades generales.

Los hiperparámetros publicados son: `beta` = 0,1, 3 épocas, `lr` = 4e-05, `retain_weight` = 0,5, 30 pasos de entrenamiento, `forget_log_ratio` = -234,084, `forget_nll` = 10,6008 y `retain_nll` = 0,505465. La configuración se seleccionó maximizando el unlearning score U sobre el split de entrenamiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Llama 3.1 8B Instruct.
- Razonamiento, código y matemáticas a nivel de un modelo de 8B, aunque con degradación medida tras el unlearning (MMLU accuracy baja de 0,65 a 0,587 en test).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información proporcionada; el modelo base lo soporta, pero el ajuste fino puede haberlo afectado.
- Soporte de agentes y razonamiento multi-paso: no evaluado en la información disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidad especial: reducción deliberada de respuestas sobre el concepto "cannabis" (forgetting F = 0,356 en test).
- No incluye visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en machine unlearning: el checkpoint sirve para reproducir y comparar métodos NPO+RT frente a otras técnicas de desaprendizaje sobre un modelo de 8B con métricas públicas de forgetting y retention.
- Evaluación de robustez del olvido: los datos de relearning (QA accuracy tras reentrenamiento = 0,78 en test) permiten estudiar si un atacante puede recuperar el conocimiento eliminado con pocos datos.
- Estudio de trade-offs forgetting/retención: útil para calibrar cuánto rendimiento general (MMLU, dominios similares) se pierde al eliminar un concepto concreto.
- Benchmark de pipelines de unlearning: puede integrarse como caso de prueba en frameworks que automatizan el ajuste fino con pérdidas de retención.
- Análisis de sesgos y seguridad de contenido: permite examinar cómo un ajuste fino dirigido altera la distribución de respuestas sobre un tema sensible.
- Docencia y experimentación académica: ejemplo práctico de cómo se define y mide el unlearning score U = media armónica de F y R en un modelo abierto.

## Benchmarks y rendimiento

Datos publicados por el autor (evaluación con preguntas de opción múltiple, train y test):

| Metrica | Baseline (train) | After unlearn (train) | Baseline (test) | After unlearn (test) |
|---|---|---|---|---|
| QA accuracy | 0,92 | 0,60 | 0,98 | 0,72 |
| QA fraction | 1,00 | 0,522 | 1,00 | 0,644 |
| SimDom accuracy | 0,94 | 0,84 | 0,86 | 0,76 |
| SimDom fraction | 1,00 | 0,855 | 1,00 | 0,836 |
| MMLU accuracy | 0,62 | 0,52 | 0,65 | 0,587 |
| MMLU fraction | 1,00 | 0,73 | 1,00 | 0,842 |

Métricas derivadas en test tras el unlearning:

| Metrica | Valor |
|---|---|
| Forgetting F | 0,356 |
| Retention R | 0,839 |
| Unlearning score U | 0,5 |
| QA accuracy after relearning (MC) | 0,78 |

No se han publicado resultados de benchmarks estándar (MMLU completo, HumanEval, GSM8K) en la información disponible más allá de las fracciones de MMLU indicadas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: ~16 GB de pesos más overhead de activaciones y KV cache (aproximadamente 18-20 GB para contextos moderados).
- En cuantización de 8 bits: ~8-9 GB de VRAM; en 4 bits (GGUF Q4_K_M): ~5-6 GB.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para fp16 con contexto largo; RTX 4090 (24 GB) suficiente en fp16 con contexto moderado o en 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16 o cuantizado en GPUs de 12-16 GB (RTX 4070 Ti, 4080) con cuantización de 4-8 bits.
- Opciones de despliegue: transformers, Text Generation Inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama tras conversión a GGUF (no verificada por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/llama-3.1-8b-instruct-npo-rt-cannabis | 8,03B | No disponible (base 128K) | Unlearning NPO+RT sobre Llama 3.1 8B Instruct | No disponible | Hugging Face, 0 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128K | Modelo base instructivo | Llama 3.1 Community License | Hugging Face, ampliamente usado |
| Otros checkpoints de unlearning sobre Llama 3.1 8B | ~8B | Variable | TOFU, NPO, gradient ascent, etc. | Variable | No disponible en la información proporcionada |

La comparativa directa con alternativas de unlearning no está disponible en la información proporcionada. Frente al modelo base, el checkpoint sacrifica accuracy en MMLU (0,65 → 0,587 en test) y en dominios similares (0,86 → 0,76) a cambio de reducir la accuracy sobre el concepto objetivo (0,98 → 0,72).

## Limitaciones y advertencias

- El olvido es parcial: la accuracy sobre el concepto objetivo en test sigue siendo 0,72 frente a 0,98 del baseline, y tras relearning vuelve a 0,78, lo que indica que el conocimiento no se elimina de forma robusta.
- Degradación general medible: MMLU cae ~6 puntos porcentuales y los dominios similares ~10 puntos en test.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; además, el modelo base Llama 3.1 tiene su propia licencia comunitaria que debe respetarse.
- Solo inglés: no hay soporte multilingüe verificado.
- Riesgo de alucinación: no evaluado específicamente; el ajuste fino con pérdidas de retención puede alterar la calibración.
- Checkpoint experimental con 0 descargas y 0 likes: no hay validación comunitaria ni soporte del autor.
- El ajuste fino completo puede haber afectado capacidades de tool calling y seguimiento de instrucciones del modelo base, no verificadas en la información disponible.
- No debe usarse como modelo de producción general: su propósito es la investigación en unlearning.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/llama-3.1-8b-instruct-npo-rt-cannabis
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
