# superagent-ai/secrity-one-27b

## Resumen

secrity-one-27b es un modelo de clasificación de texto desarrollado por superagent-ai, orientado a la detección y enrutamiento de amenazas de seguridad en entradas de prompt. Se presenta como un "decision-model" dentro de la familia de modelos "system-one", especializado en tareas de seguridad como prompt injection, seguridad de código y seguridad de infraestructura. El modelo parte del checkpoint denis-pplx/autojev-27b mediante un fine-tuning, y se distribuye bajo licencia Apache 2.0 con acceso restringido en Hugging Face.

Con 27.356.728.560 parámetros (aproximadamente 27,4 mil millones), se trata de un modelo de gran tamaño para una tarea de clasificación, lo que sugiere que reutiliza la arquitectura completa del modelo base en lugar de una cabeza ligera. Los tags indican compatibilidad con transformers y safetensors, arquitectura qwen3_5, y soporte para sglang, además de la etiqueta image-text-to-text heredada del modelo base, aunque la pipeline declarada es text-classification.

Su relevancia actual radica en la creciente necesidad de capas de defensa frente a ataques de prompt injection y de enrutamiento de decisiones de seguridad en pipelines de agentes. La información pública disponible es limitada: no se detallan datos de entrenamiento, benchmarks ni composición del dataset, por lo que esta ficha se limita a lo verificable en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tags); transformer decoder, no confirmado en detalle |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | denis-pplx/autojev-27b (fine-tune) |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamano del repo | 54,7 GB |
| Libreria | transformers |
| Despliegue compatible | sglang (según tags), endpoints_compatible |

## Arquitectura y entrenamiento

El modelo se construye como un fine-tune del checkpoint denis-pplx/autojev-27b, que a su vez se etiqueta con la arquitectura qwen3_5. Los tags incluyen "qwen3.8", "jev", "system-one" y "decision-model", lo que sugiere una variante orientada a decisiones de seguridad dentro de una familia más amplia. No se especifica si la arquitectura es densa o MoE, ni se detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO.

La model card no documenta innovaciones técnicas concretas como decodificación especulativa o atención lineal. La etiqueta image-text-to-text heredada del modelo base indica que la arquitectura subyacente podría aceptar entradas multimodales, pero la pipeline declarada para este fine-tune es text-classification, por lo que su uso previsto es la clasificación de texto. No hay información pública sobre el proceso de alineación ni sobre la metodología de evaluación.

## Capacidades

- Clasificación de texto orientada a decisiones de seguridad: enrutamiento de entradas según categorías de riesgo (prompt injection, seguridad de código, seguridad de infraestructura).
- Detección de prompt injection: el tag "prompt-injection" y la pipeline text-classification indican uso como clasificador binario o multiclase de intentos de inyección.
- Enrutamiento de decisiones de seguridad ("security-routing"): selección de la política o el modelo adecuado según la naturaleza de la entrada.
- Evaluación de seguridad de código y de infraestructura: tags "code-security" e "infrastructure-security".
- Soporte multilingüe: limitado a inglés según el campo de idiomas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible; el modelo se presenta como clasificador, no como generador de agentes.
- Capacidades especiales (modo thinking, visión, audio): no confirmadas; la etiqueta image-text-to-text del modelo base no se traduce necesariamente en capacidades activas en este fine-tune.

## Casos de uso

- Filtrado de prompt injection en pasarelas de LLM: el modelo puede clasificar cada entrada de usuario antes de enviarla al modelo generativo, bloqueando intentos de manipulación. Su tamaño de 27B permite matices que un clasificador ligero no captura, a costa de mayor latencia.
- Enrutamiento de peticiones en plataformas de agentes: clasificar la intención de seguridad de cada consulta y derivarla al pipeline correspondiente (código, infraestructura, contenido general).
- Revisión de seguridad de código en CI/CD: integrado como paso de clasificación sobre diffs o fragmentos de código para marcar patrones sospechosos antes del merge.
- Monitorización de infraestructura: clasificación de alertas y logs textuales para priorizar incidentes de seguridad de infraestructura.
- Moderación de contenido en aplicaciones de atención al cliente: clasificación de mensajes entrantes para detectar intentos de manipulación del asistente.
- Investigación en seguridad de IA: uso como baseline para estudiar la eficacia de clasificadores grandes frente a ataques de inyección, dado su origen como fine-tune de un modelo abierto.
- Evaluación de políticas de seguridad: comparar las decisiones del modelo con reglas heurísticas para calibrar umbrales en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 55 GB solo para pesos (27,4B parámetros × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 80 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 28-30 GB; en 4 bits, en torno a 15-18 GB, aunque no se distribuyen pesos cuantizados oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB, o múltiples GPU consumer con suficiente VRAM agregada.
- GPU consumer: no cabe en una RTX 4090 (24 GB) en fp16; en 4 bits podría caber ajustadamente, pero no hay artefactos GGUF publicados.
- Opciones de despliegue: transformers y sglang (según tags); endpoints_compatible. No se confirman vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Acceso |
|---|---|---|---|---|---|
| superagent-ai/secrity-one-27b | 27,4B | no disponible | Clasificación de seguridad | Apache 2.0 | Restringido (gated) |
| denis-pplx/autojev-27b (base) | 27B (según nombre) | no disponible | Modelo base | no disponible | no disponible |
| Clasificadores ligeros de prompt injection (p. ej. modelos BERT pequeños) | <1B | 512-8k típicamente | Clasificación binaria | variable | abierto |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse principalmente en inglés, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinación: menor que en modelos generativos al ser un clasificador, pero las etiquetas de decisión pueden ser erróneas en entradas ambiguas o adversariales.
- Limitaciones de contexto e idioma: solo inglés declarado; longitud de contexto no especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face; conviene revisar los términos adicionales del autor.
- Caveat para producción: no hay benchmarks publicados ni documentación de calibración; se recomienda evaluar sobre un conjunto propio antes de desplegar como única capa de defensa.
- Tamaño elevado para una tarea de clasificación: 27B parámetros implican coste de inferencia y latencia considerablemente mayores que clasificadores dedicados.
- Dependencia del modelo base: las limitaciones y sesgos de denis-pplx/autojev-27b se heredan en la medida en que el fine-tune no los corrija.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superagent-ai/secrity-one-27b
- Modelo base: https://huggingface.co/denis-pplx/autojev-27b
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales.
