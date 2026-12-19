# tom-moroney/cohere-transcribe-2.0-nano-onnx

## Resumen

`tom-moroney/cohere-transcribe-2.0-nano-onnx` es una exportación no oficial a ONNX del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0-nano`, realizada por un tercero (tom-moroney) para integrarlo en la herramienta AutoSubs. El modelo es un sistema encoder-decoder de tipo transformer para transcripción de audio, con encoder cuantizado a int8 mediante `MatMulNBits` y decoder en fp32, pensado para ejecutarse en ONNX Runtime con pesos embebidos en el propio grafo (sin ficheros `.onnx.data` externos).

El interés práctico radica en que permite ejecutar un modelo de transcripción multilingüe (14 idiomas) en CPU y en macOS vía el execution provider CoreML, con un sobrecoste de precisión mínimo: 0,24 % CER frente a las transcripciones fp32 de transformers en 28 clips de FLEURS. Incluye un vocabulario de 16 384 tokens y un esquema de prompt con etiquetas especiales para controlar puntuación, transcripción literal y detección automática de idioma.

No es un modelo original de Cohere ni está avalado por la compañía: se trata de una conversión de terceros con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Cohere Transcribe), exportado a ONNX |
| Parametros totales | no disponible (el encoder se describe como "2B encoder" en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Encoder int8 con `MatMulNBits` (block size 32, simetrico, weight-only); decoder fp32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos autocontenidos, sin `.onnx.data`); incluye `tokens.txt` con vocabulario de 16 384 tokens |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder-decoder para ASR. La exportación ONNX divide la inferencia en dos grafos: `cohere-encoder.int8.onnx`, que recibe características mel de forma `[1, 128, T]` y produce K/V de cross-attention con forma `[4, 1, T', 1024]`, y `cohere-decoder.onnx` en fp32, que recibe tokens, caché de self-attention `[4, 1, 4, 1024, 128]`, K/V de cross-attention y un `offset`, y devuelve logits y la caché actualizada. El encoder lleva metadatos `model_type=cohere-transcribe-2.0-nano` y el vocabulario de 16 384 tokens se distribuye en `tokens.txt`.

La extracción de características replica `CohereAsrFeatureExtractor` de transformers con dither desactivado: audio a 16 kHz, pre-énfasis de 0,97, STFT centrada de 512 puntos con ventana Hann de 400 muestras y hop de 160, 128 bins mel Slaney, `ln(x + 2^-24)` y normalización por bin. El prompt de entrada sigue el formato `▁ <|startofcontext|> <|startoftranscript|> <|pnc|> <|verbatim|> <|lang|>`, con `<|unklang|>` para detección automática de idioma. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

La cuantización se aplicó solo a los MatMul del encoder (8 bits, bloque de 32, simétrico) porque la cuantización dinámica per-channel de ONNX Runtime rompía el encoder en algunos clips. El decoder se mantuvo en fp32: una versión int8 producía el mismo texto pero era aproximadamente 1,6 veces más lenta en CPU.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) con pipeline `automatic-speech-recognition`.
- Soporte multilingüe en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Deteccion automatica de idioma mediante la etiqueta `<|unklang|>`.
- Control de puntuacion mediante la etiqueta `<|pnc|>` y de transcripcion literal mediante `<|verbatim|>`.
- Entrada de audio a 16 kHz con extraccion de caracteristicas mel integrada en el flujo ONNX.
- Ejecucion en ONNX Runtime en CPU y con el execution provider CoreML en macOS (los grafos son autocontenidos, sin datos externos).
- No dispone de tool calling, capacidades de agente, vision, audio generativo ni modo de razonamiento extendido: es exclusivamente un modelo ASR.

## Casos de uso

