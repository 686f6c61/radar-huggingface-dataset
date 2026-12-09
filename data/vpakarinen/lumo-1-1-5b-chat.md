# vpakarinen/Lumo-1-1.5B-Chat

## Resumen

Lumo-1-1.5B-Chat es un ajuste fino completo (full fine-tune) del modelo Apertus v1.1 1.5B Instruct, desarrollado por el usuario vpakarinen y publicado en Hugging Face. El modelo está pensado para conversaciones cortas de tipo pregunta-respuesta, con un conjunto de datos curado que cubre preguntas factuales, explicaciones, reescritura de texto y seguimiento de instrucciones. Se trata de un modelo pequeño, de aproximadamente 1.510 millones de parámetros, lo que lo sitúa en la categoría de modelos ligeros desplegables en hardware de consumo.

El modelo parte de la familia Apertus, una iniciativa suiza de modelos abiertos, y hereda su arquitectura transformer. La ficha del autor no detalla la arquitectura interna, la longitud de contexto ni la composición exacta del dataset de ajuste, por lo que buena parte de las especificaciones técnicas deben considerarse no disponibles. La licencia Apache 2.0 facilita su uso comercial y su integración en productos.

Su relevancia actual es limitada pero concreta: ofrece una alternativa ligera y permisiva para tareas conversacionales sencillas en inglés, con un coste de inferencia muy bajo. No obstante, el propio autor advierte de que las respuestas pueden ser inexactas, repetitivas o inseguras, lo que restringe su uso a entornos donde la verificación humana o automatizada esté garantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Apertus v1.1 1.5B Instruct; detalles no disponibles) |
| Parametros totales | 1.510.019.104 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors, admite cuantizacion a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Apertus v1.1 1.5B Instruct, un modelo de la familia Apertus desarrollada por Swiss AI. La model card no especifica la arquitectura interna del modelo base (número de capas, dimensiones de atención, uso de atención lineal o decodificación especulativa), por lo que estos detalles deben consultarse en la ficha del modelo base. Tampoco se indica si el modelo base emplea técnicas como RoPE, GQA o variantes de atención eficiente.

El entrenamiento consistió en un fine-tune completo sobre ejemplos de pregunta-respuesta cuidadosamente curados, orientados a conversaciones cortas. Los temas del dataset incluyen preguntas factuales, explicaciones, reescritura y seguimiento de instrucciones. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF, DPO o SFT adicionales. Tampoco se documenta el proceso de alineación ni las evaluaciones realizadas durante el entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés para turnos cortos.
- Respuesta a preguntas factuales y explicaciones sencillas.
- Reescritura de texto y paráfrasis.
- Seguimiento de instrucciones básicas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documenta modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Asistente conversacional ligero en inglés: el modelo puede gestionar intercambios de pocos turnos en aplicaciones de chat simples, con bajo coste de inferencia y despliegue en CPU o GPU de gama baja.
- Generación de respuestas FAQ: adecuado para responder preguntas frecuentes predefinidas en inglés, siempre que se valide la exactitud de las respuestas antes de publicarlas.
- Reescritura y paráfrasis de textos breves: útil en herramientas de edición o corrección de estilo para párrafos cortos en inglés.
- Prototipado rápido de aplicaciones conversacionales: su tamaño reducido permite iterar rápidamente en entornos de desarrollo sin necesidad de infraestructura dedicada.
- Filtrado y clasificación ligera de texto: puede emplearse para tareas de etiquetado o reformulación de instrucciones en pipelines de preprocesamiento.
- Educación y demostraciones: sirve como modelo de ejemplo para enseñar fine-tuning, despliegue con llama.cpp u Ollama, y evaluación de modelos pequeños.
- Generación de borradores de texto en inglés: para contenidos cortos donde se requiera una primera versión que un humano revise después.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3 GB (1.510 M parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,5-2 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 1-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (GTX 1650, RTX 3050, RTX 4060); para mayor throughput, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 4 GB o más; también puede ejecutarse en CPU con llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI, transformers con PyTorch. Requiere conversión a GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lumo-1-1.5B-Chat | 1.510 M | No disponible | Apache 2.0 | Hugging Face |
| Apertus v1.1 1.5B Instruct | 1.500 M (aprox.) | No disponible | No disponible | Hugging Face (swiss-ai) |
| Qwen2.5-1.5B-Instruct | 1.540 M | 32.768 tokens | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1.700 M | 8.192 tokens | Apache 2.0 | Hugging Face |

La comparativa con Qwen2.5-1.5B-Instruct y SmolLM2-1.7B-Instruct es orientativa: ambos son modelos de tamaño similar con licencia permisiva y contexto documentado, mientras que Lumo-1-1.5B-Chat no publica datos de contexto ni benchmarks que permitan una comparación rigurosa de rendimiento.

## Limitaciones y advertencias

- El autor advierte explícitamente de que las respuestas pueden ser inexactas, repetitivas o inseguras; se recomienda verificar la información importante de forma independiente.
- Riesgo de alucinación elevado en preguntas factuales, dado el tamaño reducido del modelo y la falta de documentación sobre el dataset de alineación.
- Solo soporta inglés; no se documenta capacidad multilingüe.
- Longitud de contexto no documentada, lo que dificulta planificar su uso en conversaciones largas o documentos extensos.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en pipelines automatizados complejos.
- Licencia Apache 2.0 permite uso comercial, pero la falta de garantías sobre exactitud y seguridad hace necesaria una capa de validación en producción.
- El modelo tiene muy pocas descargas y likes (25 descargas, 0 likes en el momento de la consulta), lo que sugiere escasa validación por parte de la comunidad.
- Existe una versión posterior, Lumo-1-1.5B-Chat-V2, que el autor recomienda como versión más reciente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vpakarinen/Lumo-1-1.5B-Chat
- Versión V2: https://huggingface.co/vpakarinen/Lumo-1-1.5B-Chat-V2
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.1-1.5B-Instruct
