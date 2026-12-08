# region23/tiny-vanya

## Resumen

Tiny Vanya (en ruso, Малёк Ванёк) es un modelo de síntesis de voz (text-to-speech) de pequeno tamano desarrollado por el usuario region23, orientado especificamente al idioma ruso con soporte secundario de ingles. Con 36 millones de parametros y un peso de aproximadamente 150 MB por voz en float32, el modelo esta disenado para ejecutarse completamente en dispositivo (on-device), sin necesidad de GPU ni conexion a internet, tanto en CPU de portatil como en iPhone o Mac mediante Core ML. Resuelve el problema de la sintesis de voz rusa de calidad en entornos con recursos limitados, donde los modelos TTS comerciales suelen requerir infraestructura en la nube.

El modelo ofrece dos voces predefinidas, una masculina (M1) y otra femenina (F1), y genera audio mono a 24 kHz. Su principal innovacion practica es el rendimiento: alcanza 77 veces el tiempo real en 4 hilos de CPU con ONNX Runtime y 93 veces con Core ML en un Mac mini M4 Pro, lo que lo hace viable para aplicaciones de lectura por voz en tiempo real sobre hardware modesto. La inteligibilidad medida con Whisper es notablemente alta: aproximadamente 0,3 % de error a nivel de caracter en ruso y 2-3 % a nivel de palabra en ingles.

La relevancia actual del modelo radica en su enfoque de despliegue local y privacidad: al no requerir servidor, encaja en escenarios de accesibilidad, asistentes offline y aplicaciones moviles donde enviar texto a la nube no es deseable o no es posible. Esta publicado bajo licencia OpenRAIL y se distribuye en formatos ONNX, Core ML y PyTorch, con una demo web ejecutable en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo acustico + vocoder, segun los checkpoints PyTorch) |
| Parametros totales | 36 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa el texto oracion por oracion, sin limite declarado) |
| Tipos de cuantizacion | Float32 (150 MB por voz); en navegador 44 MB (cuantizacion no especificada) |
| Idiomas soportados | Ruso (principal) e ingles (palabras y frases) |
| Licencia | OpenRAIL |
| Formato de pesos | ONNX, Core ML, PyTorch (.pt) |
| Frecuencia de muestreo de salida | 24 kHz mono |
| Voces | M1 (masculina), F1 (femenina) |
| Velocidad | 77x tiempo real en 4 hilos de CPU (ONNX Runtime); 93x con Core ML en Mac mini M4 Pro |
| Inteligibilidad (Whisper) | ~0,3 % de error de caracter en ruso; 2-3 % de error de palabra en ingles |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de que se compone de un modelo acustico y un vocoder separados, segun los checkpoints PyTorch (`acoustic-m1.pt` y `vocoder.pt`). No se especifica si el modelo acustico es un transformer, un modelo basado en difusion o una arquitectura tipo VITS, ni se documentan el numero de tokens de entrenamiento, la composicion del dataset o si se emplearon tecnicas de RLHF o ajuste por preferencias. Tampoco se indican innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Lo que si se documenta es el procesamiento linguistico previo a la sintesis: el modelo restaura automaticamente la letra ё en unas 84.000 palabras que nunca se escriben con е, resuelve el acento en 312 homografos comunes a partir del contexto y convierte numeros, horas y fechas a su forma hablada en ruso. Las palabras en alfabeto latino se leen en ingles, y las siglas en una frase rusa se pronuncian con nombres de letras rusas salvo excepciones reconocidas por el diccionario ingles. La entonacion se deriva de la puntuacion y se puede controlar el foco de la pregunta con el simbolo `^`.

## Capacidades

