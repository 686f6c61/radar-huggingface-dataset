# vpakarinen/lumo-1-2b-chat

## Resumen

Lumo-1-2B-Chat es un ajuste fino completo (full fine-tune) del modelo Apertus v1.1 1.5B Instruct, desarrollado por el usuario vpakarinen y publicado en Hugging Face bajo licencia Apache 2.0. El modelo parte de la familia Apertus, una iniciativa de IA abierta impulsada por Swiss AI, y se ha especializado mediante un conjunto de datos curado de pares pregunta-respuesta orientado a conversaciones cortas. Su propósito es ofrecer un asistente conversacional ligero, con 1.510.019.104 parámetros reales según los pesos en safetensors, que pueda desplegarse en entornos con recursos limitados.

El modelo cubre temáticas como preguntas factuales, explicaciones, reescritura de texto y seguimiento de instrucciones. Está etiquetado únicamente para inglés y su ventana de contexto no está documentada en la información disponible. Su relevancia actual radica en que representa un ejemplo de ajuste fino de un modelo base abierto europeo (Apertus) para tareas conversacionales concretas, con un tamaño que permite inferencia en hardware de consumo.

No obstante, se trata de un modelo con muy poca tracción en la comunidad (25 descargas y 0 likes en el momento de la consulta) y el propio autor advierte de que las respuestas pueden ser inexactas, repetitivas o inseguras. La model card apunta además a una versión más reciente (Lumo-1-1.5B-Chat-V2), lo que sugiere que este checkpoint puede considerarse una iteración temprana.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Apertus v1.1 1.5B Instruct; detalles no disponibles) |
| Parámetros totales | 1.510.019.104 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/otros no documentadas) |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Apertus v1.1 1.5B Instruct, un modelo de la familia Apertus desarrollada por Swiss AI. La información proporcionada no detalla la arquitectura interna del modelo base (tipo de atención, uso de atención lineal, decodificación especulativa u otras innovaciones), por lo que estos aspectos deben consultarse en la model card del modelo base. Tampoco se especifica el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la descripción cualitativa: ejemplos de pregunta-respuesta curados que cubren preguntas factuales, explicaciones, reescritura e instrucciones.

No se documenta si el ajuste incluyó RLHF, DPO u otras técnicas de alineación posteriores al entrenamiento supervisado. El autor describe el proceso como un full fine-tune sobre ejemplos conversacionales cortos, lo que implica que el modelo está optimizado para turnos breves más que para conversaciones de contexto largo o razonamiento multi-paso. La ausencia de detalles sobre hiperparámetros, tamaño del dataset y metodología de evaluación limita la reproducibilidad del ajuste.

## Capacidades

- Generación de texto conversacional en inglés para turnos cortos.
- Respuesta a preguntas factuales y explicaciones de conceptos.
- Reescritura de texto y reformulación de contenido.
- Seguimiento de instrucciones sencillas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente conversacional ligero en local: el modelo puede gestionar diálogos breves de pregunta-respuesta en inglés dentro de aplicaciones de escritorio o web, aprovechando su tamaño de 1,5B parámetros para ejecutarse en hardware modesto.
- Prototipado rápido de chatbots: sirve como base para validar flujos conversacionales antes de migrar a modelos mayores, gracias a su licencia Apache 2.0 y a su reducido coste de inferencia.
- Reescritura y simplificación de textos: puede reformular párrafos o adaptar el registro de un texto en inglés, una de las tareas incluidas explícitamente en su dataset de entrenamiento.
- Generación de respuestas factuales de apoyo: útil en entornos educativos o de consulta rápida donde se requiera una primera respuesta que luego se verifique, siempre con supervisión humana.
- Filtrado y preprocesado en pipelines de datos: puede emplearse para generar resúmenes breves o reformulaciones dentro de procesos automáticos en inglés.
- Experimentación académica con modelos abiertos: adecuado para estudiar el efecto del ajuste fino sobre un modelo base europeo como Apertus, comparando el comportamiento antes y después del fine-tune.
- Despliegue en entornos con restricciones de privacidad: al poder ejecutarse en local, permite procesar texto sin enviar datos a servicios externos, siempre que la sensibilidad de los datos lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3 GB solo para pesos, más overhead de activaciones y KV cache (estimación orientativa de 4-6 GB en función de la longitud de contexto).
- VRAM estimada en cuantización de 8 bits: alrededor de 1,5-2 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 0,8-1,2 GB para pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090); para cuantización 4 bits, GPUs con 4 GB o incluso CPU.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de tarjetas modernas con 6 GB o más en FP16 y en configuraciones inferiores con cuantización.
- Opciones de despliegue: transformers con PyTorch, vLLM, llama.cpp/Ollama (requiere conversión a GGUF, no publicada), TGI. No se documentan configuraciones oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Lumo-1-2B-Chat | 1,51B | No disponible | Apache 2.0 | Hugging Face | Fine-tune conversacional de Apertus v1.1 1.5B Instruct |
| Apertus v1.1 1.5B Instruct (base) | ~1,5B | No disponible en la información | No disponible en la información | Hugging Face (swiss-ai) | Modelo base sin el ajuste conversacional específico |
| Lumo-1-1.5B-Chat-V2 | No disponible | No disponible | No disponible | Hugging Face | Versión más reciente indicada por el autor |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que las respuestas pueden ser inexactas, repetitivas o inseguras; se recomienda verificar la información importante de forma independiente.
- Riesgo de alucinación inherente a modelos de este tamaño y a un ajuste fino sobre un dataset conversacional limitado.
- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- No se documenta la longitud de contexto, lo que impide planificar su uso en tareas que requieran ventanas amplias.
- No hay información sobre sesgos conocidos ni sobre procesos de alineación de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero la falta de evaluación y de garantías hace desaconsejable su uso en producción sin validación previa.
- El modelo tiene muy poca adopción (25 descargas, 0 likes) y el autor remite a una versión posterior (V2), lo que sugiere que este checkpoint puede quedar obsoleto.
- No se han publicado benchmarks ni evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vpakarinen/lumo-1-2b-chat
- Versión más reciente indicada por el autor: https://huggingface.co/vpakarinen/Lumo-1-1.5B-Chat-V2
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.1-1.5B-Instruct
