# TechnoBaptist/wav2arkit_cpu

## Resumen

wav2arkit_cpu es un modelo ONNX fusionado de extremo a extremo que convierte audio en bruto a 16 kHz en 52 blendshapes faciales compatibles con ARKit, a 30 fotogramas por segundo. Lo publica el usuario TechnoBaptist en Hugging Face y deriva del modelo LAM_audio2exp de 3DAIGC, que a su vez se apoya en el codificador Wav2Vec2 de Facebook (facebook/wav2vec2-base-960h). El problema que resuelve es la animacion facial en tiempo real a partir de voz sin necesidad de GPU: el autor reporta unos 45 ms de inferencia por segundo de audio, es decir, aproximadamente 22 veces mas rapido que el tiempo real sobre CPU.

Su relevancia practica esta en el despliegue: el modelo se distribuye como un unico grafo ONNX de 1,8 MB con entradas y salidas fijas y documentadas, ejecutable con onnxruntime en Python, C++ o JavaScript sin dependencias de frameworks de aprendizaje profundo. El repositorio ocupa 0,4 GB en total, aunque el artefacto ONNX declarado en la model card es de 1,8 MB. La licencia es Apache 2.0.

No es un modelo de lenguaje: no genera texto, no razona y no tiene ventana de contexto conversacional. Es un modelo de regresion audio-a-expresion pensado para motores de avatar, videojuegos, telepresencia y pipelines de animacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (codificador de audio) fusionado con LAM Audio2Expression en un unico grafo ONNX; identidad de hablante fijada a 11 |
| Parametros totales | no disponible (el autor no publica el recuento; el modelo base Wav2Vec2 es de tipo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; la entrada es una onda de audio de longitud variable a 16 kHz y la salida son `ceil(30 * num_samples / 16000)` fotogramas |
| Tipos de cuantizacion | no disponible (se distribuye un artefacto ONNX para CPU; el tag indica `base_model:quantized:3DAIGC/LAM_audio2exp`, sin detalle del esquema) |
| Idiomas soportados | no disponible (el modelo no procesa texto; la salida son blendshapes) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`wav2arkit_cpu.onnx`), ejecutable con onnxruntime / onnxruntime-node |

## Arquitectura y entrenamiento

El modelo es una exportacion fusionada a ONNX de dos componentes encadenados: un codificador Wav2Vec2 derivado de facebook/wav2vec2-base-960h que procesa la forma de onda a 16 kHz, y la cabeza de prediccion de expresiones de 3DAIGC/LAM_audio2exp que proyecta las representaciones acusticas a 52 blendshapes ARKit en el rango [0, 1]. La model card indica que el codificador de identidad del modelo original soporta 12 identidades de hablante (0-11) y que esta exportacion ONNX lleva la identidad 11 fijada para inferencia mono-hablante.

La interfaz es estricta: una entrada `audio_waveform` de tipo float32 con forma `[batch, samples]` y una salida `blendshapes` de tipo float32 con forma `[batch, frames, 52]`. El numero de fotogramas se calcula como `ceil(30 * (num_samples / 16000))`, de modo que un segundo de audio produce 30 fotogramas. El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo ajuste fino con RLHF o DPO; tampoco describe innovaciones como decodificacion especulativa o atencion lineal. La unica optimizacion declarada es la fusion del pipeline completo en un solo grafo ONNX orientado a CPU, con un coste reportado de unos 45 ms por segundo de audio.

## Capacidades

- Conversion de audio en bruto a 52 blendshapes faciales compatibles con ARKit, con valores normalizados en [0, 1].
- Salida temporal a 30 fps, con el numero de fotogramas derivado de la duracion del audio.
- Inferencia en tiempo real sobre CPU: el autor reporta aproximadamente 45 ms por segundo de audio, unas 22 veces mas rapido que el tiempo real.
- Ejecucion multiplataforma mediante onnxruntime: Python, C++ y JavaScript (onnxruntime-node / onnxruntime-web).
- Procesamiento por lotes (`batch` en la dimension 0 de la entrada y la salida).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de pensamiento.
- No tiene capacidades multilingues en el sentido de procesamiento de lenguaje: la salida es geometrica, no textual.
- La model card enumera los 52 indices de blendshape (browDownLeft, eyeBlinkLeft, jawOpen, mouthSmileLeft, tongueOut, etc.) para mapear directamente la salida a un rig facial.

## Casos de uso

