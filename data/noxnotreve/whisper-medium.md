# NoxNotreve/whisper-medium

## Resumen

Whisper medium en formato TFLite (LiteRT) cuantizado, publicado por el usuario NoxNotreve como derivado de openai/whisper-medium. Se trata de una exportación del checkpoint original de OpenAI a grafos TFLite de ventana fija de 30 segundos, divididos en dos firmas (encode y decode) y sometidos a cuantización post-entrenamiento. El objetivo es ejecutar el reconocimiento automático de voz de Whisper medium en entornos donde no es viable cargar el modelo en formato PyTorch, como aplicaciones de escritorio, Android o pipelines basados en el intérprete LiteRT.

El modelo conserva la arquitectura transformer encoder-decoder de Whisper medium, con frontend clásico de 80 bins mel y vocabulario de 51865 tokens (no el layout de 128 mel de la familia large-v3). Se ofrecen dos variantes: int8 (794 MB) e int4 (634 MB), ambas validadas sobre un conjunto de 9 clips en coreano e inglés con resultados equivalentes entre sí. Es relevante para quienes necesitan integrar ASR de tamaño medio en dispositivos con recursos limitados mediante LiteRT, con una interfaz de grafo compatible con las exportaciones de whisper-tiny y whisper-base de litert-community.

La licencia es MIT, heredada del modelo base de OpenAI. El repositorio tiene 38 descargas y 0 likes en el momento de la consulta, y fue creado el 2 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium), exportado a grafos TFLite con firmas encode/decode |
| Parámetros totales | no disponible (heredados de openai/whisper-medium; el repo no los declara) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana fija de 30 s de audio |
| Tipos de cuantización | int8 dynamic-range (pesos int8 channelwise, activaciones fp32) e int4 blockwise-64 con escalas fp16 y overrides int8 en embedding/logits |
| Idiomas soportados | no disponible en la model card (validado en coreano e inglés) |
| Licencia | MIT |
| Formato de pesos | TFLite (LiteRT): `whisper_medium_30s_i8.tflite` (794 MB) y `whisper_medium_30s_i4.tflite` (634 MB) |

## Arquitectura y entrenamiento

El modelo es una exportación del checkpoint openai/whisper-medium mediante `TFWhisperForConditionalGeneration`, convertido a un grafo de 30 segundos con dos firmas: encode (espectrograma log-mel de 30 s a estados ocultos del encoder) y decode (ids de token más estados del encoder a logits). El decoder es una re-ejecución completa de la secuencia en cada paso, sin caché KV, para mantener la interfaz de grafo de las exportaciones tiny/base de litert-community. El frontend usa 80 bins mel y vocabulario de 51865 tokens, propio de la familia medium, y el tokenizador debe tomarse de openai/whisper-medium.

La cuantización se realizó con `ai-edge-quantizer` 0.8.0 en modo post-entrenamiento dynamic-range. La variante i8 aplica el esquema `dynamic_wi8_afp32` (pesos int8 channelwise, activaciones fp32). La variante i4 usa `dynamic_wi4b64_afp32` (pesos int4 blockwise-64 con escalas fp16) con overrides int8 en la tabla de embedding/logits. Según la model card, el int4 de alcance completo fue probado y rechazado por errores de transcripción en coreano, y las recetas int4 channelwise y blockwise-32 se descartaron por colapso de calidad o EOS inmediato. No se documenta el proceso de entrenamiento original más allá de la procedencia del checkpoint de OpenAI.

## Capacidades

- Reconocimiento automático de voz (ASR) sobre ventanas de audio de 30 segundos.
- Transcripción en coreano e inglés validada en el conjunto de prueba del autor; la model card no declara una lista completa de idiomas soportados.
- Decodificación greedy con posibilidad de forzar idioma mediante tokens especiales (por ejemplo, etiquetas de idioma para coreano o inglés), recomendado para clips cortos.
- Ejecución en CPU x86_64 con XNNPACK y en Android arm64 mediante el intérprete LiteRT.
- Integración en pipelines construidos contra los grafos de litert-community/whisper-tiny y whisper-base, al compartir interfaz de firmas.
- No se documentan capacidades de tool calling, agentes, visión, audio más allá del ASR ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de notas de voz en aplicaciones Android: el grafo i4 de 634 MB cabe en el almacenamiento de un dispositivo de gama media-alta y se ejecuta con LiteRT sobre arm64, permitiendo dictado offline sin conexión.
- Subtitulado de reuniones o entrevistas en escritorio: la ventana fija de 30 s encaja con el troceado habitual de audio largo, y el intérprete LiteRT en Windows x86_64 con XNNPACK permite procesar por lotes en CPU.
- Procesamiento de comandos de voz en coreano: la model card valida frases cortas de comando con forzado de idioma, adecuado para asistentes embebidos que necesitan reconocer instrucciones breves.
- Integración en pipelines existentes de litert-community: al compartir la interfaz de firmas con whisper-tiny y whisper-base, se puede sustituir el modelo pequeño por medium para mejorar la precisión sin reescribir la integración.
- Prototipado de ASR en entornos sin GPU: las variantes cuantizadas permiten ejecutar un modelo de tamaño medio en CPU, útil para demos, pruebas de concepto y entornos de CI.
- Transcripción bilingüe coreano-inglés en informes tácticos o documentos operativos: el conjunto de validación del autor incluye frases de ese dominio, lo que da una referencia concreta del rendimiento esperado en ese tipo de contenido.
- Despliegue en dispositivos Snapdragon 865 o equivalentes: la model card confirma la ejecución dentro de LiteRT-LM-Unity v0.14.0 en Android arm64, apto para aplicaciones móviles de transcripción local.

