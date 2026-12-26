# SilenceKatharos/pianohear

## Resumen

pianohear es un modelo de transcripcion musical para piano desarrollado por SilenceKatharos, publicado bajo licencia MIT y distribuido en formato ONNX. Su tarea es la deteccion de notas (onset detection y clasificacion de teclas) en tiempo real a partir de una unica senal de microfono, devolviendo las teclas del piano que se estan pulsando en cada momento. Se publican dos variantes: `standard` (version 2.0.0, 271.492 parametros, 1,1 MB de pesos) y `small` (version 1.0.0, 29.764 parametros, 0,12 MB), con una relacion de computo de 1 frente a aproximadamente 0,25.

El modelo es relevante por su combinacion de tamano minimo, latencia baja y ejecucion en navegador: con 1,1 MB de pesos y un retardo tipico de 0,13 s en grabaciones reales de buena calidad, puede desplegarse en el dispositivo del usuario sin servidor. En la comparativa del autor obtiene un F1 en modo live de 89,5, por delante de ByteDance (86,3), Transkun (82,2) y Basic Pitch (74,8).

La arquitectura concreta, la composicion exacta del dataset de entrenamiento y el numero de tokens o horas de audio empleados no estan detallados en la informacion disponible. La model card menciona como datasets asociados `openslr/librispeech_asr` y `facebook/multilingual_librispeech`, ambos de reconocimiento de voz, sin explicar su papel en el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de deteccion de notas sobre audio; no se especifica si es transformer, CNN o hibrido) |
| Parametros totales | 271.492 (`standard` 2.0.0); 29.764 (`small` 1.0.0) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en vivo; la comparativa usa ventanas de 0,25 s tras cada nota) |
| Tipos de cuantizacion | no disponible (pesos ONNX; `standard` 1,1 MB y `small` 0,12 MB) |
| Idiomas soportados | no disponible (tarea de audio no linguistica) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo: no se indica si emplea capas convolucionales, atencion o una combinacion, ni el preprocesado espectral (por ejemplo, si la entrada es un espectrograma CQT o STFT). Lo que si se documenta es el regimen de inferencia: el modelo esta disenado para funcionar en streaming, emitiendo predicciones cada 50 ms con solo el audio ya transcurrido, sin esperar a las notas posteriores. Esa restriccion causal explica su comportamiento: puntua mejor en modo live que en transcripcion de grabaciones completas.

Sobre los datos de entrenamiento no se especifican horas de audio, composicion del corpus ni si hubo ajuste fino con refuerzo o preferencias. La model card cita los datasets `openslr/librispeech_asr` y `facebook/multilingual_librispeech` en los metadatos, pero no se describe su uso. Tampoco se documenta ningun mecanismo de decodificacion especulativa ni atencion lineal.

## Capacidades

- Deteccion de notas de piano en tiempo real a partir de una unica senal de microfono.
- Identificacion de que teclas se pulsan (clasificacion de 88 teclas implicitamente, aunque el numero exacto no se explicita), con una tasa de acierto del 99,5% en notas individuales escuchadas libremente.
- Prediccion con latencia de 0,13 s en grabaciones reales de buena calidad y ventana de decision de 0,25 s tras cada nota.
- Robustez frente a salas y microfonos simulados: F1 de 87,3 en live con condiciones acousticamente degradadas, frente a 89,5 en condiciones limpias.
- Ejecucion en navegador con los pesos tal como se publican, sin servidor.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling: el modelo es exclusivamente de clasificacion de audio.
- No se documenta soporte de agentes ni de razonamiento multi-paso.

## Casos de uso

- Aplicacion web de practica de piano: el modelo se carga en ONNX en el navegador y clasifica la senal del microfono cada 50 ms, permitiendo resaltar en pantalla la tecla pulsada con 0,13 s de retardo sin enviar audio a un servidor.
- Teclado virtual o MIDI-over-audio: al convertir el audio del piano acustico en eventos de nota, permite alimentar sintetizadores o DAWs sin hardware MIDI adicional y con latencia compatible con interpretacion en directo.
- Sistemas de evaluacion de interpretacion: comparar la secuencia de notas detectadas con la particitura de referencia para generar puntuaciones de precision y notas omitidas en ejercicios de estudiantes.
- Visualizacion educativa en conservatorios: mostrar en tiempo real que notas suenan y cuales se inventan o se pierden, aprovechando el F1 de 89,5 en modo live para retroalimentacion inmediata.
- Deteccion de notas en dispositivos de bajo consumo: con 1,1 MB de pesos y 0,10 s de computo por segundo de audio, es viable en Raspberry Pi o moviles para aplicaciones offline de transcripcion en vivo.
- Herramientas de accesibilidad musical: alimentar interfaces que representen en braille o en texto las notas que suenan en una actuacion, donde la latencia baja importa mas que la transcripcion exacta de la grabacion completa.

## Benchmarks y rendimiento

Datos extraidos de la model card (F1 en escala 0-100; `pianohear standard` 2.0.0):

