# news-production-app/news-voice-packs

## Resumen

News voice packs es un repositorio de paquetes de voz neuronal para lectura de articulos periodisticos en las aplicaciones Chronicler, desarrollado por el usuario news-production-app. No contiene entrenamiento nuevo: empaqueta y comprime a 8 bits modelos de sintesis de voz existentes (StyleTTS2, HolosTTS y Kokoro) exportados a ONNX, junto con los diccionarios de pronunciacion y acentuacion que necesitan los front-ends de texto de las apps, y los paquetes de traduccion automatica on-device basados en Marian/OPUS-MT.

El repositorio esta pensado para inferencia en dispositivo (iOS), con paquetes de entre 99 y 266 MB por voz, verificados mediante manifiestos con tamano y sha256. Cubre voces en ucraniano (masculina «Денис» y femenina), ruso (masculina «Дима» y femenina «Света») e ingles (masculina Michael y femenina Heart), y declara soporte de idiomas adicionales para la parte de traduccion (es, de, da, nl, ja, ko, fr, no).

Es relevante como ejemplo de empaquetado reproducible de TTS para produccion movil: versionado por commit, comprobacion de integridad de ficheros, compresion int8 selectiva y separacion clara de licencias por componente. El repositorio ocupa 2.3 GB y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (uk, ru), HolosTTS en tres etapas encoder/prosody/decoder (uk-f), Kokoro-82M y kokoro-ru basados en StyleTTS2 (en, ru-f); traduccion Marian/OPUS-MT |
| Parametros totales | no disponible (Kokoro-82M: 82M; resto no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (compresion a 8 bits); en uk/ las dos ultimas etapas del generador quedan sin comprimir; export ONNX con pesos en fichero externo `.onnx.data` |
| Idiomas soportados | TTS: uk, ru, en. Traduccion: uk, ru, en, es, de, da, nl, ja, ko, fr, no |
| Licencia | mixta (mixed): MIT (StyleTTS2 ucraniano, HolosTTS, diccionarios lang-uk y ruaccent), OpenRAIL (kokoro-ru), Apache-2.0 (Kokoro-82M) |
| Formato de pesos | ONNX (con `.onnx.data` externo), vectores de voz `.bin` float32, vocabularios `.txt`/`.json`, diccionarios SQLite comprimidos con gzip |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Cada paquete es una exportacion ONNX de un modelo TTS preexistente, comprimida a int8 y acompanada de sus artefactos auxiliares. En `uk/` se usa StyleTTS2 ucraniano multihablante con HiFi-GAN, con pesos en fichero externo y compresion int8 excepto en las dos ultimas etapas del generador; el vector de estilo del hablante «Денис Денисенко» son 256 float32. En `uk-f/` se emplean las tres etapas de HolosTTS (encoder, prosody, decoder) en la exportacion int8 del autor, con el transformer de duracion del encoder comprimido adicionalmente, y el vector de voz es la media de varias voces predefinidas.

En `ru/` y `ru-f/` se usa un fine-tune ruso de Kokoro (checkpoint `dima` y base compartido por las voces femeninas, respectivamente), con tabla de voces de 510 x 256 float32 y mapa de simbolos propio. En `en/` se usa Kokoro-82M con las voces `am_michael` y `af_heart`. El procesamiento de texto se apoya en diccionarios de acento: `stress.sqlite.gz` con 2.9M formas en ucraniano (compilado desde lang-uk/ukrainian-word-stress 2.1.0) y 3.2M formas en ruso (desde ruaccent/accentuator), mas un modelo de caracteres `nn_accent.onnx` para estimar el acento de palabras ausentes del diccionario. Los paquetes se publican por commit (`resolve/<commit>/<folder>/manifest.json`) para que un paquete publicado no cambie.

## Capacidades

- Sintesis de voz neuronal on-device en ucraniano, ruso e ingles, con voces masculinas y femeninas por idioma.
- Lectura de articulos periodisticos con pronunciacion controlada mediante diccionarios de acento y preferencias de homografos calculadas sobre texto de noticias.
- Estimacion de acento para palabras fuera del diccionario mediante modelo de caracteres (ruso).
- Traduccion automatica on-device con paquetes Marian/OPUS-MT (`opus-mt-v2/`, `opus-mt-v2-base/`, `opus-mt/`) para once idiomas.
- Verificacion de integridad de paquetes por manifiesto con tamano y sha256, y descompresion gzip posterior a la comprobacion.
- Ejecucion sobre ONNX Runtime, incluida una build propia para iOS (`onnxruntime-ios`).
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Lectura en voz alta de noticias en apps moviles sin conexion: los paquetes de 99-266 MB se descargan una vez y la inferencia ONNX se ejecuta en el dispositivo, sin enviar el texto a servidores externos.
- Localizacion ucraniana y rusa de una app de noticias: los paquetes `uk/`, `uk-f/`, `ru/` y `ru-f/` cubren voces masculinas y femeninas con diccionarios de acento adaptados a texto periodistico.
- Accesibilidad para usuarios con discapacidad visual: sintesis local de articulos completos con pronunciacion corregida de nombres propios y homografos frecuentes en prensa.
- Traduccion de articulos en el dispositivo: los paquetes OPUS-MT permiten traducir entre once idiomas antes de sintetizar, manteniendo el contenido fuera de la nube.
- Distribucion controlada de voces en produccion: el versionado por commit y la verificacion sha256 permiten publicar actualizaciones de voz sin invalidar instalaciones existentes y detectar ficheros corruptos.
- Integracion en apps iOS mediante ONNX Runtime: la build incluida en el repositorio sirve como referencia para empaquetar TTS en binarios moviles.
- Generacion de audio para resumenes de noticias en multiples idiomas combinando traduccion y TTS en un mismo pipeline local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los paquetes (99-266 MB) la huella de memoria es reducida y apta para ejecucion en CPU.
- GPU recomendadas: no disponible; el diseno esta orientado a inferencia on-device en iOS sobre ONNX Runtime, no a GPU de servidor.
- Cabe en GPU consumer: si, por el reducido tamano de los modelos (Kokoro-82M y variantes StyleTTS2), aunque no se documentan requisitos concretos.
- Opciones de despliegue: ONNX Runtime (incluida la build iOS del repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas TTS | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| News voice packs | Kokoro-82M y variantes StyleTTS2/HolosTTS (resto no disponible) | uk, ru, en | ONNX int8 | mixta (MIT, OpenRAIL, Apache-2.0) | Paquetes on-device con diccionarios de acento y traduccion OPUS-MT |
| hexgrad/Kokoro-82M | 82M | en y otros | PyTorch, ONNX | Apache-2.0 | Modelo TTS base reutilizado en este repositorio |
| patriotyk/styletts2_ukrainian_multispeaker_hifigan | no disponible | uk | PyTorch | MIT | Modelo TTS ucraniano origen del paquete `uk/` |
| patriotyk/HolosTTS | no disponible | uk | PyTorch, ONNX int8 | MIT | Modelo TTS ucraniano origen del paquete `uk-f/` |

## Limitaciones y advertencias

- El repositorio no aporta entrenamiento propio; la calidad depende enteramente de los modelos de origen y de sus datos.
- Las voces predefinidas de HolosTTS fueron tomadas sin consentimiento de sus propietarios segun el autor; para uso comercial sugiere acordar con los propietarios, clonar voces propias con audio licenciado o mezclar varias voces. `voice.bin` usa la mezcla, pero el riesgo legal persiste.
- Los pesos de kokoro-ru estan bajo OpenRAIL, con restricciones de uso adicionales que afectan a las voces rusas.
- Los primeros paquetes float32 de `uk/` y `ru/` (commit `91f135f0`) y una build anterior de ONNX Runtime iOS fueron eliminados del almacenamiento en noviembre de 2026 y ya no se pueden instalar.
- El diccionario de acentos ucraniano deriva de «Словники України» (УМІФ НАН України); conviene revisar las condiciones de esa fuente para uso comercial.
- Cobertura limitada a tres idiomas en TTS (uk, ru, en); el resto de idiomas solo aplica a traduccion.
- No hay datos publicados de calidad, latencia ni benchmarks; la evaluacion en produccion requiere pruebas propias.
- El repositorio no registra descargas, lo que sugiere adopcion muy limitada y escaso soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/news-production-app/news-voice-packs
- Licencia (README): https://huggingface.co/news-production-app/news-voice-packs/blob/main/README.md
- StyleTTS2 ucraniano multihablante: https://huggingface.co/patriotyk/styletts2_ukrainian_multispeaker_hifigan
- Demo StyleTTS2 ucraniano: https://huggingface.co/spaces/patriotyk/styletts2-ukrainian
- HolosTTS: https://huggingface.co/patriotyk/HolosTTS
- Diccionario de acentos ucraniano: https://github.com/lang-uk/ukrainian-word-stress
- kokoro-ru: https://huggingface.co/zaakirio/kokoro-ru
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Diccionarios de acentos ruso: https://huggingface.co/ruaccent/accentuator
