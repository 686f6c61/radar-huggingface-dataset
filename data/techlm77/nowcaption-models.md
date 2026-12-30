# Techlm77/nowcaption-models

## Resumen

NowCaption models es una colección de modelos de reconocimiento automático del habla (ASR) en streaming, publicada por el desarrollador Techlm77 bajo el paraguas del proyecto NowCaption. Su propósito es generar subtítulos en directo de forma totalmente local: los modelos se ejecutan en CPU, en un único hilo, sin enviar audio a ningún servidor. Están empaquetados como ONNX en int8 para la librería sherpa-onnx, lo que permite integrarlos tanto en aplicaciones de escritorio (Linux) como en el navegador (Chrome, Edge y Firefox) o incluso en una Raspberry Pi 5.

La colección cubre 29 idiomas mediante carpetas independientes por lengua (inglés, español, francés, alemán, chino mandarín, árabe, hindi, japonés, entre otros). El modelo inglés v4 es un fine-tune del FastConformer streaming de NVIDIA (NeMo) con 80 ms de look-ahead; el chino mandarín v3 emplea un encoder de 24 capas y unos 181 MB. El repositorio completo ocupa 4,1 GB y se distribuye con licencia CC-BY-4.0, salvo el módulo de puntuación inglés, que es Apache-2.0.

