# openmirlab/ddc-onset-onnx

## Resumen

DDC onset es una conversión verificada a ONNX del modelo de detección de onsets (inicios de eventos sonoros) del proyecto Dance Dance Convolution de Chris Donahue. No se trata de un modelo de lenguaje ni de un modelo generativo de audio: es una CNN ligera especializada en detectar el instante en el que comienza un evento percusivo en una señal de audio musical. OpenMIRLab mantiene la conversión a ONNX, el exportador y un frontend JavaScript reutilizable que ejecuta el modelo íntegramente en el navegador mediante ONNX Runtime Web (WASM).

El artefacto principal es un grafo ONNX de 1.296.035 bytes (aproximadamente 1,3 MB) en FP32, opset 17, exportado con el exportador legacy de TorchScript. El modelo consume características log-mel de tres resoluciones (canónicas a 44,1 kHz) con forma `[frames, 80, 3]` y produce una curva de saliencia sigmoide por frame a 100 Hz. La ventana de análisis y el framerate están fijados por el frontend JavaScript, no por el grafo.

La relevancia de esta ficha es doble: por un lado, documenta un modelo MIR (Music Information Retrieval) de tamaño muy reducido apto para despliegue en cliente; por otro, ejemplifica un flujo de conversión con verificación de paridad numérica frente al modelo nativo original, con hashes SHA256 publicados para cada artefacto. La licencia es MIT tanto para el código como para los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red neuronal convolucional) para deteccion de onsets; exportada a grafo ONNX con contexto denso de siete frames expresado como Conv1d |
| Parametros totales | no disponible (el grafo ONNX pesa 1.296.035 bytes en FP32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de analisis definida por el frontend JS, framerate de 100 Hz, numero de frames dinamico |
| Tipos de cuantizacion | no disponible (el artefacto publicado es FP32; el exportador no cuantiza) |
| Idiomas soportados | no aplica (modelo de audio, no linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17, exportador legacy TorchScript, `dynamo=False`), FP32 |
| Entrada | `features`: float32 `[frames, 80, 3]`, log-mel de tres resoluciones |
| Salida | `salience`: float32 `[frames]`, sigmoide en 0..1 (no es confianza calibrada) |
| Frecuencia de muestreo de entrada | 44100 Hz, PCM mono float32 finito (gestionado por el frontend JS) |
| Framerate de salida | 100 Hz; frames de salida = `ceil((samples+512)/441)` |
| Dificultad | fija CHALLENGE (one-hot plegado en el sesgo de la Conv1d) |

## Arquitectura y entrenamiento

La arquitectura es una CNN convolucional ligera del proyecto Dance Dance Convolution (Donahue, Lipton y McAuley, ICML 2017). El modelo original procesa audio en chunks y emplea una capa densa con contexto de siete frames; la conversión a ONNX vectoriza ese procesamiento por chunks y expresa el contexto denso como una `Conv1d`, plegando únicamente el one-hot fijo de dificultad CHALLENGE en el sesgo de dicha capa. Según la model card, la conversión no modifica los valores aprendidos ni aplica cuantización: es una reexpresión estructural del mismo cómputo.

El entrenamiento original se realizó sobre audio y anotaciones de colocación de pasos de Dance Dance Revolution, según la documentación de Chris Donahue. La model card advierte explícitamente que el rehosting de los pesos no redistribuye el audio de entrenamiento y que la publicación no incluye datos de entrenamiento ni grabaciones de test. La verificación de la conversión se apoya en fixtures de paridad de implementación (percusión sintética determinista y dos grabaciones con licencia a 6, 12 y 36 segundos, longitudes no enteras y cola de silencio), con error máximo de saliencia `<=1e-4` y frames de onset seleccionados idénticos a los del modelo nativo. La model card subraya que estos fixtures no constituyen un benchmark nuevo de precisión de detección de onsets.

El exportador (`tools/export_onnx.py`) genera una copia de exportación separada, y el staging solo se promueve si todos los fixtures solicitados pasan. Los hashes de modelo, fuente y fixtures, junto con las herramientas, se registran en `verification.json`. El commit fuente de la conversión es `4c8d685103c91c9a129504638d5898b2e319ccc7` (historial Git privado), y se publica un `source.tar.gz` saneado y con licencia que contiene el código de inferencia, los checkpoints MIT originales, el exportador y la entrada JS.

## Capacidades

- Deteccion de onsets (inicios de eventos percusivos) en audio musical, no beat tracking.
- Salida de saliencia por frame a 100 Hz en el rango 0..1, apta para peak picking nativo en el frontend.
- Acepta PCM mono float32 finito a 44,1 kHz; el frontend JS gestiona el remuestreo y el cálculo exacto de las tres resoluciones log-mel.
- Numero de frames dinamico: la longitud de entrada no está fijada en el grafo.
- Ejecución en navegador mediante ONNX Runtime Web (WASM) en CPU; ruta verificada únicamente en Chromium con ORT-Web 1.23.2.
- Umbral de música configurable en 0..1 (por defecto 0,20) en el frontend JS.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Anotación automática de onsets en herramientas DAW basadas en navegador: el modelo, de 1,3 MB, se ejecuta íntegramente en el cliente sin enviar audio a un servidor, lo que permite marcar inicios de golpes en una pista para su posterior edición.
- Segmentación rítmica en aplicaciones de educación musical: detección de ataques para evaluar la precisión temporal de un intérprete en ejercicios de percusión, aprovechando la salida a 100 Hz y el peak picking nativo.
- Preprocesado para transcripción de batería: la curva de saliencia sirve como entrada a un clasificador posterior de tipo de golpe, ejecutándose en el navegador dentro de un pipeline de MIR ligero.
- Sincronización de visuales con audio en instalaciones web: los onsets detectados en tiempo de cliente pueden disparar animaciones o efectos en una página, sin backend ni latencia de red.
- Herramientas de práctica para juegos rítmicos: generación de mapas de notas a partir de una canción subida por el usuario, usando la dificultad fija CHALLENGE del grafo.
- Investigación reproducible en MIR: el paquete incluye exportador, fixtures de paridad y hashes SHA256, lo que permite auditar la conversión y comparar la salida ONNX con el modelo nativo en un entorno controlado.
- Prototipado de frontends de audio en el navegador: el frontend JS y el `source.tar.gz` sirven como base para integrar modelos ONNX de audio con ONNX Runtime WASM en aplicaciones web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de paridad de implementación frente al modelo nativo (error máximo de saliencia `<=1e-4` y frames de onset seleccionados idénticos en los fixtures descritos), que no equivalen a una evaluación de precisión de detección de onsets.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la ruta verificada, que es CPU WASM en navegador; el grafo ONNX ocupa 1,3 MB en FP32.
- GPU recomendadas: no disponibles para la ruta verificada; WebGPU figura como no verificado en la model card.
- Cabe en cualquier equipo capaz de ejecutar Chromium con ONNX Runtime Web 1.23.2; no se han verificado móviles ni otros navegadores.
- Opciones de despliegue: ONNX Runtime Web (WASM) en Chromium, con los assets servidos desde `resolve/<commit>/<file>` de Hugging Face y configuración de assets fijada por commit. La publicación npm no es necesaria. Hugging Face aloja ficheros, no un servicio de inferencia HTTP.
- Latencia y throughput: no disponibles; la model card no publica cifras de rendimiento.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion de onsets ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- La salida de saliencia no es una confianza calibrada; el umbral por defecto de 0,20 es un punto de partida histórico sobre un conjunto de datos pequeño, no un valor óptimo universal.
- El modelo realiza detección de onsets, no beat tracking; no debe usarse para estimar tempo o compás.
- La ventana de análisis no implica localización de eventos con precisión de muestra ni un retardo de evento garantizado.
- Solo se reclama la ruta verificada en Chromium CPU WASM con ORT-Web 1.23.2; móvil, otros navegadores, WebGPU, conversión arbitraria de frecuencia de entrada y streaming quedan sin verificar.
- El grafo usa dificultad fija CHALLENGE; no es configurable en el modelo exportado.
- El entrenamiento original se basó en audio y anotaciones de Dance Dance Revolution; el rehosting no redistribuye ese audio, y la publicación no incluye datos de entrenamiento ni grabaciones de test.
- El commit fuente de la conversión es privado; los usuarios anónimos no pueden inspeccionarlo directamente, aunque se publica un `source.tar.gz` saneado con hashes.
- Licencia MIT: se debe preservar el LICENSE y la atribución a la fuente original (Chris Donahue) y a OpenMIRLab.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la saliencia puede producir falsos positivos en pasajes con percusión ambigua; no se han publicado métricas de precisión para cuantificarlo.

## Enlaces

- Hugging Face: https://huggingface.co/openmirlab/ddc-onset-onnx
- Repositorio upstream original: https://github.com/chrisdonahue/ddc_onset (commit `d02aad36297a90e00848c32f6492fad1b43b7912`)
- Paper: Donahue, Lipton y McAuley, "Dance Dance Revolution", ICML 2017 (citado en la model card)
- Snapshot de código fuente: `source.tar.gz` (1.282.706 bytes, SHA256 `07c78291e6229613fcac363a870eba0db6b2d5977a937ea7815c530d5e58f958`) publicado en el repositorio de Hugging Face
- Documentación del frontend JS: `js/README.md` dentro del snapshot de código fuente
- Verificación: `verification.json` en el repositorio de Hugging Face
