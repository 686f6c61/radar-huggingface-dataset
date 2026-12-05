# useless-ai/pitput

## Resumen

pitput (פִּטְפּוּט) es un modelo de síntesis de voz (text-to-speech) en hebreo desarrollado por useless-ai, presentado como un proyecto personal de aprendizaje. Se trata de una adaptación al hebreo de tiny-voca: un modelo TTS de tamano muy reducido disenado para ejecutarse en CPU. El modelo completo, incluido el vocoder, ocupa solo 20 MB y cuenta con 5,0 millones de parametros, generando audio mono a 24 kHz y funcionando mas rapido que el tiempo real en la CPU de un portatil.

El modelo lee hebreo sin niqqud (sin signos diacriticos de vocalizacion) en una unica voz femenina, con 8 estilos de locucion (default, excited, sad, angry, fearful, surprised, calm, whisper) y 8 etiquetas de expresion como laugh, sigh o short pause. Es relevante por su propuesta de extrema eficiencia: demuestra que es posible un TTS expresivo y multilingue con recursos minimos, sin vocoder neuronal separado y ejecutable en hardware de consumo. Esta construido sobre fiato, a su vez un fork de tiny-voca, con una arquitectura de estilo FastSpeech2 y un vocoder diferenciable integrado de tipo source-filter.

La licencia es "other", lo que implica que las condiciones de uso comercial deben consultarse directamente con el autor, ya que no se especifican en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 con vocoder diferenciable source-filter integrado |
| Parametros totales | 5,0 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa el texto oracion por oracion) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors, ONNX y PyTorch) |
| Idiomas soportados | hebreo (he) |
| Licencia | other |
| Formato de pesos | safetensors, ONNX, PyTorch (inference.pt) |
| Frecuencia de muestreo | 24 kHz, mono |
| Tamano del modelo | 20 MB (repo de 0,2 GB con fonemizador de ~40 MB incluido) |
| Entrada | 47 tokens: 29 fonemas, 5 signos de puntuacion, frontera de palabra, bordes de enunciado y 8 etiquetas de expresion |
| Encoder de texto | 4 capas transformer, 192 canales |

## Arquitectura y entrenamiento

pitput es un fork de fiato, que a su vez deriva de tiny-voca. La arquitectura sigue un esquema FastSpeech2: un encoder de texto de 4 capas transformer con 192 canales que incorpora un embedding de estilo sumado a cada token. Cada palabra o etiqueta recibe codigos de locucion (word delivery codes), y la melodia se modela como una caracteristica paralela al texto, no como un token. El acento (stress) tambien se trata como caracteristica paralela. El modelo integra un vocoder diferenciable de tipo source-filter, de modo que no necesita un vocoder neuronal separado, lo que explica su reducido tamano.

El entrenamiento se realizo desde cero sobre voz sintetica, segun indica el autor en la model card. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. El fonemizador, de unos 40 MB, se incluye con el modelo y lee cada oracion en contexto anadiendo el acento; soporta texto con o sin niqqud. El modelo procesa textos largos oracion por oracion.

## Capacidades

