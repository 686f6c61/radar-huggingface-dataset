# Suarify/suaradee-michael-v0.1

## Resumen

Suaradee Michael v0.1 (publicado también como Kecil-TTS Michael v0.1) es un modelo de síntesis de voz (text-to-speech) para bahasa melayu (malayo de Malasia) con voz masculina, desarrollado por Suarify. Se trata de un modelo extremadamente compacto: 7,9 millones de parámetros y un único archivo ONNX de 8,46 MB con pesos int8, derivado del modelo Paradee-8M-v1.3 de Sahil Mahendrakar. Su propósito es ofrecer TTS malayo ligero que pueda ejecutarse en una pestaña del navegador mediante transformers.js (WebGPU o WASM) o en un solo hilo de CPU en Python.

El modelo resuelve el problema de disponer de síntesis de voz malaya sin infraestructura pesada: un único archivo ONNX, una sola voz y un front-end fonético basado en reglas que convierte texto malayo en fonemas dentro del vocabulario de 178 símbolos de Kokoro-82M. Es la variante masculina del modelo femenino Kecil-TTS Yati v0.2, con el mismo tamaño, código y front-end. La salida es audio mono a 24 kHz.

Es relevante por su extrema ligereza (menos de 9 MB) y por su enfoque de despliegue en el navegador, pero también por sus limitaciones explícitas: es una primera versión con una tasa de error de caracteres (CER) mediana del 5,7 % en frases no vistas, y el propio autor advierte de que comete más errores que el modelo femenino. La licencia es Apache-2.0, aunque algunos componentes léxicos derivados de Wiktionary son CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal TTS de 8M parámetros (receta de Paradee-8M-v1.3), exportada a ONNX (opset 17) |
| Parametros totales | 7,9 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de TTS; el texto largo se divide en frases) |
| Tipos de cuantizacion | Pesos int8 (archivo `onnx/model_quantized.onnx`, 8,46 MB) |
| Idiomas soportados | Bahasa Melayu (Malasia), con palabras inglesas comunes en el habla malaya |
| Licencia | Apache-2.0 (léxicos derivados de Wiktionary: CC BY-SA 4.0) |
| Formato de pesos | ONNX (transformers.js / onnxruntime); paquete Python `kecil_tts` |
| Frecuencia de salida | 24 kHz mono |
| Entradas | `input_ids` (int64 `[1,T]`) y `speed` (float32 `[1]`) |
| Vocabulario fonético | 178 símbolos (el de Kokoro-82M) |
| Modelo base | sahilmahendrakar/Paradee-8M-v1.3 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura y la receta de entrenamiento de Paradee-8M-v1.3, partiendo de su fila de voz masculina estadounidense. El proceso de construcción consta de cuatro pasos: primero, un front-end malayo basado en reglas (`kecil_tts/`, portado línea por línea a `js/`) convierte el texto malayo en fonemas dentro del vocabulario de 178 símbolos de Kokoro-82M; segundo, unas 750 frases malayas se convirtieron en audio con Chatterbox Multilingual y se transformaron mediante conversión de voz a la voz masculina usando una referencia leída por Kokoro `am_michael`, recortando el audio posterior a la última palabra alineada; tercero, se entrenó la arquitectura de 8M parámetros con la receta de Paradee-8M durante menos de una hora en una única GPU T4; cuarto, los pesos se exportaron a ONNX (opset 17) con pesos int8 y se hicieron compatibles con WebGPU.

El conjunto de entrenamiento es pequeño: aproximadamente 49 minutos de voz malaya sintética, generada por Chatterbox Multilingual y sometida a conversión de voz dos veces (primero a voz femenina y luego a masculina). No se documenta el uso de RLHF ni DPO. La innovación principal no es arquitectónica sino de despliegue: un modelo de TTS de menos de 9 MB que corre en el navegador y admite streaming tanto en Python como en JavaScript.

## Capacidades

- Síntesis de voz en bahasa melayu (Malasia) con una única voz masculina sintética.
- Procesamiento de palabras inglesas comunes en el habla malaya (codeswitching limitado).
- Conversión de texto a fonemas mediante un front-end malayo basado en reglas, portado a Python y JavaScript.
- Salida de audio mono a 24 kHz.
- Control de velocidad mediante la entrada `speed` (float32).
- Ejecución en navegador con transformers.js (WebGPU o WASM) y en Python con onnxruntime.
- Soporte de streaming en las interfaces Python (`stream_python.py`) y Node (`stream_node.mjs`).
- División automática de texto largo en frases.
- No dispone de control de emoción ni de estilo, ni de soporte de tool calling, agentes o visión.

## Casos de uso

