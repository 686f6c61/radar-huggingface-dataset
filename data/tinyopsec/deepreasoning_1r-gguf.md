# tinyopsec/DeepReasoning_1R-GGUF

## Resumen

DeepReasoning_1R-GGUF es la versión cuantizada en formato GGUF del checkpoint `reaperdoesntknow/DeepReasoning_1R`, un modelo de razonamiento destilado construido sobre Qwen2.5-0.5B-Instruct. Lo publica el usuario tinyopsec y su función es facilitar la ejecución del modelo original en entornos de inferencia local mediante llama.cpp y runtimes compatibles (Ollama, LM Studio, koboldcpp), sin necesidad de GPU dedicada ni de frameworks de deep learning completos.

Se trata de un modelo pequeño: 494.032.768 parámetros totales según los pesos en safetensors del modelo base, lo que lo sitúa en la gama de los 0,5B. La arquitectura subyacente es Qwen2, un transformer decoder-only con atención causal estándar, y el checkpoint incorpora un ajuste orientado a razonamiento y destilación, según indican las etiquetas del repositorio. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia práctica es doble: por un lado, demuestra el patrón de destilación de capacidades de razonamiento hacia modelos muy pequeños, útiles para prototipado rápido y despliegue en hardware modesto; por otro, al ofrecer 13 niveles de cuantización (desde F16 hasta Q2_K), permite ajustar el equilibrio entre calidad y consumo de memoria en un rango que va de 1,0 GB a menos de 300 MB. El repositorio es de nicho (10 descargas en el momento de la consulta), por lo que debe tratarse como un artefacto experimental más que como un modelo de producción consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | no disponible (heredados de Qwen2.5, presumiblemente multilingüe, sin confirmar) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un Qwen2.5-0.5B-Instruct, un transformer decoder-only con atención causal, normalización RMSNorm y embeddings rotatorios (RoPE), la arquitectura estándar de la familia Qwen2.5. Sobre ese checkpoint se ha aplicado un proceso de destilación y ajuste orientado a razonamiento, según las etiquetas `reasoning` y `distill` del repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o destilación supervisada a partir de un modelo mayor.

La innovación técnica de esta publicación no está en el entrenamiento, sino en la distribución: se ofrecen 13 variantes de cuantización generadas con llama.cpp, desde F16 (1,0 GB) hasta Q2_K, lo que permite ejecutar el modelo en CPU, en GPUs integradas o en GPUs de consumo con muy poca VRAM. La model card no documenta detalles sobre el proceso de destilación ni sobre posibles modos de razonamiento explícito (etiquetas think u otras), por lo que no es posible confirmar si el checkpoint conserva cadenas de razonamiento visibles.

## Capacidades

- Generación de texto conversacional, heredada del ajuste instruct de Qwen2.5-0.5B.
- Razonamiento de cadena corta y respuestas paso a paso, según la orientación del checkpoint destilado (no verificado con benchmarks).
- Generación de código y tareas básicas de matemáticas, dentro de las limitaciones de un modelo de 0,5B.
- Soporte de conversaciones multi-turno mediante plantilla de chat de Qwen2 (formato ChatML).
- Ejecución en CPU y en runtimes GGUF (llama.cpp, Ollama, LM Studio, koboldcpp).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso autónomo: no confirmadas.
- Capacidades multimodales (visión, audio): no disponibles.
- Capacidades multilingües: presumiblemente heredadas de Qwen2.5, pero no documentadas en la model card.

## Casos de uso

- Prototipado de asistentes conversacionales en local: el modelo puede gestionar diálogos multi-turno con la plantilla ChatML de Qwen2 en un portátil sin GPU, gracias a las cuantizaciones Q4_K_M y Q5_K_M, que ocupan del orden de 300-400 MB.
- Pruebas de pipelines de razonamiento destilado: útil para validar si un modelo de 0,5B ajustado para razonar produce cadenas coherentes antes de escalar a checkpoints mayores.
- Clasificación y extracción de información en texto: tareas de etiquetado, resumen corto y extracción de entidades que no requieren contexto largo ni alta precisión.
- Generación de código asistida en entornos con recursos limitados: autocompletado y explicación de fragmentos en editores o scripts, aceptando la menor calidad frente a modelos de 7B o superiores.
- Educación y demos de IA open source: al ser Apache 2.0 y caber en cualquier máquina, sirve para talleres y demostraciones de cuantización GGUF y de inferencia local.
- Filtrado y preprocesado en pipelines de datos: generación de etiquetas o reformateo de texto a gran escala en CPU, donde el coste por token importa más que la calidad máxima.
- Experimentación con destilación: como referencia para comparar el efecto de distintas cuantizaciones (F16 frente a Q4_K_M) sobre la coherencia de un modelo de razonamiento pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1,5 GB en F16; en torno a 300-400 MB en Q4_K_M; por debajo de 300 MB en Q2_K. La mayor parte del peso puede residir en RAM del sistema.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM (GTX 1050 Ti, GTX 1650, RTX 3050 en adelante); también funciona en CPU pura.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU dedicadas de los últimos diez años, e incluso en GPUs integradas con memoria compartida.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en CPU moderna se espera un throughput del orden de decenas de tokens por segundo para un modelo de este tamaño, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepReasoning_1R-GGUF | 494 M | no disponible | Apache 2.0 | GGUF | Hugging Face (10 descargas) |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens (según documentación de Qwen) | Apache 2.0 | safetensors, GGUF | Hugging Face, ampliamente adoptado |
| Qwen2.5-1.5B-Instruct | 1.540 M | 32.768 tokens (según documentación de Qwen) | Apache 2.0 | safetensors, GGUF | Hugging Face, ampliamente adoptado |
| SmolLM2-360M-Instruct | 360 M | 8.192 tokens (según documentación de SmolLM2) | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparación directa con Qwen2.5-0.5B-Instruct es la más relevante: comparten arquitectura y tamaño, pero DeepReasoning_1R añade un ajuste de razonamiento destilado sin documentar y carece de la validación comunitaria del modelo original. Los datos de contexto de los modelos comparados proceden de su documentación pública, no de la información proporcionada en esta ficha.

## Limitaciones y advertencias

- Modelo de 0,5B: la calidad de razonamiento, la fidelidad factual y la coherencia en cadenas largas son limitadas por el tamaño; no es adecuado para tareas que exijan precisión alta.
- Riesgo elevado de alucinación, especialmente en preguntas factuales, matemáticas complejas y código no trivial.
- El proceso de destilación y el dataset de ajuste no están documentados; no es posible evaluar qué sesgos se han introducido ni con qué datos.
- No hay información sobre la longitud de contexto efectiva; debe asumirse la del modelo base, pero sin confirmación.
- Idiomas soportados no documentados; el rendimiento fuera del inglés y del chino puede degradarse.
- Repositorio de nicho con 10 descargas y sin likes: no hay validación comunitaria, reportes de errores ni mantenimiento conocido.
- La licencia Apache 2.0 permite uso comercial, pero el autor incluye un descargo de responsabilidad ("evaluate before use") que recomienda evaluar el modelo antes de desplegarlo.
- Las cuantizaciones agresivas (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia del razonamiento; se recomienda Q4_K_M o superior para cualquier uso serio.
- No se documenta soporte de tool calling ni de modos de agente; no debe asumirse en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/tinyopsec/DeepReasoning_1R-GGUF
- Modelo base: https://huggingface.co/reaperdoesntknow/DeepReasoning_1R
- Modelo original de referencia: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
