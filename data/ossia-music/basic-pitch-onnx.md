# ossia-music/basic-pitch-onnx

## Resumen

Basic Pitch ONNX (Ossia) es un espejo verificado del modelo ONNX oficial de Basic Pitch de Spotify, un sistema de transcripción musical automática (AMT) publicado en ICASSP 2022. El repositorio lo mantiene `ossia-music` para su uso en inferencia local sobre CPU dentro del proyecto Ossia, y redistribuye el artefacto `nmp.onnx` fijado a un commit concreto del repositorio upstream de Spotify.

El modelo resuelve el problema de convertir audio monofónico o polifónico en representaciones simbólicas de notas MIDI: detecta activaciones de nota, inicios (onsets) y contornos de afinidad por semitono. Es relevante porque el grafo ONNX es autocontenido (la CQT armónica está embebida en el propio grafo), pesa apenas 230.444 bytes y ofrece una latencia muy baja en CPU (en torno a 8 ms por ventana de 2 segundos, con un factor de tiempo real de aproximadamente 0,004), lo que lo hace apto para procesamiento en tiempo real en dispositivos sin GPU.

No es un modelo de lenguaje: no tiene parámetros de texto, contexto conversacional ni capacidades multilingües. Su ámbito es exclusivamente la señal de audio y la transcripción a notas MIDI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para transcripción musical automática (Basic Pitch, ICASSP 2022); grafo ONNX opset 15 con CQT armónica embebida |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de entrada fija de 43.844 muestras a 22.050 Hz (aproximadamente 2 s menos un hop de 256 muestras) |
| Tipos de cuantizacion | no disponible (el artefacto distribuido es un único ONNX en float32) |
| Idiomas soportados | no aplica (modelo de audio, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`nmp.onnx`, 230.444 bytes, SHA-256 `2c3c1d144bfa61ad236e92e169c13535c880469a12a047d4e73451f2c059a0ec`) |

Contrato del grafo:

| Elemento | Nombre | Forma | Significado |
|---|---|---|---|
| Entrada | `serving_default_input_2:0` | `float32 [1, 43844, 1]` | Ventana de audio mono a 22.050 Hz |
| Salida | `StatefulPartitionedCall:1` | `[1, 172, 88]` | Activaciones de nota (MIDI 21–108) |
| Salida | `StatefulPartitionedCall:2` | `[1, 172, 88]` | Probabilidades de onset |
| Salida | `StatefulPartitionedCall:0` | `[1, 172, 264]` | Contorno de pitch (3 bins por semitono) |

## Arquitectura y entrenamiento

Basic Pitch es una red neuronal de transcripción musical automática presentada en ICASSP 2022 por Spotify. El grafo exportado a ONNX (opset 15) incluye internamente el cálculo de la transformada CQT armónica, de modo que la entrada al modelo es directamente la forma de onda de audio en float32 y no un espectrograma precalculado. La salida se estructura en 172 frames temporales y 88 clases de nota correspondientes al rango MIDI 21–108, junto con una salida de contorno de pitch de 264 bins (3 bins por semitono).

No se dispone en la información proporcionada de detalles sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o ejemplos vistos ni sobre si se aplicaron técnicas de ajuste fino específicas (RLHF no aplica a un modelo de audio). La información disponible se limita a la procedencia del artefacto: el fichero `nmp.onnx` proviene de `basic_pitch/saved_models/icassp_2022/nmp.onnx` en el repositorio `spotify/basic-pitch`, fijado al commit `fa5997af0a8210982619003269994a1be25eddf3`, y se acompaña de scripts de verificación (`checkpoints.json`, `fetch.py`, `validate.py`, `requirements.lock`) que permiten reproducir la validación.

## Capacidades

- Transcripción de audio a notas MIDI: genera activaciones de nota para el rango MIDI 21–108 (A0 a C8) en 172 frames por ventana de entrada.
- Detección de onsets: salida específica de probabilidades de inicio de nota, útil para segmentación rítmica.
- Estimación de contorno de pitch: salida de 264 bins (3 por semitono) que permite seguir la afinación continua, no solo la nota discreta.
- Procesamiento de audio polifónico: validado con un acorde de Do mayor (notas MIDI 60, 64 y 67 detectadas simultáneamente).
- Inferencia en CPU: validada con ONNX Runtime en CPU con latencias de aproximadamente 8 ms por ventana.
- Entrada de audio a 22.050 Hz mono en float32; el preprocesado CQT está integrado en el grafo.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Transcripción en tiempo real en aplicaciones de escritorio: al procesar ventanas de 2 segundos en unos 8 ms en CPU (RTF aproximado de 0,004), el modelo puede alimentar un pipeline de transcripción continua por solapamiento de ventanas sin necesidad de GPU, integrándose en herramientas como Ossia.
- Afinador y seguimiento de pitch: la salida de contorno de 264 bins (3 por semitono) permite construir un afinador polifónico que muestre la desviación de afinación en cents respecto a la nota MIDI más cercana.
- Anotación automática de grabaciones musicales: conversión de audio monofónico o polifónico a ficheros MIDI para edición posterior en DAW, con detección separada de notas y onsets que facilita el ajuste rítmico.
- Análisis de acordes y armonía: a partir de las activaciones de nota por frame se pueden agrupar notas simultáneas y clasificar acordes, útil en herramientas de análisis musical o generación de cifrados.
- Segmentación rítmica y detección de ataques: la salida de onset sirve para alinear percusión o disparar eventos en aplicaciones de música interactiva y live coding.
- Educación musical y evaluación de interpretación: comparar las notas detectadas frente a una partitura de referencia para medir precisión de notas y tiempos en prácticas instrumentales.
- Procesamiento embebido o en el navegador: al ser un ONNX de 230 KB con licencia Apache-2.0, puede desplegarse en dispositivos de recursos limitados o mediante ONNX Runtime Web para transcripción local sin servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente resultados de validación funcional con `onnx.checker` y ONNX Runtime en CPU:

| Prueba | `max_note` | Notas activas | Latencia CPU | RTF |
|---|---|---|---|---|
| `silence` | 0,1607 | ninguna | no disponible | no disponible |
| `a4_440hz` | 0,8895 | [69] | 8,1 ms | 0,0041 |
| `c_major_triad` | 0,8794 | [60, 64, 67] | 8,0 ms | 0,0040 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo validado; el modelo está pensado para ejecución en CPU. El artefacto ONNX ocupa 230.444 bytes, por lo que el consumo de memoria es mínimo (del orden de decenas de MB incluyendo el runtime).
- GPU recomendadas: no se especifican; el modelo está validado en CPU con ONNX Runtime. Cualquier GPU compatible con ONNX Runtime (CUDA, DirectML, CoreML) podría ejecutarlo, pero no hay datos de rendimiento publicados.
- GPU de consumo: no es necesario; el modelo cabe y funciona en CPU de forma nativa.
- Opciones de despliegue: ONNX Runtime (CPU validado), y en general cualquier runtime compatible con ONNX opset 15. No hay evidencia de despliegue con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de audio de este tipo.
- Latencia y throughput estimados: aproximadamente 8 ms por ventana de 43.844 muestras en CPU, con RTF de 0,0040–0,0041 según la prueba; esto equivale a procesar unas 250 ventanas por segundo en el hardware de validación (no especificado).

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Basic Pitch ONNX (Ossia) | AMT (audio a MIDI) | Audio 22.050 Hz, ventana de 43.844 muestras | Apache-2.0 | ONNX opset 15 | Espejo verificado del modelo de Spotify; 230 KB; validado en CPU |
| Basic Pitch (Spotify, upstream) | AMT (audio a MIDI) | Audio 22.050 Hz | Apache-2.0 | TensorFlow / SavedModel y ONNX | Origen del artefacto; incluye pipeline completo en Python |
| Otros modelos AMT (p. ej. MT3, Onsets and Frames) | AMT | Audio o espectrograma | no disponible en esta ficha | no disponible | No se dispone de datos comparativos verificados en la información proporcionada |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada, por lo que no se pueden establecer comparaciones cuantitativas de precisión.

## Limitaciones y advertencias

- Modelo de audio, no de texto: no admite prompts, instrucciones, tool calling ni razonamiento; cualquier expectativa de uso como LLM es incorrecta.
- Ventana de entrada fija: la entrada debe ser exactamente `[1, 43844, 1]` en float32 a 22.050 Hz; el audio más largo debe trocearse en ventanas con el solapamiento adecuado, lo que puede introducir errores en las fronteras.
- Sin datos de parámetros ni de entrenamiento: no se conoce el número de parámetros, la composición del dataset ni el rendimiento en benchmarks estándar de AMT (por ejemplo, métricas note F1 sobre datasets como MAPS o GuitarSet).
- Riesgo de falsos positivos en silencio: la validación muestra `max_note = 0,1607` en silencio, por lo que se requiere un umbral de activación para descartar notas espurias.
- Ámbito de aplicación limitado: el rango MIDI cubierto es 21–108 y el modelo está entrenado para instrumentos con contenido tonal; el comportamiento en percusión pura o audio muy ruidoso no está documentado.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución y conservación del aviso de licencia; el espejo debe mantener la procedencia upstream de Spotify.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es un espejo reciente y de nicho, sin comunidad que reporte incidencias; conviene verificar la integridad con el SHA-256 publicado.
- La búsqueda web asociada no devolvió información relevante sobre el modelo (los resultados eran sobre accesos a salas VIP de aeropuertos), por lo que no hay fuentes externas adicionales que contrasten el contenido de la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ossia-music/basic-pitch-onnx
- Repositorio upstream de Spotify Basic Pitch: https://github.com/spotify/basic-pitch
- Proyecto Ossia: https://github.com/micooz/ossia
- Commit fijado del upstream: `fa5997af0a8210982619003269994a1be25eddf3` (artefacto `basic_pitch/saved_models/icassp_2022/nmp.onnx`)
- Scripts de verificación incluidos en el repositorio: `scripts/checkpoints.json`, `scripts/fetch.py`, `scripts/validate.py`, `scripts/requirements.lock`, `scripts/README.md`
- Paper de referencia: Basic Pitch, ICASSP 2022 (no se proporciona URL directa en la información disponible)
