# Suarify/kecil-tts-yati-v0.4.1

## Resumen

Kecil-TTS Yati v0.4.1 es un modelo de síntesis de voz (text-to-speech) en bahasa melayu (malasio) desarrollado por Suarify. Se trata de un modelo extremadamente compacto: 7,9 millones de parámetros y un único fichero ONNX de 8,46 MB con pesos en int8, lo que permite ejecutarlo en una pestaña del navegador mediante transformers.js (WebGPU o WASM) o en un solo hilo de CPU en Python con onnxruntime, sin necesidad de PyTorch.

El modelo deriva de la arquitectura Paradee-8M-v1.3 de sahilmahendrakar y se distribuye como una voz concreta, Yati (femenina), la voz por defecto de la demo Kecil-TTS. La versión 0.4.1 mantiene exactamente los mismos pesos entrenados que la v0.4 y solo cambia la exportación ONNX: la síntesis de ruido de respiración se recoloca entre los armónicos en lugar de superponerse a ellos, y la ruta de ruido de ráfaga solo se activa en tramas no sonoras, lo que reduce la textura apagada o acuosa.

Su relevancia actual reside en la combinación de tamaño mínimo, licencia permisiva CC BY 4.0 y ejecución local sin GPU dedicada, lo que lo hace adecuado para interfaces web, dispositivos embebidos y aplicaciones de privacidad estricta donde el audio no puede salir del dispositivo. La salida es mono a 24 kHz y la velocidad declarada es de aproximadamente 25 veces tiempo real en un hilo de CPU y unas 15 veces en WebGPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Paradee-8M-v1.3 (decodificador con parte armónica de pitch/fase y parte de ruido de respiración); exportada a ONNX |
| Parametros totales | 7,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada `input_ids` de hasta T=402 fonemas con 0 en cada extremo |
| Tipos de cuantizacion | int8 (fichero `onnx/model_quantized.onnx`) |
| Idiomas soportados | Bahasa Melayu (Malasia), con palabras inglesas frecuentes en el habla malasia |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX cuantizado a int8; paquete Python `kecil_tts` 0.4.1; integración JS mediante transformers.js 3.x |
| Frecuencia de muestreo de salida | 24 kHz mono |
| Tamano del fichero | 8,46 MB |
| Entradas | `input_ids` (int64 `[1,T]`, ids de fonemas) y `speed` (float32 `[1]`) |
| Modelo base | sahilmahendrakar/Paradee-8M-v1.3 |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Paradee-8M-v1.3, un sistema TTS de muy baja escala. El decodificador sintetiza dos componentes: una parte armónica que modela el pitch y la fase aprendida, y una parte de ruido que representa la respiración. La exportación a ONNX de la v0.4.1 recoloca ese ruido entre los armónicos (en lugar de sobre ellos) y restringe la ruta de ruido de ráfaga a las tramas no sonoras, lo que corrige la textura apagada de la versión anterior. El acumulador de fase de pitch se ejecuta en float32 para que el grafo sea compatible con WebGPU, y los límites de slice de 64 bits están acotados.

Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y el uso de RLHF o DPO no están disponibles en la información proporcionada. La model card sí indica que duplicar el audio de entrenamiento no mejoró el rendimiento en frases mixtas malayo-inglés, y que la atenuación de altas frecuencias es heredada del entrenamiento del decodificador, no de la exportación. La evaluación se realizó pasando el audio sintetizado a Whisper large-v3 y comparando la transcripción con el texto original mediante tasa de error de caracteres (CER).

## Capacidades

- Síntesis de voz en bahasa melayu a partir de texto, con salida mono a 24 kHz.
- Manejo de palabras inglesas comunes dentro de frases malayas, aunque con peor precisión.
- Pronunciación de números, cantidades monetarias, preguntas y frases cortas.
- Control de velocidad mediante la entrada `speed` (float32).
- Ejecución en navegador con transformers.js 3.x (WebGPU o WASM) y en Python con onnxruntime, sin PyTorch.
- Conversión de voz a un segundo hablante: la ruta de pitch y sonoridad se mantiene intacta en la exportación.
- No dispone de tool calling, function calling, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento; es exclusivamente un modelo TTS.
- Multilingüismo limitado al par malayo-inglés; no cubre castellano ni otras lenguas.

## Casos de uso

- Asistentes de voz locales en navegador: integrado con transformers.js, el modelo sintetiza respuestas sin enviar texto ni audio a ningún servidor, lo que encaja en aplicaciones de privacidad estricta y en entornos sin conectividad.
- Atención al cliente automatizada en malayo: el modelo cubre el estilo de centro de llamadas (CER mediana del 4,3 % en la categoría correspondiente) con frases de citas, facturas y entregas, adecuado para respuestas pregrabadas dinámicas o IVR.
- Lectura de contenido web y accesibilidad: al caber en 8,46 MB y ejecutarse en un hilo de CPU, puede incorporarse como lector de pantalla ligero en páginas y aplicaciones para usuarios con discapacidad visual.
- Dispositivos embebidos y de bajo consumo: su tamaño permite desplegarlo en Raspberry Pi o microcontroladores con onnxruntime, generando avisos hablados en malayo sin GPU.
- Prototipado rápido de interfaces de voz: el paquete Python y los ejemplos de Gradio permiten validar flujos de conversación en minutos, sin dependencias pesadas.
- Generación de audiolibros o boletines en malayo: la velocidad de unas 25 veces tiempo real en un solo hilo de CPU permite procesar lotes de texto en servidores modestos.
- Pruebas de conversión de voz: la ruta de pitch y sonoridad intacta permite experimentar con cambio de hablante sobre la voz Yati.

