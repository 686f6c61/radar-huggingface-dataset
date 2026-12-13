# voxor-ai/qnn-encoders

## Resumen

`voxor-ai/qnn-encoders` es una coleccion de binarios de contexto para el DSP Hexagon (NPU) de Qualcomm, compilados con Qualcomm AI Engine Direct 2.50 sobre el backend QNN HTP. No es un modelo de lenguaje ni un modelo de ASR completo: contiene unicamente los **encoders de audio** de cinco sistemas de reconocimiento de voz, empaquetados para ejecutarse de forma nativa en el acelerador neuronal de moviles Snapdragon. Cada binario corresponde a una arquitectura Hexagon concreta (v69, v73, v75, v79, v81) y a una precision de computo (fp16 o w8a16).

El repositorio cubre los encoders de Qwen3-ASR 0.6B y 1.7B, Whisper small y Whisper large-v3-turbo, Cohere Transcribe Arabic y Cohere Transcribe 2.0 nano. Los grafos tienen ventana fija de 30 s (35 s en Cohere 2.0 nano), entradas y salidas con batch 1 y tipos declarados en el propio binario. El objetivo es permitir inferencia de ASR en dispositivo sin depender de frameworks de Python, reduciendo latencia y consumo frente a ejecutar el encoder en CPU o GPU.