- Subtitulado automatico de video: AutoSubs utiliza estos grafos para transcribir pistas de audio y generar subtitulos en los 14 idiomas soportados, con la ventaja de ejecutarse en CPU y en macOS sin GPU dedicada.
- Transcripcion de reuniones y notas de voz en espanol: el modelo acepta audio a 16 kHz y produce transcripcion literal o con puntuacion segun se configure con `<|verbatim|>` y `<|pnc|>`, adecuado para actas y resumenes posteriores.
- Procesamiento por lotes en servidores sin GPU: al estar en ONNX con encoder int8 y decoder fp32, puede desplegarse en ONNX Runtime sobre CPU para transcribir archivos de audio en pipelines de backoffice.
- Aplicaciones de escritorio en macOS: los grafos embebidos evitan el fallo de carga de pesos externos con el execution provider CoreML, lo que permite integrar la transcripcion en apps nativas de macOS.
- Analisis de contenido multimedia multilingue: la deteccion automatica de idioma con `<|unklang|>` permite clasificar y transcribir contenido en cualquiera de los 14 idiomas sin configurar el idioma manualmente.
- Accesibilidad y busqueda de audio: transcripcion de podcasts, conferencias o archivos de archivo para indexar y buscar por texto, con un coste de precision bajo (0,24 % CER frente a fp32 en la evaluacion del autor).
- Prototipado rapido de pipelines ASR: la exportacion ONNX con `tokens.txt` y prompt documentado facilita integrar el modelo en entornos no basados en PyTorch (por ejemplo, sherpa-onnx o aplicaciones C++/Rust con ONNX Runtime).

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| CER medio en 28 clips de FLEURS (14 idiomas), grafos ONNX int8/fp32 vs. transformers fp32 | 0,24 % |
| CER medio en los mismos 28 clips, exportacion ONNX todo fp32 vs. transformers fp32 | 0,22 % |
| Velocidad del decoder int8 frente a fp32 en CPU | aproximadamente 1,6 veces mas lento (mismo texto) |

No se han publicado resultados de benchmarks estandar (WER en LibriSpeech, Common Voice, MMLU u otros) en la informacion disponible. Los datos anteriores son la unica evaluacion reportada por el autor de la exportacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 1,6 GB, por lo que la huella en memoria ronda ese orden de magnitud (encoder int8 y decoder fp32) mas las cachés de atencion.
- GPU recomendadas: no disponible; la evaluacion reportada se hizo en CPU con ONNX Runtime 1.24.2.
- GPU de consumo: no hay datos especificos; al ser un modelo ONNX de ~1,6 GB en disco con encoder int8, es plausible su ejecucion en GPUs de consumo, aunque el autor no lo documenta.
- Opciones de despliegue: ONNX Runtime (CPU y CoreML en macOS), sherpa-onnx (los grafos siguen su layout de tensores para Cohere Transcribe) y AutoSubs como integracion de referencia.
- Latencia y throughput: no disponible; solo se menciona que el decoder int8 era aproximadamente 1,6 veces mas lento que fp32 en CPU, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `tom-moroney/cohere-transcribe-2.0-nano-onnx` (esta ficha) | no disponible (encoder descrito como 2B) | no disponible | 14 | Apache 2.0 | ONNX (encoder int8, decoder fp32) |
| `CohereLabs/cohere-transcribe-2.0-nano` (modelo base) | no disponible | no disponible | 14 | Apache 2.0 | no disponible en la informacion proporcionada |
| Whisper (variantes de OpenAI) | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas; la unica referencia directa es el modelo base `CohereLabs/cohere-transcribe-2.0-nano`, del que esta exportacion difiere en formato (ONNX) y cuantizacion (encoder int8), con 0,24 % CER de diferencia frente a la salida fp32 de transformers.

## Limitaciones y advertencias

- Exportacion no oficial: no esta hecha ni avalada por Cohere; conviene validar el comportamiento en el caso de uso concreto antes de llevarla a produccion.
- La evaluacion de precision se limita a 28 clips de FLEURS (dos por idioma); no hay datos de WER/CER en dominios ruidosos, acentos o audio de baja calidad.
- La cuantizacion int8 del encoder introduce pequenas diferencias, principalmente en puntuacion, segun el autor; la cuantizacion dinamica per-channel de ONNX Runtime rompia el encoder en algunos clips, por lo que no debe sustituirse el esquema `MatMulNBits` sin validar.
- El decoder int8 es aproximadamente 1,6 veces mas lento en CPU que el fp32, por lo que no se recomienda cuantizarlo en ese entorno.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas; como todo modelo ASR, puede producir transcripciones plausibles pero incorrectas en audio ambiguo o con ruido.
- La longitud maxima de audio y el contexto efectivo no estan documentados.
- Licencia Apache 2.0: permite uso comercial, pero al ser una conversion de terceros conviene revisar tambien las condiciones del modelo base.
- No soporta tool calling, agentes, vision ni otras capacidades fuera de ASR.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tom-moroney/cohere-transcribe-2.0-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- AutoSubs (proyecto del autor de la conversion): https://github.com/tmoroney/auto-subs
- sherpa-onnx (layout de tensores y scripts de exportacion referenciados): no disponible como enlace en la informacion proporcionada
- ONNX Runtime: no disponible como enlace en la informacion proporcionada
