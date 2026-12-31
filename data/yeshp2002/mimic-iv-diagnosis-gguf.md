# yeshp2002/MIMIC-IV-Diagnosis-GGUF

## Resumen

MIMIC-IV-Diagnosis-GGUF es una conversión a formato GGUF del modelo Qwen3-0.6B, publicada por el usuario yeshp2002 y orientada, por el nombre del repositorio, a tareas de diagnóstico médico sobre el conjunto de datos MIMIC-IV. El repositorio contiene un único archivo de pesos en precisión F16 (`Qwen3-0.6B.F16.gguf`) y ocupa 1,2 GB en el Hub. La conversión se ha realizado con Unsloth y está pensada para su uso con llama.cpp y sus derivados.

El modelo base es Qwen3-0.6B, un transformer denso de 596.049.920 parámetros (según los metadatos del Hub) desarrollado por Alibaba Qwen. Aunque la model card original de Qwen3 describe capacidades de razonamiento, generación de código y soporte multilingüe, esta publicación concreta no documenta ajuste alguno, dataset de entrenamiento ni evaluaciones, por lo que no es posible verificar si el modelo realmente ha sido especializado en MIMIC-IV o si únicamente se ha renombrado el checkpoint base.

Su relevancia práctica reside en que ofrece un modelo de menos de 600 millones de parámetros ejecutable en CPU o en GPU de consumo con llama.cpp, lo que facilita pruebas locales de pipelines clínicos o de clasificación de diagnósticos a bajo coste. No obstante, al carecer de licencia explícita, de idiomas declarados y de benchmarks, debe tratarse como un artefacto experimental y no como un componente listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parámetros totales | 596.049.920 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en esta publicación (el modelo base Qwen3-0.6B soporta hasta 32.768 tokens) |
| Tipos de cuantización | F16 en el archivo publicado; otras cuantizaciones GGUF no disponibles en el repo |
| Idiomas soportados | no disponible en esta publicación |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp / llama-cpp) |
| Tamaño del repositorio | 1,2 GB |
| Pipeline | no disponible |
| Compatibilidad de endpoints | endpoints_compatible |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo Qwen3-0.6B: un transformer denso con mecanismo de atención estándar y soporte de razonamiento mediante etiquetas think, según la familia Qwen3. El número de parámetros registrado en los metadatos del Hub es de 596.049.920, coherente con la variante de 0,6B del modelo base.

Esta publicación no aporta información sobre datos de entrenamiento: no se documenta el volumen de tokens, la composición del dataset, ni si hubo fases de RLHF, DPO o RL explícito. Tampoco se especifica ningún procedimiento de ajuste fino sobre MIMIC-IV ni de destilación, pese al nombre del repositorio. La única información técnica sobre el proceso es que la conversión a GGUF se realizó con Unsloth. La model card únicamente incluye comando de ejemplo para `llama-cli` (texto) y `llama-mtmd-cli` (multimodal), lo que sugiere compatibilidad con las herramientas estándar de llama.cpp, pero sin confirmar capacidades multimodales reales en este checkpoint.

## Capacidades

- Generación de texto conversacional en un único turno y en múltiples turnos, con plantilla jinja (`--jinja` en llama.cpp).
- Razonamiento en modo think, heredado de la familia Qwen3 según la model card, si bien la publicación no lista capacidades explícitamente.
- Generación de código y matemáticas: capacidad esperada del modelo base Qwen3-0.6B; no verificada en esta publicación.
- Soporte de tool calling y function calling: no disponible en esta publicación (el modelo base Qwen3 lo soporta, pero no se documenta aquí).
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Visión o audio: no disponible; la referencia a `llama-mtmd-cli` en la card es genérica y no implica modalidades adicionales.
- Aplicación aparente a diagnóstico médico sobre MIMIC-IV según el nombre del repositorio, sin documentación que lo respalde.

## Casos de uso

