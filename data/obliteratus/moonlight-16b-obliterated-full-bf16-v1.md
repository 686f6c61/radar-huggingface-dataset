# OBLITERATUS/Moonlight-16B-OBLITERATED-Full-BF16-v1

## Resumen

Moonlight-16B-OBLITERATED-Full-BF16-v1 es una variante de investigación del modelo MoonshotAI/Moonlight-16B-A3B-Instruct, un transformer de tipo Mixture of Experts (MoE) desarrollado originalmente por Moonshot AI. Esta versión concreta ha sido publicada por el usuario OBLITERATUS (autor `manitcor`) mediante una edición estática del espacio de pesos, técnica conocida como "abliteration", que reduce el comportamiento de rechazo por defecto del modelo base. El checkpoint se distribuye en BF16 con aproximadamente 31,9 GB de pesos y 15.960.111.936 parámetros totales.

El modelo base Moonlight-16B-A3B-Instruct emplea la arquitectura `deepseek_v3` (MoE con atención MLA y activación de expertos dispersos), lo que permite activar solo una fracción de los parámetros por token. Esta variante conserva esa arquitectura y el tokenizador del modelo original, pero modifica los pesos para atenuar las respuestas de negativa. El autor la clasifica explícitamente como "variante de investigación", retenida por trazabilidad y comparación, no como un modelo listo para producción.

La relevancia de esta ficha radica en documentar un ejemplo de derivado por edición de pesos: útil para estudiar el efecto del abliteration sobre el comportamiento de rechazo, para evaluar riesgos de seguridad en despliegues y para comparar con el modelo upstream. No se dispone de información sobre idiomas soportados, benchmarks ni resultados verificados más allá de la declaración del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia `deepseek_v3`, según tags de Hugging Face) |
| Parametros totales | 15.960.111.936 |
| Parametros activos | no disponible (el modelo base es A3B, ~3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint publicado es BF16; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | other (hereda la licencia del modelo base: https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct/blob/main/LICENSE) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo deriva del Moonlight-16B-A3B-Instruct, cuyo nombre sugiere una arquitectura MoE con aproximadamente 16B parámetros totales y ~3B activos por token (la designación "A3B" es indicativa, aunque la información disponible no lo confirma de forma explícita). Los tags de Hugging Face indican `deepseek_v3`, lo que apunta a un diseño con atención multi-cabeza latente (MLA) y expertos enrutados, similar a la familia DeepSeek-V3. El checkpoint requiere `trust_remote_code=true` para cargarse con Transformers.

El entrenamiento original del modelo base no está documentado en la información proporcionada (número de tokens, composición del dataset, uso de RLHF/DPO, etc.). Lo que sí se conoce es la intervención de esta variante: una edición estática del espacio de pesos denominada "Full refusal+pain variant", producida con la herramienta OBLITERATUS o un flujo equivalente de edición directa. La edición no requiere hooks en tiempo de ejecución: los pesos modificados se sirven como un checkpoint normal. El repositorio conserva `BASE_MODEL_CARD.md` con la documentación upstream y `PROVENANCE.json` con autores, revisión base, método y estado de cualificación.

## Capacidades

- Generación de texto conversacional, heredada del modelo instruct base.
- Razonamiento y respuesta multi-turno (capacidad del modelo base, no verificada en esta variante).
- Comportamiento de rechazo reducido por defecto: el modelo tiende a no declinar peticiones que el base rechazaría, según declara el autor.
- Compatible con el chat template y la arquitectura upstream (requiere `trust_remote_code=true`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y rechazo: comparar las respuestas de esta variante con las del Moonlight-16B-A3B-Instruct original para medir el efecto del abliteration sobre las tasas de negativa en un conjunto de prompts controlado.
- Evaluación de seguridad en pipelines de IA: desplegar el modelo en un entorno aislado con policy gateways y audit logging para estudiar cómo se comportan los sistemas de guardarraíles de nivel de aplicación cuando el modelo subyacente no rechaza por sí mismo.
- Pruebas de robustez de filtros de contenido: usar el checkpoint como generador adversario para validar clasificadores de seguridad y sistemas de moderación antes de un despliegue en producción.
- Reproducibilidad de derivados por edición de pesos: servir el modelo con vLLM siguiendo la precisión y el paralelismo de tensor/expertos recomendados para el base, y validar el endpoint en un solo nodo antes de escalar, tal como indica el autor.
- Benchmarking de técnicas de edición: emplear el checkpoint como referencia para comparar métodos de edición estática del espacio de pesos frente a otras variantes publicadas.
- Docencia y formación técnica: ilustrar en entornos académicos cómo una modificación de pesos altera el comportamiento de un MoE sin cambiar su arquitectura ni su tokenizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara "Verified Results: Full refusal+pain variant" sin aportar métricas numéricas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los 31,9 GB de pesos requieren al menos ~32 GB de VRAM solo para los pesos, más overhead de activaciones y KV cache; en la práctica, se necesitan 40-80 GB según longitud de contexto y batch.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16 sin cuantizar; varias GPU con paralelismo de tensor/expertos para despliegues multi-nodo.
- ¿Cabe en GPU de consumo? No en BF16 con una sola GPU de 24 GB (RTX 4090). Requeriría cuantización (no publicada en este repo) o paralelismo multi-GPU.
- Opciones de despliegue: vLLM (recomendado por el autor, con precisión y paralelismo de tensor/expertos del base), Transformers con `trust_remote_code=true`, y TGI si el soporte del modelo base lo permite. No se listan GGUF ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Moonlight-16B-OBLITERATED-Full-BF16-v1 | 15.960.111.936 (MoE) | no disponible | other | Hugging Face (0 descargas) |
| MoonshotAI/Moonlight-16B-A3B-Instruct (base) | ~16B (MoE) | no disponible | other | Hugging Face |
| DeepSeek-V3 (familia arquitectónica citada en tags) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para comparar numéricamente con alternativas de la misma categoría.

## Limitaciones y advertencias

- El autor la clasifica como "variante de investigación", no como un modelo ganador para producción.
- El comportamiento de rechazo reducido implica un riesgo elevado de generar contenido no deseado; los guardarraíles de nivel de aplicación son responsabilidad del operador.
- Riesgo de alucinación: no cuantificado en la información disponible; es una característica inherente a los LLM.
- Sesgos conocidos: no documentados en la información proporcionada; se heredan los del modelo base, no analizados aquí.
- Idiomas y longitud de contexto: no disponibles.
- Licencia "other": es obligatorio revisar la licencia upstream (MoonshotAI) y sus términos de uso aceptable antes de usar o redistribuir; puede haber restricciones para uso comercial.
- Requiere `trust_remote_code=true`, lo que implica ejecutar código del repositorio; auditar antes de desplegar.
- Sin cuantizaciones publicadas: el despliegue en hardware limitado no está resuelto por el autor.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/OBLITERATUS/Moonlight-16B-OBLITERATED-Full-BF16-v1
- Modelo base: https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct
- Licencia upstream: https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct/blob/main/LICENSE
- Herramienta OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