- Sintesis de voz en hebreo sin niqqud, con lectura contextual y asignacion de acento por oracion.
- Ocho estilos de locucion: default, excited, sad, angry, fearful, surprised, calm y whisper.
- Ocho etiquetas de expresion insertables en el texto: laugh, chuckle, sigh, breath, gasp, throat-clearing, short pause y long pause.
- Control del genero del interlocutor (addressee m/f) para formas de tratamiento como לך, אותך o אמרת.
- Ajuste de temperatura de muestreo para controlar la variabilidad de la locucion.
- Control de velocidad (speed), desplazamiento de tono (pitch-shift) y rango melodico (pitch-range).
- Reproducibilidad mediante semilla (seed) para obtener distintas interpretaciones del mismo texto.
- Lectura de rellenos (אהמ, אממ, הממ, אהה) y uso de la puntuacion para modular la locucion.
- Ejecucion en CPU por defecto, con opcion de GPU (cuda).
- No soporta tool calling, function calling, agentes ni vision; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de articulos y noticias en hebreo: el modelo procesa textos largos oracion por oracion y aplica la puntuacion para modular la entonacion, lo que lo hace adecuado para convertir contenido escrito en audio de forma rapida en CPU.
- Audiolibros y narracion con matices emocionales: los 8 estilos y las etiquetas de expresion permiten alternar entre locucion calmada, sorprendida o triste segun el pasaje, anadiendo pausas y suspiros donde el texto lo requiera.
- Asistentes de voz embebidos y dispositivos de bajo consumo: con 20 MB y ejecucion mas rapida que el tiempo real en CPU, puede integrarse en sistemas sin GPU dedicada, como routers, Raspberry Pi o aplicaciones de escritorio.
- Accesibilidad para personas con discapacidad visual: lectura de interfaces y documentos en hebreo en tiempo real, con control de velocidad y de genero del interlocutor para adaptarse al usuario.
- Prototipado rapido de productos de voz: el bajo coste computacional y la API de Python permiten iterar sobre guiones y estilos sin infraestructura de GPU, ideal para pruebas de concepto y demos.
- Generacion de avisos y mensajes automatizados: locuciones para transporte publico, recordatorios o notificaciones con estilos concretos (por ejemplo, calm para mensajes de relajacion o surprised para alertas), con control de semilla para mantener consistencia.
- Investigacion y docencia en TTS: al ser un proyecto de aprendizaje de codigo abierto con arquitectura compacta, sirve como base para experimentar con fonemizacion, vocoders diferenciables y control de estilo en un modelo pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente afirma que el modelo funciona mas rapido que el tiempo real en la CPU de un portatil, sin aportar cifras de latencia, throughput ni metricas de calidad como MOS.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula, ya que el modelo (20 MB) y el fonemizador (~40 MB) caben en memoria RAM; en GPU el consumo es minimo.
- GPU recomendadas: no requiere GPU; funciona en CPU por defecto. Con `--device cuda` puede usar cualquier GPU compatible con PyTorch, incluidas GTX 1060, RTX 3060, RTX 4090, A100 o H100, aunque no aportan una ventaja significativa dado el tamano del modelo.
- Cabe en cualquier GPU de consumo e incluso en hardware integrado; el requisito real es CPU y unos pocos cientos de MB de RAM.
- Opciones de despliegue: script de inferencia incluido (`python -m pitput.infer`), API de Python (`load_model`, `speak_text`), y pesos en ONNX y safetensors para integracion en otros runtimes. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput: no se proporcionan cifras concretas; la model card solo indica que supera el tiempo real en CPU de portatil.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pitput | 5,0 M | Hebreo | Procesa por oraciones | other | Hugging Face, ONNX, PyTorch |
| tiny-voca | no disponible | Ingles (base) | Procesa por oraciones | no disponible | GitHub |
| fiato | no disponible | no disponible | Procesa por oraciones | no disponible | Hugging Face |

pitput es un fork de fiato, que a su vez deriva de tiny-voca, por lo que comparte su filosofia de modelo TTS minimo ejecutable en CPU. No se dispone de datos de benchmarks ni de parametros exactos de los modelos antecesores en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Solo soporta hebreo; no es multilingue ni puede sintetizar otros idiomas.
- No dispone de normalizador de texto: fechas, acronimos y cifras deben escribirse en palabras hebreas; las cadenas de digitos se leen como numeros y los caracteres no reconocidos se omiten.
- Una unica voz femenina, incluida la primera persona (בודקת, no בודק); no hay seleccion de voz.
- El modelo fue entrenado desde cero sobre voz sintetica, lo que puede introducir artefactos o una prosodia menos natural que la de modelos entrenados con voz humana.
- Con temperatura superior a ~1 la locucion empieza a degradarse; las etiquetas de risa o risita pueden salir debiles y requieren probar otra semilla.
- Riesgo de alucinacion acustica: al ser un modelo generativo de audio, puede producir pronunciaciones incorrectas o entonaciones no deseadas en textos ambiguos.
- La licencia es "other": no se especifican las condiciones de uso comercial, por lo que es necesario contactar con el autor antes de un despliegue en produccion.
- Es un proyecto personal de aprendizaje, sin garantias de mantenimiento ni soporte; la fecha de creacion indicada (2026) y el reducido numero de descargas (149) sugieren un uso experimental.
- No se han publicado benchmarks de calidad (MOS u otros), por lo que la evaluacion subjetiva del audio queda a cargo del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/useless-ai/pitput
- Demo en el Space: https://huggingface.co/spaces/useless-ai/pitput
- Repositorio tiny-voca: https://github.com/n4ze3m/tiny-voca
- Modelo fiato: https://huggingface.co/cfahlgren1/fiato
- Muestras de audio: https://huggingface.co/useless-ai/pitput/resolve/v5/samples/01-default.wav (y sucesivas 02 a 10 en la misma ruta)