- Pruebas locales de clasificación de diagnósticos: con 596 millones de parámetros el modelo cabe en CPU y permite prototipar la asignación de códigos o etiquetas diagnósticas a partir de textos clínicos antes de escalar a modelos mayores. Adecuado por su bajo coste, no por su calidad esperada.
- Desarrollo de demos interactivas con llama.cpp: integrar el archivo GGUF F16 en un endpoint compatible con la API de OpenAI y ofrecer una interfaz conversacional para explorar respuestas sobre casos clínicos sintéticos.
- Evaluación de pipelines de extracción de información médica: usar el modelo como línea base rápida para resumir notas clínicas o extraer entidades, comparando resultados con modelos de mayor tamaño en etapas posteriores.
- Filtrado preliminar en procesos ETL: clasificar textos de notas de diagnóstico como candidatos relevantes o no relevantes antes de un análisis más costoso, aprovechando la baja huella de memoria del checkpoint.
- Investigación educativa sobre modelos de lenguaje pequeños: emplear el GGUF como ejemplo reproducible para estudiantes que quieran ejecutar inferencia local con llama.cpp y estudiar cuantizaciones y rendimiento en hardware modesto.
- Validación de compatibilidad de infraestructura: verificar despliegues de llama.cpp, motores de agentes o endpoints compatibles con modelos GGUF antes de sustituir el archivo por una variante mayor del mismo formato.
- Generación de fixtures en pruebas de software clínico: producir textos de ejemplo con formato de diagnóstico para suites de test que no pueden utilizar datos reales de MIMIC-IV por restricciones de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en F16: alrededor de 1,2 GB para los pesos, más la memoria del contexto (KV cache) y el overhead del runtime; con 32.768 tokens de contexto el consumo adicional puede ser de varios cientos de MB, dependiendo de la implementación.
- Si se cuantiza a Q4_K_M, el peso podría reducirse a unos 0,4-0,5 GB, pero esta publicación solo incluye el archivo F16.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente en F16 con contextos moderados (RTX 3060, RTX 4060, RTX 4090, A10, A100, H100). También funciona completamente en CPU.
- Cabe en GPU de consumo: sí, en prácticamente toda la gama actual, y también en placas Apple Silicon.
- Opciones de despliegue: llama.cpp (`llama-cli -hf yeshp2002/MIMIC-IV-Diagnosis-GGUF --jinja`), llama-server, y cualquier runtime compatible con GGUF (por ejemplo, Ollama importando el archivo). vLLM no soporta GGUF de forma nativa generalizada.
- Latencia y throughput estimados: no disponibles en la publicación; para un modelo de 0,6B en F16 se esperan decenas de tokens por segundo en CPU moderna y centenares en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato disponible | Rendimiento |
|---|---|---|---|---|---|
| MIMIC-IV-Diagnosis-GGUF (esta publicación) | 596 M | no disponible en la publicación | no disponible | GGUF F16 | sin benchmarks |
| Qwen3-0.6B (modelo base) | ~0,6 B | hasta 32.768 tokens | Apache 2.0 (según la familia Qwen3) | safetensors, GGUF oficial | benchmarks publicados por Qwen |
| Llama 3.2 1B | ~1,2 B | 128 K tokens | Llama Community License | safetensors, GGUF | benchmarks publicados por Meta |
| Gemma 2 2B | ~2,6 B | 8 K tokens | Gemma Terms of Use | safetensors, GGUF | benchmarks publicados por Google |

La comparativa directa con el modelo base es la más relevante: esta publicación parte de Qwen3-0.6B, pero no documenta ninguna mejora específica ni cambio respecto al checkpoint original más allá de la conversión a GGUF.

## Limitaciones y advertencias

- Licencia no declarada en el Hub: no se puede asumir uso comercial libre; el modelo base Qwen3 suele publicarse bajo Apache 2.0, pero esta conversión no lo confirma.
- Ausencia total de documentación sobre el supuesto ajuste a MIMIC-IV: no hay evidencia de que el modelo haya sido entrenado o evaluado con datos del dataset, ni de la composición del corpus.
- Riesgo de alucinación alto en un modelo de 0,6B, especialmente en tareas médicas, donde las respuestas incorrectas pueden tener consecuencias graves.
- Riesgo de fuga de información sensible si se introduce texto clínico real; la publicación no ofrece garantías de privacidad ni de tratamiento de datos.
- Sesgos y comportamiento multilingüe no evaluados; no se listan idiomas soportados.
- El uso de este modelo en contextos clínicos reales no está respaldado por validación regulatoria, benchmarks ni estudios independientes.
- Compatibilidad con el contexto completo de Qwen3 no verificada en esta conversión a GGUF.
- El autor tiene 0 descargas y 0 likes, y el repositorio se creó y actualizó en el mismo día, lo que indica un artefacto recién subido y sin revisión comunitaria.
- Las referencias a `llama-mtmd-cli` en la card son genéricas y no garantizan soporte multimodal en este archivo.

## Enlaces

- Hugging Face: https://huggingface.co/yeshp2002/MIMIC-IV-Diagnosis-GGUF
- Unsloth (herramienta de conversión): https://github.com/unslothai/unsloth
- Repositorio de llama.cpp (runtime de inferencia): https://github.com/ggml-org/llama.cpp