## Benchmarks y rendimiento

Evaluación mediante Whisper large-v3 sobre 200 frases de test (CER mediana / media acotada; menor es mejor). La model card indica que el reconocedor confunde aproximadamente el 9 % de los caracteres de los clips de entrenamiento, por lo que diferencias inferiores a 1,5 puntos se consideran ruido.

| Categoria | n | v0.2 | v0.3 | v0.4 / v0.4.1 |
|---|---|---|---|---|
| Texto general (estilo Wikipedia, nombres, lugares) | 70 | 9,9 % / 13,1 % | 6,4 % / 11,2 % | 5,9 % / 10,2 % |
| Estilo centro de llamadas (citas, facturas, entregas) | 60 | 5,2 % / 6,5 % | 4,9 % / 7,3 % | 4,3 % / 6,2 % |
| Numeros y dinero | 30 | 5,0 % / 6,5 % | 0 % / 5,8 % | 2,2 % / 6,0 % |
| Malayo con palabras inglesas | 20 | 18,4 % / 23,9 % | 19,2 % / 26,2 % | 17,9 % / 24,9 % |
| Preguntas | 10 | 1,7 % / 3,3 % | 0 % / 2,4 % | 0 % / 4,3 % |
| Frases cortas | 10 | 13,5 % / 15,9 % | 0 % / 15,4 % | 4,0 % / 10,2 % |
| Total | 200 | 7,5 % / 10,8 % | 5,9 % / 10,5 % | 5,5 % / 9,5 % |

En el conjunto separado de 60 frases reservadas: v0.4 obtiene 4,8 % / 8,5 %, frente a 4,9 % / 8,9 % de v0.2 y 5,6 % / 10,3 % de v0.3.

Métricas de textura sonora comparadas con la voz de referencia Chatterbox:

| Metrica | Referencia Chatterbox | v0.4 | v0.4.1 |
|---|---|---|---|
| Periodicidad | 0,699 | 0,745 | 0,750 |
| Planitud espectral 2-6 kHz | 0,621 | 0,698 | 0,598 |
| Proporcion de energia >4 kHz | 0,080 | 0,040 | 0,032 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el fichero ONNX ocupa 8,46 MB y la inferencia en CPU no requiere VRAM. En WebGPU, el modelo cabe holgadamente en cualquier GPU integrada o dedicada.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la ruta de navegador; no se requiere A100, H100 ni RTX 4090. En servidor, una CPU moderna es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en gráficas integradas; también funciona sin GPU.
- Opciones de despliegue: onnxruntime en Python (paquete `kecil_tts` 0.4.1), transformers.js 3.x en navegador o Node, Gradio mediante `examples/gradio_app.py`, y la demo web del Space de Suarify.
- Latencia y throughput: aproximadamente 25 veces tiempo real en un hilo de CPU con onnxruntime y unas 15 veces en una pestaña de navegador con WebGPU (6 veces en la primera llamada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Ejecucion |
|---|---|---|---|---|---|
| Kecil-TTS Yati v0.4.1 | 7,9 M | Hasta 402 fonemas | Malayo (con ingles) | CC BY 4.0 | ONNX int8, CPU y navegador |
| Paradee-8M-v1.3 (modelo base) | 8 M aprox. | no disponible | no disponible | no disponible | no disponible |
| Kecil-TTS Michael v0.2 | misma arquitectura | Hasta 402 fonemas | Malayo (con ingles) | no disponible en la informacion | ONNX, CPU y navegador |
| Chatterbox (referencia de calidad) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos TTS de la misma categoría en la información proporcionada, salvo las métricas de textura frente a la referencia Chatterbox incluidas arriba.

## Limitaciones y advertencias

- La atenuación de altas frecuencias es heredada del entrenamiento del decodificador, no de la exportación: aunque la v0.4.1 elimina la textura acuosa, el brillo general sigue por debajo de la referencia Chatterbox y puede quedar una cola acuosa tenue al final de las frases.
- Las frases que mezclan malayo e inglés son el punto débil: rondan el 18 % de CER y duplicar el audio de entrenamiento no mejoró esta cifra.
- La evaluación depende de Whisper large-v3 como reconocedor, que ya confunde aproximadamente el 9 % de los caracteres de los clips de entrenamiento; las diferencias menores de 1,5 puntos no son significativas.
- El modelo solo cubre bahasa melayu; no soporta castellano ni otras lenguas, y no debe usarse como TTS multilingüe.
- Es una única voz (Yati); para otras voces hay que recurrir a los modelos hermanos de la familia Kecil-TTS.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero conviene revisar los términos de los modelos base y de los datos de entrenamiento originales antes de un despliegue en producción.
- Riesgo de alucinación en el sentido de pronunciación incorrecta de palabras no vistas o de nombres propios; no genera texto, por lo que no aplica el riesgo de alucinación textual.
- No dispone de marcas de agua ni de mecanismos de identificación de voz sintética indicados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kecil-tts-yati-v0.4.1
- Versión anterior v0.4: https://huggingface.co/Suarify/kecil-tts-yati-v0.4
- Voz masculina Michael: https://huggingface.co/Suarify/kecil-tts-michael-v0.2
- Modelo base Paradee-8M-v1.3: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Demo web (Space): https://huggingface.co/spaces/Suarify/suaradee-web
- Paquete Python: https://huggingface.co/Suarify/kecil-tts-yati-v0.4.1/resolve/main/dist/kecil_tts-0.4.1-py3-none-any.whl
