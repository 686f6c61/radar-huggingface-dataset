# Suarify/suaradee-v0.3

## Resumen

Suaradee v0.3 (publicado en la model card como Kecil-TTS Yati v0.3) es un modelo de síntesis de voz (text-to-speech) para bahasa Melayu (malayo de Malasia) desarrollado por Suarify. Se trata de un modelo extremadamente compacto: 7,9 millones de parámetros y un único archivo ONNX cuantizado de 8,46 MB, lo que le permite ejecutarse en una pestaña de navegador mediante transformers.js (WebGPU o WASM) o en un solo hilo de CPU en Python con onnxruntime. Deriva del modelo base sahilmahendrakar/Paradee-8M-v1.3, sobre el que se ha construido un front-end fonético específico para malayo.

La relevancia de esta versión radica en que es la "release de precisión": mantiene la misma arquitectura que la v0.2, pero se reentrenó tras eliminar 120 de los 742 clips de entrenamiento que el reconocedor de referencia leía mal. El resultado es una mejora de aproximadamente el 15 % en la tasa de error a nivel de palabra (medida como CER con Whisper large-v3), especialmente en texto general. La arquitectura es un modelo estilo StyleTTS2 (pipeline `style_text_to_speech_2`) con salida de audio mono a 24 kHz.

El modelo está pensado para integrarse en aplicaciones web y entornos con recursos muy limitados, no para producción de audio de alta fidelidad. Su principal limitación conocida, explícita en la model card, es un timbre apagado ("muffled") heredado de las versiones anteriores que no se ha corregido en esta entrega.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (pipeline `style_text_to_speech_2`), exportada a ONNX |
| Parametros totales | 7,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada `input_ids` de hasta T=402 fonemas; texto largo se trocea en fragmentos de máximo 400 fonemas) |
| Tipos de cuantizacion | int8 (archivo `onnx/model_quantized.onnx`, 8,46 MB) |
| Idiomas soportados | Bahasa Melayu (Malasia), con palabras inglesas comunes del habla malasia |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (cuantizado int8); distribución adicional como wheel de Python (`kecil_tts_8m-0.3.0-py3-none-any.whl`) |
| Frecuencia de muestreo de salida | 24 kHz mono |
| Entradas | `input_ids` (int64 `[1,T]`, ids de fonemas con 0 en cada extremo) y `speed` (float32 `[1]`) |
| Modelo base | sahilmahendrakar/Paradee-8M-v1.3 |
| Descargas | 266 |
| Fecha de creacion | 2026-11-15 |

## Arquitectura y entrenamiento

El modelo sigue la familia StyleTTS2, un sistema TTS neuronal que combina un codificador de texto/fonemas con un decodificador acústico y un vocoder, y que en este caso se ha exportado a un único grafo ONNX. La entrada es una secuencia de ids de fonemas (producida por el front-end de malayo incluido en `js/`, que convierte texto en fonemas) y un parámetro de velocidad. La salida es audio mono a 24 kHz. El archivo ONNX se ha adaptado para ser "WebGPU-safe": el acumulador de fase en float64 se ha pasado a float32, los límites de slice de 64 bits se han recortado y se ha eliminado una inversión de ruido superflua, sin alterar el audio resultante.

El entrenamiento parte del modelo base Paradee-8M-v1.3. Para la v0.3 se puntuaron los clips de entrenamiento con el mismo reconocedor usado en la evaluación (Whisper large-v3) y se descartaron los 120 peores de 742 (109 que el reconocedor no podía leer de vuelta y 30 con velocidades de habla inusuales o solapamientos). Después se reentrenó el decodificador y la parte de texto con la misma receta que la v0.2. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF/DPO; esa información no está disponible. La evaluación se realiza mediante ASR round-trip: se sintetiza el audio, se transcribe con Whisper large-v3 y se compara con el texto original mediante CER.

## Capacidades

- Síntesis de voz a partir de texto en bahasa Melayu (Malasia), con salida mono a 24 kHz.
- Manejo de un conjunto de unas 430 palabras inglesas comunes integradas en el habla malasia.
- Normalización rule-based de números, cantidades, fechas, horas y números de teléfono, que se leen en malayo.
- Control de velocidad mediante el parámetro `speed`.
- Ejecución en navegador con transformers.js 3.x (WebGPU si está disponible, si no WASM) y en Python con onnxruntime y numpy, sin PyTorch.
- Troceado automático de texto largo por finales de frase en fragmentos de hasta 400 fonemas.
- No dispone de control de emoción ni de estilo; una única voz femenina sintética.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Lectura de contenido web en malayo: el modelo puede integrarse en una página con transformers.js y leer artículos o avisos directamente en el navegador del usuario, sin enviar texto a un servidor, gracias a sus 8,46 MB y a su ejecución en WebGPU o WASM.
- Asistentes de voz para atención al cliente en malayo: la categoría de "call-centre style" (citas, facturas, entregas) obtiene un CER mediano del 5,3 %, lo que lo hace adecuado para respuestas cortas y guiones predecibles en un bot telefónico o de chat con voz.
- Accesibilidad en aplicaciones móviles o de escritorio: al caber en un solo hilo de CPU y no requerir PyTorch, puede empaquetarse en aplicaciones ligeras para lectura de pantalla en malayo.
- Pruebas y prototipado de interfaces de voz: su velocidad (unas 25 veces tiempo real en un hilo de CPU con onnxruntime) permite generar lotes de audio de prueba rápidamente durante el desarrollo.
- Sistemas embebidos o de borde con recursos mínimos: el archivo ONNX de 8,46 MB y la inferencia en CPU lo hacen viable en dispositivos con poca memoria, siempre que el caso de uso tolere la calidad de audio limitada.
- Generación de avisos y notificaciones habladas: frases cortas (categoría con CER mediano del 0 % en la v0.3) encajan bien con anuncios de transporte, recordatorios o alertas en malayo.
- Demos educativas de TTS en el navegador: el Space de demostración y los ejemplos de Gradio permiten mostrar el pipeline completo sin infraestructura de servidor.

