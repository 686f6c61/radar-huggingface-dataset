# Techlm77/nowcaption-models

## Resumen

NowCaption models es una coleccion de modelos de reconocimiento automatico del habla (ASR) en streaming publicada por Techlm77, disenada para generar subtitulos en directo ejecutandose integramente en el dispositivo del usuario. Los modelos se distribuyen como ficheros ONNX cuantizados a int8 para la libreria sherpa-onnx y estan pensados para correr sobre CPU, incluso con un solo hilo, sin enviar audio a ningun servidor.

La coleccion cubre 24 idiomas, entre ellos el castellano, con carpetas independientes por idioma (por ejemplo `english-v4/`, `german-v4/`, `french-v4/`, `portuguese-v8/` y versiones para chino mandarin, japones, persa, hebreo, croata, checo, danes, neerlandes, finlandes, griego, hungaro, italiano, polaco, rumano, ruso, eslovaco, sueco, turco y ucraniano). El modelo ingles v4 es un ajuste fino del FastConformer streaming de NVIDIA con 80 ms de look-ahead; el modelo chino v3 declara 24 capas de encoder y 181 MB en disco con unos 410 MB de RAM.

Su relevancia practica radica en la combinacion de baja latencia, ejecucion local y licencia permisiva CC-BY-4.0: permite integrar subtitulado en vivo en navegador, aplicaciones de escritorio o pipelines propios sin dependencia de APIs de terceros. El repositorio ocupa 3,4 GB y tiene 281 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer + transducer (streaming); paquetes ONNX para sherpa-onnx |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo streaming por ventanas; look-ahead de 80 ms en english-v4) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | 24: en, cs, da, de, el, es, fa, fi, fr, he, hr, hu, it, ja, nl, pl, pt, ro, ru, sk, sv, tr, uk, zh |
| Licencia | CC-BY-4.0 (modelos principales); Apache-2.0 para el paquete de puntuacion ingles `english-punctuation/` |
| Formato de pesos | ONNX (int8) para sherpa-onnx |

## Arquitectura y entrenamiento

Los modelos siguen una arquitectura transducer sobre un encoder FastConformer orientado a streaming. En el caso de `english-v4/`, la model card indica que se trata de un ajuste fino del modelo `nvidia/stt_en_fastconformer_hybrid_large_streaming_multi` del equipo NeMo, con un look-ahead de 80 ms, lo que equilibra latencia y calidad en transcripcion en tiempo real. Para el chino mandarin v3 se detalla que el encoder tiene 24 capas, pesa 181 MB y consume unos 410 MB de RAM, con soporte de hotwords (`hotwords.txt` con 50 000 palabras y busqueda por haz con 2 caminos, esquema `cjkchar`, score 0,5).

Los modelos generan ellos mismos mayusculas, puntuacion y digitos en la mayoria de los idiomas; el paquete `english-punctuation/` (Edge-Punct-Casing, Apache-2.0) se puede usar como postprocesador complementario. No se dispone en la informacion proporcionada de detalles sobre volumen de datos de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Reconocimiento de voz en streaming con baja latencia (look-ahead de 80 ms en ingles v4).
- Transcripcion en 24 idiomas, incluido castellano, con carpetas y versiones independientes por idioma.
- Puntuacion, mayusculas y digitos generados por el propio modelo en la mayoria de los idiomas.
- Escritura en scripts no latinos: chino simplificado con puntuacion de ancho completo, japones con kanji y kana, persa y hebreo de derecha a izquierda (hebreo sin puntos de vocalizacion).
- Soporte de hotwords y busqueda por haz en el modelo chino mandarin v3 (50 000 palabras, `cjkchar`, score 0,5).
- Ejecucion en CPU, incluso con un solo hilo, mediante sherpa-onnx (int8 ONNX).
- Uso desde Python, JavaScript, Rust y otros lenguajes a traves de sherpa-onnx.
- Capacidades de subtitulado en directo sobre video, llamadas o pestanas de navegador (segun la model card).
- No se declaran capacidades de vision, audio generativo, tool calling ni agentes; es un modelo exclusivamente ASR.

## Casos de uso

