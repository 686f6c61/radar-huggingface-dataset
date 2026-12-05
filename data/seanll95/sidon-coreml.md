# seanll95/sidon-coreml

## Resumen

Sidon es un modelo de restauración de voz (speech restoration/enhancement) desarrollado originalmente por el laboratorio sarulab-speech, cuyo objetivo es limpiar grabaciones de voz degradadas por ruido, compresión con pérdida o apantallamiento (muffling), devolviendo audio de mayor calidad sin alterar la duración. Esta ficha trata de `seanll95/sidon-coreml`, una conversión a Core ML del modelo base `sarulab-speech/sidon-v0.1`, publicada por el usuario seanll95 y utilizada en la práctica por Excerpt, un reproductor de audiolibros para iOS que mejora la narración directamente en el dispositivo.

La relevancia de esta conversión es de ingeniería: reconstruye el grafo del modelo para que compile y ejecute en el Neural Engine (ANE) del iPhone, algo que el modelo original en PyTorch no permite directamente. Convierte audio de entrada a 16 kHz en salida a 48 kHz, preservando la duración, y ofrece cuatro variantes (raíz, `v2/`, `v3/` y `v4/`) con distintas fine-tunes orientadas a corregir artefactos de vibrato (warble), coherencia de fase y ruido de siseo.

