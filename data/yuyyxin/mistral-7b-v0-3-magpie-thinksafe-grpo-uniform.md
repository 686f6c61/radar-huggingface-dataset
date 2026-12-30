# Yuyyxin/Mistral-7B-v0.3-Magpie-ThinkSafe-GRPO-Uniform

## Resumen

Mistral-7B-v0.3-Magpie-ThinkSafe-GRPO-Uniform es un ajuste fino de investigación del modelo Mistral-7B-v0.3, desarrollado por el usuario Yuyyxin. Parte de un punto de control SFT previo denominado Mistral-7B-v0.3-Magpie-SFT y se somete a entrenamiento con GRPO (Group Relative Policy Optimization) usando prompts del conjunto ThinkSafe y recompensas generadas por Qwen3Guard-Gen-8B. El resultado es un modelo conversacional de 7.248 millones de parámetros en formato BF16.

La revisión principal corresponde al paso 2032 de GRPO y se distribuye como pesos autónomos, sin adaptador LoRA separado: la actualización de rango 128 (alpha 256) se fusionó en FP32 y se convirtió a BF16. El modelo conserva la arquitectura transformer decoder-only de Mistral-7B-v0.3 y añade en el tokenizer la plantilla de chat utilizada durante el entrenamiento. La licencia es Apache 2.0.

Su interés radica en documentar una cadena completa de ajuste (SFT sobre datos Magpie seguido de RL con GRPO y recompensas de un modelo guardián) sobre una base de 7B ampliamente estudiada, con checkpoints intermedios publicados (pasos 100, 1000 y 2032) para analizar la evolución del entrenamiento. No obstante, el autor advierte explícitamente de que se trata de checkpoints de investigación que pueden generar respuestas dañinas o inexactas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Mistral (no se detallan detalles internos en la información disponible) |
| Parámetros totales | 7.248.023.552 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Mistral-7B-v0.3, no confirmada en la model card) |
| Tipos de cuantización | no disponible (se publica en BF16; no se listan cuantizaciones GGUF/INT8) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Mistral-7B-v0.3 basado en Mistral-7B-v0.3-Magpie-SFT, que a su vez parte de datos generados con la metodología Magpie. Sobre esa base SFT se aplicó entrenamiento con GRPO, un algoritmo de optimización de política relativa a grupos que refuerza comportamientos mediante recompensas comparativas entre respuestas. Las recompensas se obtuvieron con Qwen3Guard-Gen-8B, un modelo guardián de 8B utilizado para evaluar la seguridad de las respuestas frente a los prompts ThinkSafe.

La actualización se realizó mediante LoRA de rango 128 con alpha 256, que se fusionó en los pesos en FP32 y posteriormente se convirtió a BF16. El tokenizer incluido incorpora la plantilla de chat de entrenamiento. La cadena de checkpoints publicados (paso 100, 1000 y 2032) permite reconstruir la evolución del entrenamiento. La model card indica que estos checkpoints preceden a un ajuste posterior con datos Alpaca. No se especifican el número de tokens de entrenamiento, la composición del dataset ni otros detalles del proceso.

## Capacidades

