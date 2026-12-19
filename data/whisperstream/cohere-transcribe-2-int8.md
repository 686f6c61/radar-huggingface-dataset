# whisperstream/cohere-transcribe-2-int8

## Resumen

Whisperstream/cohere-transcribe-2-int8 es una exportación a ONNX Runtime con cuantización INT8 del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0. Lo publica el usuario whisperstream para su aplicación de dictado Whisperstream, y está diseñado específicamente para ejecutarse en CPU mediante ONNX Runtime, sin necesidad de GPU. La cuantización se aplica a los pesos MatMul en bloques de 32 con su propia escala (operador `MatMulNBits`), lo que permite reducir el tamaño del modelo manteniendo una precisión prácticamente idéntica a la versión FP32.

El modelo cubre 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 6,2 GB e incluye grafos separados para preprocesado, encoder, decoder y cabezas de alineamiento temporal de palabras. La versión recomendada es la actualización de diciembre de 2026, que corrige pérdidas de precisión detectadas en la versión original en algunos idiomas y en grabaciones con silencio.

Su relevancia radica en que permite desplegar un modelo ASR de alta calidad en entornos sin GPU, como aplicaciones de escritorio o servidores con CPU, con una degradación mínima frente a la versión de precisión completa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (exportación ONNX del modelo Cohere Transcribe 2.0) con cabezas de alineamiento CTC y de límites de palabra |
| Parámetros totales | No disponible (el encoder pesa unos 2,92 GB en INT8 y el decoder unos 218 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 en bloques de 32 con escala propia (`MatMulNBits`); cabezas de alineamiento en FP32 |
| Idiomas soportados | Árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder, decoder, preprocessor y alignment_head); tokens en `tokens.txt` y vocabulario CTC en JSON |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder de tipo transformer orientada a reconocimiento automático del habla. La exportación ONNX divide la inferencia en cuatro grafos: `preprocessor.onnx` convierte forma de onda mono a 16 kHz en características log-mel de 128 bandas; `encoder.int8.onnx` produce las claves y valores de atención cruzada apilados (`cross_k`, `cross_v`) junto con una máscara aditiva `cross_bias`, además de los estados CTC y de límites de palabra; `decoder.int8.onnx` ejecuta un paso de decodificación con caché KV de autoatención explícita; y `alignment_head.onnx` (en FP32) calcula las probabilidades logarítmicas del cabezal CTC sobre tramas de 80 ms y las puntuaciones log-sigmoid de inicio y fin de palabra sobre tramas de 10 ms.

La decodificación se realiza de forma voraz con el prompt `▁ <|startofcontext|> <|startoftranscript|> <|pnc|>`, seguido de `<|clean|>` o `<|verbatim|>`, la etiqueta de idioma correspondiente (por ejemplo `<|en|>`) y se detiene al alcanzar `<|endoftext|>`. Los tiempos de palabra se obtienen forzando la alineación de las etiquetas CTC del transcript sobre las tramas de 80 ms y refinando después los límites a 10 ms con las puntuaciones de frontera, siguiendo el método `CohereAsrV2Processor.align_word_timestamps` de transformers.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base Cohere Transcribe 2.0. La cuantización se realizó sobre la revisión `48365bd792a8542f8a833ee468c261106a9dc80d` del modelo original, y la versión recomendada (diciembre de 2026, commit `10604d257fa2731826759a8365f5acc8b0ff51bf`) sustituye a la original (`aa113664fbaacb8cd1f6e8441e1de5886d9882f2`), que podía perder precisión en algunos idiomas y en grabaciones con silencio.

## Capacidades

- Reconocimiento automático del habla en 14 idiomas con soporte de puntuación y capitalización (modo `<|pnc|>`).
- Dos modos de transcripción: `<|clean|>` (texto limpio) y `<|verbatim|>` (transcripción literal).
- Alineamiento temporal a nivel de palabra con resolución de 10 ms mediante cabezas CTC y de límites de palabra.
- Ejecución en CPU con ONNX Runtime, incluyendo CPUs antiguas sin VNNI (verificado con el emulador SDE de Intel en 152 clips con texto idéntico).
- Procesamiento de audio de 16 kHz mono con preprocesador log-mel integrado.
- Inferencia con caché KV explícita para decodificación incremental.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Aplicaciones de dictado en escritorio: el modelo está pensado para Whisperstream y se ejecuta en CPU con ONNX Runtime, lo que permite integrarlo en aplicaciones nativas sin depender de GPU ni de servicios en la nube.
- Transcripción de reuniones y notas de voz: con alineamiento de palabras a 10 ms, se pueden generar subtítulos sincronizados o resaltar el texto a medida que se reproduce el audio.
- Subtitulado y transcripción de contenido audiovisual: el soporte de 14 idiomas y los modos clean/verbatim permiten generar transcripciones limpias o literales según el uso.
- Servidores de transcripción autoalojados: al ser un modelo Apache 2.0 exportado a ONNX, se puede desplegar en infraestructura propia con CPU y ONNX Runtime, sin coste de licencia.
- Procesamiento por lotes de archivos de audio: la inferencia por pasos con caché KV y el preprocesador integrado facilitan pipelines de transcripción masiva en entornos con recursos limitados.
- Aplicaciones de accesibilidad: transcripción en tiempo real o diferida de audio para personas con discapacidad auditiva, ejecutable localmente en equipos sin GPU.
- Investigación en ASR multilingüe: el modelo cubre idiomas como árabe, griego, vietnamita o coreano, útiles para estudios comparativos o evaluación de cuantización.

