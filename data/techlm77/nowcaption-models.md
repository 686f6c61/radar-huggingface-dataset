# Techlm77/nowcaption-models

## Resumen

NowCaption models es una colección de modelos de reconocimiento automático del habla (ASR) en streaming, empaquetados en formato ONNX con cuantización int8 para su uso con la librería sherpa-onnx. Los desarrolla Techlm77 como base del proyecto NowCaption, una aplicación de subtítulos en directo que se ejecuta localmente en el ordenador del usuario, y de NowCaption Web, la misma funcionalidad dentro del navegador sin enviar audio a ningún servidor.

La colección cubre 21 idiomas (inglés, checo, danés, alemán, griego, español, persa, finés, francés, croata, húngaro, italiano, japonés, neerlandés, polaco, portugués, rumano, ruso, eslovaco, sueco, ucraniano y chino mandarín), cada uno en su propia carpeta con versiones independientes. El modelo inglés es un ajuste fino del FastConformer streaming de NVIDIA (NeMo) con 80 ms de look-ahead; el resto de idiomas se distribuyen como paquetes de la aplicación de escritorio (nowcaption-XX-vN) con sus propios ficheros de reconocimiento, puntuación y mayúsculas.

Su relevancia radica en que son modelos ligeros (el paquete chino ocupa 181 MB y consume unos 410 MB de RAM) que corren en CPU con un solo hilo, lo que permite subtitulado en tiempo real en dispositivos sin GPU y en el propio navegador, con licencia CC-BY-4.0. El repositorio completo ocupa 3,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer + transducer (RNN-T) en streaming; el modelo inglés es un fine-tune del FastConformer streaming de NVIDIA |
| Parametros totales | no disponible (el paquete chino v3 tiene 24 capas de encoder y 181 MB en int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (streaming con 80 ms de look-ahead en el modelo inglés) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | 21: en, cs, da, de, el, es, fa, fi, fr, hr, hu, it, ja, nl, pl, pt, ro, ru, sk, sv, uk, zh |
| Licencia | CC-BY-4.0 (el módulo de puntuación inglés Edge-Punct-Casing es Apache-2.0) |
| Formato de pesos | ONNX (int8) para sherpa-onnx |

## Arquitectura y entrenamiento

Los modelos son transducers (RNN-T) con encoder FastConformer en modo streaming, empaquetados como grafos ONNX cuantizados a int8 para sherpa-onnx. El modelo inglés (`english-v4/`) es un ajuste fino del modelo streaming de NVIDIA `stt_en_fastconformer_hybrid_large_streaming_multi` del equipo NeMo, con 80 ms de look-ahead. Los modelos del resto de idiomas se distribuyen como paquetes de la aplicación de escritorio con versiones numeradas (por ejemplo, `portuguese-v8/`, `polish-v5/`, `spanish-v4/`, `chinese-mandarin-v3/`), lo que indica iteraciones sucesivas de entrenamiento y ajuste.

No se dispone de información sobre el número de tokens de entrenamiento, la composición de los datasets ni si se emplearon técnicas de RLHF o DPO. Como innovaciones destacables, los modelos escriben puntuación, mayúsculas y dígitos de forma autónoma en la mayoría de idiomas; el modelo chino incluye un fichero `hotwords.txt` con 50.000 palabras comunes para búsqueda por haz con 2 rutas (hotwords de sherpa-onnx, tokenizador `cjkchar`, score 0,5). El módulo `english-punctuation/` (Edge-Punct-Casing de frankyoujian, empaquetado por k2-fsa como `sherpa-onnx-online-punct-en-2024-08-06`) añade puntuación y mayúsculas al inglés.

## Capacidades

- Reconocimiento de voz en streaming en tiempo real con 80 ms de look-ahead en inglés.
- Subtitulado en directo de audio del micrófono, vídeos, llamadas o pestañas del navegador.
- Ejecución en CPU con un solo hilo, sin GPU y sin envío de audio a servidores.
- 21 idiomas con modelos independientes por idioma.
- Puntuación, mayúsculas y dígitos generados por el propio modelo en la mayoría de idiomas.
- Chino mandarín con caracteres simplificados y puntuación de ancho completo (，。？！、：；), números en numerales chinos y palabras latinas tal como se pronuncian.
- Japonés con kanji y kana sin espacios entre palabras y puntuación japonesa (、。？！).
- Persa con escritura de derecha a izquierda, puntuación y dígitos propios.
- Soporte de hotwords en chino mediante búsqueda por haz (50.000 palabras, 2 rutas, score 0,5).
- Integración desde Python, JavaScript, Rust y otros lenguajes a través de sherpa-onnx.
- Ejecución en navegador (Chrome, Edge, Firefox) mediante NowCaption Web.

## Casos de uso

- Subtitulado en directo de reuniones y videollamadas: el modelo transcribe el audio del micrófono o de una pestaña en streaming con 80 ms de look-ahead, suficiente para mostrar subtítulos con latencia perceptualmente baja sin enviar audio a la nube.
- Accesibilidad para personas con discapacidad auditiva: NowCaption Web descarga el modelo una vez en el navegador y genera subtítulos locales de vídeos o llamadas, cumpliendo requisitos de privacidad al no salir el audio del dispositivo.
- Transcripción de vídeos y contenido multimedia en 21 idiomas: cada carpeta de idioma permite procesar grabaciones con puntuación y mayúsculas automáticas, útil para generar subtítulos en plataformas o archivos.
- Aplicaciones de escritorio sin GPU: el modelo chino v3 ocupa 181 MB y unos 410 MB de RAM en CPU con un hilo, lo que permite integrar ASR en portátiles modestos o equipos industriales sin acelerador.
- Asistentes de voz y dictado offline: la integración con sherpa-onnx desde Python, JavaScript o Rust facilita incorporar dictado por voz en aplicaciones de escritorio que deben funcionar sin conexión.
- Análisis de llamadas y atención al cliente en local: el modelo transcribe conversaciones en el propio equipo, lo que permite extraer texto para búsqueda o análisis sin exponer datos personales a servicios externos.
- Sistemas de kiosco o punto de venta multilingües: con modelos por idioma y bajo consumo de CPU, se pueden desplegar interfaces por voz en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU con un solo hilo; no requiere GPU.
- VRAM estimada: no aplica (ejecución en CPU). El paquete chino v3 consume aproximadamente 410 MB de RAM.
- GPU recomendadas: no disponibles ni necesarias; el diseño está orientado a CPU.
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU dedicada.
- Opciones de despliegue: sherpa-onnx (Python, JavaScript, Rust y otros lenguajes), NowCaption (aplicación de escritorio en Linux) y NowCaption Web (navegador Chrome, Edge o Firefox).
- Latencia y throughput: no disponibles; el modelo inglés declara 80 ms de look-ahead en streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NowCaption models (esta ficha) | no disponible (181 MB int8 en chino v3) | streaming, 80 ms look-ahead (inglés) | sin benchmarks publicados | CC-BY-4.0 | Hugging Face, sherpa-onnx, navegador |
| NVIDIA FastConformer streaming (`stt_en_fastconformer_hybrid_large_streaming_multi`) | no disponible en la información | streaming | sin datos en la información | no disponible en la información | Hugging Face (NeMo) |
| Edge-Punct-Casing (`sherpa-onnx-online-punct-en-2024-08-06`) | no disponible | no aplica (puntuación) | sin datos en la información | Apache-2.0 | Hugging Face, k2-fsa |

El modelo inglés de NowCaption es un ajuste fino del FastConformer streaming de NVIDIA, por lo que comparte arquitectura base con él; la diferencia principal es el empaquetado int8 ONNX para sherpa-onnx y la orientación a ejecución en CPU y navegador.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que no hay métricas objetivas de precisión (WER) por idioma.
- No está probado en dispositivos Apple; el propio autor pide abrir un issue si algo falla en esas plataformas.
- El modelo inglés depende de un módulo de puntuación separado (Edge-Punct-Casing, Apache-2.0) para mayúsculas y puntuación.
- El modelo chino escribe números mayoritariamente como numerales chinos y palabras latinas tal como se pronuncian, lo que puede requerir postprocesado según el caso de uso.
- La licencia CC-BY-4.0 exige atribución; el módulo de puntuación inglés tiene licencia Apache-2.0 independiente.
- Al ser modelos de streaming con 80 ms de look-ahead, la precisión puede ser inferior a la de modelos offline de mayor tamaño.
- No se dispone de información sobre sesgos, datos de entrenamiento ni riesgos de alucinación específicos de ASR.
- El repositorio completo ocupa 3,2 GB, aunque cada idioma se descarga por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Techlm77/nowcaption-models
- Repositorio NowCaption: https://github.com/Techlm77/NowCaption
- Demo web: https://web.nowcaption.co.uk/
- Issues: https://github.com/Techlm77/NowCaption/issues
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo base inglés (NVIDIA FastConformer streaming): https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
- Edge-Punct-Casing: https://github.com/frankyoujian/Edge-Punct-Casing