- Lectura de contenido web en malayo: integración en el navegador mediante transformers.js y WebGPU para leer artículos o interfaces en bahasa melayu sin enviar texto a un servidor, gracias a que el modelo pesa menos de 9 MB.
- Asistentes de voz embebidos en aplicaciones móviles o de escritorio: el modelo cabe en un solo hilo de CPU, lo que permite síntesis local en dispositivos sin GPU dedicada.
- Accesibilidad para personas con discapacidad visual: lectura de texto malayo en pantalla con una voz masculina, ejecutándose íntegramente en el cliente.
- Avisos y anuncios cortos en malayo: frases breves de atención al cliente o mensajes de sistema, donde el modelo rinde mejor (CER mediano del 1,1 % en la categoría de números y 0,0 % en preguntas).
- Prototipado rápido de productos de voz para el mercado malasio: el paquete Python `kecil_tts` y los ejemplos de streaming permiten validar una idea en minutos sin infraestructura de GPU.
- Generación de audio para pruebas automatizadas: al ser determinista y ligero, sirve para generar locuciones de prueba en pipelines de CI sin coste de API.
- Demos educativas de TTS en el navegador: ejemplo de modelo ONNX cuantizado a int8 ejecutado con WebGPU, útil para enseñar despliegue de modelos en el cliente.

## Benchmarks y rendimiento

La calidad se midió reproduciendo el habla del modelo a Whisper large-v3 y comparando con el texto (tasa de error de caracteres, CER; menor es mejor). No es un benchmark estándar de TTS, sino una evaluación interna del autor.

| Conjunto | n | CER mediana | CER media acotada | Proporción ≤ 8 % |
|---|---|---|---|---|
| Frases de test no vistas (cada 5.ª fila del test de 200 frases) | 40 | 5,7 % | 9,3 % | 55 % |
| Frases reservadas del conjunto de entrenamiento | 60 | 10,0 % | 15,6 % | 38 % |

Desglose por categoría en frases de test:

| Categoría | n | CER mediana |
|---|---|---|
| Codeswitch | 4 | 6,9 % |
| Conversacional | 12 | 11,9 % |
| General | 14 | 10,0 % |
| Números | 6 | 1,1 % |
| Preguntas | 2 | 0,0 % |
| Frases cortas | 2 | 11,9 % |

Como referencia, el habla con la que se entrenó el modelo obtiene un 4,3 % de CER mediana en los clips reservados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a un modelo de TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente despreciable; el archivo ONNX int8 ocupa 8,46 MB y la inferencia cabe en CPU.
- GPU recomendadas: cualquier GPU integrada o dedicada; en navegador se recomienda WebGPU. El entrenamiento se realizó en una única T4 en menos de una hora.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y también en CPU de un solo hilo.
- Opciones de despliegue: onnxruntime en Python (paquete `kecil_tts`), transformers.js en navegador (WebGPU o WASM), Node.js mediante los ejemplos de streaming.
- Latencia y throughput: no se han publicado cifras concretas de latencia o throughput en la información disponible; el autor indica que se ejecuta en un solo hilo de CPU y en una pestaña del navegador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / alcance | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Suaradee Michael v0.1 | 7,9 M | TTS, frases cortas | Malayo | Apache-2.0 | Hugging Face, ONNX |
| Kecil-TTS Yati v0.2 (modelo hermano femenino) | 8 M aprox. | TTS, frases cortas | Malayo | Apache-2.0 | Hugging Face |
| Paradee-8M-v1.3 (modelo base) | 8 M aprox. | TTS | Inglés (voz masculina EE. UU.) | No disponible en la información | Hugging Face |
| Kokoro-82M | 82 M | TTS multilingüe | Varios | No disponible en la información | Hugging Face |

El modelo hermano femenino Kecil-TTS Yati v0.2 comparte tamaño, código y front-end malayo, y según el autor es más preciso. Paradee-8M-v1.3 aporta la arquitectura y la receta de entrenamiento, pero está orientado a inglés. Kokoro-82M aporta el vocabulario fonético de 178 símbolos y la voz de referencia `am_michael`, pero es un modelo mucho mayor.

## Limitaciones y advertencias

- Tasa de error: el 45 % de las frases de test superaron el 8 % de CER (una palabra errónea o ausente o más); los nombres, números, palabras inglesas y frases largas son los puntos débiles.
- El modelo femenino v0.2 es más preciso según el autor.
- Una única voz masculina sintética, sin control de emoción ni de estilo; algunas frases suenan con acento ligeramente estadounidense.
- Entrenado con un conjunto pequeño: unos 49 minutos de voz malaya sintética generada por Chatterbox Multilingual y convertida dos veces.
- Diseñado para frases cortas; el texto largo se divide en frases y los front-ends Python y JS admiten streaming.
- Es habla sintética: el autor pide indicarlo explícitamente cuando se use.
- Licencia Apache-2.0 para código y pesos, pero los archivos `kecil_tts/lexicon_e.json` y `js/g2p/lexicon_e.json` derivan de datos de Wiktionary y son CC BY-SA 4.0, lo que impone obligaciones de atribución y compartir igual para esos componentes.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí de pronunciación incorrecta o palabras omitidas en textos fuera de dominio.
- No soporta tool calling, agentes, visión ni audio de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/suaradee-michael-v0.1
- Modelo hermano femenino Kecil-TTS Yati v0.2: https://huggingface.co/Suarify/kecil-tts-yati-v0.2
- Modelo base Paradee-8M-v1.3: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Kokoro-82M (hexgrad): https://huggingface.co/hexgrad/Kokoro-82M
- Chatterbox Multilingual (Resemble AI): no disponible en la información proporcionada
- Paquete Python `kecil_tts` (wheel): https://huggingface.co/Suarify/kecil-tts-michael-v0.1/resolve/main/dist/kecil_tts_8m-0.3.0-py3-none-any.whl