Su relevancia actual radica en que ofrece subtitulado en tiempo real de baja latencia y con requisitos de hardware mínimos, una alternativa práctica a los servicios ASR en la nube para privacidad, accesibilidad y despliegue en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer streaming (FastConformer en inglés v4; encoder de 24 capas en chino mandarín v3) |
| Parametros totales | No disponible (tamaño del repo: 4,1 GB; chino mandarín v3: 181 MB de pesos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (streaming con 80 ms de look-ahead en inglés v4) |
| Tipos de cuantizacion | int8 (ONNX int8) |
| Idiomas soportados | 29: en, ar, bg, cs, da, de, el, es, fa, fi, fr, he, hi, hr, hu, id, it, ja, lt, nl, pl, pt, ro, ru, sk, sv, tr, uk, zh |
| Licencia | CC-BY-4.0 (puntuacion inglesa: Apache-2.0) |
| Formato de pesos | ONNX (int8) para sherpa-onnx |

## Arquitectura y entrenamiento

Los modelos son transducers (RNN-T) orientados a streaming y empaquetados en ONNX cuantizado a int8 para sherpa-onnx. El modelo inglés v4 es un fine-tune del FastConformer streaming hybrid large multi de NVIDIA (NeMo), con 80 ms de look-ahead. El modelo de chino mandarín v3 emplea un encoder de 24 capas (181 MB, unos 410 MB de RAM en ejecución) y se acompaña de un fichero `hotwords.txt` con 50.000 palabras para búsqueda por haz con 2 rutas (hotwords sherpa-onnx, `cjkchar`, score 0.5). El módulo inglés de puntuación y mayúsculas es Edge-Punct-Casing (Apache-2.0), empaquetado como `sherpa-onnx-online-punct-en-2024-08-06`.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta de los conjuntos de datos ni el uso de RLHF o DPO. Se menciona que los modelos de árabe v1 y búlgaro v1 se entrenaron en una AMD Radeon AI PRO R9700. Los modelos de varios idiomas generan por sí mismos mayúsculas, puntuación y dígitos, y el árabe y el hebreo escriben de derecha a izquierda sin marcas vocálicas.

## Capacidades

- Reconocimiento de voz en streaming de baja latencia (80 ms de look-ahead en inglés v4) con salida incremental de subtítulos.
- ASR multilingüe en 29 idiomas, con carpetas y versiones específicas por lengua.
- Puntuación, mayúsculas y dígitos generados por el propio modelo en la mayoría de los idiomas; módulo de puntuación inglés independiente.
- Soporte de caracteres no latinos: chino simplificado con puntuación de ancho completo, árabe y hebreo de derecha a izquierda, hindi en Devanagari con danda (।), japonés con kanji y kana sin espacios.
- Hotwords para guiar el decodificado (por ejemplo, 50.000 palabras en chino mandarín).
- Ejecución en CPU en un solo hilo, sin envío de audio a servidores.
- Integración mediante sherpa-onnx desde Python, JavaScript, Rust y otras plataformas; uso en navegador (Chrome, Edge, Firefox).
- No consta soporte de tool calling, agentes ni visión: es un modelo especializado en ASR.

## Casos de uso

- Subtitulado en directo de vídeos y pestañas en el navegador: la demo web (web.nowcaption.co.uk) permite elegir idioma y subtitular vídeo, llamadas o pestañas con los modelos int8, sin cuenta y procesando el audio en el dispositivo.
- Aplicación de escritorio de subtítulos en Linux: el paquete NowCaption usa estos mismos modelos y carpetas (por ejemplo, `nowcaption-es-v?`) para generar subtítulos locales en tiempo real sin conectividad.
- Dispositivos de borde: en Raspberry Pi 5 los modelos consumen aproximadamente un quinto de un núcleo con la misma precisión que en un PC (medición publicada por idioma), lo que los hace aptos para quioscos, salas de reunión o dispositivos accesibles.
- Accesibilidad para personas sordas o con discapacidad auditiva: subtitulado continuo de vídeos, clases o reuniones en local, preservando la privacidad del audio.
- Transcripción de llamadas y reuniones en tiempo real: el streaming con look-ahead bajo permite mostrar texto conforme se habla, con puntuación y mayúsculas del propio modelo.
- Integración en aplicaciones propias: mediante sherpa-onnx (Python, JavaScript, Rust) se pueden incrustar los modelos en herramientas de transcripción, grabadoras o pipelines de procesamiento de audio sin infraestructura de servidor.
- Procesamiento masivo con privacidad: al no requerir red ni GPU, encaja en flujos de transcripción on-premise donde el audio no puede salir del entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona mediciones de precisión y uso de CPU en Raspberry Pi 5 por idioma, pero no se incluyen cifras (WER, latencia) en los datos proporcionados.

## Requisitos de hardware

- Inferencia en CPU, en un único hilo; no requiere GPU.
- Chino mandarín v3: 181 MB de pesos ONNX int8 y unos 410 MB de RAM en ejecución.
- Repo completo: 4,1 GB (todos los idiomas y versiones).
- Raspberry Pi 5: alrededor de un quinto de un núcleo, con precisión equivalente a un PC (según la model card).
- Modelos de árabe v1 y búlgaro v1 entrenados en AMD Radeon AI PRO R9700 (el entrenamiento no implica requisitos de GPU para inferencia).
- Despliegue mediante sherpa-onnx (C++, Python, JavaScript, Rust) y empaquetado para la app NowCaption y el navegador.
- Latencia y throughput: no disponibles en detalle; el inglés v4 declara 80 ms de look-ahead.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato / cuantización | Licencia |
|---|---|---|---|---|
| NowCaption models | FastConformer/transducer streaming | 29 | ONNX int8 (sherpa-onnx) | CC-BY-4.0 (puntuación en: Apache-2.0) |
| nvidia/stt_en_fastconformer_hybrid_large_streaming_multi | FastConformer híbrido streaming | Inglés | NeMo (modelo base del fine-tune) | No disponible |
| sherpa-onnx-online-punct-en-2024-08-06 | Puntuación y mayúsculas | Inglés | ONNX (sherpa-onnx) | Apache-2.0 |

Los datos para una comparativa cuantitativa (WER, latencia) con alternativas no están disponibles en la información proporcionada. Estructuralmente, NowCaption se apoya en el modelo de NVIDIA como base para su inglés v4 y reutiliza el empaquetado de k2-fsa para la puntuación inglesa.

## Limitaciones y advertencias

- No se han publicado métricas de precisión (WER) en la información disponible; el rendimiento debe validarse por caso de uso.
- Primeras versiones en varios idiomas (hebreo, hindi, finés, etc.), lo que puede implicar menor robustez que en inglés v4 o chino mandarín v3.
- El árabe y el hebreo no incluyen marcas vocálicas; el hebreo es explícitamente una primera versión.
- El navegador aún no se ha probado en dispositivos Apple; pueden aparecer fallos en esas plataformas.
- Licencia CC-BY-4.0: permite uso comercial con atribución; la puntuación inglesa añade Apache-2.0 con sus propios requisitos.
- El modelo es exclusivamente de ASR: no ofrece razonamiento, tool calling, visión ni generación de texto.
- La información sobre sesgos de los conjuntos de entrenamiento no está disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Techlm77/nowcaption-models
- Aplicación NowCaption: https://github.com/Techlm77/NowCaption
- Demo web: https://web.nowcaption.co.uk/
- Mediciones en Raspberry Pi 5: https://nowcaption.co.uk/#models-pi5
- Incidencias: https://github.com/Techlm77/NowCaption/issues
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo base inglés: https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
- Edge-Punct-Casing: https://github.com/frankyoujian/Edge-Punct-Casing
