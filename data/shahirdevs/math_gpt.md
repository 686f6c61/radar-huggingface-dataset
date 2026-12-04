# ShahirDevs/Math_GPT

## Resumen

MathGPT es un modelo de lenguaje de tipo decoder-only Transformer entrenado desde cero por el desarrollador ShahirDevs para razonamiento aritmético. Con tan solo 10,7 millones de parámetros, explora cómo representaciones numéricas cuidadosamente diseñadas, scratchpads estructurados y datos de entrenamiento aleatorizados permiten a modelos muy pequeños ejecutar operaciones aritméticas con precisión sorprendente en tareas concretas.

El modelo emplea un tokenizador a nivel de carácter, donde cada dígito se representa como un token individual, y genera las respuestas empezando por el dígito menos significativo. Esta decisión de diseño, junto con el uso de scratchpads que guían las operaciones intermedias, es la clave de su rendimiento en sumas y multiplicaciones de varios dígitos.

Es relevante como caso de estudio de investigación: demuestra que un modelo de 10,7M de parámetros puede superar a GPT-3 en varias tareas aritméticas específicas (suma de 3 a 5 dígitos, multiplicación de 2 dígitos), aunque con limitaciones claras de generalización. Su licencia Apache-2.0 y su naturaleza from-scratch lo hacen útil para experimentación académica sobre tokenización numérica y generación estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer |
| Parametros totales | 10,7M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (entrenado en PyTorch) |

## Arquitectura y entrenamiento

MathGPT es un Transformer decoder-only implementado en PyTorch y entrenado desde cero (from scratch) en una GPU NVIDIA T4 de Google Colab. Usa un tokenizador a nivel de carácter en el que cada dígito numérico se representa como un token individual. La generación de respuestas se realiza empezando por el dígito menos significativo (least-significant-digit first), lo que facilita el manejo de acarreos en las operaciones aritméticas.

La metodología combina tres elementos: representación numérica dígito a dígito, scratchpads estructurados que enseñan las operaciones aritméticas intermedias, y problemas aleatorizados para aportar variedad a los ejemplos de entrenamiento. El modelo vio aproximadamente 14 millones de ejemplos durante el entrenamiento. No se especifican en la información disponible detalles sobre el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto orientada a aritmética: sumas, restas y multiplicaciones de varios dígitos.
- Razonamiento aritmético con scratchpad estructurado para operaciones intermedias.
- Generación de respuestas en orden de dígito menos significativo primero.
- Operaciones con números de hasta 5 dígitos (con degradación de precisión según complejidad).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Investigación sobre tokenización numérica: permite estudiar cómo la representación dígito a dígito afecta al rendimiento aritmético de modelos pequeños, sirviendo como banco de pruebas controlado para comparar estrategias de tokenización.
- Experimentación académica con modelos from-scratch: su tamaño de 10,7M de parámetros permite entrenarlo y evaluarlo en hardware modesto (una T4 de Colab), lo que lo hace idóneo para cursos y trabajos de fin de máster sobre arquitecturas Transformer.
- Validación de técnicas de scratchpad: se puede usar para medir el impacto de los scratchpads estructurados en la precisión de operaciones de varios dígitos frente a generación directa.
- Generación de datos sintéticos aritméticos: puede producir pares de operaciones y resultados para aumentar datasets de entrenamiento de otros modelos, siempre con verificación posterior.
- Reproducción de benchmarks de aritmética: permite replicar la comparación con GPT-3 few-shot sobre los ficheros de benchmark aritmético de OpenAI con 300 problemas por tarea.
- Estudio de generalización y límites: útil para analizar la degradación de precisión al aumentar la complejidad aritmética (por ejemplo, resta de 5 dígitos con 29,3% de acierto) y documentar dónde falla un modelo pequeño.

## Benchmarks y rendimiento

Evaluación frente a resultados publicados de GPT-3 en few-shot, con muestras de 300 problemas por tarea de los ficheros de benchmark aritmético de OpenAI:

| Tarea | MathGPT | GPT-3 |
|---|---:|---:|
| Suma de 2 dígitos | 100,0% | 100,0% |
| Suma de 3 dígitos | 99,3% | 80,4% |
| Suma de 4 dígitos | 95,3% | 25,5% |
| Suma de 5 dígitos | 80,0% | 9,3% |
| Resta de 2 dígitos | 86,0% | 98,9% |
| Resta de 3 dígitos | 80,7% | 94,2% |
| Resta de 4 dígitos | 74,0% | 26,8% |
| Resta de 5 dígitos | 29,3% | 9,9% |
| Multiplicación de 2 dígitos | 98,3% | 29,2% |
| Compuesta de 1 dígito | 6,3% | 21,3% |

MathGPT supera a GPT-3 en 6 de las 10 tareas. El propio autor advierte que estos resultados son específicos de cada tarea y no deben interpretarse como superioridad matemática general sobre GPT-3. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 10,7M de parámetros, los pesos en fp32 ocupan aproximadamente 43 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.); el entrenamiento original se realizó en una NVIDIA T4 de Google Colab.
- Cabe en GPU consumer: sí, en prácticamente todas, e incluso podría ejecutarse en CPU con latencia aceptable.
- Opciones de despliegue: PyTorch nativo (el modelo se entrenó con este framework); no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MathGPT (ShahirDevs) | 10,7M | no disponible | Aritmética from-scratch | Apache-2.0 | Hugging Face |
| GPT-3 (referencia del autor) | 175B | 2.048 tokens | LLM generalista few-shot | Propietaria | API |
| Modelos pequeños de aritmética (p. ej. variantes tipo tinyGPT) | <100M | variable | Tareas específicas | variable | variable |

La comparación con GPT-3 procede de los resultados publicados por el propio autor y se limita a tareas aritméticas concretas; no constituye una comparación de capacidades generales. Para alternativas de la misma categoría (modelos pequeños entrenados desde cero para aritmética) no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Generalización débil a problemas verbales en lenguaje natural no vistos durante el entrenamiento.
- Menor precisión en aritmética compleja con paréntesis y expresiones anidadas.
- El rendimiento disminuye a medida que aumenta la complejidad aritmética (por ejemplo, resta de 5 dígitos: 29,3%).
- La evaluación se basa en muestras de 300 preguntas por tarea, lo que limita la robustez estadística de los resultados.
- Solo soporta inglés; no hay capacidades multilingües.
- Riesgo de alucinación en contextos fuera del dominio aritmético para el que fue entrenado.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero el modelo está pensado para investigación y experimentación, no para producción en tareas generales.
- No se especifican la longitud de contexto ni los formatos de pesos, lo que dificulta su integración directa en pipelines de despliegue estándar.

## Enlaces

- Hugging Face: https://huggingface.co/ShahirDevs/Math_GPT
- Repositorio GitHub (código, notebooks de entrenamiento y scripts de evaluación): https://github.com/Shahir1134/MATH_GPT