El interes practico es doble: por un lado, ofrece una via de despliegue en produccion movil para encoders ya consolidados; por otro, publica mediciones de fidelidad (similitud coseno frente al encoder PyTorch en fp32 y variacion de WER/CER en FLEURS) que permiten evaluar el coste de la conversion. El repo ocupa 37,8 GB y los ficheros de mas de 1 MB estan comprimidos con zstd (`.zst`), por lo que deben descomprimirse antes de su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoders de audio transformer (Qwen3-ASR, Whisper, Cohere Transcribe) compilados como grafos QNN HTP para Hexagon |
| Parametros totales | No disponible por encoder (los modelos completos de origen van de 0.6B a large-v3-turbo; el repo solo incluye el encoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana fija de audio de 30 s (35 s en Cohere Transcribe 2.0 nano) |
| Tipos de cuantizacion | fp16 y w8a16 (pesos 8 bits, activaciones 16 bits, calibrado) segun binario |
| Idiomas soportados | No disponible como lista cerrada; validado en FLEURS con en, de, ar, hi y 14 idiomas en la prueba de similitud de Cohere 2.0 nano |
| Licencia | Por modelo: Apache 2.0 (Qwen3-ASR, Cohere Arabic, Cohere 2.0 nano), MIT (Whisper small y large-v3-turbo); licencia global `other` con ficheros `LICENSE` y `NOTICE` por directorio |
| Formato de pesos | Binarios de contexto QNN (`encoder.bin`, `chunk00.bin`–`chunk02.bin`), comprimidos con zstd (`.zst`) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos: convierte encoders ya existentes a grafos QNN mediante Qualcomm AI Engine Direct 2.50 con backend HTP. Cada binario encapsula un unico grafo con forma fija y batch 1. Las entradas son log-mel de 30 s (`[1, 128, 3000]` en Qwen3-ASR, Whisper large-v3-turbo y Cohere; `[1, 80, 3000]` en Whisper small; `[1, 128, 3500]` en Cohere 2.0 nano) y, en algunos casos, un tensor `length` int32 con el numero de frames validos. Las salidas varian: `[1, 390, 1024]` y `[1, 390, 2048]` en Qwen3-ASR 0.6B y 1.7B, `[1, 1500, 768]` en Whisper small, `[1, 1500, 1280]` en large-v3-turbo y `[1, 438, 1024]` en Cohere 2.0 nano.

Cohere Transcribe Arabic se divide en tres grafos encadenados (`chunk00`, `chunk01`, `chunk02`) con mascaras `key_mask` y `pad_mask`, y publica la formula exacta para calcular las filas validas a partir de `length`. La variante w8a16 se ofrece solo donde el HTP no computa fp16 de forma nativa (generaciones v69 y v73 en algunos modelos). Whisper large-v3-turbo no tiene variante v69 ni v73 porque el grafo excede la memoria por grafo de esas generaciones. No se documentan datos de entrenamiento, RLHF ni innovaciones de decodificacion: el valor tecnico esta en la conversion y en las metricas de fidelidad publicadas.

## Capacidades

- Extraccion de caracteristicas de audio (embeddings de encoder) para pipelines de ASR en dispositivo, no generacion de texto por si mismo.
- Compatibilidad con cinco familias de reconocimiento: Qwen3-ASR 0.6B y 1.7B, Whisper small, Whisper large-v3-turbo, Cohere Transcribe Arabic y Cohere Transcribe 2.0 nano.
- Ejecucion en NPU Hexagon de Snapdragon 8 Gen 1, 8 Gen 2, 7 Gen 4, 8 Gen 3, 8 Elite y 8 Elite Gen 5 segun la variante.
- Precision fp16 en toda la gama 8-series y w8a16 calibrado en generaciones sin fp16 nativo.
- Entrada de audio de ventana fija de 30 s (35 s en Cohere 2.0 nano) con log-mel precalculado.
- Soporte de longitud variable mediante el tensor `length` (Qwen3-ASR y Cohere), con filas validas calculables.
- Capacidades multilingues heredadas de los modelos de origen, verificadas en FLEURS para en, de, ar, hi y 14 idiomas en Cohere 2.0 nano.
- No incluye decodificador, tokenizer, tool calling ni modo de razonamiento: esas piezas deben aportarse desde el modelo de origen.

## Casos de uso

- **Transcripcion offline en movil**: integrar el encoder Qwen3-ASR 1.7B con su decodificador en una app Android para dictado sin conexion; la ventana de 30 s y la salida `[1, 390, 2048]` encajan con el pipeline original y evitan enviar audio a la nube.
- **Asistentes de voz con latencia baja**: usar Whisper small fp16 en Snapdragon 8 Gen 1 o 8 Gen 2 para comandos de voz y notas de voz cortas, aprovechando que el encoder corre en HTP y libera CPU y GPU para el resto de la app.
- **Subtitulado en dispositivo de contenido largo**: procesar audio por ventanas de 30 s con Whisper large-v3-turbo en 8 Gen 3, 8 Elite o 8 Elite Gen 5, donde el grafo cabe en memoria NPU, y concatenar hipotesis con el decodificador de Whisper.
- **Transcripcion de arabe en produccion**: desplegar Cohere Transcribe Arabic en tres grafos encadenados sobre v73–v81 con w8a16 para aplicaciones de atencion al cliente en arabe, aceptando el incremento medido de 4.02 % a 4.20 % WER en FLEURS.
- **Pipeline multilingue de 14 idiomas**: emplear Cohere Transcribe 2.0 nano en v75, v79 o v81 para reconocimiento en 14 idiomas con ventana de 35 s, usando la similitud coseno de 0.998–0.999 como criterio de aceptacion de la conversion.
- **Evaluacion de cuantizacion en hardware real**: comparar las variantes fp16 y w8a16 del mismo encoder (por ejemplo, Qwen3-ASR 0.6B en v73) para decidir el compromiso entre memoria NPU y precision antes de fijar una build.
- **Prototipado de ASR embebido sin Python**: cargar los binarios desde un runtime QNN nativo (C/C++ o Android NNAPI) en lugar de un stack PyTorch, reduciendo el tamano de la app y el consumo energetico.

## Benchmarks y rendimiento

Los datos publicados son de fidelidad de conversion, no de calidad absoluta del ASR.

| Modelo y variante | Metrica | Resultado |
|---|---|---|
| Qwen3-ASR 0.6B fp16 | Similitud coseno vs. encoder PyTorch fp32 | 0.9994 media, 0.9885 minima |
| Qwen3-ASR 0.6B fp16 | Delta WER/CER en FLEURS (en, de, ar, hi; 240 clips) | -0.37 a +0.39 puntos por idioma |
| Qwen3-ASR 0.6B w8a16 | Delta WER/CER en FLEURS | -0.46 a +0.92 puntos |
| Qwen3-ASR 1.7B fp16 | Delta WER/CER en FLEURS (240 clips) | -0.27 a +0.33 puntos; 58/60 clips en ingles identicos |
| Whisper small fp16 | Delta WER en FLEURS (en, de; 120 clips) | +0.07 a +0.38 puntos |
| Whisper small w8a16 | Delta WER en FLEURS | +0.30 a +0.36 puntos |
| Whisper large-v3-turbo fp16 | Delta WER en FLEURS (en, de; 120 clips) | -0.14 a +0.00 puntos; 58/60 y 57/60 identicos |
| Cohere Transcribe Arabic w8a16 | WER absoluto en FLEURS arabe (60 clips) | 4.20 % frente a 4.02 % del encoder sin convertir |
| Cohere Transcribe 2.0 nano fp16 | Similitud coseno vs. fp32 (33 clips, 14 idiomas) | 0.998 (v69, v73, v75) y 0.999 (v79, v81) |
| Cohere Transcribe 2.0 nano v75 fp16 | WER en FLEURS (150 en_us + 150 de_de) | 4.20 % / 3.75 %, identico al fp32; 296/300 transcripciones iguales |

No se publican cifras de latencia, throughput ni consumo energetico por arquitectura Hexagon.

## Requisitos de hardware

- NPU Hexagon obligatoria: Snapdragon 8 Gen 1 (v69), 8 Gen 2 y 7 Gen 4 (v73), 8 Gen 3 (v75), 8 Elite (v79), 8 Elite Gen 5 (v81).
- No se ejecuta en GPU de escritorio ni en CPU convencional: los binarios son grafos QNN HTP especificos de Hexagon.
- Memoria NPU: Whisper large-v3-turbo no cabe en un grafo de v69 ni v73, por lo que solo hay variantes v75, v79 y v81.
- Precision: fp16 en toda la gama 8-series; w8a16 en generaciones sin fp16 nativo (v69, v73) para los modelos que lo ofrecen.
- Despliegue mediante runtime QNN (Qualcomm AI Engine Direct 2.50) o a traves de Android NNAPI; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: repo de 37,8 GB; descomprimir los `.zst` antes de cargar los binarios.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-ASR 0.6B (encoder en este repo) | 0.6B en el modelo completo | 30 s | Apache 2.0 | HF, binarios QNN v69–v81 (fp16 y w8a16 en v73) |
| Qwen3-ASR 1.7B (encoder en este repo) | 1.7B en el modelo completo | 30 s | Apache 2.0 | HF, binarios QNN v69–v81 fp16 |
| Whisper small (encoder en este repo) | ~244M en el modelo completo | 30 s | MIT | HF, binarios QNN v69–v81 (fp16 y w8a16 en v73) |
| Whisper large-v3-turbo (encoder en este repo) | ~809M en el modelo completo | 30 s | MIT | HF, solo v75, v79 y v81 fp16 |
| Cohere Transcribe Arabic (encoder en este repo) | No disponible | 30 s | Apache 2.0 | HF, v73–v81 w8a16 en tres grafos |
| Cohere Transcribe 2.0 nano (encoder en este repo) | No disponible | 35 s | Apache 2.0 | HF, v69–v81 fp16 |

La comparativa relevante no es frente a otros modelos de ASR, sino frente a ejecutar los mismos encoders en PyTorch fp32: los deltas de WER publicados sitúan la perdida por conversion entre -0.46 y +0.92 puntos segun modelo y variante.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el decodificador y el tokenizer del modelo de origen no produce transcripciones.
- Ventana de audio fija (30 s o 35 s); audios mas largos requieren segmentacion y concatenacion externas.
- Solo funciona en NPU Hexagon de las generaciones listadas; no hay ruta CPU, GPU ni otros SoC.
- La cuantizacion w8a16 introduce degradacion medible: hasta +0.92 puntos de WER/CER en Qwen3-ASR 0.6B y 4.20 % frente a 4.02 % en Cohere Arabic.
- Whisper large-v3-turbo carece de variantes para v69 y v73 por limites de memoria NPU.
- Licencias heterogeneas por directorio (Apache 2.0, MIT) bajo una licencia global `other`: revisar `LICENSE` y `NOTICE` de cada modelo antes de uso comercial.
- Los ficheros de mas de 1 MB estan comprimidos con zstd; cargarlos sin descomprimir provoca fallo.
- La model card no documenta sesgos, riesgos de alucinacion del decodificador ni cobertura completa de idiomas; la validacion se limita a FLEURS en, de, ar, hi y 14 idiomas en un unico modelo.
- Sin datos publicados de latencia, consumo o rendimiento en produccion por generacion de Hexagon.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/voxor-ai/qnn-encoders
- Enlace de licencia indicado en la model card: https://huggingface.co/coffeecatai/qnn-encoders/tree/main
- Qwen3-ASR 0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Qwen3-ASR 1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Whisper (OpenAI): https://github.com/openai/whisper
- Cohere Transcribe Arabic: https://huggingface.co/CohereLabs/cohere-transcribe-arabic-07-2026
- Cohere Transcribe 2.0 nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