## Benchmarks y rendimiento

La model card reporta CER (character error rate, menor es mejor) medido con Whisper large-v3 sobre 200 frases de test no vistas, comparando v0.2 y v0.3. El propio reconocedor tiene un error de aproximadamente el 9 % sobre los clips de entrenamiento, por lo que ninguna puntuación llega a 0; diferencias menores de unos 2 puntos se consideran ruido.

| Categoria | n | v0.2 (mediana / media capada) | v0.3 (mediana / media capada) |
|---|---|---|---|
| Texto general (estilo Wikipedia, nombres, lugares) | 70 | 11,8 % / 14,7 % | 7,0 % / 10,0 % |
| Estilo call-centre (citas, facturas, entregas) | 60 | 5,6 % / 6,3 % | 5,3 % / 7,1 % |
| Números y dinero | 30 | 5,0 % / 8,3 % | 0,8 % / 6,3 % |
| Malayo con palabras inglesas | 20 | 21,2 % / 23,0 % | 22,5 % / 24,6 % |
| Preguntas | 10 | 0 % / 3,0 % | 0 % / 2,7 % |
| Frases cortas | 10 | 7,3 % / 14,3 % | 0 % / 10,4 % |
| **Global** | **200** | **7,5 % / 11,4 %** | **6,2 % / 9,7 %** |

En un conjunto separado de 60 frases held-out (distintas pero de estilo similar) la mediana es del 5,3 %. La model card advierte que las frases held-out provienen del mismo pool de prompts que las de entrenamiento, por lo que texto libre de otras fuentes será más difícil que lo que sugieren estas cifras. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el archivo ONNX int8 ocupa 8,46 MB y la inferencia puede ejecutarse en CPU o en GPU integrada.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la ejecución en navegador; en Python basta CPU con onnxruntime. No requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo e incluso en un solo hilo de CPU: aproximadamente 25 veces tiempo real en un hilo de CPU con onnxruntime y unas 15 veces en una pestaña de navegador con WebGPU (6 veces en la primera llamada).
- Opciones de despliegue: onnxruntime + numpy en Python (wheel `kecil_tts_8m-0.3.0-py3-none-any.whl`), transformers.js 3.x en navegador o Node (WebGPU o WASM), y Gradio mediante `examples/gradio_app.py`.
- Latencia y throughput: los valores anteriores (25x y 15x tiempo real) son los únicos datos publicados; no se detallan latencias absolutas por petición.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos TTS en malayo comparables en parámetros, contexto o rendimiento. La model card solo compara la v0.3 con la v0.2 del mismo proyecto y menciona el modelo base Paradee-8M-v1.3, pero sin ofrecer una tabla comparativa de rendimiento frente a alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Suaradee v0.3 (Kecil-TTS Yati) | 7,9 M | hasta 402 fonemas por fragmento | Apache 2.0 | Hugging Face, ONNX int8 |
| Kecil-TTS Yati v0.2 | 7,9 M (misma arquitectura) | hasta 402 fonemas por fragmento | Apache 2.0 | Hugging Face |
| Paradee-8M-v1.3 (modelo base) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sonido apagado ("muffled") sin cambios respecto a v0.1 y v0.2: el audio tiene aproximadamente un 30 % menos de energía por encima de 4 kHz que el habla de entrenamiento y los armónicos superiores están difuminados. La causa es el entrenamiento del decodificador, no la corrección de timing que mejoró las palabras; se probó una reparación sin entrenamiento y se rechazó (el sonido distribuido fue preferido 8 de 8 veces).
- Las palabras inglesas son el punto débil: las frases que mezclan malayo e inglés puntúan alrededor del 22 % de CER, y solo se manejan palabras inglesas de una lista de unas 430 comunes.
- El texto general (estilo Wikipedia, nombres, topónimos) tiene aproximadamente un 7 % de error mediano.
- Una única voz femenina sintética, sin control de emoción ni de estilo.
- Diseñado para frases cortas: el texto largo se trocea por finales de frase en fragmentos de hasta 400 fonemas.
- Los números, cantidades, fechas, horas y teléfonos se leen en malayo mediante un normalizador rule-based, lo que puede fallar en formatos no previstos.
- Es habla sintética: la model card pide indicarlo explícitamente cuando se use.
- Las frases held-out de evaluación provienen del mismo pool que las de entrenamiento, por lo que el rendimiento en texto libre real puede ser peor que las cifras reportadas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Paradee-8M-v1.3, cuya licencia no se detalla en la información disponible.
- No se han publicado datos sobre sesgos demográficos o acentos; al estar entrenado para malayo de Malasia, puede no representar bien otras variantes del malayo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/suaradee-v0.3
- Modelo base: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Versión anterior v0.2: https://huggingface.co/Suarify/kecil-tts-yati-v0.2
- Demo web (Space): https://huggingface.co/spaces/Suarify/kecil-tts-web
- Wheel de Python: https://huggingface.co/Suarify/kecil-tts-yati-v0.3/resolve/main/dist/kecil_tts_8m-0.3.0-py3-none-any.whl
