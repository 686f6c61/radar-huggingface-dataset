# voxor-ai/qwen3-asr-0.6b-coreml

## Resumen

`voxor-ai/qwen3-asr-0.6b-coreml` es una conversión a Core ML del codificador de audio del modelo de reconocimiento automático del habla Qwen3-ASR-0.6B, desarrollado originalmente por Qwen (Alibaba). El repositorio publica únicamente el componente `AudioEncoder.mlmodelc` en precisión fp16, compilado para ejecutarse en iOS 17 o macOS 14 y versiones posteriores, con el objetivo de habilitar la transcripción de voz en dispositivos Apple sin necesidad de servidores externos.

El modelo no es un sistema de ASR completo por sí solo: transforma 30 segundos de tramas log-mel en una secuencia de características de audio (`audio_features`) que después debe consumir el decodificador de texto del pipeline Qwen3-ASR. La conversión mantiene una fidelidad muy alta respecto al codificador original en PyTorch (similitud coseno media de 0,9994) y un rendimiento prácticamente idéntico en FLEURS (9,20 % WER/CER frente a 9,21 %).

Su relevancia radica en que permite integrar ASR de calidad en aplicaciones nativas de Apple con latencia local, privacidad por diseño y sin dependencia de la nube, algo útil para apps de notas, subtitulado o asistentes de voz en iOS y macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio de Qwen3-ASR (transformer) convertido a Core ML |
| Parametros totales | No disponible (el modelo base es de 0,6 B; el codificador es un subcomponente) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (entrada fija de 30 s de audio: mel [1, 128, 3000]) |
| Tipos de cuantizacion | fp16 (compilado `.mlmodelc`); archivos comprimidos con zstd |
| Idiomas soportados | No disponible en la model card (FLEURS evaluado en 14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlmodelc`, fp16), archivos `.zst` para ficheros > 1 MB |

## Arquitectura y entrenamiento

El repositorio contiene el codificador de audio del modelo Qwen3-ASR-0.6B convertido a Core ML. La arquitectura corresponde al encoder de un sistema ASR basado en transformer, con entrada de espectrograma log-mel de 30 segundos (`mel` [1, 128, 3000] float32) y una longitud válida (`length` [1] int32), y salida de características de audio (`audio_features` [1, 390, 1024] float32). El modelo se distribuye compilado en fp16 para iOS 17 / macOS 14 o superior.

No se detallan en la información disponible los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La model card solo documenta el proceso de conversión y la evaluación de fidelidad: similitud coseno media de 0,9994 y mínima de 0,989 frente al encoder fp32 en PyTorch, y una diferencia de WER/CER en FLEURS de -0,30 a +0,26 puntos (IC bootstrap pareado al 95 %).

## Capacidades

- Extracción de características de audio a partir de 30 segundos de tramas log-mel.
- Integración en pipelines de reconocimiento automático del habla junto al decodificador de Qwen3-ASR-0.6B.
- Ejecución local en dispositivos Apple (iOS 17+, macOS 14+) mediante Core ML.
- Inferencia en fp16 con fidelidad numérica muy alta respecto al encoder original.
- Soporte multilingüe heredado del modelo base (evaluado en 14 idiomas en FLEURS; la lista completa no está disponible).
- No incluye tool calling, agentes, visión ni modo de razonamiento: es un componente de codificación de audio.

## Casos de uso

- Transcripción de voz en apps nativas de iOS y macOS: el codificador procesa 30 s de audio localmente y entrega características al decodificador de Qwen3-ASR, evitando enviar audio a la nube y cumpliendo requisitos de privacidad.
- Notas de voz y actas de reuniones: integrado en una app de productividad, permite transcribir grabaciones en el dispositivo con latencia baja y sin conexión.
- Subtitulado en tiempo casi real de vídeo o pódcast: al encodificar ventanas de 30 s de forma local, se puede alimentar un pipeline de subtitulado en macOS.
- Asistentes de voz offline: el encoder permite construir asistentes que funcionan sin red en iPhone o Mac, con el decodificador ejecutándose en el mismo dispositivo.
- Accesibilidad: transcripción de conversaciones para personas con discapacidad auditiva en apps de iOS, aprovechando la ejecución local y la licencia Apache 2.0.
- Procesamiento por lotes en servidores macOS: despliegue en Mac Studio o Mac mini para transcribir grandes volúmenes de audio con Core ML, sin depender de GPUs dedicadas.
- Investigación en ASR multilingüe: uso del encoder como componente reproducible en experimentos con 14 idiomas evaluados en FLEURS.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Similitud coseno media vs. encoder fp32 PyTorch | 0,9994 |
| Similitud coseno mínima vs. encoder fp32 PyTorch | 0,989 |
| WER/CER en FLEURS (14 idiomas, 840 clips) con este encoder | 9,20 % |
| WER/CER en FLEURS con el encoder sin convertir | 9,21 % |
| Diferencia (IC bootstrap pareado al 95 %) | -0,30 a +0,26 puntos |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es un codificador de audio y no un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,7 GB; el modelo compilado en fp16 requiere aproximadamente 0,6-0,7 GB de memoria en el dispositivo.
- GPU recomendadas: no aplica GPU dedicada; está pensado para la Neural Engine y la GPU integrada de chips Apple (A-series y M-series).
- Compatibilidad consumer: sí, cabe en cualquier iPhone o Mac con iOS 17 / macOS 14 o superior.
- Opciones de despliegue: Core ML en apps nativas de Apple; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voxor-ai/qwen3-asr-0.6b-coreml | No disponible (base 0,6 B) | 30 s de audio por ventana | 9,20 % WER/CER en FLEURS | Apache 2.0 | Hugging Face (Core ML) |
| Qwen/Qwen3-ASR-0.6B | 0,6 B | No disponible | 9,21 % WER/CER en FLEURS (encoder original) | Apache 2.0 | Hugging Face (PyTorch) |
| Whisper (OpenAI, familia) | 39 M - 1,55 B | 30 s de audio | No disponible en la información proporcionada | MIT | Hugging Face, múltiples formatos |

La comparativa se limita al modelo base y a Whisper como referencia de la categoría; no se dispone de datos suficientes para comparar con otras alternativas de ASR en Core ML.

## Limitaciones y advertencias

- El repositorio solo contiene el codificador de audio; no es un sistema ASR completo y requiere el decodificador de Qwen3-ASR-0.6B para producir transcripciones.
- La entrada está fija a 30 segundos de audio (`mel` [1, 128, 3000]); audios más largos deben segmentarse.
- Los archivos mayores de 1 MB están comprimidos con zstd (`.zst`) y deben descomprimirse antes de su uso.
- Requiere iOS 17 / macOS 14 o superior; no funciona en versiones anteriores ni en plataformas no Apple.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones por idioma más allá de la evaluación en 14 idiomas de FLEURS.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE` del repositorio.
- No se proporcionan datos de latencia, throughput ni consumo energético en producción.

## Enlaces

- Hugging Face: https://huggingface.co/voxor-ai/qwen3-asr-0.6b-coreml
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
