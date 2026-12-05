# OpenLLM-France/Luciole-8B-KD-Math-Thinking-1.1-FP8

## Resumen

Luciole-8B-KD-Math-Thinking-1.1-FP8 es una versión cuantizada a FP8 del modelo Luciole-8B-KD-Math-Thinking-1.1, desarrollado por LINAGORA dentro del consorcio OpenLLM-France (proyecto France2030 financiado por Bpifrance). Se trata de un modelo de lenguaje de 8.360 millones de parámetros orientado a generación de texto conversacional, con especial énfasis en razonamiento matemático y modo de pensamiento (thinking), y con soporte nativo para francés e inglés.

La relevancia de esta variante reside en su formato de cuantización FP8 en compressed-tensors, pensado para servirse con vLLM sobre GPUs con soporte nativo de FP8 (arquitecturas NVIDIA Hopper, Ada Lovelace o Blackwell). Esto permite reducir el peso del repositorio a 9,3 GB y acelerar la inferencia sin necesidad de conversiones adicionales por parte del usuario.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y hereda las capacidades del modelo base, incluyendo el modo de razonamiento con etiquetas think, útil para tareas de matemáticas y razonamiento multi-paso. Es una opción interesante para despliegues en producción que priorizan el idioma francés y necesitan un equilibrio entre tamaño, coste de inferencia y calidad en tareas de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Nemotron, según tags del repositorio); detalles finos no disponibles |
| Parametros totales | 8.360.209.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (formato compressed-tensors, generado con LLM Compressor) |
| Idiomas soportados | francés (fr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors FP8) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es Luciole-8B-KD-Math-Thinking-1.1, un transformer de 8.360 millones de parámetros con soporte de modo thinking y orientación a matemáticas. Los tags del repositorio incluyen "nemotron", lo que sugiere que la arquitectura deriva de la familia Nemotron de NVIDIA, aunque no se detalla la configuración interna (número de capas, dimensiones ocultas, cabezas de atención).

El sufijo "KD" en el nombre sugiere destilación de conocimiento (knowledge distillation) desde un modelo mayor, y "Math-Thinking" indica un ajuste específico para razonamiento matemático con modo de pensamiento explícito. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO.

La variante FP8 se ha generado con LLM Compressor y se empaqueta en el formato compressed-tensors, lo que permite su carga directa en vLLM. Esta cuantización reduce el peso del repositorio a 9,3 GB y habilita aceleración por hardware en GPUs con soporte FP8 nativo.

## Capacidades

- Generación de texto conversacional multi-turno en francés e inglés.
- Razonamiento matemático con modo de pensamiento explícito (etiquetas think), orientado a problemas de varios pasos.
- Razonamiento multi-paso y descomposición de problemas complejos.
- Capacidades de generación de código y texto técnico (heredadas del modelo base, aunque no se detallan explícitamente en la model card).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistencia matemática educativa en francés: el modelo puede resolver problemas paso a paso aprovechando el modo thinking, mostrando el razonamiento intermedio, lo que resulta útil en plataformas de tutoría para estudiantes francófonos.
- Generación de explicaciones técnicas en francés: para documentación, artículos o respuestas en foros donde se requiere precisión terminológica en francés y razonamiento estructurado.
- Despliegue en producción con vLLM: al estar en formato FP8 compressed-tensors, se puede servir directamente con `vllm serve` sobre GPUs Hopper, Ada Lovelace o Blackwell, reduciendo el coste de memoria frente al modelo en BF16.
- Procesamiento de consultas analíticas multi-paso: tareas de razonamiento encadenado como cálculo de métricas, verificación de hipótesis o resolución de problemas de lógica, donde el modo thinking mejora la trazabilidad del resultado.
- Chatbot especializado bilingüe francés-inglés: atención a usuarios en ambos idiomas con contexto conversacional, adecuado para servicios de soporte en organizaciones francófonas con presencia internacional.
- Generación de código con explicación razonada: el modelo puede producir fragmentos de código acompañados de justificación paso a paso, útil en entornos de revisión de código o formación de desarrolladores.
- Evaluación comparativa de modelos en investigación: como variante cuantizada de un modelo abierto con licencia permisiva, sirve para estudiar el impacto de FP8 en la calidad del razonamiento matemático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 9,3 GB en FP8, por lo que se necesita al menos ~10 GB de VRAM para cargar los pesos, más memoria para KV cache y overhead del runtime (estimación típica: 12-16 GB según longitud de contexto).
- GPUs recomendadas con soporte FP8 nativo: NVIDIA H100, H200, B200 (Hopper/Blackwell), y GPUs Ada Lovelace como L40S, RTX 4090 y RTX 6000 Ada.
- En GPUs sin soporte FP8 nativo (Ampere, Turing), vLLM puede ejecutar el modelo pero sin las ventajas de aceleración FP8, con posible degradación del rendimiento.
- Cabe en GPUs de consumo como RTX 4090 (24 GB) con margen para contexto moderado.
- Opciones de despliegue: vLLM es el runtime recomendado explícitamente por el autor. Otros runtimes (llama.cpp, Ollama, TGI) no están mencionados en la model card y requerirían conversión adicional del formato compressed-tensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Idiomas |
|---|---|---|---|---|---|
| Luciole-8B-KD-Math-Thinking-1.1-FP8 | 8,36 B | no disponible | FP8 | Apache 2.0 | fr, en |
| Luciole-8B-KD-Math-Thinking-1.1 (base) | 8,36 B | no disponible | BF16 (presumible) | Apache 2.0 | fr, en |
| Alternativas de 7-8 B con foco matemático (p. ej. Qwen2.5-Math-7B) | ~7 B | no disponible en esta ficha | múltiples | variable | en principalmente |

La comparación con modelos de otras familias no puede completarse con datos verificados en la información proporcionada; los datos de contexto y rendimiento de los competidores no están disponibles aquí.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse principalmente con datos en francés e inglés, puede presentar sesgos culturales y lingüísticos propios de esos corpus.
- Riesgo de alucinación: inherente a los modelos de 8 B; el modo thinking no garantiza corrección matemática, solo trazabilidad del razonamiento.
- Limitaciones de idioma: solo se declaran francés e inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto: no especificada, lo que dificulta planificar despliegues con documentos largos.
- La cuantización FP8 puede introducir degradación de calidad respecto al modelo base en tareas sensibles; no se han publicado evaluaciones comparativas.
- El formato compressed-tensors limita la portabilidad: no es directamente compatible con llama.cpp u Ollama sin conversión.
- La aceleración FP8 requiere hardware específico (Hopper, Ada Lovelace, Blackwell); en GPUs anteriores el rendimiento puede no ser óptimo.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del proyecto OpenLLM-France y la atribución a LINAGORA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenLLM-France/Luciole-8B-KD-Math-Thinking-1.1-FP8
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-8B-KD-Math-Thinking-1.1
- Proyecto OpenLLM-France: https://openllm-france.fr/
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