## Benchmarks y rendimiento

Los datos publicados corresponden a tasas de error (%) en FLEURS (60 clips por idioma) y en conjuntos en inglés del Open ASR Leaderboard (60 clips cada uno), comparando la versión de precisión completa (FP32 ONNX) con esta versión INT8. Menor es mejor. En chino, japonés y coreano se usa tasa de error de caracteres; en el resto, tasa de error de palabras.

| Idioma (FLEURS) | Precisión completa | Este modelo | Precisión completa con ruido | Este modelo con ruido |
|---|---:|---:|---:|---:|
| Árabe | 13,2 | 13,0 | 12,7 | 12,7 |
| Chino | 4,6 | 4,6 | 5,6 | 5,6 |
| Neerlandés | 5,0 | 5,0 | 3,4 | 3,4 |
| Inglés | 3,9 | 3,9 | 2,6 | 2,6 |
| Francés | 6,5 | 6,5 | 6,4 | 6,4 |
| Alemán | 2,3 | 2,3 | 3,8 | 3,8 |
| Griego | 6,0 | 6,0 | 5,7 | 5,7 |
| Italiano | 3,2 | 3,2 | 2,7 | 2,7 |
| Japonés | 2,8 | 2,8 | 3,4 | 3,6 |
| Coreano | 1,7 | 1,7 | 1,1 | 1,1 |
| Polaco | 4,2 | 4,2 | 4,7 | 4,7 |
| Portugués | 3,9 | 3,9 | 3,4 | 3,4 |
| Español | 3,2 | 3,7 | 2,7 | 2,7 |
| Vietnamita | 4,0 | 4,0 | 4,9 | 4,6 |

| Conjunto en inglés | Precisión completa | Este modelo |
|---|---:|---:|
| LibriSpeech clean | 1,8 | 1,8 |
| LibriSpeech other | 3,0 | 3,0 |
| AMI | 9,3 | 9,3 |
| Earnings22 | 9,7 | 9,9 |
| VoxPopuli | 7,3 | 7,3 |

En 1.129 de los 1.140 clips de ambas tablas, el texto normalizado es idéntico al de precisión completa. Las columnas con ruido añaden 2 segundos de silencio antes y después del habla en 25 clips por idioma, simulando un dictado con pausas. El texto se normalizó con `whisper-normalizer` antes de puntuar y se usó el prompt `<|clean|>`. El autor advierte de que estas muestras son pequeñas y no son comparables con puntuaciones publicadas de leaderboards.

## Requisitos de hardware

- VRAM estimada: el modelo está pensado para CPU; en GPU, el encoder INT8 ocupa unos 2,92 GB y el decoder unos 218 MB, por lo que la memoria necesaria ronda los 3,5-4 GB en FP32 de activaciones y overhead.
- GPU recomendadas: no se especifican; al ser una exportación ONNX Runtime, puede ejecutarse en CPU o en GPU con el proveedor de ejecución correspondiente (CUDA, DirectML, etc.).
- Cabe en GPU de consumo: sí, por tamaño (por debajo de 4 GB de pesos), aunque no se documenta rendimiento en GPU.
- Opciones de despliegue: ONNX Runtime (principal), con soporte de CPUs antiguas sin VNNI verificado mediante el emulador SDE de Intel.
- Latencia y throughput: no disponibles. El autor solo indica que se ejecuta en CPU con ONNX Runtime y que la salida es idéntica en CPUs sin VNNI en los clips probados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisperstream/cohere-transcribe-2-int8 | No disponible (repo 6,2 GB) | No disponible | FLEURS inglés WER 3,9; LibriSpeech clean 1,8 | Apache 2.0 | Hugging Face, ONNX |
| CohereLabs/cohere-transcribe-2.0 | No disponible | No disponible | Igual o ligeramente superior (FP32) | Apache 2.0 | Hugging Face |
| Whisper (OpenAI) | 39M-1,55B según variante | 30 s de audio | Depende de la variante | MIT | Hugging Face, múltiples formatos |
| Otros modelos ASR multilingües | No disponible | No disponible | No disponible | Variable | Variable |

La comparación detallada con alternativas concretas no está disponible en la información proporcionada. La diferencia principal de esta exportación frente al modelo base es el formato ONNX INT8 y la orientación a CPU.

## Limitaciones y advertencias

- La cuantización introduce pequeñas diferencias: en español la tasa de error pasa de 3,2 a 3,7 en FLEURS, y en Earnings22 de 9,7 a 9,9; en japonés y vietnamita con ruido también hay ligeras variaciones.
- La versión original (commit `aa113664...`) podía perder precisión en algunos idiomas y en grabaciones con silencio; se recomienda usar la actualización de diciembre de 2026.
- Los benchmarks publicados usan muestras pequeñas (60 clips por idioma) y no son comparables con puntuaciones oficiales de leaderboards.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto o idioma más allá de los 14 idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero se deben conservar los avisos de licencia y el archivo LICENSE.
- No hay información sobre latencia, throughput ni requisitos mínimos de CPU, por lo que el rendimiento en producción debe medirse en el hardware objetivo.
- El modelo está orientado a transcripción; no se documentan capacidades de diálogo, agentes ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/whisperstream/cohere-transcribe-2-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Open ASR Leaderboard: https://huggingface.co/datasets/hf-audio/open-asr-leaderboard
