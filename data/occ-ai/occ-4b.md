# occ-ai/OCC-4B

## Resumen

OCC-4B es un modelo de lenguaje multimodal de tipo image-text-to-text desarrollado por occ-ai, obtenido mediante fine-tuning del modelo base Qwen/Qwen3.5-4B. Está diseñado específicamente para tareas agénticas de larga duración que combinan interacción con el usuario y uso de herramientas, con especial énfasis en flujos multi-turno y búsqueda iterativa. El modelo se presenta como el primer modelo agéntico de propósito general de su autor.

El modelo conserva la arquitectura del Qwen3.5-4B original (familia Qwen3.5, tag `qwen3_5` en Hugging Face) y añade entrenamiento específico para function calling, razonamiento multi-paso y modos duales de inferencia: instruct (por defecto) y thinking. Con 4.659.865.088 parámetros totales y un repositorio de 9,3 GB en formato safetensors, está pensado para desplegarse en entornos con recursos moderados sin renunciar a capacidades agénticas.

Su relevancia actual radica en la creciente demanda de modelos pequeños (rango 4B) capaces de ejecutar bucles de agente con llamadas a herramientas y búsqueda iterativa, un nicho tradicionalmente dominado por modelos mucho mayores. La licencia Apache 2.0 y la disponibilidad de versiones GGUF y ONNX facilitan su integración en producción y en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; existe version GGUF publicada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (principal); GGUF y ONNX disponibles en repositorios separados |

## Arquitectura y entrenamiento

OCC-4B parte del modelo Qwen/Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5 que procesa entradas de imagen y texto. El fine-tuning realizado por occ-ai se orienta a comportamiento agéntico: el modelo ha sido entrenado para mantener conversaciones multi-turno, invocar funciones y realizar búsquedas iterativas en las que cada hallazgo guía la siguiente consulta. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal declarada es el entrenamiento agéntico con soporte nativo de function calling y dos modos de inferencia (instruct y thinking), lo que permite al modelo alternar entre respuestas directas y razonamiento extendido según la tarea. No se especifican en la información disponible detalles sobre mecanismos de atención, decodificación especulativa u otras optimizaciones internas.

## Capacidades

- Generación de texto conversacional multi-turno con preservación de contexto a lo largo de la interacción.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text), lo que habilita tareas de comprensión visual combinadas con diálogo.
- Function calling nativo: el modelo puede invocar herramientas y encadenar acciones a medida que avanza la conversación.
- Búsqueda iterativa: responde preguntas realizando consultas sucesivas a diversas fuentes, usando cada resultado para refinar la siguiente búsqueda y conectar evidencias.
- Razonamiento multi-paso orientado a agentes de larga duración.
- Modo thinking: razonamiento extendido antes de responder, activable según la necesidad de la tarea.
- Modo instruct (por defecto): respuestas directas sin cadena de razonamiento explícita.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes agénticos de atención al cliente: el modelo puede gestionar conversaciones multi-turno e invocar herramientas internas (consulta de pedidos, gestión de tickets) gracias a su soporte nativo de function calling, manteniendo el hilo a lo largo de la interacción.
- Investigación asistida con búsqueda iterativa: para preguntas que requieren consultar varias fuentes, el modelo encadena búsquedas guiadas por hallazgos previos, lo que lo hace adecuado para agentes de research web o bases documentales.
- Automatización de flujos con múltiples herramientas: integrado en pipelines donde el modelo decide qué API llamar en cada paso (por ejemplo, CRM, correo, calendario), usando el modo instruct para respuestas rápidas y el modo thinking para decisiones complejas.
- Análisis de documentos con imágenes: al aceptar entradas image-text-to-text, puede extraer información de capturas, formularios escaneados o gráficos y continuar la conversación sobre ellos.
- Agentes de soporte técnico multi-paso: diagnóstico iterativo donde el modelo formula preguntas, consulta bases de conocimiento mediante herramientas y propone soluciones encadenadas.
- Prototipado en hardware de consumo: con 4,66B parámetros y versiones GGUF/ONNX, es viable desplegar asistentes agénticos locales en estaciones de trabajo sin GPU de datacenter, útil para demos y pruebas de concepto.
- Evaluación de pipelines agénticos: su doble modo instruct/thinking permite comparar el impacto del razonamiento extendido en tareas de tool use sin cambiar de modelo base.

