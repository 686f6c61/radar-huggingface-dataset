# shiva123782/KaveriMed-Full-CUA

## Resumen

KaveriMed-Full-CUA es un ajuste fino completo (full fine-tuning) del modelo Qwen2.5-0.5B-Instruct, publicado por el usuario `shiva123782` bajo el paraguas del proyecto "Kaveri AI". Se presenta como un modelo monolítico de pesos fusionados (`merge_and_unload()`), pensado para triaje clínico en el contexto sanitario indio. El modelo parte de la arquitectura transformer decoder-only de Qwen2.5 y conserva su tokenizador original.

La relevancia del modelo es limitada y muy específica: no es un modelo médico de propósito general, sino una demostración de pipeline de entrenamiento (fine-tuning completo con AdamW real, exportación de pesos fusionados y scrubbing de PII conforme a la normativa india DPDP). El conjunto de entrenamiento declarado consta de solo 12 pares de conversación de triaje clínico, lo que lo convierte en un artefacto de validación técnica más que en un modelo listo para producción.

Con 494 millones de parámetros y un tamaño de repositorio de 1,0 GB en FP16, el modelo cabe holgadamente en cualquier GPU de consumo. Su licencia Apache 2.0 facilita la experimentación, pero la escasez de datos de entrenamiento y la ausencia de benchmarks publicados limitan seriamente cualquier evaluación de calidad clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct, no confirmada) |
| Tipos de cuantizacion | FP16 en el repositorio; no se documentan otras (GGUF, AWQ, GPTQ no disponibles) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16, `safe_serialization=True`) |

## Arquitectura y entrenamiento

El modelo es un Qwen2.5-0.5B-Instruct (transformer decoder-only con atención causal estándar, sin mecanismos MoE ni SSM) sometido a un fine-tuning completo supervisado. Según la model card, el entrenamiento usó retropropagación real con el optimizador AdamW de PyTorch, 5 épocas, una tasa de aprendizaje de 0,0005 y una duración total de 338,4 segundos. La pérdida media descendió de 3,1399 en la época 1 a 0,3550 en la época 5.

El dataset de entrenamiento es `data/custom_dataset.jsonl` y consta de solo 12 pares de triaje clínico, con 2 tokens de PII redactados (un Aadhaar y un teléfono) mediante scrubbing conforme a la DPDP india; se preservó un identificador de laboratorio (`234567890121`). Los pesos se exportaron como artefacto monolítico fusionado (`merge_and_unload()`, `torch.float16`, 988.097.536 bytes), de modo que se cargan directamente con `AutoModelForCausalLM` sin necesidad de un adaptador PEFT separado. No se documentan fases de RLHF, DPO ni innovaciones técnicas adicionales más allá de la fusión de pesos.

## Capacidades

- Generación de texto conversacional en el dominio del triaje clínico, heredada de la base instruct de Qwen2.5.
- Razonamiento clínico básico orientado a sospecha diagnóstica y recomendación de pruebas (según el ejemplo de la model card: sospecha de dengue, solicitud de NS1 y recuento de plaquetas).
- Soporte multilingüe: no disponible de forma declarada; se desconoce si conserva las capacidades multilingües de Qwen2.5.
- Tool calling / function calling: no disponible de forma declarada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma declarada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Cumplimiento de scrubbing de PII en el pipeline de datos (no es una capacidad de inferencia, sino del proceso de entrenamiento).

## Casos de uso

- Prototipado de asistentes de triaje clínico: el modelo puede generar respuestas estructuradas ante descripciones de síntomas, útil para validar pipelines de extremo a extremo antes de escalar a modelos mayores.
- Demostración de fine-tuning completo con exportación de pesos fusionados: sirve como referencia técnica para equipos que quieran replicar el flujo `merge_and_unload()` sin dependencia de PEFT en producción.
- Validación de pipelines de scrubbing de PII: el dataset de ejemplo con redacción de Aadhaar y teléfono permite probar flujos de anonimización conforme a DPDP.
- Entornos con recursos muy limitados: al ocupar ~1 GB en FP16 y ~250-500 MB en cuantizaciones de 4-8 bits, puede desplegarse en GPUs de consumo o incluso en CPU para pruebas de latencia.
- Generación de borradores de recomendaciones clínicas en entornos controlados de investigación, siempre con revisión humana.
- Base para experimentos de destilación o comparación de metodologías de fine-tuning sobre modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la curva de pérdida de entrenamiento (3,1399 → 0,3550 en 5 épocas) y un ejemplo cualitativo de inferencia sin system prompt.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: ~1 GB para los pesos más overhead de activaciones; en la práctica, ~2-3 GB con contexto moderado.
- Cuantización a 8 bits: ~500 MB; a 4 bits: ~250-300 MB.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM (RTX 3050, RTX 4060, T4, L4). No requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), text-generation-inference (etiqueta `text-generation-inference` presente), vLLM, llama.cpp/Ollama si se generan GGUF (no publicados), endpoints compatibles.
- Latencia y throughput: no disponibles de forma documentada; por el tamaño, se espera un throughput alto en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Dominio | Disponibilidad |
|---|---|---|---|---|---|
| KaveriMed-Full-CUA | 494 M | no disponible | Apache 2.0 | Triaje clínico (12 pares) | Hugging Face |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens (según documentación de Qwen) | Apache 2.0 | General | Hugging Face |
| Qwen2.5-1.5B-Instruct | ~1,5 B | 32.768 tokens | Apache 2.0 | General | Hugging Face |
| BioMistral-7B | ~7 B | 2.048-4.096 tokens | Apache 2.0 | Biomédico | Hugging Face |

La comparación directa es difícil porque KaveriMed-Full-CUA es un ajuste sobre Qwen2.5-0.5B-Instruct con un dataset mínimo; frente a la base, la diferencia esperable es un sesgo hacia el dominio de triaje, pero sin benchmarks no puede cuantificarse.

## Limitaciones y advertencias

- Dataset de entrenamiento de solo 12 pares: altísimo riesgo de sobreajuste y de alucinación fuera del dominio de triaje.
- No es un dispositivo médico ni sustituye el juicio clínico; no debe usarse para decisiones diagnósticas o terapéuticas reales.
- Sesgos potenciales derivados del contexto indio (Bengaluru, dengue, normativa DPDP) y de la base Qwen2.5, no evaluados.
- Idiomas soportados no declarados; se desconoce el comportamiento en castellano u otras lenguas.
- Longitud de contexto no confirmada en la model card.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a la base.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validación clínica hace desaconsejable cualquier despliegue en producción sanitaria.
- El identificador de laboratorio preservado en el dataset de ejemplo sugiere que el scrubbing de PII no es exhaustivo; revisar antes de reutilizar datos.

## Enlaces

- Hugging Face: https://huggingface.co/shiva123782/KaveriMed-Full-CUA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Documentación de Qwen2.5: no disponible en la busqueda web
- Paper o blog del autor: no disponible
- Repositorio de código: no disponible
- Demo: no disponible