- Subtitulado en directo en navegador: los modelos corren en Chrome, Edge o Firefox con sherpa-onnx y sin envio de audio a servidores, lo que permite ofrecer transcripcion en tiempo real de videos o pestanas con privacidad por diseno.
- Aplicacion de escritorio con captions locales: el proyecto NowCaption en Linux usa estos mismos modelos en formato paquete (`nowcaption-<idioma>-v<N>`), util para usuarios que quieren transcripcion sin cuenta ni conexion permanente.
- Transcripcion de reuniones y llamadas en castellano: el paquete espanol puede integrarse en pipelines de captura de audio para generar actas o subtitulos, ejecutandose en CPU sin GPU dedicada.
- Busqueda de palabras clave en audio grabado: el uso de hotwords en el modelo chino y el streaming por ventanas permiten detectar terminos especificos en emisiones o podcasts con un coste de computo muy bajo.
- Integracion en aplicaciones propias en Rust, Python o JavaScript: la API de sherpa-onnx permite embarcar ASR local en herramientas de linea de comandos o extensiones, evitando costes de API y latencia de red.
- Accesibilidad y apoyo a personas con discapacidad auditiva: los modelos pueden generar subtitulos sobre contenido en directo en el dispositivo, con licencia CC-BY-4.0 que permite redistribucion en productos derivados con atribucion.
- Sistemas embebidos o de bajo consumo: el requisito de ejecucion en un unico hilo de CPU y el formato int8 lo hacen viable en dispositivos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia estimada: los modelos estan cuantizados a int8 y pensados para ejecutarse en CPU con un solo hilo. Para el modelo chino mandarin v3 la model card indica 181 MB en disco y aproximadamente 410 MB de RAM.
- GPU recomendadas: no se requieren; la model card enfatiza ejecucion en CPU. No se especifican GPUs recomendadas.
- Ejecucion en GPU de consumo: no aplica ni se documenta; los modelos estan disenados para CPU.
- Opciones de despliegue: sherpa-onnx (libreria oficial de k2-fsa), con integraciones en Python, JavaScript y Rust; el proyecto NowCaption lo usa como paquete de escritorio y el servicio web como descarga para navegador.
- Latencia y throughput estimados: no disponibles; la model card solo indica streaming con look-ahead de 80 ms en el modelo ingles v4 y ejecucion en un hilo de CPU.
- Tamano del repositorio completo: 3,4 GB (todos los idiomas y versiones).

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Cuantizacion | Licencia | Ejecucion local |
|---|---|---|---|---|---|
| Techlm77/nowcaption-models | FastConformer transducer streaming (sherpa-onnx) | 24 | int8 ONNX | CC-BY-4.0 | CPU, un hilo |
| nvidia/stt_en_fastconformer_hybrid_large_streaming_multi | FastConformer hybrid (NeMo) | Ingles | no disponible | CC-BY-4.0 (segun referencia de la model card) | Requiere NeMo/PyTorch, GPU recomendada |
| sherpa-onnx-online-punct-en-2024-08-06 (Edge-Punct-Casing) | Postprocesado de puntuacion | Ingles | no disponible | Apache-2.0 | CPU |

No se dispone de comparativas detalladas con otros motores ASR en streaming (por ejemplo, Whisper streaming o Vosk) en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks de WER ni metricas objetivas en la informacion disponible, por lo que no se puede cuantificar la calidad frente a alternativas.
- El soporte de Apple (Safari, macOS, iOS) no esta probado segun la model card del servicio web, aunque la libreria subyacente es ONNX/sherpa-onnx.
- El modelo de hebreo v1 esta declarado como primera version y escribe sin puntos de vocalizacion, lo que puede afectar la legibilidad.
- El modelo de chino mandarin v3 representa los numeros mayoritariamente como numerales chinos, no como digitos arabigos.
- Al ser modelos cuantizados a int8, pueden producirse errores de transcripcion en audio con ruido o acentos no representados en el entrenamiento; la cuantizacion int8 puede degradar precision frente a los modelos originales en punto flotante.
- La licencia CC-BY-4.0 exige atribucion al autor y permite uso comercial, pero el paquete de puntuacion ingles se distribuye bajo Apache-2.0, con condiciones distintas.
- No se dispone de informacion sobre el dataset de entrenamiento ni sobre sesgos linguisticos o dialectales; los modelos parecen orientados a habla estandar en cada idioma.
- La model card no documenta requisitos de memoria por idioma mas alla del modelo chino; habra que medir el consumo real antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Techlm77/nowcaption-models
- Demo web: https://web.nowcaption.co.uk/
- Repositorio NowCaption: https://github.com/Techlm77/NowCaption
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Repositorio Edge-Punct-Casing: https://github.com/frankyoujian/Edge-Punct-Casing
- Modelo base NVIDIA FastConformer: https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
- Carpeta english-v4: https://huggingface.co/Techlm77/nowcaption-models/tree/main/english-v4
- Carpeta chinese-mandarin-v3: https://huggingface.co/Techlm77/nowcaption-models/tree/main/chinese-mandarin-v3
