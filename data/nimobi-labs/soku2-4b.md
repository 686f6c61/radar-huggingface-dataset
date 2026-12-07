# nimobi-labs/Soku2-4B

## Resumen

Soku2-4B es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-4B desarrollado por Nimobi Labs. Se presenta como un modelo "daily-driver" de 4B parámetros orientado a ejecutarse con fluidez en portátiles de consumo y CPU, con especial énfasis en respuestas ágiles, tono conversacional cálido y eliminación de guiones largos (em dashes) en su salida. El modelo se distribuye tanto en formato safetensors como en cuantización GGUF Q4_K_M, con integración directa en Ollama y llama.cpp.

Con 4.205.751.296 parámetros totales y un tamaño de repositorio de 13 GB, Soku2-4B se posiciona en la franja de modelos pequeños optimizados para inferencia local. La licencia Apache 2.0 facilita su uso comercial y su integración en productos. El modelo hereda la arquitectura Qwen3.5, aunque la información pública disponible sobre el modelo base y sobre el proceso de entrenamiento es limitada.

La relevancia actual de Soku2-4B radica en su propuesta de modelo ligero, cuantizado y listo para desplegar en hardware modesto, orientado a asistentes conversacionales y tareas cotidianas de generación de texto. No obstante, la ausencia de benchmarks publicados y de documentación detallada sobre el dataset de entrenamiento limita la evaluación rigurosa de sus capacidades frente a alternativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B; tag `qwen3_5_text`) |
| Parámetros totales | 4.205.751.296 (~4,2B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (GGUF); pesos fp16 tras el merge del QLoRA |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Soku2-4B se construye sobre Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,2B parámetros. El ajuste fino se realizó mediante QLoRA de 4 bits, cuyos adaptadores se fusionaron posteriormente a fp16 y se exportaron también a GGUF en cuantización Q4_K_M. El dataset de entrenamiento es `nimobi-labs/allbark`, propiedad del mismo autor, si bien no se especifican en la información disponible su composición, número de tokens ni metodología de curación.

No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o fases de RLHF/DPO. El énfasis del autor está en el comportamiento de salida (tono cálido, ausencia de em dashes) y en la facilidad de despliegue local, más que en detalles arquitectónicos propios. Cualquier detalle sobre la composición del dataset o el proceso de alineación debe considerarse no disponible.

## Capacidades

- Generación de texto conversacional en tono cálido y directo, según la descripción del autor.
- Ejecución en CPU y portátiles de consumo mediante cuantización Q4_K_M.
- Integración con Ollama (`soku2:4b`) y llama.cpp para inferencia local.
- Salida libre de em dashes por diseño del ajuste fino.
- Capacidades de razonamiento, código y matemáticas: no disponibles de forma explícita en la información proporcionada (heredadas potencialmente del base Qwen3.5-4B, sin confirmar).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse en un portátil mediante Ollama y gestionar conversaciones multi-turno de uso diario, aprovechando su cuantización Q4_K_M para mantener requisitos de memoria bajos.
- Chatbot de atención al cliente en entornos con recursos limitados: su tamaño de 4B permite ejecutarlo en servidores sin GPU dedicada, ofreciendo respuestas en tono cálido adecuado para interacción con usuarios finales.
- Generación de texto en herramientas de escritorio: integrable en aplicaciones de edición o productividad que requieran un modelo embebido sin dependencia de la nube, gracias a los formatos GGUF y llama.cpp.
- Prototipado rápido de aplicaciones de IA: la licencia Apache 2.0 y la disponibilidad en Ollama facilitan experimentar y validar ideas sin costes de licencia ni infraestructura GPU.
- Educación y demostraciones: útil para talleres y entornos docentes donde se necesita un modelo pequeño que corra en hardware asequible y con instalación sencilla.
- Procesamiento de texto por lotes en CPU: para tareas de resumen o reescritura de documentos en volúmenes moderados donde el throughput no es crítico y se prioriza el coste cero de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB en cuantización Q4_K_M (4,2B parámetros a ~4,5 bits efectivos); en fp16 se requieren en torno a 8,5-9 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para Q4_K_M (por ejemplo, RTX 3050, GTX 1660); para fp16, GPU con 10-12 GB (RTX 3080, RTX 4070).
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con cuantización Q4_K_M; también en CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/nimobi-labs/Soku2-4B-Q4:Q4_K_M`), llama.cpp (`llama-cli -hf nimobi-labs/Soku2-4B-Q4:Q4_K_M`), y potencialmente vLLM o TGI con los pesos safetensors (no confirmado en la información disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Soku2-4B | ~4,2B | no disponible | Apache 2.0 | safetensors, GGUF | Fine-tune de Qwen3.5-4B, orientado a uso local |
| Qwen3.5-4B (base) | ~4B | no disponible | no disponible | no disponible | Modelo base del que deriva Soku2-4B |
| Alternativas de ~4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real frente al modelo base o a alternativas no está verificado.
- La composición del dataset `nimobi-labs/allbark` no está documentada, lo que impide evaluar sesgos potenciales introducidos en el ajuste fino.
- Riesgo de alucinación inherente a los modelos de 4B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Idiomas soportados no especificados; el comportamiento multilingüe no está garantizado más allá de lo que herede del base.
- Longitud de contexto no disponible, lo que limita la planificación de casos de uso con documentos largos.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones del modelo base Qwen3.5-4B, cuya licencia no se detalla en la información proporcionada.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que carece de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nimobi-labs/Soku2-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nimobi-labs/allbark
- Repositorio GGUF referenciado en la model card: nimobi-labs/Soku2-4B-Q4 (Q4_K_M)