## Benchmarks y rendimiento

Resultados de validación del autor sobre 9 clips en coreano e inglés, decodificación greedy, CPU de escritorio con XNNPACK y 8 hilos, CER contra referencias normalizadas (sin espacios):

| Variante | Exactos /9 | CER coreano | CER inglés | RTF medio | ms/paso medio |
|---|---:|---:|---:|---:|---:|
| i8 | 7 | 0,042 | 0,000 | 1,67 | 295 |
| i4 | 7 | 0,042 | 0,000 | 1,74 | 311 |

La variante i4 reproduce las transcripciones de i8 en todos los clips. El único error de contenido es un clip corto de comando de voz transcrito como 음향 증가 en lugar de 음량 증가 (CER 0,250 en ese clip); el resto de discrepancias son de espaciado o artefactos de nombre de fichero. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, LibriSpeech) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero i8 ocupa 794 MB y el i4 634 MB en disco; la inferencia en CPU requiere memoria adicional para activaciones fp32, no cuantificada en la model card.
- GPU recomendadas: no se documenta uso de GPU; la validación se realizó en CPU x86_64 con XNNPACK y en Android arm64 (dispositivo tipo Snapdragon 865).
- Cabe en hardware de consumo: sí, tanto en escritorio como en móvil Android de gama media-alta, según la validación del autor.
- Opciones de despliegue: intérprete LiteRT (`ai-edge-litert`), pipeline LiteRT-LM-Unity v0.14.0 (LiteRT-LM v0.14.0). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: RTF medio de 1,67 (i8) y 1,74 (i4) en CPU de escritorio con 8 hilos; 295 y 311 ms por paso de decodificación respectivamente. El decoder sin caché KV penaliza la velocidad por token; un runtime con caché KV sería sustancialmente más rápido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NoxNotreve/whisper-medium (este) | no declarados (hereda medium) | 30 s audio | TFLite i8/i4 | MIT | Hugging Face, 38 descargas |
| litert-community/whisper-base | no declarados (base) | 30 s audio | TFLite | no disponible en la información | Hugging Face (referenciado) |
| litert-community/whisper-tiny | no declarados (tiny) | 30 s audio | TFLite | no disponible en la información | Hugging Face (referenciado) |
| openai/whisper-medium | no declarados | 30 s audio | PyTorch/safetensors | MIT | Hugging Face (modelo base) |

La comparación de rendimiento entre estos modelos no está disponible en la información proporcionada; la model card solo aporta métricas internas de las dos variantes cuantizadas de este repositorio.

## Limitaciones y advertencias

- Ventana fija de 30 segundos: no procesa audio más largo sin troceado externo.
- Decoder sin caché KV: cada paso re-ejecuta la secuencia completa, lo que reduce la velocidad frente a runtimes con caché.
- Confusión conocida en coreano: 음량 se transcribe como 음향 en un clip de comando de voz, en ambas variantes (misma confusión que whisper-base i4).
- El conjunto de validación es muy reducido (9 clips) y bilingüe (coreano e inglés); no hay evidencia publicada sobre otros idiomas ni sobre dominios distintos al probado.
- La lista completa de idiomas soportados no está declarada en la model card; se recomienda forzar idioma en clips cortos.
- Riesgo de alucinación inherente a los modelos Whisper, no evaluado específicamente en esta exportación.
- Restricciones de licencia: MIT, heredada del modelo base de OpenAI; permite uso comercial, pero conviene revisar los términos del checkpoint original.
- El tokenizador debe tomarse de openai/whisper-medium, no de whisper-base, para evitar incompatibilidades.
- Repositorio con muy poca adopción (38 descargas, 0 likes) y sin mantenimiento documentado más allá de la fecha de creación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NoxNotreve/whisper-medium
- Modelo base: https://huggingface.co/openai/whisper-medium
- Referencia de interfaz: https://huggingface.co/litert-community/whisper-tiny
- Referencia de interfaz: https://huggingface.co/litert-community/whisper-base
- Proyecto productor: https://github.com/Leuconoe/LiteRT-LM-Unity
