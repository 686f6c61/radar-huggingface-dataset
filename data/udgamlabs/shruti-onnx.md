# udgamlabs/Shruti-ONNX

## Resumen

Shruti ONNX es una familia de modelos de reconocimiento automático de voz (ASR) en formato ONNX publicada por Udgam Labs, derivada del modelo base Cactus-Compute/whistle. Se distribuye como un modelo pequeño (aproximadamente 55 millones de parámetros) por idioma, con pesos cuantizados a 4 bits y un peso aproximado de 32 MB por carpeta de modelo, pensado para inferencia offline en dispositivo.

El objetivo del proyecto es ofrecer transcripción de voz a texto sin conexión para 22 idiomas del subcontinente indio (entre ellos hindi, urdu, bengalí, tamil, telugu, maratí, nepalí y asamés) más inglés, con soporte explícito de code-switching (mezcla de idioma local con palabras en inglés en alfabeto latino). La relevancia actual reside en que cubre un hueco poco atendido: ASR multilingüe indio de baja latencia y bajo consumo que funciona en navegador (onnxruntime-web) y en móvil (sherpa-onnx) sin depender de la nube.

La distribución se organiza en tres variantes por idioma: `onnx/` (32 MB, para ONNX Runtime y navegadores), `onnx-int8/` (53 MB, para servidores y máquinas ARM con poca memoria) y `sherpa-onnx/` (54 MB, para Android, iOS y escritorio). El repositorio completo ocupa 3,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Cactus-Compute/whistle; formato Moonshine en sherpa-onnx) |
| Parametros totales | Aproximadamente 55 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio; los paquetes cortan clips de 30 s o más) |
| Tipos de cuantizacion | 4 bits (variante `onnx/`), int8 (variante `onnx-int8/`) |
| Idiomas soportados | 22 idiomas indios (as, bn, brx, doi, gu, hi, kn, kok, ks, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (operadores estándar); carpetas `onnx/`, `onnx-int8/` y `sherpa-onnx/` con `preprocess.onnx`, `encode.onnx`, `uncached_decode.onnx`, `cached_decode.onnx` y `tokens.txt` |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento en la información proporcionada. El modelo deriva de Cactus-Compute/whistle y se exporta a ONNX con operadores estándar, lo que permite ejecutarlo en ONNX Runtime, onnxruntime-web y sherpa-onnx (donde se carga como modelo Moonshine con preprocesador, codificador y decodificadores cacheado y no cacheado separados).

Los pesos distribuidos están cuantizados a 4 bits en la variante principal y a int8 en la variante de bajo consumo, con un consumo de memoria medido de aproximadamente 120 MB tras la carga en la variante int8 para hindi. El repositorio incluye un `MANIFEST.json` por idioma con tamaño y sha256 de cada fichero. No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Transcripción de voz a texto offline en 22 idiomas indios e inglés.
- Detección automática del idioma en la entrada, con opción de forzar el idioma (por ejemplo, inglés para acentos indios).
- Soporte de code-switching: reconocimiento de palabras en inglés escritas en alfabeto latino dentro de enunciados en idioma local.
- Ejecución en navegador mediante onnxruntime-web (JavaScript/Node) y en móvil/escritorio mediante sherpa-onnx (Android, iOS, C++).
- Ejecución en Python mediante el paquete `shruti-onnx` y la CLI `shruti-onnx clip.wav --lang urdu`.
- Variante int8 para servidores y máquinas ARM con memoria limitada.
- No se documentan capacidades de tool calling, agentes, visión ni audio generativo.

## Casos de uso

- Transcripción offline en aplicaciones móviles: integrar la carpeta `sherpa-onnx/` en una app Android o iOS para dictado y notas de voz sin conexión, con 54 MB por idioma y sin enviar audio a servidores.
- Subtitulado en navegador: usar onnxruntime-web con la variante `onnx/` (32 MB) para transcribir audio del micrófono o de ficheros WAV a 16 kHz en una web, sin backend.
- Atención al cliente en idiomas indios: desplegar la variante int8 en servidores para transcribir llamadas en hindi, tamil o bengalí con code-switching a inglés, aprovechando el consumo de memoria reducido (aproximadamente 120 MB tras la carga en hindi).
- Documentación clínica o administrativa dictada: transcripción en dispositivo de informes en maratí, guyaratí o urdu en entornos con conectividad limitada o requisitos de privacidad.
- Búsqueda y análisis de audio archivado: procesar grandes volúmenes de grabaciones en varios idiomas indios con la variante `onnx/` en Linux x86, que el autor recomienda como la más pequeña para descarga.
- Prototipado rápido en Python: usar `pip install shruti-onnx` y `Shruti.load("urdu")` para evaluar la calidad de transcripción por idioma antes de elegir la variante de despliegue.
- Sistemas de accesibilidad: dictado en tiempo real en aplicaciones de escritorio con sherpa-onnx en C++, cubriendo idiomas con pocos recursos como konkani, maithili o manipuri.

## Benchmarks y rendimiento

El autor publica comparativas de tasa de error de palabras (WER) entre cada build ONNX y el modelo original en su motor, con intervalos de confianza del 95% pareados por clip. No se publican valores absolutos de WER en la información disponible, solo diferencias respecto al motor original (un valor positivo indica más errores). Ningún idioma obtuvo la etiqueta PASS; todos incumplen al menos una de las seis reglas del autor, principalmente la de que sherpa-onnx coincida con Python en todos los clips (falla sobre todo en dos clips en inglés de 30 s o más, donde los paquetes cortan el audio y sherpa-onnx no).

| Idioma | Codigo | Check | Conjuntos fuera de intervalo, `onnx/` | Conjuntos fuera de intervalo, `onnx-int8/` | Conjuntos fuera de intervalo, `sherpa-onnx/` |
|---|---|---|---|---|---|
| Asames | as | MIXED | ninguno | ninguno | Svarah, ingles, set/detected: -0,80 [-1,50, -0,19] |
| Bengali | bn | MIXED | ninguno | ninguno | Svarah, ingles, set/detected: +0,90 [+0,21, +1,66] |
| Bodo | brx | MIXED | ninguno | DiarBench, romanizado: +1,44 [+0,18, +3,07] | ninguno |
| Dogri | doi | FAIL | DiarBench, propia escritura: +1,88 [+0,40, +3,29]; DiarBench, romanizado: +1,46 [+0,22, +2,83] | IndicVoices, romanizado: -1,17 [-2,73, -0,02] | ninguno |
| Gujarati | gu | MIXED | LibriSpeech, ingles, set/detected: -0,16 [-0,28, -0,04] | ninguno | ninguno |
| Hindi | hi | FAIL | DiarBench, propia escritura: +1,19 [+0,09, +3,14]; DiarBench, romanizado: +1,19 [+0,03, +3,17] | DiarBench, propia escritura: +1,25 [+0,14, +3,21]; DiarBench, romanizado: +1,22 [+0,04, +3,26] | DiarBench, propia escritura: +1,18 [+0,06, +3,12] |
| Kannada | kn | FAIL | FLEURS, propia escritura: +0,65 [+0,03, +1,29] | FLEURS, propia escritura: +1,20 [+0,53, +1,97] | ninguno |
| Konkani | kok | FAIL | IndicVoices, propia escritura: -0,56 [-1,07, -0,09]; IndicVoices, romanizado: -0,74 [-1,49, -0,16] | IndicVoices, propia escritura: -0,68 [-1,25, -0,15]; IndicVoices, romanizado: -0,92 [-1,73, -0,27] | IndicVoices, romanizado: -0,77 [-1,56, -0,12] |
| Cachemir | ks | MIXED | ninguno | ninguno | ninguno |
| Maithili | mai | MIXED | ninguno | ninguno | ninguno |
| Malayalam | ml | MIXED | ninguno | Svarah, ingles, set/detected: -0,45 [-0,92, -0,02] | ninguno |
| Manipuri | mni | MIXED | DiarBench, romanizado: +6,01 [+0,11, +18,87] | ninguno | ninguno |
| Marati | mr | MIXED | DiarBench, romanizado: +1,62 [+0,25, +3,32] | DiarBench, romanizado: +1,38 [+0,07, +3,09] | ninguno |
| Nepali | ne | MIXED | ninguno | ninguno | FLEURS, propia escritura: +1,45 [+0,21, +2,94] |

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 120 MB de memoria tras la carga con la variante int8 (medido en hindi); la variante `onnx/` ocupa 32 MB en disco, la int8 53 MB y la sherpa-onnx 54 MB.
- GPU recomendadas: no se especifican; el proyecto está orientado a CPU y ejecución en dispositivo (navegador, móvil, escritorio).
- Cabe en GPU de consumo: no hay datos de inferencia en GPU; por tamaño (55 M de parámetros) es viable en cualquier equipo, pero no se documenta soporte GPU.
- Opciones de despliegue: ONNX Runtime (Python), onnxruntime-web (navegador y Node), sherpa-onnx (Android, iOS, C++, Python), CLI `shruti-onnx`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| Shruti ONNX | Aproximadamente 55 M | No disponible (corta clips de 30 s o más) | Apache 2.0 | Hugging Face, pip, npm, sherpa-onnx |
| Cactus-Compute/whistle | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Whisper small | 244 M | 30 s por ventana | MIT | OpenAI, múltiples runtimes |
| Moonshine | No disponible | No disponible | No disponible | sherpa-onnx (formato compatible) |

No se dispone de datos de rendimiento comparativo entre Shruti ONNX y estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Ningún idioma cumple las seis reglas de validación del autor: todos están etiquetados como MIXED o FAIL, con desviaciones estadísticamente significativas frente al motor original en varios conjuntos.
- sherpa-onnx no coincide con la implementación Python en todos los clips, especialmente en clips en inglés de 30 s o más, donde los paquetes cortan el audio y sherpa-onnx no.
- En maratí, manipuri y nepalí, la proporción de letras latinas en la salida de sherpa-onnx difiere de la del motor en más de un punto porcentual.
- El modelo está orientado a 22 idiomas indios e inglés; no se documenta soporte para otros idiomas.
- No hay datos publicados sobre sesgos, tasas de alucinación, número de tokens de entrenamiento ni composición del dataset.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del modelo base Cactus-Compute/whistle.
- El repositorio tiene 121 descargas y 6 likes; la adopción es muy limitada y no hay evidencia de uso en producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/Shruti-ONNX
- Modelo base: https://huggingface.co/Cactus-Compute/whistle
- Resultados detallados: [RESULTS.md](RESULTS.md) (referenciado en la model card, dentro del repositorio)
- Paquete Python: `pip install shruti-onnx`
- Paquete npm: `npm i shruti-onnx onnxruntime-web`
- sherpa-onnx: referenciado en la model card para Android, iOS y escritorio
