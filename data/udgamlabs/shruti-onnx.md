# udgamlabs/Shruti-ONNX

## Resumen

Shruti ONNX es una familia de modelos de reconocimiento automático del habla (ASR) publicada por Udgam Labs, derivada del modelo base Cactus-Compute/whistle. Su particularidad es que distribuye un modelo independiente y compacto por cada uno de los 22 idiomas cubiertos (21 lenguas de la India más el inglés), con aproximadamente 55 millones de parámetros y unos 32 MB por idioma en su variante ONNX más ligera. El objetivo es ofrecer transcripción de voz totalmente offline y en dispositivo, sin depender de servicios en la nube.

El modelo está empaquetado específicamente para runtimes de producción ya establecidos: ONNX Runtime en Python, onnxruntime-web en navegador y Node.js, y sherpa-onnx para Android, iOS y escritorio (bajo el formato de modelo Moonshine). Esta orientación a despliegue real, con pesos en 4 bits y operadores ONNX estándar, lo hace relevante para aplicaciones de dictado, subtitulado y asistentes de voz que necesitan funcionar sin conexión y con requisitos de memoria muy bajos.

Una innovación destacable es el soporte nativo de code-switching: cada modelo reconoce su propio idioma, el inglés y la mezcla de ambos, escribiendo las palabras inglesas en alfabeto latino. La licencia Apache 2.0 y el tamaño reducido lo sitúan como una alternativa práctica a modelos ASR multilingües mucho más pesados para escenarios de borde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Cactus-Compute/whistle; empaquetada como modelo Moonshine en sherpa-onnx) |
| Parámetros totales | ~55 M por idioma |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio; se mencionan clips de 30 s o más) |
| Tipos de cuantización | 4 bits (pesos publicados); variante int8 adicional (`onnx-int8/`) |
| Idiomas soportados | as, bn, brx, doi, gu, hi, kn, kok, ks, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur, en (21 lenguas de la India + inglés), con code-switching idioma-inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (operadores estándar); carpetas `onnx/`, `onnx-int8/` y `sherpa-onnx/` con `preprocess.onnx`, `encode.onnx`, `uncached_decode.onnx`, `cached_decode.onnx`, `tokens.txt` y `MANIFEST.json` |

## Arquitectura y entrenamiento

No se detalla en la información disponible la arquitectura interna del modelo base Cactus-Compute/whistle (número de capas, tipo de encoder/decoder, datos de entrenamiento o número de tokens). Lo que sí se especifica es el proceso de empaquetado: Udgam Labs exporta los pesos del modelo original en 4 bits utilizando exclusivamente operadores ONNX estándar, generando tres variantes por idioma. La variante `onnx/` es la más pequeña (32 MB) y la recomendada en Linux x86; la `onnx-int8/` (53 MB) está pensada para servidores y máquinas ARM con poca memoria, con unos 120 MB de memoria tras la carga medida en hindi; y la `sherpa-onnx/` (54 MB) sigue el esquema de modelo Moonshine con preprocesador, encoder y decodificadores cacheado y no cacheado separados.

