# Suarify/suaradee-v0.2

## Resumen

Suaradee v0.2 (publicado en el repositorio como Kecil-TTS Yati v0.2) es un modelo de sintesis de voz (text-to-speech) para bahasa melayu (malasio) desarrollado por Suarify. Se trata de un modelo extremadamente compacto: 7,9 millones de parametros y un unico archivo ONNX cuantizado en int8 de 8,46 MB, lo que permite ejecutarlo en una pestana de navegador mediante transformers.js (WebGPU o WASM) o en un solo hilo de CPU en Python con onnxruntime, sin necesidad de PyTorch.

El modelo deriva de Paradee-8M-v1.3 de sahilmahendrakar, del que hereda arquitectura y receta de entrenamiento, y se ha especializado en malasio mediante un front-end fonetico basado en reglas y un corpus sintetico generado con Chatterbox Multilingual. La version 0.2 corrige el alineamiento fonetico de la version 0.1 (que estimaba los limites de fonema por proporciones) usando alineamiento forzado a nivel de letra, lo que reduce aproximadamente a la mitad el error de caracteres en frases no vistas.

Su relevancia actual radica en su perfil de despliegue: es un TTS de un solo altavoz, 24 kHz mono, que corre a unas 25 veces tiempo real en un hilo de CPU y unas 15 veces en WebGPU, con licencia Apache 2.0. No obstante, arrastra una limitacion de calidad timbrica (sonido apagado) que el autor documenta explicitamente y que no se ha corregido en esta version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTextToSpeech2 (familia Paradee-8M), exportada a ONNX opset 17 |
| Parametros totales | 7,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; entrada `input_ids` de hasta 402 fonemas por fragmento |
| Tipos de cuantizacion | int8 (archivo `onnx/model_quantized.onnx`, 8,46 MB) |
| Idiomas soportados | Bahasa Melayu (Malasia), con unas 430 palabras inglesas de uso comun |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (cuantizado int8); pesos originales en el modelo base Paradee-8M |
| Frecuencia de muestreo de salida | 24 kHz mono |
| Vocabulario | 178 simbolos (heredado de Kokoro-82M) |
| Entradas | `input_ids` (int64 `[1,T]`, ids de fonema con 0 en cada extremo) y `speed` (float32 `[1]`) |
| Libreria | transformers.js 3.x |
| Region | us |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura StyleTextToSpeech2 de Paradee-8M-v1.3, un modelo TTS de 8 millones de parametros, inicializado desde los pesos de ese modelo base. La entrada de texto se convierte primero a fonemas mediante un front-end malasio basado en reglas (paquete `kecil_tts/`, portado linea a linea a JavaScript en `js/`), que utiliza el vocabulario de 178 simbolos de Kokoro-82M y un lexico de 24.000 palabras para resolver las vocales pepet y taling. El modelo consume ids de fonema y un parametro de velocidad, y produce audio a 24 kHz.

El entrenamiento se realizo sobre un corpus sintetico: aproximadamente 750 frases se convirtieron a voz con Chatterbox Multilingual (un modelo mayor), se normalizaron a una unica voz y se recortaron hasta conservar unos 49 minutos de audio; 60 frases se reservaron para test. La innovacion clave de la version 0.2 es el alineamiento temporal: en 0.1 la mitad de los limites de fonema dentro de palabra estaban desviados mas de un fotograma (25 ms) porque se estimaban por proporciones; en 0.2 se temporizan los fonemas de cada palabra malasia mediante alineamiento forzado a nivel de letra sobre el audio de entrenamiento (6.050 de 6.318 palabras), manteniendo la misma arquitectura y receta. El entrenamiento completo llevo menos de una hora en una unica GPU T4. No se documenta uso de RLHF ni DPO.

## Capacidades

- Sintesis de voz a partir de texto en bahasa melayu (Malasia), con salida mono a 24 kHz.
- Pronunciacion de numeros, importes, fechas, horas y numeros de telefono mediante un normalizador basado en reglas que los lee en malasio.
- Manejo de un conjunto cerrado de unas 430 palabras inglesas frecuentes en el habla malasia.
- Control de velocidad mediante la entrada `speed`.
- Ejecucion en navegador con transformers.js (WebGPU o WASM) y en Python con onnxruntime, sin PyTorch.
- Procesamiento por fragmentos: el texto largo se divide en frases y se envia en piezas de como maximo 400 fonemas.
- No dispone de control de emocion, estilo ni seleccion de voz: una unica voz femenina sintetica.
- No soporta tool calling, agentes ni razonamiento multi-paso; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de textos cortos en malasio en aplicaciones web: el modelo se carga con transformers.js en una pestana y sintetiza frases de hasta 400 fonemas por fragmento, sin enviar datos al servidor (el propio autor publica un Space de demostracion que funciona en local).
- Atencion al cliente automatizada en malasio: el modelo cubre el estilo de call center (citas, facturas, entregas) con un CER mediano del 4,8 % en frases no vistas de ese dominio, adecuado para respuestas habladas de longitud corta.
- Anuncios y mensajes de voz para numeros, importes y fechas: el normalizador basado en reglas lee cifras y horas en malasio con un CER mediano del 2,9 % en el conjunto de numeros y dinero evaluado.
- Sistemas embebidos y de bajo consumo: con 8,46 MB en int8 y unas 25 veces tiempo real en un solo hilo de CPU, cabe en dispositivos sin GPU y en entornos con memoria limitada.
- Prototipado y pruebas de accesibilidad: al no requerir PyTorch ni GPU, permite integrar voz malasia en demos de Node, Gradio (`examples/gradio_app.py`) o paginas web con un coste de infraestructura minimo.
- Generacion de audio para contenidos educativos o avisos en malasio: util para locuciones cortas donde la calidad timbrica no es critica y se acepta una voz sintetica unica, declarando su naturaleza sintetica.

