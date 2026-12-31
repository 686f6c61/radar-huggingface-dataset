# sahillatif0/whisper-small-sindhi-gguf

## Resumen

Whisper Small Sindhi GGUF es una exportación en formato GGUF del modelo de reconocimiento automático del habla Whisper Small, ajustado para transcribir voz en sindhi (escritura perso-árabe) por el autor sahillatif0. Se trata de una cuantización del checkpoint original `sahillatif0/whisper-small-sindhi`, que a su vez deriva del Whisper Small de OpenAI, un modelo encoder-decoder de tipo transformer con aproximadamente 241,7 millones de parámetros.

El repositorio ofrece varias variantes cuantizadas (Q4_K_M, Q5_K_M y f16) destinadas a reducir el espacio en disco y el ancho de banda de descarga, además de una versión nativa para el runtime transcribe.cpp que incluye tokenizer, mel filterbank y ventana en un único archivo. Es relevante porque facilita el despliegue de transcripción en sindhi en entornos con recursos limitados, un idioma con muy poca cobertura en herramientas ASR convencionales.

El modelo está pensado para clips de hasta 30 segundos en WAV mono a 16 kHz y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de hasta 30 segundos) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, f16; variante nativa Q5_K_M para transcribe.cpp |
| Idiomas soportados | sindhi (sd) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (variantes para PyTorch y para transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper de OpenAI: un encoder que procesa representaciones mel del audio y un decoder autorregresivo que genera tokens de texto. El checkpoint base es `sahillatif0/whisper-small-sindhi`, un ajuste de Whisper Small para sindhi en escritura perso-árabe. No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens de audio utilizados ni si hubo etapas de ajuste fino supervisado o preferencias.

La exportación GGUF aplica la selección de capas K_M de llama.cpp de forma independiente al encoder y al decoder. La embedding de tokens compartida y las proyecciones value y feed-forward down de las capas 0, 3, 6, 9, 10 y 11 usan Q6_K (31 tensores); las otras 162 matrices de proyección usan Q4_K o Q5_K. Embeddings posicionales, convoluciones, sesgos y parámetros de normalización permanecen en FP16 (286 tensores). Los 479 tensores FP16 coinciden exactamente con el checkpoint fuente y la dequantización en Python concuerda con GGML nativo dentro de la tolerancia de coma flotante. La variante nativa para transcribe.cpp se construyó directamente desde el checkpoint FP16 Safetensors con el conversor de Whisper de transcribe.cpp v0.6.0 y transcribe-quantize.

## Capacidades

- Reconocimiento automático del habla en sindhi (transcripción de audio a texto en escritura perso-árabe).
- Procesamiento de clips de audio de hasta 30 segundos en formato WAV mono a 16 kHz PCM16.
- Decodificación greedy configurada para el idioma sindhi (`sd`).
- Ejecución en CPU mediante el runtime transcribe.cpp o mediante el cargador Python incluido con PyTorch.
- No soporta tool calling, agentes, visión, audio generativo ni razonamiento multi-paso; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de entrevistas y testimonios en sindhi: el modelo convierte grabaciones de hasta 30 segundos por segmento en texto perso-árabe, adecuado para archivos orales o investigación lingüística.
- Subtitulado de vídeos en sindhi: integrado en un pipeline que segmenta el audio en clips de 30 segundos y concatena las transcripciones, con la ventaja de ejecutarse en CPU con la variante Q5_K_M nativa.
- Atención ciudadana en sindhi: transcripción de llamadas o mensajes de voz para su posterior clasificación o enrutado, aprovechando el bajo requisito de memoria de las variantes cuantizadas.
- Accesibilidad para personas con discapacidad auditiva: generación de transcripciones en tiempo casi real en dispositivos sin GPU dedicada mediante transcribe.cpp.
- Digitalización de contenidos educativos en sindhi: conversión de clases grabadas a texto para búsqueda y reutilización, con la variante f16 cuando se prioriza fidelidad sobre tamaño.
- Investigación en ASR de bajos recursos: punto de partida para evaluar o ajustar modelos en sindhi, con variantes cuantizadas que reducen el coste de experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (WER, MMLU, etc.) en la información disponible. El autor sí reporta métricas de concordancia con el modelo fuente sobre cuatro clips de demostración de 25 segundos en sindhi, decodificados en CPU con greedy:

| Variante | Ediciones frente al fuente | Porcentaje sobre 1.049 caracteres |
|---|---|---|
| FP16 | 0 | 0% (reproducción exacta) |
| Q5_K_M | 73 | 6,96% |
| Q4_K_M | 87 | 8,29% |

Estas cifras miden la distancia de edición de caracteres respecto al modelo fuente, no la precisión frente a transcripciones humanas.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para las variantes cuantizadas (161,7 MB Q4_K_M, 181,6 MB Q5_K_M, 483,5 MB f16 en disco); el cargador Python expande los pesos a FP16 en memoria antes de la inferencia.
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de memoria libre es suficiente; también funciona en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, integradas con memoria compartida) y en Raspberry Pi o portátiles modestos con la variante nativa Q5_K_M de transcribe.cpp.
- Opciones de despliegue: transcribe.cpp v0.6.0 (runtime CPU nativo, probado en Windows), cargador Python incluido con PyTorch, transformers y gguf; para whisper-cli se recomienda la versión GGML separada del autor. Los archivos no están pensados para llama.cpp.
- Latencia y throughput: no disponibles de forma cuantificada; el autor indica que las tres variantes transcribieron los cuatro clips de 25 segundos en CPU con decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Whisper Small Sindhi GGUF (este) | 241,7 M | clips de 30 s | sindhi | Apache 2.0 | GGUF |
| Whisper Small original (OpenAI) | 244 M | clips de 30 s | multilingüe (99 idiomas) | MIT | Safetensors, GGML |
| Whisper Small Sindhi (checkpoint base) | 241,7 M | clips de 30 s | sindhi | Apache 2.0 | Safetensors |

