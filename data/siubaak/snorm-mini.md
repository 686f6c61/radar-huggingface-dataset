# Siubaak/snorm-mini

## Resumen

snorm-mini es un modelo de corrección de texto especializado que transforma transcripciones de voz a texto (ASR) en inglés y chino en texto editado y utilizable. Lo desarrolla Siubaak bajo la marca snorm, y está pensado para ejecutarse en dispositivo (on-device), de modo que la transcripción nunca abandona el dispositivo del usuario. No realiza reconocimiento acústico: recibe la salida de un motor ASR y la reescribe según un registro y una estructura solicitados.

El modelo parte de Qwen/Qwen3.5-0.8B (licencia Apache-2.0) y se afina con LoRA mediante `mlx-lm`, exportándose como MLX de 4 bits para iOS. El resultado tiene 752.393.024 parámetros y un repositorio de 0,4 GB, lo que lo hace apto para inferencia local en hardware de consumo y dispositivos móviles.

Su relevancia actual radica en el nicho que cubre: la posprocesado de dictado y transcripción en aplicaciones de productividad, donde la calidad del texto final importa más que la generación creativa. El formato de entrada sigue el esquema de S1-mini: un system prompt fijo, una línea de control (`Styling`, `Structure`, `Context`) y la transcripción en bruto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-0.8B, afinado con LoRA) |
| Parámetros totales | 752.393.024 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (exportación MLX) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (exportación MLX de 4 bits) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-0.8B, un transformer denso de aproximadamente 0,75 mil millones de parámetros, y se afina con LoRA usando `mlx-lm`. La exportación final es una cuantización de 4 bits en formato MLX, orientada a ejecución en iOS. No se documentan innovaciones arquitectónicas propias más allá del ajuste fino; la contribución principal es el dataset y el esquema de control de estilo.

El entrenamiento consistió en 1.800 pasos de LoRA, aproximadamente 1,1 épocas sobre 6.559 ejemplos. En el conjunto de test no visto de 400 ejemplos, la pérdida es de 0,127 y la perplejidad de 1,136. La última pérdida de validación registrada durante el entrenamiento fue de 0,491, medida sobre 25 lotes. No se especifica la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Corrección y reescritura de transcripciones ASR en inglés y chino.
- Control de registro y estilo mediante una línea de control con las opciones `Styling`, `Structure` y `Context`.
- Conversión de habla transcrita a texto con formato y estructura solicitados.
- Generación de texto conversacional (pipeline declarado: text-generation).
- Ejecución en dispositivo (on-device) con pesos de 4 bits para iOS.
- No realiza reconocimiento de voz; depende de un motor ASR externo.
- No está diseñado para chat general.

## Casos de uso

- Dictado en aplicaciones de notas: el motor ASR transcribe localmente y snorm-mini reescribe el texto con puntuación y estructura, manteniendo todo el flujo en el dispositivo.
- Corrección de transcripciones de reuniones: se aplica la línea de control `Structure` para organizar el texto en párrafos y listas a partir de una transcripción en bruto.
- Ajuste de registro en mensajería: con `Styling` se transforma una transcripción informal en un mensaje con tono formal o casual según el contexto de la conversación.
- Posprocesado de subtítulos generados automáticamente: el modelo limpia muletillas y errores de segmentación en inglés o chino antes de publicar.
- Integración en apps de accesibilidad: usuarios que dictan texto reciben una salida legible sin enviar audio ni transcripción a servidores externos.
- Normalización de transcripciones para análisis posterior: se aplica `Context` para preservar terminología específica de un dominio antes de indexar el texto en un sistema de búsqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son métricas de entrenamiento y validación: pérdida de 0,127 y perplejidad de 1,136 en un test no visto de 400 ejemplos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con cuantización de 4 bits (repositorio de 0,4 GB).
- GPU recomendadas: no disponible; el modelo está orientado a ejecución en iOS mediante MLX, no a GPUs de servidor.
- Cabe en GPU de consumo y en dispositivos móviles Apple con soporte MLX.
- Opciones de despliegue: MLX (formato nativo del export); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| snorm-mini | 752.393.024 | no disponible | Apache-2.0 | Corrección de transcripciones ASR, on-device |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | Apache-2.0 | Modelo generalista; según el autor, insuficiente para esta tarea sin ajuste |
| superwhisper/s1-mini | no disponible | no disponible | no disponible | Corrección de texto con esquema de control similar |

## Limitaciones y advertencias

- No realiza reconocimiento de voz; requiere un motor ASR previo.
- No está pensado para chat general ni para generación creativa.
- Solo soporta inglés y chino.
- Las muletillas aisladas como `um` o `嗯` son menos fiables que `ah` o `哈哈`.
- El modelo reescribe el habla en el registro solicitado, lo que puede alterar el contenido original si el control de estilo es ambiguo.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos: no documentados.
- La licencia Apache-2.0 permite uso comercial, pero al ser un derivado de Qwen/Qwen3.5-0.8B debe conservarse la licencia base y declarar el ajuste fino.
- Los pesos no se almacenan en el repositorio git; la distribución se realiza mediante el repositorio de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Siubaak/snorm-mini
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Esquema de referencia S1-mini: https://huggingface.co/superwhisper/s1-mini