| Metrica | pianohear | ByteDance | Transkun | Basic Pitch |
|---|---|---|---|---|
| Live (F1) | 89,5 | 86,3 | 82,2 | 74,8 |
| Live, salas y microfonos simulados (F1) | 87,3 | 76,7 | 81,1 | 65,3 |
| Grabacion completa (F1) | 91,7 | 88,0 | 93,7 | 78,3 |
| Grabacion completa, salas y microfonos simulados (F1) | 88,9 | 77,5 | 92,8 | 65,3 |
| Tamano del fichero de modelo | 1,1 MB | 172 MB | 56 MB | 0,23 MB |
| Tiempo de computo por 1 s de audio | 0,10 s | 0,8 s | 1,5 s | 0,04 s |
| Ejecucion en navegador (tal cual se publica) | si | no | no | si |

Notas metodologicas del autor: la prueba live comprende 21 fragmentos de 20 segundos con 3.884 notas; al anadir conciertos de MAESTRO la ventaja sobre el siguiente modelo baja de 3,3 puntos [2,0; 4,6] a 1,7 puntos [0,5; 3,0]. Los otros tres modelos no estan disenados para uso live, por lo que sus cifras en esa columna son un minimo. No se han publicado resultados de benchmarks en la informacion disponible para el modelo `small` 1.0.0 ni para `standard` 1.0.0 (este ultimo nunca fue publicado).

## Requisitos de hardware

- VRAM para inferencia: inferior a 10 MB para los pesos `standard` (1,1 MB en ONNX mas buffers activaciones); practicamente despreciable en cualquier GPU o CPU.
- GPU recomendadas: no requiere GPU. Puede ejecutarse en CPU, en navegador (WebAssembly/WebNN via ONNX) y en dispositivos embebidos.
- Cabe en cualquier GPU consumer, tambien en GPUs de gama baja, iGPUs y aceleradores de movil.
- Opciones de despliegue: runtime de ONNX (ONNX Runtime web, Python, C++), integracion en navegador; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,13 s de retardo tipico en grabaciones reales de buena calidad; 0,10 s de computo por segundo de audio; predicciones cada 50 ms y decision a 0,25 s tras cada nota.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Contexto y modo | F1 live | F1 grabacion completa | Licencia | Navegador |
|---|---|---|---|---|---|---|---|
| pianohear `standard` 2.0.0 | 271.492 | ONNX, 1,1 MB | streaming causal, 0,25 s | 89,5 | 91,7 | MIT | si |
| pianohear `small` 1.0.0 | 29.764 | ONNX, 0,12 MB | streaming causal | no disponible | no disponible | MIT | si |
| Transkun | no disponible | 56 MB | no preparado para live | 82,2 | 93,7 | no disponible | no |
| ByteDance (detector de piano) | no disponible | 172 MB | no preparado para live | 86,3 | 88,0 | no disponible | no |
| Basic Pitch | no disponible | 0,23 MB | no preparado para live | 74,8 | 78,3 | no disponible | si |

Modelos live no medidos por el autor: Mobile-AMT, Onsets and Velocities, los modelos autorregresivos de Kwon, Jeong y Nam, y el modelo de baja latencia de Hu y colaboradores.

## Limitaciones y advertencias

- En transcripcion de grabaciones completas, Transkun supera a pianohear (93,7 frente a 91,7): el modelo es causal y no espera a las notas posteriores, por lo que no es la eleccion optima para transcripcion offline de alta fidelidad.
- La prueba live que respalda la cifra de 89,5 es pequena (21 fragmentos, 3.884 notas), y la ventaja sobre el siguiente modelo se reduce al anadir MAESTRO; no se han medido los otros detectores live existentes.
- No se documentan sesgos, riesgo de alucinacion (notas inventadas) en la informacion disponible; el autor advierte que el F1 penaliza tanto notas omitidas como notas inventadas.
- El ambito queda restringido a piano: no se documenta soporte para otros instrumentos, polifonia general ni audio con voz.
- No se especifica el numero de teclas cubiertas ni el rango de frecuencias ni la tasa de muestreo de entrada.
- La licencia MIT permite uso comercial y modificacion, pero no se detalla ningun aviso adicional ni restriccion de datos de entrenamiento.
- El modelo `standard` 1.0.0 nunca fue publicado y no hay resultados para `small` 1.0.0, por lo que la eleccion entre variantes no puede basarse en datos publicados.
- Riesgo de alucinacion de notas ante ruido, reverberacion o microfonos de baja calidad: el propio autor reporta caidas de 2,2 puntos en live (89,5 a 87,3) con salas y microfonos simulados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SilenceKatharos/pianohear
- Mobile-AMT (paper): https://eurasip.org/Proceedings/Eusipco/Eusipco2024/pdfs/0000036.pdf
- Onsets and Velocities (paper): https://doi.org/10.48550/arXiv.2303.04485
- Kwon, Jeong y Nam (paper): https://doi.org/10.48550/arXiv.2404.06818
- Hu y colaboradores, modelo de baja latencia (paper): https://doi.org/10.48550/arXiv.2509.07586
- Dataset openslr/librispeech_asr: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset facebook/multilingual_librispeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