## Benchmarks y rendimiento

La calidad se midio haciendo escuchar la salida del modelo a Whisper large-v3 y comparando la transcripcion con el texto original (tasa de error de caracteres, CER; menor es mejor). El propio reconocedor comete alrededor de un 9 % de errores sobre los clips de referencia, de modo que ningun modelo puntua 0.

| Conjunto de frases no vistas | n | CER mediana v0.1 | CER mediana v0.2 | v0.2 con CER <= 8 % |
|---|---|---|---|---|
| Estilo call center (citas, facturas, entregas) | 40 | 9,7 % | 4,8 % | 70 % |
| Conjunto mixto retenido, global | 60 | 17 % | 6,3 % | 52 % |
| — de estilo call center | 23 | 12,5 % | 2,9 % | no disponible |
| — numeros y dinero | 12 | 21 % | 2,9 % | no disponible |
| — texto general | 17 | 17 % | 12 % | no disponible |
| — malasio con palabras inglesas | 6 | 17 % | 18 % | no disponible |

Rendimiento de inferencia declarado por el autor: aproximadamente 25 veces tiempo real en un hilo de CPU con onnxruntime; aproximadamente 15 veces en una pestana de navegador con WebGPU (6 veces en la primera llamada). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) por tratarse de un modelo TTS.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en int8; el archivo ONNX pesa 8,46 MB y el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: ninguna en particular; funciona en cualquier GPU con soporte WebGPU para la ruta de navegador y en CPU para la ruta de onnxruntime. El autor entreno en una T4, pero la inferencia no requiere GPU dedicada.
- Cabe en GPU consumer: si, en cualquier modelo (incluidas integradas) y tambien en CPU.
- Opciones de despliegue: onnxruntime en Python (con `numpy`, `huggingface_hub` y `soundfile`), transformers.js 3.x en navegador o Node, Gradio (`examples/gradio_app.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: unas 25 veces tiempo real en un hilo de CPU; unas 15 veces en WebGPU (6 veces en la primera llamada). El texto se procesa en fragmentos de hasta 400 fonemas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Suaradee v0.2 (Kecil-TTS Yati) | 7,9 M | Malasio (+ ingles acotado) | ONNX int8, transformers.js / onnxruntime | Apache 2.0 | Voz unica, 24 kHz, sonido apagado documentado |
| Paradee-8M-v1.3 (modelo base) | 8 M | No disponible en la informacion | Pesos del modelo base; exportable a ONNX | No disponible en la informacion | Origen de arquitectura y receta; sin especializacion malasia |
| Kecil-TTS Yati v0.1 (version previa) | 7,9 M | Malasio | ONNX int8 | Apache 2.0 | Mismo timbre apagado; CER mediana global del 17 % frente al 6,3 % de v0.2 |
| Kokoro-82M | 82 M | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Fuente del vocabulario de 178 simbolos usado por el front-end |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la informacion proporcionada.

## Limitaciones y advertencias

- Sonido apagado sin corregir respecto a v0.1: el audio tiene aproximadamente un 30 % menos de energia por encima de 4 kHz que la voz de entrenamiento y los armonicos superiores estan difuminados (cualidad "amortiguada" o ligeramente faseada). El autor atribuye la causa al entrenamiento del decodificador, no al arreglo temporal.
- Punto debil en palabras inglesas: las frases que mezclan malasio e ingles puntuan alrededor del 18 % de CER; solo se cubren palabras inglesas incluidas en una lista de unas 430.
- Texto general (estilo Wikipedia, nombres propios, toponimos) presenta un CER mediano de aproximadamente el 12 %.
- Una unica voz femenina sintetica, sin control de emocion ni de estilo.
- Disenado para frases cortas: el texto largo se trocea en frases y en piezas de como maximo 400 fonemas.
- Las frases de evaluacion provienen del mismo pool de prompts que las de entrenamiento (distintas frases, estilo similar), por lo que el texto libre de otras fuentes sera mas dificil que lo que sugieren las cifras.
- Riesgo de alucinacion acustica y de errores de pronunciacion en vocabulario fuera del lexico de 24.000 palabras; conviene validar la salida en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el autor pide declarar explicitamente que la voz es sintetica.
- No se documentan sesgos demograficos ni de otro tipo en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/suaradee-v0.2
- Modelo base: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Version anterior: https://huggingface.co/Suarify/kecil-tts-yati-v0.1
- Demo web (Space): https://huggingface.co/spaces/Suarify/kecil-tts-web
- Paquete Python (wheel): https://huggingface.co/Suarify/kecil-tts-yati-v0.2/resolve/main/dist/kecil_tts_8m-0.3.0-py3-none-any.whl