- Generación de texto conversacional en formato de chat (plantilla incluida en el tokenizer).
- Entrenamiento orientado a seguridad y conformidad mediante prompts ThinkSafe y recompensas de Qwen3Guard-Gen-8B.
- Razonamiento conversacional multi-turno heredado de la base Mistral-7B-v0.3.
- Capacidad de código y matemáticas derivada de la base y del SFT Magpie, sin datos cuantitativos publicados.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación de investigación de RLHF/GRPO: comparar los checkpoints de los pasos 100, 1000 y 2032 para medir cómo evoluciona el comportamiento bajo recompensas de seguridad, usando la misma plantilla de chat.
- Estudio de líneas base de seguridad: analizar la eficacia relativa de Qwen3Guard-Gen-8B como recompensa frente a modelos de 7B sin ajuste de seguridad.
- Generación de respuestas conversacionales en entornos controlados de prueba, aprovechando la plantilla de chat integrada para pipelines de transformers.
- Reproducción de la cadena de ajuste: reutilizar el checkpoint SFT Magpie y los prompts ThinkSafe como punto de partida para experimentos propios con GRPO.
- Comparativa de metodologías de alineación: servir como referencia con datos de pasos intermedios frente a modelos ajustados con DPO o RLHF clásico.
- Desarrollo de evaluaciones de seguridad en modelos 7B: utilizar el modelo como sujeto de pruebas en bancos de red-teaming antes de cualquier despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 14,5 GB solo de pesos (7,248 mil millones de parámetros a 2 bytes), más memoria para el contexto y el overhead de ejecución; se recomienda al menos 24 GB para comodidad con contextos largos.
- Cuantización: no se publican versiones cuantizadas; en INT8 o 4 bits se reduciría a ~7 GB y ~4 GB respectivamente, pero sería necesario convertir los pesos previamente.
- GPU recomendadas: A100 40/80 GB, H100, L40S, A10G para producción; RTX 4090 (24 GB) para inferencia en BF16 con margen ajustado; RTX 3090 (24 GB) igualmente viable.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en BF16 y, con más margen, mediante cuantización a 4/8 bits.
- Opciones de despliegue: transformers (biblioteca indicada en la model card), text-generation-inference (etiqueta endpoints_compatible), vLLM y llama.cpp tras conversión a GGUF (no se proporcionan archivos GGUF oficiales).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yuyyxin/Mistral-7B-v0.3-Magpie-ThinkSafe-GRPO-Uniform | 7,25B | no disponible | GRPO con recompensas Qwen3Guard | Apache 2.0 | Hugging Face, 0 descargas |
| Yuyyxin/Mistral-7B-v0.3-Magpie-SFT | no disponible | no disponible | SFT con datos Magpie (base del modelo) | Apache 2.0 | Hugging Face |
| Mistral-7B-v0.3 (oficial) | 7,25B | no disponible en la información | Base pretrained/instrucción oficial | Apache 2.0 | Hugging Face |
| Mistral 7B Instruct v0.3 (oficial) | 7,25B | no disponible en la información | Ajuste de instrucciones | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El autor advierte explícitamente de que son checkpoints de investigación que pueden producir respuestas dañinas o inexactas; deben evaluarse antes de cualquier despliegue.
- Riesgo de alucinación inherente a un modelo de 7B ajustado con RL; no hay benchmarks publicados que lo cuantifiquen.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; el comportamiento multilingüe no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de evaluaciones de seguridad documentadas desaconseja producción sin validación propia.
- El modelo antecede a un ajuste con datos Alpaca, por lo que no refleja ese paso posterior.
- La información disponible es muy limitada (0 descargas, 0 likes, sin paper ni benchmarks), lo que reduce la fiabilidad de cualquier uso fuera de investigación.
- No se publican cuantizaciones GGUF ni configuraciones de despliegue validadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yuyyxin/Mistral-7B-v0.3-Magpie-ThinkSafe-GRPO-Uniform
- Checkpoint SFT base (revisión 5cc24c612c9e02a7b35d21d593e71bb2db0998ba): https://huggingface.co/Yuyyxin/Mistral-7B-v0.3-Magpie-SFT/tree/5cc24c612c9e02a7b35d21d593e71bb2db0998ba
- Checkpoint paso 100: https://huggingface.co/Yuyyxin/Mistral-7B-v0.3-Magpie-ThinkSafe-GRPO-Uniform/tree/step-100
- Checkpoint paso 1000: https://huggingface.co/Yuyyxin/Mistral-7B-v0.3-Magpie-ThinkSafe-GRPO-Uniform/tree/step-1000
- Checkpoint paso 2032: https://huggingface.co/Yuyyxin/Mistral-7B-v0.3-Magpie-ThinkSafe-GRPO-Uniform/tree/step-2032
- Referencias de la model card: SHA256SUMS y merge.json para hashes y configuración de fusión (en el repositorio)
- No se proporcionan papers, blogs, repositorios ni demos adicionales en la información disponible.
