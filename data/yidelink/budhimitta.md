# yidelink/BudhiMitta

## Resumen

BudhiMitta es un modelo de lenguaje en indonesio derivado de Qwen/Qwen3.5-2B, publicado por el usuario yidelink en Hugging Face. Se trata de una versión cuantizada en formato GGUF (Q4_K_M) con poda de vocabulario orientada a indonesio, inglés y mandarín, lo que reduce el tamaño efectivo a unos 1.800 millones de parámetros y el archivo a aproximadamente 1,2 GB. El modelo está ajustado para conversación e información en bahasa indonesia y se distribuye pensando en ejecución local en CPU, portátiles y dispositivos edge o Android mediante llama.cpp u Ollama.

Su relevancia radica en ofrecer una alternativa ligera y de código abierto (licencia Apache 2.0) para aplicaciones en indonesio que no pueden depender de modelos grandes en la nube, con un formato listo para desplegar en entornos con recursos limitados. La arquitectura declarada es `qwen35`, heredada del modelo base, y el contexto operativo sugerido en los ejemplos de la model card es de 4096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35 (transformer, derivada de Qwen/Qwen3.5-2B) |
| Parametros totales | ~1.765.439.296 (metadatos del Hub); ~1,8B efectivos tras poda de vocabulario |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (valor usado en los ejemplos de la model card; no se especifica máximo oficial) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | indonesio (id), inglés (en), mandarín (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo BudhiMitta-2B-Q4_K_M.gguf, ~1,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de aproximadamente 2.000 millones de parámetros, y aplica una poda de vocabulario centrada en indonesio, inglés y mandarín, lo que reduce el número efectivo de parámetros a unos 1.800 millones. Posteriormente se ha ajustado (fine-tuning) para conversación e información en indonesio y se ha cuantizado a Q4_K_M con el formato GGUF de llama.cpp. La model card menciona el uso de imatrix (matriz de importancia) en el proceso de cuantización, etiqueta presente en los tags del repositorio.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones técnicas específicas más allá de la poda de vocabulario y la cuantización Q4_K_M orientada a despliegue en edge.

## Capacidades

- Generación de texto y conversación multi-turno en indonesio, inglés y mandarín.
- Respuestas informativas y conversacionales en bahasa indonesia, según el ajuste declarado.
- Ejecución local en CPU, portátiles y dispositivos edge/Android mediante llama.cpp y Ollama.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el repositorio).
- No se documenta soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües limitadas a los tres idiomas indicados (id, en, zh).

## Casos de uso

- Asistente conversacional en indonesio para dispositivos móviles: el modelo cabe en ~1,2 GB y puede ejecutarse con Ollama o llama.cpp en Android o portátiles modestos, gestionando diálogos multi-turno con contexto de 4096 tokens.
- Chatbot de atención al cliente en bahasa indonesia: integrable en aplicaciones locales o en el borde de la red para responder consultas frecuentes sin depender de APIs en la nube.
- Generación de contenido y resúmenes en indonesio: útil para redactar borradores, resúmenes o respuestas informativas en entornos con recursos limitados.
- Prototipado rápido de aplicaciones NLP en indonesio: al estar en GGUF y ser compatible con llama.cpp y Ollama, permite iterar localmente sin infraestructura GPU.
- Educación y aprendizaje de indonesio: puede servir como asistente de práctica conversacional en inglés-indonesio en entornos offline.
- Despliegue en entornos sin conectividad o con requisitos de privacidad: al ejecutarse localmente, evita el envío de datos a servicios externos.
- Integración en pipelines de generación de texto en el borde (edge computing): adecuado para tareas de generación ligera donde el throughput no es crítico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~1,2 GB para el archivo Q4_K_M; se recomienda al menos 2 GB de RAM libre para ejecución cómoda en CPU.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU y dispositivos edge. Puede ejecutarse en cualquier GPU con suficiente memoria para cargar el GGUF (por ejemplo, GPUs consumer con 4 GB o más).
- Cabe en GPU consumer: sí, en la mayoría de GPUs consumer actuales gracias a su tamaño reducido (~1,2 GB).
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (`ollama run hf.co/yidelink/BudhiMitta:Q4_K_M`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| BudhiMitta (2B) | ~1,8B efectivos | 4096 (ejemplos) | id, en, zh | Apache 2.0 | GGUF Q4_K_M | Derivado de Qwen3.5-2B con poda de vocabulario |
| CittaMitta (0.8B) | 0,8B | no disponible | indonesio (según familia) | no disponible | GGUF (~486 MB) | Ultra-ligero para voice chat y RAM limitada |
| ManoMitta (1.7B) | 1,7B | no disponible | indonesio (según familia) | no disponible | GGUF (~1,0 GB) | Equilibrio entre velocidad y calidad |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | multilingüe | Apache 2.0 (según base) | safetensors/GGUF | Modelo base sin ajuste específico a indonesio |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al derivar de un modelo base multilingüe y ajustarse a indonesio, pueden persistir sesgos del modelo original.
- Riesgo de alucinación: presente como en cualquier LLM de ~2B; la cuantización Q4_K_M puede degradar ligeramente la precisión respecto al modelo en precisión completa.
- Limitaciones de contexto o idioma: contexto operativo sugerido de 4096 tokens; el soporte multilingüe se limita a indonesio, inglés y mandarín.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-2B.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un modelo recién publicado y sin validación comunitaria amplia; no hay benchmarks publicados que respalden el rendimiento.
- La poda de vocabulario puede afectar a la cobertura de idiomas distintos de id, en y zh.

## Enlaces

- Hugging Face: https://huggingface.co/yidelink/BudhiMitta
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- CittaMitta (0.8B): https://huggingface.co/yidelink/CittaMitta
- ManoMitta (1.7B): https://huggingface.co/yidelink/ManoMitta