El repositorio ocupa 2,3 GB y contiene pesos en formato `.mlpackage` (fp16), junto con un binario de constantes para el front-end de extracción de características. La licencia es MIT, lo que facilita su uso comercial, aunque el modelo está pensado específicamente para despliegue en Apple Silicon (iPhone/iPad) y no para servidores con GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo conformer + decoder DAC (reconstruido en Python); conversión Core ML para Neural Engine |
| Parametros totales | no disponible (tamaño de pesos: encoder 468 MB fp16, decoder 101 MB fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 300 frames de encoder (6 s por llamada); decoder 68 frames por llamada con solape de 12 frames |
| Tipos de cuantizacion | fp16 (pesos y activaciones en Core ML); front-end en float32 |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | `.mlpackage` (Core ML, sin compilar), `sidon_fbank.bin` (constantes float32) |

## Arquitectura y entrenamiento

El modelo base es un sistema de restauración de voz compuesto por un encoder tipo conformer que procesa características fbank apiladas de 160 dimensiones y un decoder DAC (Descript Audio Codec) que reconstruye la forma de onda a 48 kHz. En esta conversión, el extractor de características original (`SeamlessM4TFeatureExtractor` de `facebook/w2v-bert-2.0`) se ha sacado del grafo: el encoder recibe directamente las features y `sidon_fbank.bin` contiene la ventana Povey de 400 taps y los 257 × 80 filtros mel exactos para calcularlas de forma nativa. El encoder se limita a 300 frames (6 s) por llamada porque el compilador del Neural Engine falla a 600 frames por falta de memoria al expandir las tablas de posición relativa; a 300 frames compila y ejecuta el 99,3 % en el ANE. El decoder se reconstruyó en Python desde la configuración del repositorio y sus convoluciones transpuestas se reescribieron como forma sub-pixel (dos convoluciones intercaladas), exacta porque cada capa tiene `kernel == 2 * stride`.

Las variantes `v2/`, `v3/` y `v4/` incorporan fine-tunes: `v2/` se entrenó sobre narración de audiolibros comprimida con cadenas reales de códec (MP3, AAC, HE-AAC, Opus, Vorbis, de una a tres generaciones) para eliminar el vibrato que el modelo original añade en algunas vocales; `v3/` ataca la causa de ese vibrato con coherencia de fase; `v4/` reentrena la receta de `v3/` sobre audiolibros xHE-AAC con penalizaciones por siseo y clics añadidos. No se detalla el número de tokens de entrenamiento ni la composición completa del dataset en la información disponible.

## Capacidades

- Restauración y mejora de voz: elimina ruido, apantallamiento y artefactos de compresión, con entrada a 16 kHz y salida a 48 kHz preservando la duración.
- Procesamiento de audio por ventanas con solape: el encoder opera en bloques de 6 s y el decoder en bloques de 68 frames con halo de 12 frames, reconstruyendo llamadas largas con precisión de 120 dB.
- Ejecución en el Neural Engine del iPhone: 99,3 % de las operaciones del encoder en ANE (99,4 % en `v2/`), con `MLComputeUnits.cpuAndNeuralEngine`.
- Funcionamiento en segundo plano: al no depender de la GPU (inaccesible en apps en background de iOS), mantiene 11,2x tiempo real en caliente frente a 4,8x en CPU sola.
- Variantes especializadas: `v2/` reduce el vibrato en vocales (del 20,3 % al 9,3 % de vocales por encima del umbral), `v3/` mejora la coherencia de fase y `v4/` reduce siseo y clics.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo textual, al ser un modelo de audio.

## Casos de uso

- Reproductores de audiolibros en iOS: Excerpt usa esta conversión para limpiar la narración de ruido y apantallamiento en el dispositivo; la ventana de 6 s del encoder y el procesamiento por ventanas con solape permiten tratar capítulos completos sin subir audio a la nube.
- Restauración de grabaciones de voz antiguas o comprimidas: las fine-tunes `v2/` a `v4/` están entrenadas sobre cadenas reales de códec (MP3, AAC, HE-AAC, Opus, Vorbis, xHE-AAC), por lo que son adecuadas para recuperar podcasts y archivos históricos degradados.
- Preprocesado de audio para ASR: al mejorar la relación señal-ruido y eliminar apantallamiento, puede colocarse antes de un sistema de reconocimiento de voz en pipelines móviles, con salida a 48 kHz.
- Transcripción y subtitulado en dispositivos Apple: integrado en apps de notas o accesibilidad, aprovecha el ANE para procesar audio en tiempo real sin consumir batería de GPU.
- Limpieza de audio para vídeo doméstico: grabaciones de móvil con ruido de fondo pueden restaurarse localmente antes de montaje, manteniendo la duración exacta para sincronizar con la pista de vídeo.
- Aplicaciones de accesibilidad auditiva: mejora de inteligibilidad de voces en entornos ruidosos, ejecutándose en el propio dispositivo para preservar la privacidad del audio del usuario.

## Benchmarks y rendimiento

Los datos disponibles comparan variantes del modelo y su ejecución en ANE frente a GPU/CPU, no benchmarks estándar de NLP:

| Metrica | Upstream | v2 |
|---|---|---|
| NISQA quality score | 4,74 | 4,77 |
| Vocales por encima del umbral de vibrato | 20,3 % | 9,3 % |
| Movimiento tonal frente al original (1,0 = igual de vivo) | 0,99 | 0,95 |

| Metrica de ejecución | Valor |
|---|---|
| Encoder en Neural Engine (raíz) | 99,3 % |
| Encoder en Neural Engine (v2) | 99,4 % |
| Velocidad en iPhone en caliente | 11,2x tiempo real |
| Velocidad en CPU sola | 4,8x tiempo real |
| Pérdida de SNR en ANE frente a GPU | 1,7 dB (52 dB por debajo de 16 kHz; dentro de 0,4 dB en banda de voz) |

En pruebas de escucha ciega, las renderizaciones en PyTorch, GPU, GPU + ANE y solo ANE no se distinguieron entre sí. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en el Neural Engine y CPU de dispositivos Apple, no en GPU de escritorio.
- GPU recomendadas: no aplica para esta conversión; el modelo base en PyTorch podría ejecutarse en GPU, pero la conversión está orientada a Apple Silicon.
- Cabe en dispositivos de consumo: sí, en iPhone/iPad con Neural Engine; los `.mlpackage` ocupan 468 MB (encoder) y 101 MB (decoder) en fp16.
- Opciones de despliegue: Core ML con `MLComputeUnits.cpuAndNeuralEngine`; compilar con `MLModel.compileModel(at:)` y cachear el resultado (la primera compilación puede tardar un minuto o más).
- Latencia y throughput: 11,2x tiempo real en caliente en iPhone; 4,8x en CPU sola; el decoder es 1,65x más rápido en GPU del iPhone tras la reescritura sub-pixel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seanll95/sidon-coreml | no disponible (569 MB fp16) | 6 s encoder / 68 frames decoder | Restauración de voz en ANE | MIT | Hugging Face |
| sarulab-speech/sidon-v0.1 | no disponible | sin longitud fija | Restauración de voz en PyTorch | no disponible en la información | Hugging Face |
| DAC (Descript Audio Codec) | no disponible | no disponible | Códec neuronal (usado como decoder) | no disponible en la información | Repositorio público |

No se dispone de datos de benchmarks comparables con otros modelos de restauración de voz en la información proporcionada.

## Limitaciones y advertencias

- El vibrato en algunas vocales (especialmente "a") persiste en el modelo original y solo se reduce parcialmente en `v2/` (del 20,3 % al 9,3 %); algunas frases siguen vibrantes.
- Las pruebas de escucha de `v2/` se realizaron con un solo narrador, por lo que la generalización a otras voces no está validada.
- La ventana de 6 s del encoder reduce la precisión unos 2 dB de SNR frente a ventanas de 12 s, aunque resultó inaudible en pruebas ciegas.
- La salida en ANE mide 1,7 dB menos de SNR que en GPU, diferencia concentrada por encima de 16 kHz.
- El modelo está diseñado para audio de voz; no se documenta su comportamiento con música u otras señales.
- Requiere compilación en el dispositivo y caché; la primera compilación puede tardar más de un minuto.
- El decoder debe ejecutarse con ventanas solapadas y halo de 12 frames; rellenar con ceros la última ventana introduce artefactos.
- Licencia MIT permite uso comercial, pero el modelo base `sarulab-speech/sidon-v0.1` debe verificarse por separado.
- No hay información sobre sesgos, alucinaciones (no aplica a audio) ni soporte multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seanll95/sidon-coreml
- Modelo base: https://huggingface.co/sarulab-speech/sidon-v0.1
- Extracto de características de referencia: https://huggingface.co/facebook/w2v-bert-2.0