- Sintesis de voz en ruso con dos voces: masculina (M1) y femenina (F1).
- Lectura de frases y palabras en ingles, incluidas dentro de texto ruso (code-switching).
- Conversion automatica de numeros, horas y fechas a forma hablada en ruso.
- Restauracion automatica de la letra ё en aproximadamente 84.000 palabras.
- Resolucion contextual del acento en 312 homografos; control manual del acento mediante el prefijo `+`.
- Control de entonacion a partir de la puntuacion (interrogacion, exclamacion, pausas).
- Control del foco interrogativo mediante el simbolo `^` antes de la palabra relevante.
- Ajuste de velocidad, tono y rango de tono mediante parametros (`--speed`, `--pitch-shift`, `--pitch-range`).
- Procesamiento de texto de longitud arbitraria, leido oracion por oracion.
- Ejecucion offline en CPU, en navegador y en dispositivos Apple mediante Core ML.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Lectura por voz en aplicaciones moviles offline: el modelo puede integrarse en una app de iPhone mediante Core ML para leer noticias o mensajes sin conexion, gracias a sus 44 MB en el navegador y su ejecucion on-device.
- Accesibilidad para personas con discapacidad visual: un lector de pantalla en ruso puede sintetizar texto de cualquier longitud con latencia baja (77x tiempo real en CPU), funcionando en portatiles sin GPU.
- Asistentes de voz para automocion o dispositivos embebidos: al no requerir GPU ni red, el modelo cabe en un servidor modesto o en hardware de borde para dar respuestas habladas en ruso.
- Audiolibros y contenido narrado: la capacidad de procesar texto arbitrario oracion por oracion y de ajustar velocidad y tono permite generar narraciones con dos voces y entonacion derivada de la puntuacion.
- Educacion de idiomas: la lectura correcta de numeros, fechas y homografos con acento contextual, ademas del soporte de palabras en ingles, lo hace util para materiales de aprendizaje de ruso.
- Prototipado rapido de interfaces de voz: la instalacion via wheel de Python y la API `Speech.speak()` permiten integrar TTS en un pipeline en pocas lineas, sin infraestructura de servidor.
- Demos web interactivas: la demo oficial se ejecuta en el navegador del usuario, lo que sirve como escaparate para productos que priorizan la privacidad del texto introducido.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Error de caracter en ruso (Whisper) | ~0,3 % |
| Error de palabra en ingles (Whisper) | 2-3 % |
| Velocidad en CPU (4 hilos, ONNX Runtime) | 77x tiempo real |
| Velocidad con Core ML (Mac mini M4 Pro) | 93x tiempo real |
| Parametros | 36 M |
| Peso por voz (float32) | 150 MB |
| Peso en navegador | 44 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS (MOS, MCD u otras metricas subjetivas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo corre en CPU. En float32 ocupa aproximadamente 150 MB por voz.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU y para el Neural Engine de Apple via Core ML.
- Cabe en cualquier GPU de consumo y en hardware sin GPU; el requisito practico es CPU con al menos 4 hilos para alcanzar las cifras de velocidad declaradas.
- Opciones de despliegue: ONNX Runtime (via el paquete `tiny-vanya[onnx]`), Core ML en iPhone y Mac, y PyTorch (via `tiny-vanya[torch]` con modelo acustico y vocoder). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: 77x tiempo real en 4 hilos de CPU y 93x en Mac mini M4 Pro con Core ML; el procesamiento es por oraciones, lo que permite empezar a reproducir audio antes de terminar textos largos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas con otros modelos TTS en la informacion proporcionada. Como referencia cualitativa, los modelos TTS multilingues de gran tamano suelen requerir GPU y pesos de cientos de MB a varios GB, mientras que Tiny Vanya prioriza el despliegue en CPU y dispositivo con 36 M de parametros y 150 MB por voz. No se dispone de datos para comparar parametros, contexto, rendimiento ni licencia con alternativas concretas como Piper, VITS o modelos comerciales de sintesis de voz.

## Limitaciones y advertencias

- El modelo esta orientado principalmente al ruso; el soporte de ingles se limita a palabras y frases, con un error de palabra del 2-3 %.
- No se documentan sesgos especificos, pero al ser un modelo entrenado para ruso puede presentar limitaciones en nombres propios, dialectos o terminologia especializada no cubierta por su diccionario.
- Riesgo de errores de pronunciacion en palabras ambiguas: el acento solo se resuelve automaticamente en 312 homografos; en el resto puede requerir marcado manual con `+`.
- La letra ё solo se restaura automaticamente en palabras que nunca se escriben con е; en casos como все/всё o небо/нёбо el usuario debe escribirla.
- La licencia OpenRAIL incluye restricciones de uso (uso responsable); conviene revisar sus terminos antes de un despliegue comercial.
- No se documentan limitaciones de longitud de contexto; el texto se procesa oracion por oracion, lo que puede afectar a la coherencia prosodica en parrafos muy largos.
- Es un modelo TTS, no un modelo de lenguaje: no realiza razonamiento, tool calling ni generacion de texto.
- La fecha de creacion del repositorio (2026) y la version citada (v0.4.14) indican un proyecto en evolucion; conviene fijar la revision al desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/region23/tiny-vanya
- Demo en navegador: https://makeitbeta.ru/tinyvanya/
- Wheel de instalacion (v0.4.14): https://huggingface.co/region23/tiny-vanya/resolve/v0.4.14/code/tiny_vanya-0.4.14-py3-none-any.whl
- Muestras de audio: https://huggingface.co/region23/tiny-vanya/resolve/main/samples/m1-greeting.wav (y equivalentes f1-greeting.wav, m1-numbers.wav, f1-numbers.wav, m1-question.wav, f1-question.wav, m1-story.wav, f1-story.wav, m1-mixed.wav, f1-mixed.wav, m1-english.wav, f1-english.wav)
- Icono del proyecto: https://huggingface.co/region23/tiny-vanya/resolve/main/assets/vanechka-icon.png