- Animacion de avatares en tiempo real en aplicaciones de telepresencia: el modelo consume el flujo de microfono a 16 kHz y devuelve 30 fotogramas por segundo de blendshapes que se aplican directamente a un rig ARKit, con margen sobrado gracias a las 22 veces de velocidad frente al tiempo real.
- Videojuegos y experiencias interactivas en cliente: al ejecutarse con onnxruntime en C++ o JavaScript y pesar 1,8 MB, puede integrarse en el bucle de render sin depender de GPU ni de servicios en la nube.
- Locucion virtual y doblaje: a partir de una pista de voz pregrabada se generan las curvas de expresion fotograma a fotograma, que despues se importan en un software de animacion facial para retocar o mezclar con captura de interprete.
- Pipelines de produccion de video con lip-sync y expresiones: el modelo se inserta como etapa de un pipeline offline que convierte guiones locutados en animaciones faciales, procesando audio por lotes con la dimension `batch`.
- Prototipado de motores de avatar en navegador: la exportacion ONNX permite cargar el grafo en onnxruntime-web y animar un avatar en una pagina sin backend, util para demos y validacion de rigs.
- Sistemas de accesibilidad y comunicacion aumentada: generacion de expresiones faciales para voces sinteticas en interfaces donde el rostro del avatar aporta informacion no verbal.
- Integracion en herramientas de creacion de contenido: como modulo de un editor que acepta un WAV y devuelve un archivo de blendshapes por fotograma para motores como Unity o Unreal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado por el autor es el coste de inferencia: aproximadamente 45 ms por segundo de audio sobre CPU, equivalente a unas 22 veces el tiempo real, con una salida de 30 fps y 52 blendshapes.

## Requisitos de hardware

- VRAM estimada: no aplica; el artefacto esta orientado a `CPUExecutionProvider` de onnxruntime y no requiere GPU.
- GPU recomendadas: no disponibles ni necesarias segun la model card; el modelo esta optimizado explicitamente para CPU.
- Cabe en cualquier CPU moderna: el grafo ONNX declarado ocupa 1,8 MB y el repositorio completo 0,4 GB, por lo que el requisito dominante es memoria RAM para el audio de entrada y los fotogramas de salida.
- Opciones de despliegue: onnxruntime en Python (`ort.InferenceSession` con `CPUExecutionProvider`), onnxruntime C++ (`onnxruntime_cxx_api.h`) y onnxruntime-node / onnxruntime-web en JavaScript. No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: unos 45 ms por segundo de audio en CPU, segun el autor; no se especifica la CPU de referencia ni el numero de hilos.
- Preprocesado necesario en el cliente: remuestreo a 16 kHz, conversion a mono y a float32 (la model card muestra un ejemplo con librosa y soundfile).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| wav2arkit_cpu (TechnoBaptist) | ONNX fusionado audio a 52 blendshapes ARKit | no disponible | Audio 16 kHz, salida 30 fps | ~45 ms por segundo de audio en CPU (22x tiempo real) | Apache 2.0 | Hugging Face, onnxruntime |
| 3DAIGC/LAM_audio2exp | Modelo base audio a expresion | no disponible | Audio; soporta 12 identidades de hablante | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| facebook/wav2vec2-base-960h | Codificador de voz (ASR) | tipo base | Audio 16 kHz | no disponible | no disponible en la informacion proporcionada | Hugging Face |

La comparativa se limita a los modelos citados en la model card como base. No se dispone de datos de benchmarks ni de especificaciones completas de las alternativas en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de calidad de animacion.

## Limitaciones y advertencias

- Identidad de hablante fija: la exportacion lleva la identidad 11 del codificador de identidad incrustada, de modo que no se puede seleccionar otra de las 12 identidades soportadas por el modelo original sin reexportar.
- Entrada restringida: solo acepta audio mono a 16 kHz en float32; cualquier otra frecuencia o numero de canales requiere remuestreo y mezcla previos en el cliente.
- Sin datos de entrenamiento ni evaluacion: el autor no publica corpus, numero de tokens, metricas de error de blendshapes ni comparaciones con el modelo base, por lo que la fidelidad de la animacion no esta cuantificada.
- Riesgo de artefactos en la animacion: al ser un modelo de regresion sobre audio, es previsible ruido o saltos en los blendshapes con audio ruidoso, musica o voces fuera de dominio; no hay informacion publicada sobre su robustez en esos casos.
- Sin soporte de texto ni de idioma: no procesa instrucciones, no tiene ventana de contexto y no se puede condicionar por texto; la salida es exclusivamente geometrica.
- Repositorio con 0 descargas y 0 likes y creado y actualizado en la misma marca temporal: no hay evidencia de uso en produccion ni de mantenimiento posterior.
- La model card menciona un diagrama de arquitectura (`arch_diagram.png`) y un ejemplo en C++ con rutas de Windows; no se documenta versionado del grafo ONNX ni compatibilidad con versiones concretas de onnxruntime.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base (3DAIGC/LAM_audio2exp y facebook/wav2vec2-base-960h), que no se detallan en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TechnoBaptist/wav2arkit_cpu
- Modelo base LAM Audio2Expression: https://huggingface.co/3DAIGC/LAM_audio2exp
- Codificador Wav2Vec2 base: https://huggingface.co/facebook/wav2vec2-base-960h
