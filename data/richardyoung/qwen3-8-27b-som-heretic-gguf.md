# richardyoung/Qwen3.8-27B-SOM-heretic-GGUF

## Resumen

Qwen3.8-27B-SOM-heretic-GGUF es una cuantización en formato GGUF del modelo richardyoung/Qwen3.8-27B-SOM-heretic, un derivado de la familia Qwen3 con 26.895.998.464 parámetros (aproximadamente 27B). El autor, richardyoung, publica esta versión orientada a inferencia local mediante llama.cpp y Ollama, con cuantizaciones generadas a partir de una matriz de importancia (imatrix) para preservar la calidad en bits reducidos. El modelo se distribuye bajo licencia Apache 2.0, aunque el acceso al repositorio está restringido y requiere aceptar condiciones en Hugging Face.

La etiqueta "heretic" junto con "abliterated" y "uncensored" indica que el modelo base ha sido sometido a un proceso de abliteración, una técnica que elimina o atenúa la dirección de rechazo en el espacio de activaciones para reducir las negativas del modelo ante determinadas peticiones. Esto lo sitúa en la categoría de modelos "uncensored" orientados a investigación, no a despliegues de producción con requisitos de moderación. El sufijo "SOM" no está documentado en la información disponible.

La relevancia de esta ficha reside en que ofrece una vía práctica para ejecutar un modelo de ~27B en hardware de consumo mediante cuantizaciones GGUF, con compatibilidad con llama.cpp y Ollama, y con endpoints compatibles según las etiquetas del repositorio. El repo ocupa 101,6 GB, lo que refleja la presencia de múltiples niveles de cuantización en un mismo repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de la familia Qwen3; detalles no publicados en la informacion disponible) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la información proporcionada. El modelo se presenta como un derivado de la familia Qwen3 con aproximadamente 27B de parámetros, cuantizado a GGUF. La etiqueta "imatrix" indica que las cuantizaciones se han calibrado con una matriz de importancia, técnica habitual en llama.cpp para minimizar la pérdida de calidad en niveles bajos de bits.

El modelo base ha pasado por un proceso de abliteración (etiquetas "abliterated", "heretic", "uncensored"), que modifica el comportamiento de rechazo del modelo original. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones técnicas específicas más allá de la cuantización con imatrix.

## Capacidades

- Generación de texto conversacional en inglés (pipeline text-generation, etiqueta conversational).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3 (no verificable en la información disponible).
- Compatibilidad con llama.cpp y Ollama para inferencia local.
- Endpoints compatibles según las etiquetas del repositorio.
- Comportamiento "uncensored" derivado de la abliteración: menor tendencia a rechazar peticiones.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a inglés según la etiqueta de idioma.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Investigación sobre alineación y abliteración: el modelo permite estudiar cómo la eliminación de la dirección de rechazo afecta al comportamiento en tareas sensibles, comparando respuestas con el modelo base original.
- Inferencia local en estación de trabajo: al estar en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con GPU de consumo, útil para prototipado sin depender de APIs.
- Generación de texto creativo sin restricciones de moderación: adecuado para experimentación con narrativa, guiones o contenido que otros modelos rechazarían, siempre en entornos controlados.
- Evaluación de cuantizaciones con imatrix: sirve como caso de estudio para medir la degradación de calidad entre niveles de cuantización en un modelo de ~27B.
- Despliegue de endpoints compatibles en entornos de investigación: las etiquetas indican compatibilidad con endpoints, lo que facilita integrarlo en pipelines internos de prueba.
- Benchmarking de modelos abliterated: permite comparar el rendimiento del modelo heretic frente a alternativas no modificadas en tareas estándar de generación de texto en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; para un modelo de ~27B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 16-18 GB, y las de 8 bits en torno a 28-30 GB (estimación orientativa, no confirmada en la información).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar RTX 4090 (24 GB) para cuantizaciones de 4 bits y A100/H100 para niveles superiores.
- Cabe en GPU de consumo: probablemente en RTX 4090 y GPUs con 24 GB para cuantizaciones bajas, aunque no está confirmado.
- Opciones de despliegue: llama.cpp y Ollama (según etiquetas); endpoints compatibles.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-SOM-heretic-GGUF | ~27B | no disponible | apache-2.0 | GGUF | Abliterated, solo inglés, acceso restringido |
| Modelo base Qwen3.8-27B-SOM-heretic | ~27B | no disponible | apache-2.0 | safetensors (presumible) | Sin cuantizar, misma base |
| Alternativas abliterated de ~27B | no disponible | no disponible | variable | GGUF/safetensors | No se dispone de datos comparables en la información |

No se dispone de información suficiente para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El proceso de abliteración reduce los rechazos, lo que puede producir contenido inapropiado, ofensivo o dañino; no recomendado para producción sin moderación adicional.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas.
- Idioma limitado al inglés según la etiqueta del repositorio.
- Longitud de contexto no documentada; puede afectar a tareas de contexto largo.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento uncensored puede incumplir políticas de plataformas o normativas locales.
- El sufijo "SOM" y los detalles del modelo base no están documentados en la información disponible.
- No se han publicado benchmarks que permitan validar la calidad tras la cuantización con imatrix.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen3.8-27B-SOM-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/Qwen3.8-27B-SOM-heretic
- llama.cpp: no disponible en la información proporcionada
- Ollama: no disponible en la información proporcionada
