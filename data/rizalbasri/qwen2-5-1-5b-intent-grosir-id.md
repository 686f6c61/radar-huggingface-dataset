# rizalbasri/qwen2.5-1.5b-intent-grosir-id

## Resumen

Qwen2.5 1.5B Intent Grosir (Indonesia) es un ajuste fino mediante LoRA del modelo Qwen/Qwen2.5-1.5B-Instruct, publicado por rizalbasri. Está especializado en clasificación de intenciones y generación de respuestas en formato JSON para un chatbot de negocio mayorista de bebidas en indonesio. El modelo determina el tema de la consulta, reconoce si existe el dato solicitado, selecciona la guía adecuada y rechaza preguntas fuera del dominio del negocio.

El modelo se distribuye en dos formatos: un adaptador LoRA en safetensors para cargar sobre el modelo base, y una versión cuantizada en GGUF (q8) lista para ejecutar con llama.cpp u Ollama. Con 1.500 millones de parámetros y una ventana de contexto de 4.096 tokens en la configuración de referencia, está pensado para despliegues ligeros en entornos de atención al cliente o automatización de consultas comerciales.

Su relevancia radica en que demuestra cómo un ajuste fino pequeño (LoRA rank 16) sobre un modelo base generalista puede mejorar drásticamente métricas de dominio específico: según la model card, la puntuación F1 macro de intención pasa de 0,772 a 0,956 y la tasa de rechazo correcto de preguntas fuera del negocio pasa de 0,559 a 1,000 en un conjunto de 232 preguntas sintéticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con LoRA (PEFT) |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (según configuración de ejecución en la model card) |
| Tipos de cuantizacion | GGUF q8 disponible; el adaptador LoRA se usa en precisión nativa |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) y GGUF (q8) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros desarrollado por Alibaba. Sobre él se aplica un ajuste fino con LoRA de rango 16 y alpha 32, entrenado durante tres épocas. Según la model card, la pérdida de validación descendió de 0,030 en la primera época a 0,020 en la tercera.

No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición detallada del conjunto de datos, más allá de que los datos de entrenamiento y prueba son sintéticos. El modelo está diseñado para recibir un prompt de sistema específico (el mismo usado durante el entrenamiento) y devolver respuestas en JSON con campos estructurados que indican intención, disponibilidad del dato, guía seleccionada y respuesta.

## Capacidades

- Clasificación de intenciones en consultas de negocio mayorista de bebidas en indonesio.
- Generación de respuestas estructuradas en formato JSON.
- Reconocimiento de disponibilidad de datos: determina si la información solicitada existe en el contexto del negocio.
- Selección de guías o procedimientos predefinidos según la consulta.
- Rechazo de preguntas fuera del dominio del negocio mayorista.
- Extracción y verificación de cifras numéricas en las respuestas.
- Generación de texto en indonesio.
- No se documenta soporte de tool calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Atención al cliente en tiendas mayoristas de bebidas: el modelo clasifica la intención de cada consulta (precio, stock, pedido, envío) y devuelve un JSON con la guía adecuada, lo que permite enrutar la conversación a flujos automatizados sin intervención humana.
- Automatización de respuestas sobre disponibilidad de producto: el modelo comprueba si el dato solicitado está disponible y, si no lo está, indica la ausencia en lugar de inventar cifras, reduciendo alucinaciones en consultas de stock.
- Filtrado de consultas fuera de dominio: el modelo rechaza preguntas ajenas al negocio (0,559 a 1,000 en la métrica de rechazo correcto según la model card), lo que evita respuestas irrelevantes en canales de mensajería.
- Integración en chatbots de bajo coste: la versión GGUF q8 permite ejecutar el modelo con llama.cpp u Ollama en hardware modesto, adecuado para pymes sin infraestructura GPU dedicada.
- Generación de respuestas con cifras verificables: el modelo produce respuestas numéricas que pueden contrastarse con la base de datos de la aplicación, útil en consultas de precios y cantidades.
- Clasificación previa en pipelines de procesamiento de pedidos: el JSON de intención puede alimentar un sistema de gestión de pedidos que decida la siguiente acción (consulta de stock, creación de pedido, escalado a humano).
- Prototipado de asistentes verticales: sirve como referencia para ajustar modelos pequeños a dominios concretos con LoRA, dado que el adaptador puede sustituirse o reentrenarse.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 232 preguntas de prueba sintéticas (medidos con el adaptador LoRA):

| Metrica | Modelo base | Tras ajuste fino |
|---|---:|---:|
| Formato JSON correcto | 0,961 | 1,000 |
| F1 macro de intención | 0,772 | 0,956 |
| Rechazo correcto de preguntas fuera del negocio | 0,559 | 1,000 |
| Preguntas del negocio no rechazadas por error | 0,786 | 0,977 |
| Guía seleccionada correcta | 0,038 | 1,000 |
| Tipo de respuesta correcto | 0,467 | 0,983 |
| Cifras en la respuesta correctas | 0,000 | 0,983 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en cuantización q8 para el modelo de 1.5B; el adaptador LoRA en precisión nativa requiere algo más de memoria según el framework.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque el modelo está dimensionado para hardware de gama media.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-server con el GGUF q8), Ollama, y frameworks compatibles con PEFT para cargar el adaptador sobre Qwen2.5-1.5B-Instruct.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5 1.5B Intent Grosir (Indonesia) | 1.5B | 4.096 tokens (config. de ejecución) | Chatbot mayorista de bebidas en indonesio, salida JSON | Apache 2.0 | Hugging Face (adaptador LoRA + GGUF q8) |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens (según documentación de Qwen2.5) | Asistente generalista multilingüe | Apache 2.0 | Hugging Face |
| qwen2.5-0.5b-intent-grosir-id | 0.5B | No disponible | Versión reducida del mismo dominio | Apache 2.0 | Hugging Face (referenciado en la model card) |

El modelo ajustado sacrifica generalidad frente a Qwen2.5-1.5B-Instruct a cambio de una mejora sustancial en tareas de dominio específico (F1 de intención de 0,772 a 0,956). La versión de 0,5B es una alternativa más ligera del mismo autor, aunque no se dispone de sus métricas.

## Limitaciones y advertencias

- Los datos de entrenamiento y prueba son sintéticos; el rendimiento en preguntas reales de propietarios de tiendas puede ser inferior al reportado.
- El modelo puede equivocarse, especialmente con jerga o lenguaje coloquial; las cifras de sus respuestas deben contrastarse con los datos de la aplicación.
- Está especializado exclusivamente en negocio mayorista de bebidas en indonesio; no es un asistente generalista.
- Requiere el mismo prompt de sistema usado durante el entrenamiento; sin él, los resultados de los benchmarks no son válidos.
- Solo soporta indonesio; no se documenta soporte multilingüe.
- Riesgo de alucinación en consultas fuera del dominio o con lenguaje informal.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct también debe cumplir su propia licencia.
- No se documentan sesgos específicos, pero al estar entrenado con datos sintéticos en indonesio, puede reflejar sesgos del conjunto de datos generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rizalbasri/qwen2.5-1.5b-intent-grosir-id
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Versión reducida mencionada: qwen2.5-0.5b-intent-grosir-id (referenciada en la model card, sin URL directa disponible)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
