# PGRG/Qwen3-8B-FinQA-Gr-step150

## Resumen

Qwen3-8B-FinQA-Gr-step150 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-8B, publicado por el usuario PGRG en Hugging Face bajo licencia Apache 2.0. Se trata de un checkpoint de inferencia entrenado durante 150 pasos sobre datos de MMOPD Finance (evaluación FinQA), orientado a tareas de preguntas y respuestas sobre documentos financieros.

El entrenamiento destaca por una técnica concreta de enmascarado de gradientes: solo las posiciones de respuesta contribuyen a la actualización de Adam (alpha = 0), es decir, se aplica un gradient masking en las posiciones del prompt. El learning rate fijado es 1e-6 y la semilla de entrenamiento, 42.

El modelo conserva la arquitectura y el tamaño del Qwen3-8B base (8.190.735.360 parámetros según los metadatos del Hub), por lo que su contexto y capacidades heredadas corresponden a las del modelo original, aunque la model card no las detalla explícitamente. El único dato de rendimiento publicado es una precisión in-domain del 73,44% con tres semillas de evaluación y un límite de 8192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-8B; no se detalla en la model card) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluación se realizó con un límite de 8192 tokens) |
| Tipos de cuantizacion | no disponible (el autor indica inferencia en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer de 8.190.735.360 parámetros. El ajuste se realizó con un método en el que únicamente las posiciones de la respuesta contribuyen a la actualización de Adam (alpha = 0), lo que implica enmascarar los gradientes de las posiciones del prompt durante el entrenamiento. Los datos empleados son MMOPD Finance, evaluados sobre FinQA.

Los hiperparámetros publicados son 150 pasos de entrenamiento, learning rate de 1e-6 y semilla 42. No se especifican el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicó RLHF o DPO. Se indica explícitamente que los pesos son para inferencia y que los digests SHA256 están en `checksums.json`.

## Capacidades

- Generación de texto conversacional en el pipeline `text-generation`.
- Preguntas y respuestas sobre documentos financieros (dominio FinQA) como tarea principal del ajuste.
- Capacidades generales heredadas de Qwen3-8B (razonamiento, código, matemáticas y multilingüismo), aunque no están documentadas en la model card.
- Soporte de etiquetas think, herencia del modelo base Qwen3, no verificado específicamente en este checkpoint.
- No se documenta soporte de tool calling, function calling, agentes ni visión.
- No se documenta la lista de idiomas soportados.

## Casos de uso

- Análisis de informes financieros: extracción de respuestas a preguntas de negocio sobre estados contables usando la ventana de 8192 tokens empleada en la evaluación.
- Automatización de QA en equipos de finanzas: revisión de documentación financiera interna donde las preguntas se formulan en lenguaje natural.
- Evaluación comparativa de fine-tuning: referencia para experimentos con gradient masking y checkpoints cortos (150 pasos) sobre un modelo base conocido.
- Investigación en métodos de ajuste eficiente: el checkpoint permite reproducir el efecto de entrenar solo con gradientes en la respuesta frente a fine-tuning completo.
- Prototipado de asistentes financieros: base para pruebas de concepto sobre datos FinQA antes de escalar a modelos mayores.
- Generación de resúmenes financieros: resumir secciones de informes anuales dentro del límite de contexto validado.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| FinQA (in-domain accuracy) | 73,44% | 3 semillas de evaluación, límite de 8192 tokens, inferencia BF16 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16,4 GB solo para los pesos (8,19 parámetros × 2 bytes); con activaciones y caché KV, del orden de 20-24 GB para contextos moderados.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) puede ejecutar BF16 con margen ajustado.
- Cuantización no documentada por el autor; el uso de cuantización a 8 bits o 4 bits reduciría la VRAM por debajo de 10 GB, aunque no se ha validado.
- Opciones de despliegue: Transformers con `AutoModelForCausalLM` (único método indicado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-FinQA-Gr-step150 | 8,19 B | no disponible (validado a 8192) | FinQA 73,44% | Apache 2.0 | Hugging Face, 25 descargas |
| Qwen/Qwen3-8B (base) | 8,19 B | no disponible en la información | no disponible | Apache 2.0 | Hugging Face |
| Otros fine-tunes FinQA sobre Qwen3-8B | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos comparativos de otros modelos FinQA en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar Qwen3-8B puede presentar los sesgos del modelo base y del dataset financiero utilizado.
- Riesgo de alucinación: propio de modelos generativos; en respuestas financieras puede producir cifras incorrectas.
- Limitación de contexto: la evaluación se realizó con un tope de 8192 tokens, inferior al contexto máximo posible del modelo base.
- Solo se ha validado el rendimiento in-domain en FinQA; no hay evidencia de comportamiento fuera de dominio.
- Licencia Apache 2.0 permite uso comercial, pero no se aclaran restricciones derivadas del dataset MMOPD Finance o de FinQA.
- No se documentan idiomas, cuantizaciones ni integración con servidores de inferencia.
- Checkpoint con 25 descargas y sin likes: bajo nivel de validación comunitaria.
- El autor indica explícitamente que los pesos son para inferencia; no están pensados para seguir entrenando.

## Enlaces

- Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-FinQA-Gr-step150
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
