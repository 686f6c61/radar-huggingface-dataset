# tom-moroney/cohere-transcribe-2.0-onnx

## Resumen

Cohere Transcribe 2.0 es un modelo de reconocimiento automático del habla (ASR) desarrollado por Cohere Labs, distribuido originalmente en formato nativo para transformers. Esta ficha documenta la conversión no oficial a ONNX publicada por el usuario tom-moroney, pensada para su integración en la herramienta AutoSubs (generación automática de subtítulos) mediante el runtime sherpa-onnx.

La conversión mantiene la arquitectura original del modelo base: un encoder de aproximadamente 2.000 millones de parámetros y un decoder autorregresivo de 8 capas con atención cruzada, con un vocabulario de 16.384 tokens y soporte para 14 idiomas. El encoder se cuantiza a int8 mediante `MatMulNBits` (block size 32, simétrico), mientras que el decoder se mantiene en fp32 para preservar el rendimiento en CPU.

Su relevancia radica en que permite ejecutar un modelo ASR multilingüe de gran tamaño en entornos sin GPU, con una fidelidad de transcripción que, según el autor, coincide exactamente con la exportación fp32 en las 28 muestras de FLEURS evaluadas. Es una opción práctica para pipelines de subtitulado y transcripción que necesitan despliegue ligero y determinista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (encoder ~2B parámetros, decoder de 8 capas con self-attention y cross-attention) |
| Parametros totales | no disponible (el encoder se describe como de 2B; el total no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de entrada variable, `mel [1, 128, T]`) |
| Tipos de cuantizacion | Encoder int8 (MatMulNBits, block size 32, simétrico); decoder fp32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`cohere-encoder.int8.onnx` + `.onnx.data`, `cohere-decoder.onnx` + `.onnx.data`, `tokens.txt`) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR encoder-decoder de tipo transformer. El encoder procesa características mel de 128 bins (audio a 16 kHz, pre-énfasis 0.97, STFT centrada de 512 puntos, ventana Hann de 400 muestras, hop 160, normalización por bin tras `ln(x + 2^-24)`) y produce claves/valores de atención cruzada con forma `[8, 1, T', 1024]`. El decoder, de 8 capas, es autorregresivo y mantiene una caché de self-attention de forma `[8, 1, 4, 1024, 128]`, además de la caché de atención cruzada y un desplazamiento (`offset`) para el enmascaramiento posicional.

El prompt de decodificación sigue el formato `▁ <|startofcontext|> <|startoftranscript|> <|pnc|> <|verbatim|> <|lang|>`, con la posibilidad de usar `<|unklang|>` para detección automática del idioma. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta conversión no los detalla. La innovación técnica principal de esta variante es la cuantización weight-only por bloques del encoder, que evita la rotura observada con la cuantización dinámica int8 por canal de ONNX Runtime en algunos clips, manteniendo la salida cercana a fp32.

## Capacidades

- Transcripción de voz a texto en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino).
- Detección automática del idioma mediante el token `<|unklang|>`.
- Control de puntuación y mayúsculas mediante el token `<|pnc|>`.
- Modo verbatim (transcripción literal) mediante el token `<|verbatim|>`.
- Procesamiento de audio a 16 kHz con extracción de características compatible con `CohereAsrFeatureExtractor` de transformers (con dither desactivado).
- Generación de subtítulos con marcas de tiempo, orientada a la herramienta AutoSubs.
- No se menciona soporte de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Generación automática de subtítulos para vídeo: el modelo se integra en AutoSubs para producir archivos de subtítulos sincronizados, aprovechando el decoder autorregresivo y el vocabulario de 16.384 tokens para una salida limpia y puntuada.
- Transcripción multilingüe en servidores sin GPU: al ejecutarse en ONNX Runtime sobre CPU con el encoder en int8, permite procesar audio en entornos con recursos limitados.
- Archivado y búsqueda de contenido audiovisual: la transcripción verbatim facilita la indexación de grabaciones en 14 idiomas para motores de búsqueda internos.
- Subtitulado de reuniones y webinars: la detección automática de idioma (`<|unklang|>`) permite manejar sesiones con participantes de distintos idiomas sin configuración previa.
- Localización de contenido educativo: la transcripción en múltiples idiomas sirve como base para traducción posterior y generación de materiales accesibles.
- Pipelines de accesibilidad en tiempo casi real: la ejecución en CPU con ONNX Runtime permite desplegar subtitulado en dispositivos de borde o servidores modestos, aunque la latencia exacta no está documentada.
- Procesamiento por lotes de archivos de audio: la exportación ONNX facilita la integración en flujos automatizados (por ejemplo, scripts de Python con ONNX Runtime) para transcribir grandes volúmenes de grabaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una comparación cualitativa: en 28 clips de FLEURS que cubren los 14 idiomas, la salida con estos grafos ONNX (ONNX Runtime 1.24.2, CPU) es idéntica al texto de la exportación ONNX fp32; en los 4 clips con referencias fp32 de transformers, las únicas diferencias son espacios en blanco circundantes y una coma en japonés. También se indica que un decoder int8 producía el mismo texto pero era aproximadamente 1,6 veces más lento en CPU, motivo por el que se mantuvo en fp32.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 3,8 GB, lo que da una orientación del espacio en disco necesario.
- GPU recomendadas: no especificadas; el autor valida la ejecución en CPU con ONNX Runtime 1.24.2.
- Compatibilidad con GPU de consumo: no confirmada; el diseño está orientado a CPU.
- Opciones de despliegue: ONNX Runtime (versión validada 1.24.2), sherpa-onnx (diseño de tensores compatible) y AutoSubs.
- Latencia y throughput: no disponibles; solo se documenta que el decoder int8 era unas 1,6 veces más lento que fp32 en CPU.
- Nota de despliegue: cada archivo `.onnx.data` debe permanecer junto a su `.onnx` correspondiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 (ONNX, esta ficha) | encoder ~2B + decoder 8 capas | no disponible | 14 | Apache 2.0 | ONNX (int8/fp32) |
| Cohere Transcribe 2.0 (original) | mismo modelo base | no disponible | 14 | Apache 2.0 | transformers |
| Whisper large-v3 | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha ni respaldada por Cohere; el soporte y la garantía de comportamiento recaen en el autor de la conversión.
- Solo se ha validado la fidelidad en 28 clips de FLEURS y 4 referencias fp32 de transformers; el conjunto de evaluación es reducido.
- El decoder se mantiene en fp32, lo que limita la reducción de tamaño y puede afectar al rendimiento en entornos muy restringidos.
- La cuantización int8 del encoder con cuantización dinámica por canal de ONNX Runtime provocó fallos en algunos clips, según el autor; no se recomienda ese esquema alternativo.
- No se documentan sesgos, tasas de alucinación ni comportamiento en audio con ruido, acentos o dominios específicos.
- La longitud máxima de audio y el contexto efectivo no están especificados.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de las dependencias (sherpa-onnx, AutoSubs) antes de un uso comercial.
- El rendimiento depende de la versión de ONNX Runtime; la validación se hizo con la 1.24.2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tom-moroney/cohere-transcribe-2.0-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- AutoSubs: https://github.com/tmoroney/auto-subs