## Benchmarks y rendimiento

La model card incluye tablas de benchmarks en modo instruct y thinking comparando OCC-4B con Qwen3.5-4B, NeoHorse1-4B, Qwen3.5-9B y Gemma 4 26B A4B, pero los valores numéricos no están disponibles en la información proporcionada (las tablas aparecen truncadas). No se presentan cifras concretas de MMLU, HumanEval, GSM8K ni de otros benchmarks en el material accesible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 12-16 GB para contexto moderado.
- Cuantización GGUF (disponible en occ-ai/OCC-4B-GGUF): permite reducir la huella a rangos de 3-6 GB según el nivel de cuantización, aunque los niveles concretos publicados no están disponibles en la información proporcionada.
- GPU recomendadas: A100 o H100 para despliegues de producción con concurrencia; RTX 4090 (24 GB) para inferencia en fp16 con margen; GPUs consumer de 8-12 GB viables con cuantización.
- Cabe en GPU consumer: sí, especialmente mediante GGUF con llama.cpp/Ollama o con cuantizaciones de 4-8 bits.
- Opciones de despliegue: transformers (librería declarada), llama.cpp/Ollama vía GGUF, ONNX Runtime vía el repositorio ONNX, y servidores compatibles con endpoints (tag `endpoints_compatible`). vLLM y TGI no se mencionan explícitamente en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OCC-4B | 4,66B | no disponible | Apache 2.0 | HF (safetensors, GGUF, ONNX) | Fine-tune agéntico de Qwen3.5-4B con modos instruct/thinking |
| Qwen3.5-4B | ~4B | no disponible | no disponible | HF | Modelo base multimodal; referencia directa en los benchmarks de la model card |
| NeoHorse1-4B | ~4B | no disponible | no disponible | no disponible | Incluido como comparación en los benchmarks de OCC-4B |
| Qwen3.5-9B | ~9B | no disponible | no disponible | HF | Alternativa de mayor tamaño en la comparativa del autor |
| Gemma 4 26B A4B | 26B (A4B) | no disponible | no disponible | HF | Modelo MoE de mayor escala usado como referencia |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada; la model card referencia tablas que no pudieron extraerse completas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al derivar de Qwen3.5-4B, hereda los sesgos del modelo base, que tampoco se detallan.
- Riesgo de alucinación: no se documenta mitigación específica; en tareas de búsqueda iterativa, la calidad depende de las fuentes consultadas y de la verificación de evidencias.
- Longitud de contexto no especificada, lo que impide garantizar el comportamiento en conversaciones muy largas o con muchos pasos de agente.
- Idiomas soportados no declarados: no hay garantía documentada de calidad multilingüe más allá de lo que herede del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio y las condiciones del modelo base Qwen3.5-4B.
- Modelo reciente (creado en noviembre de 2026) con pocas descargas (509) y validación externa limitada; los benchmarks del autor no pudieron verificarse con los datos disponibles.
- El pipeline declarado es image-text-to-text; no se detallan limitaciones específicas de la componente visual (resolución, tipos de imagen, etc.).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/occ-ai/OCC-4B
- Version GGUF: https://huggingface.co/occ-ai/OCC-4B-GGUF
- Version ONNX: https://huggingface.co/occ-ai/OCC-4B-ONNX
- Repositorio GitHub: https://github.com/optimal-cognitive-core/OCC
- Informe tecnico: https://github.com/optimal-cognitive-core/OCC/blob/main/OCC_Technical_Report.pdf
- Licencia: https://huggingface.co/occ-ai/OCC-4B/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
