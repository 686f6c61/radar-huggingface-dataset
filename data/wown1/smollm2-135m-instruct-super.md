# WOWN1/smollm2-135m-instruct-SUPER

## Resumen

smollm2-135m-instruct-SUPER es un ajuste fino completo (todos los parámetros) del modelo HuggingFaceTB/SmolLM2-135M-Instruct, publicado por el usuario WOWN1 en Hugging Face. El modelo parte de la familia SmolLM2 de Hugging Face, una serie de modelos compactos diseñados para ejecutarse en dispositivos con recursos limitados, y ha sido entrenado específicamente sobre el split de entrenamiento del dataset openai/gsm8k con el objetivo de mejorar el razonamiento aritmético de nivel escolar.

Se trata de un experimento educativo de muy pequeña escala: 134.515.008 parámetros, licencia Apache 2.0 y un único idioma declarado (inglés). El entrenamiento se realizó con un learning rate de 2e-05, 2 épocas, batch efectivo de 32 y precisión fp16, y el autor reporta una mejora en la precisión sobre GSM8K (muestra de 200 preguntas de test, decodificación greedy) del 2,0 % al 5,5 %. Es relevante como ejemplo de ajuste fino sobre un dataset matemático concreto y como caso de estudio de los límites de los modelos de 135M de parámetros en tareas de razonamiento.

La ficha se basa exclusivamente en la información disponible en Hugging Face y en la model card del autor; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, base SmolLM2) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; el modelo base admite cuantizaciones habituales como GGUF, pero no se confirma para este ajuste) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 134,5 millones de parámetros, heredado de la arquitectura de SmolLM2 (familia Llama), sin modificaciones estructurales conocidas: el ajuste es un full fine-tuning sobre el checkpoint instructivo base. No se dispone de información sobre el número total de tokens de entrenamiento del modelo original ni sobre la composición de su dataset; la model card solo documenta el ajuste fino.

El ajuste se realizó sobre el split de entrenamiento de openai/gsm8k (problemas matemáticos de nivel escolar con solución paso a paso), con learning rate 2e-05, 2 épocas, batch efectivo de 32 y precisión fp16. No se menciona el uso de RLHF, DPO ni técnicas de alineación adicionales, ni innovaciones como decodificación especulativa o atención lineal. El autor recomienda usar la plantilla de chat nativa y un prompt matemático concreto que empieza por "Solve the following math problem step by step, and end with the final answer."

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo instructivo base.
- Razonamiento aritmético elemental, reforzado mediante el ajuste fino sobre GSM8K.
- Resolución de problemas matemáticos de enunciado con solución paso a paso, si se usa el prompt recomendado.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo base no está orientado a agentes.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (visión, audio, modo de razonamiento explícito): no disponibles.
- No se documentan capacidades de código ni de matemáticas avanzadas más allá de GSM8K.

## Casos de uso

- Experimentación educativa sobre ajuste fino: sirve para estudiar cómo un full fine-tuning sobre un dataset matemático concreto modifica el comportamiento de un modelo de 135M; es adecuado por su tamaño reducido y su licencia permisiva.
- Prototipado de asistentes de matemáticas escolares: con el prompt recomendado, el modelo puede generar soluciones paso a paso de problemas aritméticos sencillos, aunque con una precisión baja (5,5 % en GSM8K).
- Evaluación de pipelines de entrenamiento: útil como caso de referencia para comparar hiperparámetros (learning rate, épocas, batch) en modelos pequeños.
- Pruebas de infraestructura de inferencia: al ocupar unos 0,5 GB en safetensors, permite validar despliegues con transformers o text-generation-inference en entornos con pocos recursos.
- Generación de texto conversacional básica en inglés: puede emplearse en demos de chatbots de bajo coste donde la precisión matemática no sea crítica.
- Docencia e investigación sobre límites de escala: permite ilustrar empíricamente las limitaciones de los modelos de 135M en razonamiento, comparando el rendimiento antes y después del ajuste.

## Benchmarks y rendimiento

| Benchmark | Antes del ajuste | Después del ajuste |
|---|---|---|
| GSM8K (200 preguntas de test, greedy) | 2,0 % | 5,5 % |

No se han publicado otros resultados de benchmarks en la información disponible (MMLU, HumanEval, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,27 GB solo para pesos (134,5M × 2 bytes), más overhead de activaciones y KV cache; en la práctica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; también funciona en CPU.
- Cabe en GPU consumer: sí, incluidas GTX 1050, RTX 3050, RTX 4060 y superiores; también en GPUs integradas y en dispositivos móviles.
- Opciones de despliegue: transformers, text-generation-inference (el modelo incluye la etiqueta correspondiente), llama.cpp/Ollama si se convierte a GGUF (no confirmado para este ajuste), vLLM (compatibilidad no verificada).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera una latencia muy baja en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smollm2-135m-instruct-SUPER | 134,5M | no disponible | 5,5 % (200 test, greedy) | Apache 2.0 | Hugging Face |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135M | no disponible en la información | 2,0 % (según el autor, misma muestra) | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360M | no disponible en la información | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 500M | no disponible en la información | no disponible | Apache 2.0 | Hugging Face |

Los datos de GSM8K de los modelos alternativos no se han incluido porque no aparecen en la información proporcionada; no se inventan cifras.

## Limitaciones y advertencias

- Precisión matemática muy baja: 5,5 % en GSM8K (200 preguntas, greedy), lo que lo hace inadecuado para cualquier uso donde la exactitud sea relevante.
- Riesgo elevado de alucinación y de razonamiento incorrecto, propio de un modelo de 135M de parámetros.
- Idioma limitado al inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto no documentada; no se recomienda para conversaciones largas ni documentos extensos.
- Sesgos: no documentados por el autor; al heredar el modelo base, puede reproducir sesgos presentes en sus datos de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor declara que es un experimento educativo y no para decisiones importantes.
- El ajuste se realizó solo sobre GSM8K; puede degradar capacidades generales del modelo base no evaluadas por el autor.
- No hay información sobre tool calling, agentes ni cuantizaciones verificadas para este checkpoint concreto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WOWN1/smollm2-135m-instruct-SUPER
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
