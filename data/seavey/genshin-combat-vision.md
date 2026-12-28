# seavey/genshin-combat-vision

## Resumen

Genshin Combat Vision es una coleccion de cuatro modelos ONNX ligeros publicada por el usuario seavey para extraer eventos de combate a partir de grabaciones de video de *Genshin Impact* en PC (formato 16:9). El paquete no es un modelo generativo, sino un pipeline de vision por computador que combina deteccion de objetos, OCR de digitos y redes temporales para reconstruir la linea de tiempo de dano flotante, cambios de personaje activo y lanzamientos de habilidades E y Q sin depender de registros de combate internos del juego.

La relevancia practica esta en que funciona sobre video estandar de partidas reales grabadas con OBS, sin necesidad de escenarios de prueba ni de la barra de registro de combate, y esta disenado para ejecutarse en CPU. El conjunto lo componen `floating_dmg_yolo_v2.onnx` (10,4 MiB), `floating_dmg_ocr_v2.onnx` (5,2 MiB), `hud_encoder_v3.onnx` (4,1 MiB) y `hud_temporal_v3_1a.onnx` (1,5 MiB), acompanados de un fichero de umbrales calibrados.

El proyecto acompanante es `B1anker/genshin-axis`, cuyo comando `bun run read:combat` consume estos pesos. El repositorio se publico el 28 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado del repositorio es de 0,0 GB (los pesos suman aproximadamente 21,2 MiB segun la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline heterogeneo: detector YOLO11n (deteccion de objetos), CRNN de reconocimiento de digitos, CNN codificadora de HUD por fotograma y red temporal de 98 dimensiones (stage-2) |
| Parametros totales | No disponible (pesos ONNX de 10,4 MiB, 5,2 MiB, 4,1 MiB y 1,5 MiB; no se indica el numero de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica como modelo de lenguaje; la red temporal de stage-2 opera sobre secuencias de embeddings de HUD (98 dimensiones) |
| Tipos de cuantizacion | No disponible (los ficheros se distribuyen ya en formato ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible; el OCR esta restringido al alfabeto de digitos `0-9` mas un token de rechazo `X` |
| Licencia | AGPL-3.0 como licencia paraguas del repositorio; tres modelos y el JSON de metadatos son MIT (ver advertencias) |
| Formato de pesos | ONNX; metadatos en JSON (`hud_v3_1a_meta.json`) |

Ficheros incluidos segun la model card:

| Fichero | Tamano | Proposito | Licencia base |
|---|---|---|---|
| `floating_dmg_yolo_v2.onnx` | 10,4 MiB | Detector de dano flotante de 2 clases (`0: damage`, `1: non_damage` para texto de reaccion y `+healing`) | AGPL-3.0 (fine-tune de Ultralytics YOLO11n) |
| `floating_dmg_ocr_v2.onnx` | 5,2 MiB | CRNN de digitos (`0-9` + token `X`), entrada `48x224` BGR, pad izquierdo de 8 px, cubre los 8 elementos y numeros de 7 digitos | MIT (entrenado desde cero) |
| `hud_encoder_v3.onnx` | 4,1 MiB | Codificador CNN de HUD por fotograma (E `96x80`, Q `96x80`, 4 slots de party `4x48x96`) a embeddings, estado de 5 clases, flags de cooldown y regresor continuo de cooldown de E | MIT (desde cero) |
| `hud_temporal_v3_1a.onnx` | 1,5 MiB | Red temporal agnostica al personaje de 98 dimensiones: slot activo suavizado, picos de inicio de casteo de E y Q, probabilidades de tap de E | MIT (desde cero) |
| `hud_v3_1a_meta.json` | 1,7 KiB | Umbrales de decodificacion calibrados en validacion (`th_e`, `th_q`, espaciado de NMS) y metricas de benchmark | MIT |

## Arquitectura y entrenamiento

El pipeline se divide en dos ramas. La rama de dano flotante usa un detector YOLO11n de dos clases fine-tuneado (clase `damage` frente a `non_damage`, que agrupa texto de reacciones y `+healing`) seguido de un CRNN de reconocimiento de digitos entrenado desde cero en PyTorch, con entrada BGR de `48x224`, pad izquierdo de 8 pixeles y un token de rechazo `X` para descartar distractoridades. La rama de HUD es un sistema de dos etapas: un codificador CNN procesa por fotograma los recortes de las habilidades E y Q (`96x80`) y de los cuatro slots de la party (`4x48x96`), produciendo embeddings, un estado de 5 clases, flags de cooldown y una regresion continua del cooldown de E; despues, una red temporal agnostica al personaje de 98 dimensiones suaviza el slot activo (puenteando las cinemáticas de Q) y detecta picos de inicio de casteo de E y Q asi como probabilidades de tap de E.

El entrenamiento de la rama HUD se realizo sobre 39 combates etiquetados con pulsaciones fisicas reales registradas por OBS (los recortes de HUD excluyen estrictamente las superposiciones de teclas) mas 8 combates auditados en 2K, lo que suma 77.911 fotogramas de entrenamiento, 674 eventos E, 244 eventos Q y 52.547 fotogramas con cooldown continuo. Para la evaluacion zero-shot se reservaron 2 combates en 2K con personajes completamente no vistos (`neuvillette`, `sandrone`). No se documenta el numero de tokens, la composicion del dataset de la rama de dano ni el uso de RLHF/DPO, dado que no es un modelo de lenguaje. La decodificacion final emplea umbrales calibrados en validacion y espaciado NMS, y el runtime de referencia integra fusion con superposiciones de teclas de OBS y seguimiento multi-fotograma.

## Capacidades

- Deteccion de numeros de dano flotante en pantalla mediante YOLO11n, distinguiendo dano de texto de reaccion y de curacion.
- Reconocimiento OCR de digitos de dano con rechazo de distractores, soporte para los 8 elementos y numeros de hasta 7 digitos.
- Extraccion de la linea de tiempo de casteos E y Q y de la probabilidad de tap de E.
- Seguimiento del slot activo de la party (4 slots) con suavizado temporal y puenteo de cinemáticas de Q.
- Deteccion de flags de cooldown y regresion continua del cooldown de la habilidad E.
- Fusion opcional con superposiciones de pulsaciones de teclas registradas por OBS para reducir falsos positivos.
- Procesamiento puramente offline sobre fotogramas de video: no interactua con memoria, procesos ni entradas del juego.
- Ejecucion en CPU: los cuatro modelos suman aproximadamente 21,2 MiB en ONNX.
- No soporta tool calling, function calling, razonamiento multi-paso ni otras capacidades propias de modelos de lenguaje.

## Casos de uso

- Analisis de DPS en grabaciones de partidas: el pipeline detecta cada numero de dano flotante y lo OCRiza, permitiendo reconstruir series temporales de dano por instante a partir de videos de OBS sin barra de registro de combate.
- Auditoria de rotaciones y tiempos de casteo: la rama HUD temporal marca los picos de inicio de E y Q y el slot activo, lo que hace posible medir gaps entre habilidades y validar rotaciones en contenido de alto nivel.
- Entrenamiento de jugadores y correccion de habitos: con las lineas de tiempo de cambios de personaje y habilidades se generan informes automaticos de tiempos muertos, ticks de cooldown desaprovechados y uso de tap frente a hold en la E.
- Revision de rendimiento en contenido de fin de juego: sobre combates en 2K, la red temporal reporta cambios de personaje y casteos incluso cuando aparecen personajes que no estaban en el conjunto de entrenamiento (evaluacion zero-shot documentada).
- Investigacion sobre deteccion temporal de acciones en video de juego: los cuatro modelos y el JSON de umbrales sirven como linea base reproducible para experimentos de accion temporal y OCR en escenas de videojuegos.
- Generacion de estadisticas agregadas para comunidades de guias: el script `bun run read:combat` del proyecto `genshin-axis` produce eventos de combate que se pueden agregar por personaje, elemento o reaccion, dado que la deteccion incluye reacciones elementales.
- Reduccion de falsos positivos con fusion de entradas: cuando se dispone de grabacion de teclas de OBS, la fusion con la salida de la red temporal permite validar casteos reales frente a detecciones visuales espurias.

## Benchmarks y rendimiento

Resultados de la rama de dano flotante (v2):

| Componente | Metrica | Valor |
|---|---|---|
| `floating_dmg_yolo_v2.onnx` | mAP50 clase `damage` (validacion) | 98,9 % |
| `floating_dmg_yolo_v2.onnx` | mAP50 clase `non_damage` (validacion) | 98,6 % |
| `floating_dmg_ocr_v2.onnx` | Coincidencia exacta de cadena (validacion) | 96,44 % (1.274 / 1.321) |
| `floating_dmg_ocr_v2.onnx` | Rechazo de distractores | 96,74 % |
| Evaluacion ciega en video (registro de combate izquierdo enmascarado, tail no visto del 20 %, `stride=1`) | Precision / Recall | 86,8 % / 78,7 % |
| Evaluacion ciega en video (clip Geo Lunar-Crystallize) | Ratios medianos de dano frente a replay en Rust | 99,97 % a 100,03 % |

Resultados de la rama HUD espacio-temporal (v3_1a):

| Split de benchmark | Slot Acc | E Cast F1 | Q Cast F1 | Notas |
|---|---:|---:|---:|---|
| `ffmpeg` H.264 720p CRF30 real (Neuvillette no visto) | — | 82,8 % (MAE 18 m, `3,29 s`) | 100,0 % | Baseline OCR basada en reglas: E F1 66,7 % (`10,84 s`, 3,3x mas lenta) |
| Test zero-shot con personajes no vistos (2K limpio) | 99,57 % | 85,3 % (`29/33`, 6 FP) | 100,0 % (`13/13`, 0 FP) | 100 % de personajes no vistos |
| Test zero-shot con personajes no vistos (720p simulado) | 99,58 % | 84,1 % (`29/33`, 7 FP) | 100,0 % (`13/13`, 0 FP) | 100 % de personajes no vistos |
| Validacion gold de OBS retenida (limpio) | 98,99 % | 68,1 % (`65/94`) | 95,9 % (`35/36`) | Incluye Q de 4 estrellas sin cinemática y E multicarga |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los pesos ONNX suman aproximadamente 21,2 MiB, por lo que la huella en memoria es minima y el conjunto esta pensado para ejecutarse en CPU.
- GPU recomendadas: no disponibles; la model card no recomienda GPU concreta y enfatiza la ejecucion en CPU.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de los pesos, aunque no se documenta ningun requisito ni prueba en GPU concreta.
- Opciones de despliegue: runtime ONNX consumido por los scripts del proyecto `B1anker/genshin-axis` (`scripts/recording/floating.py`, `scripts/recording/hud_nn.py`, `scripts/recording/obs_keys.py`, `scripts/recording/combat_vision.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput estimados: no disponibles cifras globales de throughput; en la comparativa de la rama HUD, la red neuronal alcanza un MAE de 18 ms (`3,29 s`) frente a `10,84 s` de la baseline OCR basada en reglas, es decir, aproximadamente 3,3 veces mas rapida. No se indica el hardware de medida.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `seavey/genshin-combat-vision` | Pipeline de vision ONNX (deteccion + OCR + red temporal) | No disponible (pesos de 1,5 a 10,4 MiB) | Recortes de HUD `96x80`/`48x96` y OCR `48x224` | mAP50 98,9 % / 98,6 %; OCR 96,44 %; E F1 hasta 85,3 % zero-shot; Q F1 100 % zero-shot | AGPL-3.0 (paraguas) y MIT en tres componentes | Hugging Face, 0 descargas, 0 likes |
| Ultralytics YOLO11n (base del detector) | Detector de objetos generico | No disponible en la informacion proporcionada | Imagenes de entrada arbitrarias | No disponible en la informacion proporcionada | AGPL-3.0 | Publico |
| Baseline OCR basada en reglas citada en la model card | OCR + reglas sobre HUD | No aplica | Fotogramas de HUD | E F1 66,7 % (`10,84 s`) | No disponible | Incluida en el proyecto `genshin-axis` |

No se dispone de informacion sobre otros modelos comparables de deteccion de eventos de combate especificos de este juego.

## Limitaciones y advertencias

- Disenado exclusivamente para HUD de party de 4 personajes en PC con teclado y raton en relacion de aspecto 16:9; otros formatos o HUD no estan soportados.
- En fotogramas de estallido con sobreexposicion extrema o con muchos numeros de dano superpuestos sobre multiples objetivos, algunos numeros flotantes pueden quedar ocultos.
- En modo HUD ciego (red neuronal sin superposicion de teclas), el modo de apuntado cargado con arco, que oculta y restaura temporalmente el icono de E, puede disparar falsos positivos de eventos E.
- El OCR solo reconoce digitos `0-9` y un token de rechazo; no transcribe texto de reacciones ni nombres de personaje.
- La evaluacion documentada proviene de un conjunto pequeno (39 combates OBS y 8 combates auditados en 2K) y de dos personajes no vistos en zero-shot; la generalizacion a otros personajes, resoluciones o regiones grafias no esta garantizada.
- Riesgo de deriva ante cambios de interfaz, reescalado de HUD o mods visuales del juego: los recortes de HUD tienen coordenadas fijas documentadas.
- Restricciones de licencia: el repositorio se publica bajo AGPL-3.0 como licencia paraguas porque `floating_dmg_yolo_v2.onnx` es un fine-tune de Ultralytics YOLO11n (AGPL-3.0). El resto de componentes (`floating_dmg_ocr_v2.onnx`, `hud_encoder_v3.onnx`, `hud_temporal_v3_1a.onnx` y `hud_v3_1a_meta.json`) se entrenaron desde cero y pueden usarse bajo MIT. Para uso comercial hay que revisar con cuidado las obligaciones de AGPL-3.0 del detector.
- El JSON de umbrales esta calibrado en validacion; reutilizarlo en dominios distintos sin recalibrar puede degradar precision y recall.
- Al ser un proyecto con 0 descargas y 0 likes, no hay evidencia externa de uso en produccion ni soporte de la comunidad.
- Aunque la model card indica que el analisis es puramente offline y no interactua con memoria ni procesos del juego, cualquier uso debe respetar los terminos de servicio del juego y la legislacion aplicable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seavey/genshin-combat-vision
- Proyecto acompanante genshin-axis: https://github.com/B1anker/genshin-axis
- Documentacion de combate del proyecto: `docs/recording-combat.md` dentro de `B1anker/genshin-axis`
- Scripts de inferencia de referencia: `scripts/recording/floating.py`, `scripts/recording/hud_nn.py`, `scripts/recording/obs_keys.py`, `scripts/recording/combat_vision.py`
- Scripts de entrenamiento y evaluacion: `scripts/recording/ml/`
- Descarga via `huggingface_hub`: `uvx --from huggingface_hub hf download seavey/genshin-combat-vision --local-dir ./models`
- Paper, blog o demo: no disponibles en la informacion proporcionada
