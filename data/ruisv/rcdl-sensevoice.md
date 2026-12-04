# ruisv/rcdl-sensevoice

## Resumen

rcdl-sensevoice es una compilación del modelo SenseVoice-Small de FunAudioLLM empaquetada en formato `.rnpu` para ejecutarse directamente sobre la NPU del SoC Rockchip RK3588 y RK3588S. El autor, ruisv, lo publica como parte del ecosistema RCDL, una biblioteca en C++17 y Python para visión y voz en placas Rockchip. El problema que resuelve es la fricción de despliegue: no requiere FunASR, ni exportación a ONNX, ni compilar con rknn-toolkit2; el grafo fp16 ya está compilado y el runtime de RCDL lo ejecuta conduciendo directamente el driver rknpu del kernel.

El modelo realiza reconocimiento automático de voz multilingüe (chino mandarín, inglés, cantonés, japonés y coreano) y, además del texto transcrito, devuelve tres etiquetas: idioma detectado, emoción y evento de audio. Cada llamada procesa una grabación de hasta 9,96 segundos (166 filas LFR), con formas estáticas que fijan el coste computacional independientemente de la duración real del clip.

Es relevante para desarrolladores que despliegan ASR en dispositivos edge con RK3588: ofrece latencias de 365-378 ms para una frase de 5,9 segundos en un solo núcleo NPU, con pesos redistribuibles bajo la FunASR Model License siempre que se mantenga la atribución. El repositorio ocupa 0,5 GB y requiere RCDL 0.3.1 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SenseVoice-Small (transformer con CTC, exportado a grafo NPU estático) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio fija de 166 filas LFR (9,96 s) |
| Tipos de cuantizacion | fp16 (único formato publicado) |
| Idiomas soportados | zh, en, yue, ja, ko |
| Licencia | FunASR Model License (funasr-model-license) |
| Formato de pesos | `.rnpu` (grafo compilado para NPU Rockchip) |
| Entrada | `[1, 166, 560]` características LFR |
| Salida | `[1, 170, 25055]` logits (4 filas de etiquetas + 1 por fila LFR) |
| Ficheros auxiliares | `sensevoice_tokens.txt` (vocabulario), `sensevoice_am.mvn` (estadísticas CMVN) |
| Tamano del repo | 0,5 GB (modelo: 481,1 MB) |
| Hardware objetivo | Rockchip RK3588 / RK3588S (NPU) |
| Runtime requerido | RCDL >= 0.3.1 |

## Arquitectura y entrenamiento

El modelo subyacente es SenseVoice-Small de FunAudioLLM, publicado a través de FunASR. Esta ficha corresponde a una conversión de ese modelo a un grafo estático para la NPU del RK3588: RCDL compiló el modelo a partir de la exportación ONNX de sherpa-onnx, fijando la entrada de longitud en 166 filas LFR para que todas las formas sean estáticas. El front end (Kaldi fbank, LFR 7/6, CMVN) y la decodificación CTC se ejecutan en CPU dentro de RCDL; solo el grafo neuronal corre en la NPU.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original. La innovación técnica destacable de esta compilación es la eliminación de dependencias: el runtime de RCDL conduce directamente el driver rknpu del kernel, sin librknnrt ni rknn-toolkit2. El modelo original SenseVoice incorpora predicción auxiliar de emoción y evento de audio además de la transcripción, capacidades que se preservan en esta conversión.

## Capacidades

- Reconocimiento automático de voz en chino mandarín, inglés, cantonés, japonés y coreano.
- Detección automática de idioma o selección explícita por llamada (`"auto"`, `"zh"`, `"en"`, `"yue"`, `"ja"`, `"ko"`).
- Predicción de emoción (por ejemplo, `HAPPY` en las pruebas reportadas).
- Predicción de evento de audio (por ejemplo, `Speech`).
- Normalización de texto inversa (ITN) activada por defecto: añade puntuación y números en forma escrita; `itn=False` devuelve las palabras sin formato.
- Indicador `truncated` cuando el audio supera los 9,96 segundos.
- Separación del front end y el modelo mediante `asr.features(pcm)` y `asr.transcribe_features(feats)`.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Transcripción de voz en dispositivos empotrados: integración en placas RK3588 para asistentes locales que transcriben comandos de voz sin conexión a la nube, con latencias inferiores a 400 ms por frase.
- Subtitulado en tiempo real de reuniones o clases: segmentando el audio con un VAD (por ejemplo, `rcdl-silero-vad`) y enviando cada intervención al modelo, que devuelve texto con puntuación gracias a ITN.
- Análisis de sentimiento en atención al cliente: la etiqueta de emoción permite clasificar llamadas grabadas por tono (por ejemplo, `HAPPY`) y priorizar revisiones en un panel de calidad.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de grabaciones cortas para generar índices de texto buscables en sistemas de archivo locales.
- Detección de eventos de audio en vigilancia: la etiqueta de evento (`Speech`, entre otros) permite filtrar segmentos relevantes antes de un análisis más costoso.
- Aplicaciones de accesibilidad: dictado por voz en dispositivos de bajo consumo con soporte multilingüe (mandarín, inglés, cantonés, japonés, coreano) para usuarios que alternan idiomas.
- Kioscos interactivos multilingües: selección de idioma por llamada para adaptar la transcripción al idioma del usuario en terminales de autoservicio desplegadas en hardware Rockchip.