El diseño es monolingüe por carpeta: cada idioma tiene su propio conjunto de pesos, lo que mantiene el tamaño por descarga muy bajo a costa de no compartir un único modelo multilingüe. El soporte de code-switching se resuelve dentro de cada modelo, que emite texto en el alfabeto propio del idioma y palabras inglesas en latino. No se indica en la información proporcionada si hubo RLHF, DPO ni detalles sobre la composición del dataset de entrenamiento.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en 21 lenguas de la India más inglés, con un modelo dedicado por idioma.
- Code-switching idioma-inglés: reconoce frases mixtas y escribe las palabras inglesas en alfabeto latino.
- Detección automática del idioma en la transcripción (la API devuelve el idioma detectado), con opción de forzar el idioma, por ejemplo inglés para acentos indios.
- Ejecución totalmente offline y en dispositivo, sin llamadas a red.
- Despliegue multiplataforma: Python (ONNX Runtime), navegador y Node.js (onnxruntime-web), y Android, iOS y escritorio (sherpa-onnx).
- Entrada de audio a 16 kHz mono en formato Float32 o WAV.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado por voz offline en aplicaciones móviles: integrado vía sherpa-onnx en Android o iOS, el modelo de 32-54 MB permite transcribir dictado sin conexión y con consumo de memoria mínimo, adecuado para dispositivos de gama baja.
- Subtitulado en tiempo real de contenido en lenguas indias: el modelo por idioma procesa clips de audio y genera texto en el alfabeto nativo, útil para plataformas de vídeo que necesitan subtítulos en hindi, tamil, bengala, etc.
- Asistentes de voz para inglés con acento indio: forzando `language="en"`, el modelo mejora la transcripción de inglés hablado con acento indio, lo que encaja en centros de atención telefónica regionales.
- Transcripción de reuniones con code-switching: al reconocer mezclas de idioma e inglés con palabras inglesas en latino, sirve para actas de reuniones donde los hablantes alternan entre su lengua y términos técnicos en inglés.
- Aplicaciones web de accesibilidad sin backend: con onnxruntime-web y el paquete npm, la transcripción ocurre íntegramente en el navegador, lo que evita enviar audio a servidores y simplifica el cumplimiento de privacidad.
- Procesamiento por lotes en servidores ARM de bajo coste: la variante `onnx-int8/` con unos 120 MB de memoria tras la carga permite desplegar transcripción masiva en instancias ARM económicas.
- Herramientas de campo para zonas con conectividad limitada: al ser offline y ligero, permite transcribir entrevistas o notas de voz en regiones sin cobertura, en cualquiera de los 22 idiomas soportados.

## Benchmarks y rendimiento

La model card publica comparaciones de tasa de error de palabras (WER) entre cada build y el mismo modelo en el motor original, sobre los conjuntos de prueba propios de cada idioma, además de inglés (LibriSpeech y Svarah). No se ofrecen cifras absolutas de WER, sino diferencias con intervalos de confianza del 95% emparejados por clip. Un valor positivo indica más errores que el motor original. La tabla siguiente resume los conjuntos donde el intervalo de cada build excluye el 0:

| Idioma | Código | Resultado | `onnx/` | `onnx-int8/` | `sherpa-onnx/` |
|---|---|---|---|---|---|
| Assamés | as | MIXED | ninguno | ninguno | Svarah inglés: -0,80 [-1,50, -0,19] |
| Bengalí | bn | MIXED | ninguno | ninguno | Svarah inglés: +0,90 [+0,21, +1,66] |
| Bodo | brx | MIXED | ninguno | DiarBench romanizado: +1,44 [+0,18, +3,07] | ninguno |
| Dogri | doi | FAIL | DiarBench propio: +1,88; DiarBench romanizado: +1,46 | IndicVoices romanizado: -1,17 | ninguno |
| Gujarati | gu | MIXED | LibriSpeech inglés: -0,16 [-0,28, -0,04] | ninguno | ninguno |
| Hindi | hi | FAIL | DiarBench propio: +1,19; romanizado: +1,19 | DiarBench propio: +1,25; romanizado: +1,22 | DiarBench propio: +1,18 |
| Kannada | kn | FAIL | FLEURS propio: +0,65 [+0,03, +1,29] | FLEURS propio: +1,20 [+0,53, +1,97] | ninguno |
| Konkani | kok | FAIL | IndicVoices propio: -0,56; romanizado: -0,74 | IndicVoices propio: -0,68; romanizado: -0,92 | IndicVoices romanizado: -0,77 |
| Malayalam | ml | MIXED | ninguno | Svarah inglés: -0,45 [-0,92, -0,02] | ninguno |
| Manipuri | mni | MIXED | DiarBench romanizado: +6,01 [+0,11, +18,87] | ninguno | ninguno |
| Marathi | mr | MIXED | DiarBench romanizado: +1,62 [+0,25, +3,32] | DiarBench romanizado: +1,38 [+0,07, +3,09] | ninguno |
| Nepalí | ne | MIXED | ninguno | ninguno | FLEURS propio: +1,45 [+0,21, +2,94] |

