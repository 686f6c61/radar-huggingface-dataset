# Pakorn2112/Archa-speech-v1

## Resumen

Archa-speech-v1 es un modelo de investigación de 494 millones de parámetros, ajustado a partir de Qwen/Qwen2.5-0.5B por el autor Pakorn2112, que integra en un único transformer capacidades de reconocimiento de voz (ASR), generación de texto conversacional y síntesis de voz (TTS) para tailandés e inglés. El autor lo publica como modelo experimental para explorar la unificación de modalidades de voz y texto en un único modelo de lenguaje de pequeño tamaño.

La innovación principal reside en representar el audio mediante códigos SNAC a 24 kHz (7 códigos por trama de aproximadamente 85 ms), que el modelo lee y escribe como si fueran tokens de texto. De este modo, el mismo modelo puede escuchar (voz a texto), conversar en formato chat de Qwen2.5-Instruct y hablar (texto a códigos de voz), sin necesidad de un modelo ASR separado.

Es relevante como prueba de concepto de modelos de voz unificados de bajo coste computacional, aunque el propio autor advierte de que se trata de un modelo de investigación con numerosos errores y que no debe usarse en aplicaciones donde la precisión sea crítica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Qwen2.5-0.5B (fine-tune) |
| Parámetros totales | 494.032.768 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (repo en safetensors, 2.2 GB) |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-0.5B |
| Pipeline (Hub) | feature-extraction |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only de 0,5B parámetros, y se ajusta para operar sobre tokens de texto y códigos SNAC de audio de 24 kHz. La representación de voz emplea 7 códigos por trama de aproximadamente 85 ms, lo que permite al modelo tratar el habla como una secuencia de tokens más, leyendo y escribiendo códigos de audio del mismo modo que texto. El modelo conserva el formato de chat de Qwen2.5-Instruct para la parte conversacional.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor indica que el modelo se entrenó con datos de voz en tailandés e inglés, incluyendo clips de Common Voice Thai (CC0), LibriTTS-R (CC BY 4.0) y LJSpeech (dominio público), según se refleja en los ejemplos de evaluación con datos retenidos. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de voz (speech a texto) en tailandés e inglés, con calidad limitada (CER tailandés del 36,7 % y WER inglés del 52,7 % en datos retenidos).
- Generación de texto conversacional en formato chat de Qwen2.5-Instruct.
- Síntesis de voz (texto a códigos de audio SNAC), palabra a palabra, con una única voz genérica.
- Conversación voz a voz en un solo modelo, encadenando escucha y respuesta hablada.
- Capacidades multilingües limitadas a tailandés e inglés.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), visión ni audio de entrada distinto de los códigos SNAC.

## Casos de uso

- Investigación en modelos de voz unificados: sirve como punto de partida para estudiar la representación de audio como tokens SNAC dentro de un LLM pequeño, permitiendo experimentar con arquitecturas de voz-texto en un solo modelo.
- Prototipado de asistentes de voz en tailandés: el modelo puede encadenar escucha y respuesta hablada para demostraciones de concepto, siempre que no se requiera precisión alta.
- Generación de audio sintético para pruebas: la síntesis de voz en inglés es clara (WER del 9,7 % transcrito por Whisper) y puede usarse para generar clips de prueba en pipelines de audio.
- Experimentos de destilación o compresión: al ser un modelo de 494M parámetros, es adecuado como referencia para comparar técnicas de compresión de modelos multimodales de voz.
- Evaluación de representaciones SNAC: permite estudiar cómo se comporta un LLM al leer y escribir códigos de audio, con métricas de perplejidad de texto (18,2 / 49,0 frente a 5,7 / 35,1 del base).
- Educación y demostraciones: útil para ilustrar en charlas o talleres cómo un modelo de lenguaje puede unificar ASR, chat y TTS en un único checkpoint.

## Benchmarks y rendimiento

Datos medidos por el autor en datos retenidos:

| Tarea | Resultado |
|---|---|
| Escucha, CER tailandés | 36,7 % |
| Escucha, WER inglés | 52,7 % |
| Habla, CER tailandés (transcrito por Whisper) | 20,6 % |
| Habla, WER inglés (transcrito por Whisper) | 9,7 % |
| Perplejidad de texto (base Qwen2.5-0.5B: 5,7 / 35,1) | 18,2 / 49,0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 494M parámetros en safetensors (2,2 GB de repo), la inferencia en precisión completa requiere aproximadamente 2-3 GB de VRAM; con cuantización a 8 bits o 4 bits podría reducirse a 1-2 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también cabe en GPUs de gama baja y en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers (librería declarada), text-embeddings-inference (según tags del Hub), endpoints compatibles; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Archa-speech-v1 | 494M | no disponible | ASR + chat + TTS (th/en) | MIT | Hugging Face |
| Qwen2.5-0.5B (base) | 494M | 32K (según documentación de Qwen2.5) | Solo texto | Apache 2.0 | Hugging Face |
| Whisper (small/medium) | 244M-769M | no aplica | Solo ASR | MIT | Hugging Face |
| Modelos TTS dedicados (p. ej. VITS) | variable | no aplica | Solo TTS | variable | Hugging Face |

La comparativa con modelos de voz unificados de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El propio autor lo declara modelo de investigación: comete muchos errores y no debe usarse donde la precisión sea crítica.
- El reconocimiento de voz es débil: CER tailandés del 36,7 % y WER inglés del 52,7 %; el autor recomienda usar Whisper u otro ASR dedicado cuando la exactitud importe.
- Las respuestas factuales en tailandés son frecuentemente incorrectas.
- No se puede interrumpir al modelo mientras habla.
- La voz sintetizada es una única voz genérica que varía ligeramente entre frases y no suena como una grabación de estudio.
- La perplejidad de texto empeora respecto al modelo base (18,2 / 49,0 frente a 5,7 / 35,1), lo que indica degradación de las capacidades de lenguaje tras el ajuste multimodal.
- Licencia MIT: permite uso comercial, pero el estado experimental del modelo desaconseja su uso en producción.
- No se documentan sesgos específicos, pero al estar entrenado con datasets de voz limitados (Common Voice Thai, LibriTTS-R, LJSpeech) es probable que herede sesgos de esos corpus.
- La longitud de contexto no está documentada, lo que dificulta planificar despliegues con conversaciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/Pakorn2112/Archa-speech-v1
- Muestras de audio: https://huggingface.co/Pakorn2112/Archa-speech-v1/tree/main/samples
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