Frente a Whisper Small original, este modelo está especializado en sindhi pero pierde cobertura multilingüe; frente al checkpoint base, las variantes GGUF reducen el tamaño en disco a cambio de una pequeña pérdida de concordancia (6,96-8,29% de ediciones de caracteres). No se dispone de datos de benchmarks comparativos con otros modelos ASR para sindhi.

## Limitaciones y advertencias

- Solo soporta sindhi; no está entrenado ni configurado para otros idiomas.
- Procesa clips de hasta 30 segundos; audios más largos requieren segmentación previa.
- Riesgo de alucinación y errores de transcripción inherente a los modelos Whisper, especialmente en audio ruidoso o con acentos no representados en el ajuste.
- Las métricas publicadas miden concordancia con el modelo fuente, no precisión frente a transcripciones humanas; no hay evaluación con ground truth humano.
- Las variantes cuantizadas introducen divergencias respecto al modelo FP16 (hasta un 8,29% de ediciones de caracteres en Q4_K_M).
- Requiere mantener los archivos JSON junto a los pesos al usar el cargador Python.
- Los archivos GGUF de este repositorio no son compatibles con llama.cpp; para whisper-cli hay que usar la versión GGML separada.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sahillatif0/whisper-small-sindhi-gguf
- Modelo base: https://huggingface.co/sahillatif0/whisper-small-sindhi
- Versión GGML para whisper-cli: https://huggingface.co/sahillatif0/whisper-small-sindhi-ggml
- Cargador Python: https://huggingface.co/sahillatif0/whisper-small-sindhi-gguf/blob/main/transcribe_whisper_gguf.py
- transcribe.cpp v0.6.0: https://github.com/handy-computer/transcribe.cpp/tree/v0.6.0
- Conversor de Whisper: https://github.com/handy-computer/transcribe.cpp/blob/v0.6.0/scripts/convert-whisper.py
- Herramienta de cuantización: https://github.com/handy-computer/transcribe.cpp/tree/v0.6.0/tools/transcribe-quantize
- Selección K_M de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/src/llama-quant.cpp
- Clips de demostración en sindhi: https://github.com/Sahillatif0/sindhi-asr/tree/main/web/public/samples