El resto de idiomas (Kashmiri, Maithili, Odia, Punjabi, Sánscrito, Santali, Sindhi, Tamil, Telugu, Urdu) no muestran conjuntos fuera de rango en las filas disponibles de la información proporcionada. Según el autor, ningún idioma cumple las seis reglas de validación y por tanto ninguno se etiqueta como PASS; además, todos incumplen la regla de que sherpa-onnx debe coincidir con Python en cada clip, principalmente en dos clips ingleses de 30 s o más donde los paquetes recortan el audio. En marathi, manipuri y nepalí la proporción de letras latinas en la salida de sherpa-onnx difiere del motor en más de un punto. Los resultados completos están en RESULTS.md del repositorio.

## Requisitos de hardware

- VRAM/memoria estimada: la variante `onnx/` ocupa 32 MB en disco; la `onnx-int8/` unos 53 MB en disco y aproximadamente 120 MB de memoria tras la carga (medido en hindi); la `sherpa-onnx/` ocupa 54 MB en disco.
- GPU: no requiere GPU; está diseñado para CPU y ejecución en dispositivo. No se especifican GPU recomendadas.
- Cabe holgadamente en cualquier GPU de consumo y en dispositivos móviles; el factor limitante es la memoria RAM, no la VRAM.
- Opciones de despliegue: ONNX Runtime (Python), onnxruntime-web (navegador y Node.js), sherpa-onnx (Android, iOS, C++ y Python), con paquetes `shruti-onnx` en PyPI y npm y CLI `shruti-onnx clip.wav --lang urdu`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto/entrada | Licencia | Despliegue |
|---|---|---|---|---|---|
| Shruti ONNX | ~55 M por idioma | 21 lenguas de la India + inglés, con code-switching | audio, clips de 30 s o más | Apache 2.0 | ONNX Runtime, navegador, sherpa-onnx |
| Whisper (OpenAI) | 39 M (tiny) a 1,55 B (large) | ~99 idiomas en un solo modelo | audio hasta 30 s | MIT | múltiples runtimes, incluido ONNX |
| Moonshine | no disponible en la información | inglés principalmente | audio de duración variable | no disponible en la información | sherpa-onnx y otros |
| Cactus-Compute/whistle | no disponible en la información | base de Shruti | no disponible | no disponible en la información | motor original |

Shruti se diferencia de Whisper por su enfoque monolingüe por carpeta, que reduce el tamaño por descarga a decenas de MB frente a cientos o miles en las variantes grandes de Whisper, y por su cobertura específica de lenguas indias con code-switching. No se dispone de cifras comparativas de WER frente a estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Ningún idioma alcanza la etiqueta PASS según los criterios del autor; varios aparecen como FAIL (Dogri, Hindi, Kannada, Konkani y al menos otro) por diferencias significativas de WER en algún conjunto.
- Discrepancias entre sherpa-onnx y Python en clips ingleses de 30 s o más, debido a que los paquetes recortan el audio y sherpa-onnx no.
- En marathi, manipuri y nepalí la proporción de letras latinas en la salida de sherpa-onnx difiere del motor original en más de un punto, lo que puede afectar a la consistencia del texto romanizado.
- El modelo es monolingüe por carpeta: no hay un único modelo que cubra los 22 idiomas, por lo que hay que cargar el correspondiente a cada idioma.
- No se documentan sesgos específicos, pero al ser modelos entrenados sobre lenguas de la India y audio de referencia (DiarBench, IndicVoices, FLEURS, Svarah, LibriSpeech) pueden presentar sesgos de dominio y de acento.
- Riesgo de alucinación no cuantificado en la información disponible; como todo ASR, puede generar texto incorrecto en audio ruidoso o con solapamiento de hablantes.
- No se especifican limitaciones de longitud de audio más allá de las referencias a clips de 30 s; conviene validar el comportamiento en audios largos.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- Para producción, conviene validar el WER en el dominio concreto y elegir la variante (`onnx/`, `onnx-int8/` o `sherpa-onnx/`) según la plataforma y la memoria disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/Shruti-ONNX
- Modelo base: https://huggingface.co/Cactus-Compute/whistle
- Resultados completos: RESULTS.md en el repositorio del modelo
- Paquete Python: `pip install shruti-onnx` (PyPI)
- Paquete JavaScript: `npm i shruti-onnx onnxruntime-web` (npm)
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- ONNX Runtime: https://onnxruntime.ai
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
