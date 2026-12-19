# Pakorn2112/Archa-speech-v1

## Resumen

Archa-speech-v1 es un modelo de investigación de 494 millones de parámetros, ajustado a partir de Qwen2.5-0.5B, que unifica escucha, escritura y habla en un único modelo para tailandés e inglés. En lugar de emplear un modelo de reconocimiento de voz separado, representa el audio como códigos SNAC a 24 kHz (7 códigos por trama de unos 85 ms), de modo que el modelo de lenguaje lee y genera voz como si fuera texto.

El modelo procede del autor Pakorn2112 y se publica bajo licencia MIT. Su interés radica en que demuestra una técnica de integración de voz y lenguaje sobre una base pequeña (Qwen2.5-0.5B), con un repositorio de código y guía paso a paso en tailandés. Es un modelo experimental con calidad limitada: el propio autor advierte de errores frecuentes en la escucha y de respuestas fácticas poco fiables en tailandés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2) ajustado con representación de voz SNAC |
| Parámetros totales | 494.032.768 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer de 494 millones de parámetros, y se ajusta para operar sobre códigos de audio SNAC a 24 kHz. Cada trama de aproximadamente 85 ms se codifica en 7 códigos, que el modelo procesa como si fueran tokens de texto. De este modo, la misma arquitectura de lenguaje cubre tres tareas: transcripción (audio a texto), conversación en formato de chat de Qwen2.5-Instruct y síntesis de voz (texto a códigos de audio, palabra a palabra).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona el uso de datos de evaluación como Common Voice Thai (CC0), LibriTTS-R (CC BY 4.0) y LJSpeech (dominio público) para las pruebas, pero no detalla el conjunto de entrenamiento.

## Capacidades

- Reconocimiento de voz (escucha): convierte audio en texto para tailandés e inglés, con precisión limitada.
- Generación de texto y conversación: sigue el formato de chat de Qwen2.5-Instruct.
- Síntesis de voz (habla): genera códigos SNAC a partir de texto, palabra a palabra, con una voz genérica sin clonación.
- Procesamiento multilingüe: tailandés e inglés.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento ni capacidades de visión o audio más allá de la voz.

## Casos de uso

- Prototipos de asistentes de voz en tailandés: el modelo puede integrar escucha, respuesta y síntesis en un único componente de 494M de parámetros, útil para experimentar con arquitecturas unificadas de voz y lenguaje en entornos de investigación.
- Investigación sobre representaciones de audio con SNAC: sirve como referencia para estudiar cómo un modelo de lenguaje pequeño puede leer y escribir códigos de audio, con código y guía disponibles en el repositorio del autor.
- Generación de voz para pruebas de interfaz: permite sintetizar frases cortas en inglés y tailandés para validar pipelines de audio antes de usar un sistema TTS de producción.
- Demostraciones educativas de modelos multimodales ligeros: su tamaño reducido (494M) facilita ejecutarlo en hardware modesto para ilustrar conceptos de tokenización de audio.
- Evaluación comparativa de técnicas de voz unificada: los resultados publicados (CER/WER) permiten contrastar enfoques frente a modelos dedicados como Whisper.
- No se recomienda para atención al cliente, transcripción de producción ni tareas donde la precisión sea crítica, dado que la escucha falla con frecuencia y las respuestas fácticas en tailandés son poco fiables.

## Benchmarks y rendimiento

| Tarea | Resultado |
|---|---|
| Escucha, CER en tailandés | 36,7 % |
| Escucha, WER en inglés | 52,7 % |
| Habla, CER en tailandés (transcrito con Whisper) | 20,6 % |
| Habla, WER en inglés (transcrito con Whisper) | 9,7 % |
| Perplejidad de texto (base Qwen2.5-0.5B: 5,7 / 35,1) | 18,2 / 49,0 |

Los datos provienen de la model card y corresponden a conjuntos de validación reservados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 494M de parámetros en safetensors, el peso en precisión completa ronda 1 GB y en cuantización de 8 bits aproximadamente 0,5 GB, más el coste del decodificador SNAC.
- GPU recomendadas: no disponible; por tamaño, cabe en GPUs de consumo como RTX 3060 o superiores.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM, aunque no se documenta oficialmente.
- Opciones de despliegue: transformers (biblioteca declarada), text-embeddings-inference y endpoints compatibles según las etiquetas del Hub; no se documenta soporte de vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Archa-speech-v1 | 494M | no disponible | MIT | Hugging Face |
| Qwen2.5-0.5B (base) | 494M | no disponible | no disponible | Hugging Face |
| Whisper (ASR dedicado) | variable | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa detallada con alternativas de la misma categoría (modelos unificados de voz y lenguaje de tamaño similar). El autor recomienda usar Whisper para tareas de reconocimiento de voz donde la precisión importe.

## Limitaciones y advertencias

- La escucha es poco fiable: CER del 36,7 % en tailandés y WER del 52,7 % en inglés; en algunos clips de ejemplo los errores superan el 70 %.
- Las respuestas fácticas en tailandés son frecuentemente incorrectas, según el propio autor.
- No se puede interrumpir al modelo mientras habla.
- La voz sintetizada es genérica, varía ligeramente entre frases y no suena como una grabación de estudio; en tailandés presenta deslices de pronunciación.
- La perplejidad de texto empeora respecto al modelo base (18,2 / 49,0 frente a 5,7 / 35,1), lo que indica degradación en capacidades de lenguaje.
- Es un modelo de investigación; no debe usarse en producción donde la precisión sea crítica.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene sus propias condiciones que conviene revisar.
- Riesgo de alucinación elevado en transcripción y en respuestas de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pakorn2112/Archa-speech-v1
- Repositorio de código y guía (en tailandés): https://github.com/YangNobody12/Archa-speech
- Muestras de audio: https://huggingface.co/Pakorn2112/Archa-speech-v1/tree/main/samples
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