## Benchmarks y rendimiento

| Prueba | RK3588S | RK3588 |
|---|---|---|
| Frase LibriSpeech de 5,9 s → texto | 378 ms | 365 ms |
| Palabras correctas (LibriSpeech) | 16 de 17 (`Quiter` por `Quilter`); etiquetas `en`, `HAPPY`, `Speech` | igual |
| Frase AISHELL-1 en mandarín | 0 de 14 caracteres erróneos; etiqueta `zh` | igual |
| Voz mandarín de `rcdl-kokoro` | 0 de 14 caracteres erróneos | igual |

Condiciones de medida: paquetes conda de RCDL 0.3.0, runtime NPU propio de RCDL, un núcleo NPU, driver NPU 0.9.8, kernel BSP 6.1.118 en RK3588S y 6.1.141 en RK3588, gobernador de CPU en `performance` y proceso fijado a los cuatro núcleos A76. Bajo el gobernador por defecto `schedutil`, las tareas que alternan NPU y CPU midieron hasta cuatro veces más lentas con los mismos resultados. En los cuatro clips AISHELL-1 de los datos de prueba de RCDL, todos los caracteres son correctos y el argmax de cada fotograma coincide con el del modelo en coma flotante.

No se han publicado resultados de benchmarks estándar (WER global, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Rockchip RK3588 o RK3588S con NPU; el grafo se ejecuta en un núcleo NPU.
- VRAM: no aplica; el modelo usa memoria unificada del SoC. El fichero de pesos ocupa 481,1 MB en fp16.
- GPU: no se usa GPU; la inferencia es NPU + CPU (front end y decodificación CTC en CPU).
- No cabe ni está pensado para GPUs de consumo (RTX 4090, etc.); es específico para la NPU Rockchip.
- Despliegue: paquetes conda de RCDL (`conda create -n rcdl -c https://mirrors.ruis.ai/conda -c conda-forge rcdl`), en linux-aarch64 sobre la placa.
- Requiere RCDL 0.3.1 o superior; no necesita librknnrt ni rknn-toolkit2.
- Latencia medida: 365-378 ms por frase de 5,9 s con gobernador `performance` y proceso fijado a los núcleos A76; hasta cuatro veces más lento con `schedutil`.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rcdl-sensevoice (esta ficha) | no disponible | audio fijo de 9,96 s | zh, en, yue, ja, ko | FunASR Model License | Hugging Face, formato `.rnpu` para RK3588 |
| SenseVoice-Small (FunAudioLLM) | no disponible | variable (modelo original) | zh, en, yue, ja, ko | FunASR Model License | Hugging Face / FunASR, pesos originales |
| rcdl-paraformer (ruisv) | no disponible | no disponible | zh (principalmente) | FunASR Model License | Hugging Face, formato `.rnpu` para RK3588 |
| rcdl-silero-vad (ruisv) | no disponible | no aplica (VAD) | no aplica | no disponible | Hugging Face, formato `.rnpu` para RK3588 |

La comparación directa con el SenseVoice-Small original es la más relevante: esta versión sacrifica flexibilidad de longitud de entrada (ventana fija de 9,96 s) a cambio de formas estáticas que permiten la ejecución en NPU sin recompilación en el dispositivo. No se dispone de datos de rendimiento del modelo original en la información proporcionada para comparar WER.

## Limitaciones y advertencias

- Ventana de audio fija: cada llamada procesa como máximo 9,96 segundos; el audio más largo se recorta y se marca `truncated`. Es necesario segmentar con un VAD previo.
- Un clip corto cuesta aproximadamente lo mismo que uno largo: el trabajo de la NPU no se reduce con la duración real del audio.
- No hay remuestreador: la entrada debe ser 16 kHz mono, en float en [-1, 1] o int16.
- Las comprobaciones del autor cubren mandarín e inglés; el rendimiento en cantonés, japonés y coreano es el del modelo original y no se ha medido en esta conversión.
- El idioma debe ser uno de `"auto"`, `"zh"`, `"en"`, `"yue"`, `"ja"`, `"ko"`; cualquier otro se rechaza.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos no cubiertos o solapamiento de hablantes: no se han publicado tasas de error sistemáticas.
- Licencia FunASR Model License: permite usar, copiar, modificar y compartir los pesos, pero exige atribuir la fuente y los autores y mantener el nombre del modelo. Verificar los términos completos antes de uso comercial.
- La licencia de RCDL (Apache-2.0) es independiente y no cubre estos pesos.
- Dependencia del ecosistema RCDL y del hardware RK3588: no es portable a otras plataformas sin reconversión.
- Sensibilidad al gobernador de CPU: con `schedutil` la latencia puede multiplicarse por cuatro.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruisv/rcdl-sensevoice
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Documentación del stack NPU de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Script de compilación de modelos de RCDL: https://github.com/ruisv/rcdl/blob/main/scripts/fetch_models.sh
- SenseVoice upstream: https://github.com/FunAudioLLM/SenseVoice
- SenseVoice-Small en Hugging Face: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- FunASR: https://github.com/modelscope/FunASR
- Licencia FunASR Model License: https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE
- rcdl-paraformer: https://huggingface.co/ruisv/rcdl-paraformer
- rcdl-kokoro: https://huggingface.co/ruisv/rcdl-kokoro
- rcdl-silero-vad: https://huggingface.co/ruisv/rcdl-silero-vad
