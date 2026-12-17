# Serkan007/Zipformer-Asya_8_Dilli_Paket

## Resumen

Zipformer Asya 8 Dilli Paket es un paquete de modelos de reconocimiento automático del habla (ASR) en modo streaming, empaquetados en formato ONNX y compatibles con el runtime sherpa-onnx. Lo publica el usuario Serkan007 en Hugging Face y no es un modelo entrenado desde cero, sino una recopilación de ocho modelos Zipformer de la familia `csukuangfj` (proyecto sherpa-onnx / k2-fsa), uno por idioma o combinación de idiomas: mandarín, chino-inglés bilingüe, cantonés, coreano, japonés, tailandés, vietnamita e indonesio.

El problema que resuelve es disponer de ASR en tiempo real para lenguas asiáticas en un único repositorio, con pesos ya exportados a ONNX y listos para desplegar en dispositivos de borde o servidores sin GPU. La arquitectura Zipformer es un encoder de tipo transformer con atención lineal y resolución temporal reducida, diseñado específicamente para streaming de baja latencia. El repositorio ocupa 4,0 GB en total.

Es relevante porque sherpa-onnx es un runtime C++/ONNX ligero y multiplataforma que permite ejecutar ASR en Android, iOS, Raspberry Pi o navegador sin dependencias pesadas de Python, lo que facilita integrar transcripción en tiempo real en aplicaciones de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer (encoder transformer con atención lineal y submuestreo temporal), con decodificador CTC/transducer según cada submodelo |
| Parámetros totales | No disponible (el único dato explícito es 14M para el submodelo mandarín `zh-14M`) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos ONNX; el autor no detalla variantes int8/fp32) |
| Idiomas soportados | Chino mandarín (zh), inglés (en, en el modelo bilingüe), cantonés (yue), coreano (ko), japonés (ja), tailandés (th), vietnamita (vi), indonesio (id) |
| Licencia | No disponible |
| Formato de pesos | ONNX (compatible con sherpa-onnx) |

## Arquitectura y entrenamiento

Cada uno de los ocho submodelos es un Zipformer, la arquitectura de encoder desarrollada en el proyecto k2-fsa/icefall para ASR. Zipformer reduce la resolución temporal por etapas (downsampling progresivo) y emplea atención lineal con mecanismos de memoria, lo que permite decodificación en streaming con latencia baja y consumo de cómputo reducido frente a transformers estándar. Los modelos se exportan a ONNX junto con el vocabulario y los ficheros de configuración que espera sherpa-onnx.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste con RLHF o DPO (no aplica en ASR). Los modelos originales provienen del repositorio `csukuangfj` de sherpa-onnx, con fechas de publicación entre febrero de 2023 y agosto de 2024 según el listado del autor. No se detalla ninguna innovación adicional más allá de las propias de Zipformer y de la exportación ONNX.

## Capacidades

- Reconocimiento de voz en streaming (real-time) en ocho configuraciones de idioma: mandarín, chino-inglés bilingüe, cantonés, coreano, japonés, tailandés, vietnamita e indonesio.
- Transcripción de audio con baja latencia gracias al modo streaming de Zipformer.
- Ejecución mediante sherpa-onnx, con soporte para CPU y despliegue en dispositivos de borde.
- Detección de fin de enunciado y segmentación por endpointing (funcionalidad estándar de sherpa-onnx, aunque no se detalla en la model card).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento (no aplica a un modelo ASR).

## Casos de uso

