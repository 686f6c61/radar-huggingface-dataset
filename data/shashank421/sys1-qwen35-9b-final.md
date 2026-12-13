# shashank421/sys1-qwen35-9b-final

## Resumen

shashank421/sys1-qwen35-9b-final es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B, desarrollado por el usuario shashank421, orientado a un contrato de "System-1": respuestas directas sin razonamiento explícito previo. El modelo elimina por completo el modo de pensamiento (etiquetas think), de forma que la generación comienza directamente con la respuesta, y en el caso de tareas estructuradas emite JSON minificado con la llave de apertura en el primer token. Está construido sobre la arquitectura Qwen3_5ForCausalLM con 8.953.803.264 parámetros totales y una ventana de contexto nativa de 262.144 tokens.

El modelo se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamaño de repositorio de 17,9 GB, y está pensado para servirse con vLLM sin necesidad de flags adicionales (con `--max-model-len 131072` en el ejemplo del autor). Su relevancia radica en el nicho que cubre: aplicaciones que requieren latencia baja y salidas deterministas y parseables, donde el coste de un bloque de razonamiento intermedio no es deseable.

La información pública disponible es escasa: el repositorio no registra descargas ni interacciones, no se declaran idiomas soportados y no se han publicado resultados de benchmarks ni detalles sobre el dataset de entrenamiento más allá de la mención a "Track-1 Wave1/2+GRPO" y a una mezcla de especialistas ("Specialist Soup") en el título de la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer causal, standalone) |
| Parámetros totales | 8.953.803.264 (≈8,95 B) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos (`max_position_embeddings: 262144`); ejemplo de servicio con 131.072 |
| Tipos de cuantización | no disponible (repo publicado en safetensors sin cuantizaciones declaradas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de la familia Qwen3.5, con 8,95 mil millones de parámetros y una ventana de contexto nativa de 262.144 posiciones. Se sirve como un `Qwen3_5ForCausalLM` independiente, es decir, con los pesos consolidados en un único checkpoint y no como adaptador LoRA. La model card menciona un proceso de entrenamiento compuesto por "Track-1 Wave1/2 + GRPO" junto con una "Specialist Soup" de Track-2, lo que sugiere una combinación de fases de ajuste supervisado por oleadas, optimización con GRPO (Group Relative Policy Optimization) y una fusión de especialistas, aunque no se detallan hiperparámetros, número de tokens ni composición del dataset.

La innovación principal no es arquitectónica sino de contrato de comportamiento: el autor ha "horneado" (baked) la ausencia de etiquetas think directamente en `tokenizer_config.json` y en `chat_template.jinja`, de modo que el modelo no entra en modo de razonamiento extendido. Además, para salidas estructuradas impone JSON minificado con la llave `{` en el primer token generado, lo que facilita el parseo determinista en producción sin post-procesado heurístico.

## Capacidades

- Generación de texto conversacional en modo directo (System-1), sin bloque de razonamiento previo.
- Salida estructurada en JSON minificado con la llave de apertura en el token 1, adecuada para pipelines que consumen respuestas parseables.
- Conversación multi-turno gracias a la ventana de contexto nativa de 262.144 tokens.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue gestionado.
- Capacidad de razonamiento y código heredada del modelo base Qwen3.5-9B, aunque sin cadena de pensamiento explícita.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (no se declara explícitamente).
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades de visión o audio: no disponible (el pipeline declarado es text-generation).

## Casos de uso

- Extracción de datos estructurados: el contrato de JSON minificado con `{` en el primer token permite usar el modelo para convertir texto libre en objetos JSON validables directamente, sin limpieza posterior ni riesgo de preámbulos conversacionales.
- Clasificación y etiquetado a gran escala: al no generar bloques de razonamiento, el coste por petición en tokens de salida es menor, lo que reduce la latencia y el gasto en cargas masivas de clasificación.
- Asistentes de atención al cliente: la ventana de 262.144 tokens permite mantener historiales de conversación muy largos y documentación de producto en el mismo contexto, con respuestas directas y de baja latencia.
- Enrutamiento y agentes con salida controlada: el modo System-1 encaja en el nodo de decisión de un agente, donde se necesita una respuesta corta y parseable (por ejemplo, selección de herramienta) en lugar de un razonamiento extenso.
- Generación de código en pipelines de CI/CD: hereda la capacidad de código de Qwen3.5-9B y puede integrarse en herramientas de revisión o generación de parches donde la respuesta debe ser directamente consumible.
- Resumen y análisis de documentos largos: con 262.144 tokens de contexto puede procesar contratos, informes o bases de código completas en una sola pasada sin troceado.
- Servicio de alto rendimiento con vLLM: el autor documenta un arranque sin flags (`vllm serve ... --max-model-len 131072`), lo que simplifica el despliegue en infraestructura estándar de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18 GB solo para pesos, más overhead de KV cache; se recomienda un mínimo de 24 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 9-10 GB para pesos; en 4 bits, alrededor de 5-6 GB (las cuantizaciones no están publicadas en el repo, habría que generarlas).
- GPU recomendadas para FP16: A100 40/80 GB, H100, L40S o A10G 24 GB para contextos recortados.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) en FP16 con contexto limitado; en RTX 4080/4070 Ti (16 GB) requeriría cuantización.
- Opciones de despliegue: vLLM (documentado por el autor), TGI y transformers; llama.cpp/Ollama requerirían conversión a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles; a 9 B parámetros en una A100 o H100 se espera un throughput alto, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| shashank421/sys1-qwen35-9b-final | 8,95 B | 262.144 | Apache 2.0 | Fine-tune System-1 sin etiquetas think; sin benchmarks publicados |
| Qwen/Qwen3.5-9B (base) | ≈9 B | 262.144 | Apache 2.0 (según base) | Modelo original con modo de razonamiento disponible; referencia directa |
| Modelos de ~8-9 B de la familia Llama o Mistral | 7-9 B | variable (8k-128k) | licencias variables | Alternativas generalistas; contexto habitualmente menor |

La comparación cuantitativa de rendimiento no está disponible al no haberse publicado benchmarks del fine-tune.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el fine-tune preserve las capacidades del modelo base; el proceso de "Specialist Soup" y GRPO podría degradar tareas fuera de la distribución entrenada.
- El contrato System-1 elimina el razonamiento explícito, lo que puede reducir la precisión en tareas que se benefician de cadenas de pensamiento (matemáticas complejas, lógica multi-paso).
- El forzado de JSON minificado con `{` en el primer token puede producir salidas inválidas o truncadas si la tarea no es estructurada; conviene validar el esquema en producción.
- No se declaran idiomas soportados; el comportamiento multilingüe es incierto y depende del modelo base.
- Sin descargas ni validación comunitaria: el repositorio no registra uso, por lo que no hay señales externas de calidad o estabilidad.
- Riesgo de alucinación inherente a los modelos de 9 B, no mitigado por el contrato de salida.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación sobre el dataset de entrenamiento y sus posibles sesgos.
- El tag `endpoints_compatible` sugiere despliegue gestionado, pero no se documentan requisitos adicionales de plantilla o tokenizador más allá de los ficheros incluidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shashank421/sys1-qwen35-9b-final
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
