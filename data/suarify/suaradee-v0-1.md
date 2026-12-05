# Suarify/suaradee-v0.1

## Resumen

Suaradee v0.1 (publicado también como Kecil-TTS Yati v0.1) es un modelo de síntesis de voz (text-to-speech) para bahasa melayu (malasio) desarrollado por Suarify. Su característica principal es el tamano: 7,9 millones de parametros y un unico archivo ONNX de 8,46 MB con pesos cuantizados a int8, lo que permite ejecutarlo en una pestana de navegador mediante transformers.js (WebGPU o WASM) o en un solo hilo de CPU en Python, a unas 25 veces tiempo real. Derivado del modelo Paradee-8M-v1.3 de sahilmahendrakar, hereda su arquitectura y receta de entrenamiento.

El modelo resuelve el problema de sintetizar voz malasia de forma comprensible en entornos con recursos muy limitados: navegador, dispositivos sin GPU o aplicaciones embebidas. No obstante, es una primera version con calidad limitada: el audio suena apagado (aproximadamente un 40% menos de energia por encima de 4 kHz respecto al habla de entrenamiento) y alrededor de una frase de cada diez contiene una palabra erronea. El autor recomienda la version v0.2, con un error tipico aproximadamente la mitad.

La relevancia actual reside en su caracter extremo de despliegue: un TTS de 8,5 MB que corre integramente en el cliente sin enviar datos a ningun servidor, con licencia Apache 2.0 y un front-end fonetico malasio basado en reglas y un lexico de 24.000 palabras. Es una pieza util para prototipos de accesibilidad, interfaces de voz offline y experimentacion con TTS de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paradee-8M (modelo de dos etapas: predictor de duraciones, tono, sonoridad y caracteristicas a partir de fonemas, mas decodificador de audio) |
| Parametros totales | 7,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; entrada de hasta 402 fonemas por fragmento (trozos de maximo 400 fonemas) |
| Tipos de cuantizacion | int8 (archivo `onnx/model_quantized.onnx`, 8,46 MB) |
| Idiomas soportados | Bahasa Melayu (Malasia), con palabras inglesas comunes del habla malasia |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (cuantizado int8); pesos originales en safetensors no disponibles en el repo |
| Frecuencia de salida | 24 kHz mono |
| Vocabulario | 178 simbolos foneticos (compartido con Kokoro-82M) |
| Velocidad | ~25x tiempo real en un hilo de CPU (onnxruntime); ~15x en navegador con WebGPU (6x en la primera llamada) |
| Entradas | `input_ids` (int64 `[1,T]`, ids de fonemas con 0 en cada extremo) y `speed` (float32 `[1]`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Paradee-8M: una etapa de texto que predice duraciones de fonema, tono, sonoridad y caracteristicas acusticas, y un decodificador que convierte esas predicciones en audio a 24 kHz. Los pesos de partida son los de Paradee-8M-v1.3, y el entrenamiento completo se realizo en menos de una hora sobre una unica GPU T4.

Los datos de entrenamiento son sinteticos: unas 750 frases malasias se convirtieron a voz con Chatterbox Multilingual (un modelo mayor) y se normalizaron a una unica voz. Tras el recorte se conservaron aproximadamente 49 minutos de audio, de los cuales 60 frases se reservaron para test. El front-end de texto a fonemas es un sistema basado en reglas (`kecil_tts/`, portado linea a linea a `js/`) que distingue la vocal pepet de la taling mediante un lexico de 24.000 palabras y normaliza numeros, abreviaturas y prestamos del ingles. La exportacion a ONNX se adapto para ser compatible con WebGPU: el acumulador de fase en doble precision se convirtio a float32 y se limitaron los indices de corte de 64 bits, sin cambios medibles en el audio.

## Capacidades

- Sintesis de voz a partir de texto malasio con salida mono a 24 kHz.
- Control basico de velocidad mediante la entrada `speed`.
- Normalizacion de numeros, importes, fechas, horas y telefonos a lectura en malasio mediante reglas.
- Manejo de palabras inglesas de uso comun en el habla malasia (lista de unas 430 palabras como `confirm`, `booking`, `email`).
- Desambiguacion de vocales malasias (pepet frente a taling) gracias al lexico de 24.000 palabras.
- Ejecucion en navegador con transformers.js (WebGPU o WASM) y en Python con onnxruntime, sin PyTorch.
- Division automatica de textos largos en fragmentos de hasta 400 fonemas cortando en finales de frase.
- No dispone de control de emocion, estilo ni de multiples voces: una unica voz femenina sintetica.

## Casos de uso

- Lectura por voz en el navegador sin servidor: integrar el archivo ONNX con transformers.js para leer contenido malasio en una aplicacion web, sin que el texto salga del dispositivo y con latencia baja gracias a WebGPU.
- Asistentes de voz offline en dispositivos embebidos: el modelo cabe en 8,5 MB y corre en un solo hilo de CPU, por lo que es viable en Raspberry Pi o moviles sin acelerador dedicado para respuestas cortas.
- Prototipado de interfaces de atencion al cliente en malasio: el conjunto de prueba de estilo call-centre (citas, facturas, entregas) obtiene un CER mediano del 9,7%, suficiente para demos de flujos de confirmacion y avisos.
- Accesibilidad para personas con discapacidad visual: lectura de textos breves en bahasa melayu dentro de aplicaciones de escritorio o web, con la advertencia de que nombres y cifras son puntos debiles.
- Generacion de avisos y notificaciones automatizadas: mensajes cortos de recordatorio (citas, pagos, entregas) donde el modelo acierta en un 42% de los casos con CER igual o inferior al 8%.
- Educacion y aprendizaje de pronunciacion: usar las muestras de audio para ilustrar la fonetica malasia (vocales pepet y taling, prestamos ingleses) en materiales didacticos, indicando que es voz sintetica.
- Pruebas de integracion en pipelines de CI: validar el flujo completo texto-fonemas-ONNX en Node 24 con transformers.js 3.8, ya que la salida coincide muestra a muestra con la de Python.

## Benchmarks y rendimiento

La calidad se midio transcribiendo el audio con Whisper large-v3 y comparando con el texto de entrada (tasa de error de caracteres, CER; menor es mejor). El propio reconocedor comete un 7-9% de error sobre los clips humanos de referencia, por lo que ninguna puntuacion llega a cero.

| Conjunto de frases no vistas | n | CER mediana | Proporcion con CER <= 8% |
|---|---|---|---|
| Estilo call-centre (citas, facturas, entregas) | 40 | 9,7% | 42% |
| Conjunto mixto retenido, global | 60 | 17% | 23% |
| — texto general | 17 | 17% | no disponible |
| — numeros e importes | 12 | 21% | no disponible |
| — malasio con palabras inglesas | 6 | 17% | no disponible |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el archivo int8 ocupa 8,46 MB y la inferencia en CPU usa onnxruntime con un solo hilo.
- GPU recomendadas: ninguna imprescindible. En navegador, WebGPU acelera la inferencia (~15x tiempo real) frente a WASM.
- Cabe en cualquier GPU de consumo e incluso en CPU sin aceleracion; no se necesita A100, H100 ni RTX 4090.
- Opciones de despliegue: onnxruntime en Python (con el wheel `kecil_tts_8m-0.3.0`), transformers.js 3.x en navegador o Node, y Gradio mediante `examples/gradio_app.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 25x tiempo real en un hilo de CPU; aproximadamente 15x en navegador con WebGPU (6x en la primera llamada, por la compilacion de shaders).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Suaradee v0.1 (Kecil-TTS Yati) | 7,9 M | hasta 402 fonemas por fragmento | ms | Apache 2.0 | ONNX en HF, transformers.js |
| Kecil-TTS Yati v0.2 | no disponible | no disponible | ms | no disponible | HF (referenciado por el autor) |
| Paradee-8M-v1.3 (modelo base) | ~8 M | no disponible | no disponible | no disponible | HF |
| Kokoro-82M (referencia de vocabulario) | 82 M | no disponible | varios | no disponible | HF |

La comparacion cuantitativa de calidad con Paradee-8M-v1.3 y Kokoro-82M no esta disponible en la informacion proporcionada; solo se conoce que Suaradee reutiliza el vocabulario fonetico de Kokoro-82M y los pesos iniciales de Paradee-8M-v1.3.

## Limitaciones y advertencias

- Audio apagado: aproximadamente un 40% menos de energia por encima de 4 kHz respecto al habla de entrenamiento y armonicos superiores difuminados (cualidad "damp" o ligeramente phasey).
- Alrededor de una frase de cada diez contiene una palabra erronea; el fallo aumenta con nombres propios, toponimos y palabras poco frecuentes.
- Una unica voz femenina sintetica, sin control de emocion ni de estilo.
- Disenado para frases cortas: el texto largo se divide en fragmentos de hasta 400 fonemas.
- Las palabras inglesas solo se manejan si pertenecen a la lista de unas 430 palabras comunes.
- Los numeros, importes, fechas, horas y telefonos se leen en malasio mediante un normalizador basado en reglas, con posibles errores en formatos atipicos.
- Entrenado sobre voz sintetica generada por Chatterbox Multilingual (aproximadamente 49 minutos), lo que limita la naturalidad y la diversidad de hablantes.
- Es voz sintetica: el autor pide indicarlo explicitamente cuando se utilice.
- Licencia Apache 2.0 permite uso comercial, pero no se han documentado sesgos especificos ni evaluaciones de robustez mas alla del CER con Whisper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/suaradee-v0.1
- Version v0.2: https://huggingface.co/Suarify/kecil-tts-yati-v0.2
- Demo web (Kecil-TTS web Space): https://huggingface.co/spaces/Suarify/kecil-tts-web
- Modelo base Paradee-8M-v1.3: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Wheel de Python: https://huggingface.co/Suarify/kecil-tts-yati-v0.1/resolve/main/dist/kecil_tts_8m-0.3.0-py3-none-any.whl