- Subtitulado en tiempo real de vídeo o streaming en mandarín, cantonés, japonés o coreano: el modo streaming de Zipformer permite emitir transcripciones parciales conforme llega el audio, adecuado para plataformas de vídeo en directo.
- Asistentes de voz en dispositivos móviles o Raspberry Pi: al ejecutarse con sherpa-onnx sobre ONNX en CPU, se integra en aplicaciones Android, iOS o Linux embebido sin GPU.
- Atención al cliente telefónica en idiomas asiáticos: transcripción de llamadas en tailandés, vietnamita o indonesio para generar registros y análisis de calidad posteriores.
- Bilingüe chino-inglés en entornos corporativos: el submodelo `zh_en` cubre reuniones y llamadas donde se mezclan ambos idiomas.
- Accesibilidad para personas con discapacidad auditiva: generación de subtítulos en directo en aplicaciones de videoconferencia.
- Pipelines de transcripción offline por lotes: los modelos ONNX pueden procesar ficheros de audio en servidores CPU sin depender de APIs externas.
- Integración en sistemas de búsqueda o indexación de audio: transcripción previa para indexar contenido hablado en motores de búsqueda internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye cifras de WER (word error rate), latencia ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible. Al ser modelos ONNX de tamaño reducido (el submodelo mandarín se etiqueta como 14M de parámetros), la inferencia típica de sherpa-onnx es en CPU, sin necesidad de GPU.
- GPU recomendadas: no aplica de forma habitual; cualquier CPU moderna es suficiente. En caso de usar GPU, sherpa-onnx puede ejecutar en CUDA, pero no se documentan requisitos.
- Cabe en hardware de consumo y en dispositivos de borde (Raspberry Pi, móviles) gracias a la exportación ONNX y al runtime ligero.
- Opciones de despliegue: sherpa-onnx (runtime principal, C++/Python/Android/iOS), y en general cualquier runtime ONNX compatible. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a ASR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zipformer Asya 8 Dilli Paket (este repo) | ASR streaming Zipformer | zh, en, yue, ko, ja, th, vi, id | ONNX (sherpa-onnx) | No disponible | Hugging Face, 0 descargas, 1 like |
| Modelos originales `csukuangfj/sherpa-onnx-streaming-zipformer-*` | ASR streaming Zipformer | Uno por idioma | ONNX (sherpa-onnx) | Según cada repo original | Hugging Face (repositorios de referencia) |
| Whisper (OpenAI) | ASR transformer encoder-decoder | Multilingüe (99 idiomas) | PyTorch, ONNX, GGUF | MIT (según versión) | Amplia |
| Vosk / Kaldi | ASR streaming | Múltiples idiomas | Modelos Kaldi | Apache 2.0 (según componente) | Amplia |

La ventaja de este paquete frente a Whisper es el modo streaming nativo y el menor consumo de recursos; frente a los repositorios originales de `csukuangfj`, ofrece la agregación de ocho idiomas en un único lugar, aunque sin mejoras técnicas documentadas.

## Limitaciones y advertencias

- La licencia no está indicada en la información disponible; antes de usar en producción o comercialmente hay que verificar la licencia de cada submodelo original en `csukuangfj`.
- Es un repositorio de agregación: el autor no documenta entrenamiento propio ni validación de los modelos, por lo que la calidad debe contrastarse con los repositorios originales.
- No hay benchmarks publicados (WER, latencia) en la información proporcionada.
- El paquete ocupa 4,0 GB, lo que puede ser excesivo si solo se necesita un idioma; conviene descargar únicamente la carpeta correspondiente.
- No cubre idiomas europeos ni español; para esos casos hay que usar otros modelos.
- Al ser modelos ASR, no realizan traducción, resumen ni razonamiento; su salida es texto transcrito.
- La fecha de creación del repositorio (2026-11-28) y la ausencia de descargas sugieren un paquete reciente y poco validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Serkan007/Zipformer-Asya_8_Dilli_Paket
- Modelo mandarín original: https://huggingface.co/csukuangfj/sherpa-onnx-streaming-zipformer-zh-14M-2023-02-23
- Modelo bilingüe zh-en original: https://huggingface.co/csukuangfj/sherpa-onnx-streaming-zipformer-bilingual-zh-en-2023-02-20
- Modelo cantonés original: https://huggingface.co/csukuangfj/sherpa-onnx-streaming-zipformer-cantonese-2024-03-13
- Modelo coreano original: https://huggingface.co/csukuangfj/sherpa-onnx-streaming-zipformer-korean-2024-06-16
- Modelo japonés original: https://huggingface.co/csukuangfj/sherpa-onnx-streaming-zipformer-ja-2024-08-01
- Modelo tailandés original: https://huggingface.co/csukuangfj/sherpa-onnx-streaming-zipformer-th-2024-06-20
- Modelo vietnamita original: https://huggingface.co/csukuangfj/sherpa-onnx-streaming-zipformer-vi-2024-04-29
- Modelo indonesio original: https://huggingface.co/csukuangfj/sherpa-onnx-streaming-zipformer-id-2024-07-01
- Proyecto sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Proyecto icefall (entrenamiento Zipformer): https://github.com/k2-fsa/icefall
