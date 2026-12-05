# Suarify/kecil-tts-yati-v0.5.0

## Resumen

Kecil-TTS Yati v0.5.0 es un modelo de síntesis de voz (text-to-speech) en bahasa melayu (malasio) con voz femenina, desarrollado por Suarify. Se trata de un modelo extremadamente compacto: 7,9 millones de parámetros y un único archivo ONNX de 8,47 MB con pesos en int8, lo que permite ejecutarlo íntegramente en el navegador mediante transformers.js (WebGPU o WASM) o en un solo hilo de CPU en Python, sin enviar datos a ningún servidor.

El modelo deriva de Paradee-8M-v1.3 de Sahil Mahendrakar y se distribuye como una destilación práctica de un profesor de mayor calidad (Chatterbox Multilingual de Resemble AI). La versión 0.5.0 incorpora un decodificador afinado de forma adversarial (calentamiento del discriminador más etapa GAN en fp32) respecto a la versión 0.4.1, manteniendo intactos el lado del texto, la arquitectura del decodificador y el tamaño del archivo.

Su relevancia radica en la combinación de tamaño mínimo, funcionamiento totalmente offline y soporte de code-switching con palabras inglesas habituales en el habla malasia, lo que lo hace adecuado para aplicaciones embebidas, web y de privacidad estricta donde no cabe un modelo TTS convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal basada en Paradee-8M, con decodificador afinado adversarialmente; exportada a ONNX |
| Parametros totales | 7,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos del archivo `onnx/model_quantized.onnx`); sin operaciones float64 |
| Idiomas soportados | Bahasa Melayu (Malasia), con palabras inglesas comunes en el habla malasia |
| Licencia | CC BY 4.0 (código y pesos); `lexicon_e.json` derivado de Wiktionary bajo CC BY-SA 4.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 8,47 MB); paquete Python `kecil_tts-0.5.0-py3-none-any.whl` |
| Frecuencia de salida | 24 kHz mono |
| Entradas | `input_ids` (int64 `[1,T]`) y `speed` (float32 `[1]`) |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El modelo parte de Paradee-8M-v1.3, un TTS neuronal de 7,9 M de parámetros, y se ha destilado a partir de clips del profesor Chatterbox Multilingual. La versión 0.5.0 introduce únicamente un cambio respecto a 0.4.1: un decodificador afinado de forma adversarial, con una fase de calentamiento del discriminador seguida de una etapa GAN en fp32 (fase 3 del documento REVIEW.md del repositorio de entrenamiento). El lado del texto, la receta de exportación FIX H, la arquitectura del decodificador y el tamaño del archivo permanecen sin cambios.

El entrenamiento se evaluó con UTMOS22-strong sobre un conjunto fijo de 80 frases (40 generales, 20 de code-switching y 20 numéricas). Un intento de expansión de datos (fase 4) fue descartado: sobre 50 frases nuevas, los clips generales (2,2 %) y conversacionales (1,9 %) superaron la puerta de 2,5 % CER, pero los numéricos (43,8 %) y de code-switching (10,8 %) no lo hicieron. El modelo conserva el problema de sonoridad F0 identificado en REVIEW.md (aproximadamente un 18 % de caídas de voz sonora) porque esta versión no modificó el lado del texto. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición exacta del dataset.

## Capacidades

- Síntesis de voz femenina en bahasa melayu a 24 kHz mono.
- Control de velocidad mediante la entrada `speed` (float32).
- Code-switching: admite palabras inglesas de uso común en el habla malasia.
- Ejecución en navegador mediante transformers.js con WebGPU o WASM.
- Ejecución en Python en un solo hilo de CPU con onnxruntime.
- Funcionamiento totalmente offline: un único archivo, sin servidor ni API.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo TTS).
- No dispone de modo thinking, visión ni audio de entrada.
- Capacidades multilingües limitadas al malasio y al inglés incrustado.

## Casos de uso

- Lectura de contenido web en malasio: integración con transformers.js para leer artículos o avisos en voz alta directamente en el navegador, sin enviar el texto a un servidor y con un único archivo de 8,47 MB.
- Asistentes de voz embebidos en dispositivos de bajos recursos: el modelo cabe en un solo hilo de CPU y en 8,47 MB, por lo que puede ejecutarse en Raspberry Pi o dispositivos IoT para dar respuestas habladas en malasio.
- Atención al cliente automatizada en malasio: generar respuestas de voz para sistemas IVR o chatbots telefónicos, con soporte de palabras inglesas frecuentes en el habla malasia y control de velocidad para adaptarse a distintos contextos.
- Accesibilidad para personas con discapacidad visual: lectura de pantalla en aplicaciones móviles o de escritorio en bahasa melayu, con funcionamiento offline que garantiza la privacidad del contenido leído.
- Aplicaciones de privacidad estricta: sectores sanitario, legal o financiero donde el texto no puede salir del dispositivo; el modelo procesa todo localmente en el navegador o en CPU.
- Prototipado rápido de interfaces de voz: gracias al paquete Python `kecil_tts` y a la integración con transformers.js, permite validar flujos de voz en malasio sin infraestructura de servidores ni costes de API.
- Generación de avisos y anuncios pregrabados: producción de clips de voz para megafonía, transporte público o aplicaciones de domótica en malasio, con la advertencia de que es voz sintética.

## Benchmarks y rendimiento

Resultados medidos con UTMOS22-strong a 16 kHz sobre un conjunto fijo de 80 frases (40 generales, 20 de code-switching, 20 numéricas), media y percentil 10:

| Modelo | UTMOS media | UTMOS p10 |
|---|---|---|
| Chatterbox teacher (techo) | 3,553 | 3,162 |
| **Yati v0.5 (este modelo)** | **2,275** | **1,793** |
| Yati v0.4.1 | 2,158 | 1,738 |
| Michael v0.3.1 | 1,813 | 1,445 |

Clasificación completa del desarrollo (mismo conjunto de 80 frases):

| Candidato | UTMOS media | UTMOS p10 | Publicado |
|---|---|---|---|
| Chatterbox teacher (techo) | 3,553 | 3,162 | — |
| **P3 → v0.5 (decodificador adversarial)** | **2,275** | **1,793** | Sí, este modelo |
| P1 (cabeza de texto log-F0 + voiced/unvoiced) | 2,180 | 1,765 | No, sin ganancia audible |
| Yati v0.4.1 (base) | 2,158 | 1,738 | Sí, versión anterior |
| P2 (fine-tune del decodificador GTA) | 2,010 | 1,540 | No, peor que la base |

La mejora sobre v0.4.1 es de +0,12 UTMOS y, según la prueba de escucha ciega del autor con igualación de sonoridad, no fue claramente perceptible. La distancia al profesor Chatterbox es de aproximadamente 1,28 UTMOS.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el archivo ONNX ocupa 8,47 MB con pesos int8.
- GPU recomendadas: no requiere GPU; funciona en CPU de un solo hilo. En navegador puede acelerarse con WebGPU.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU; también en Raspberry Pi y dispositivos IoT.
- Opciones de despliegue: onnxruntime (Python), transformers.js (WebGPU o WASM en navegador), paquete `kecil_tts` (wheel de Python).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | UTMOS media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Kecil-TTS Yati v0.5.0** | 7,9 M | no disponible | 2,275 | CC BY 4.0 | Hugging Face, ONNX |
| Yati v0.4.1 | 7,9 M | no disponible | 2,158 | CC BY 4.0 | Hugging Face |
| Michael v0.3.1 | no disponible | no disponible | 1,813 | no disponible | Hugging Face |
| Chatterbox teacher (techo) | no disponible | no disponible | 3,553 | no disponible | no disponible |

## Limitaciones y advertencias

- La mejora sobre v0.4.1 es de +0,12 UTMOS y no fue claramente perceptible en la prueba de escucha ciega del autor; no debe presentarse como un salto cualitativo.
- Persiste el problema de sonoridad F0 identificado en REVIEW.md (aproximadamente un 18 % de caídas de voz sonora), sin cambios en esta versión.
- Distancia grande al profesor Chatterbox: aproximadamente 1,28 UTMOS por debajo del techo.
- El rendimiento en números es deficiente: el intento de expansión de datos mostró un 43,8 % CER en frases numéricas, por lo que no se recomienda para lectura de cifras críticas.
- El code-switching presenta un 10,8 % CER en la evaluación de expansión, superior a la puerta del 2,5 %.
- Idioma limitado al malasio con palabras inglesas; no soporta otros idiomas.
- Es voz sintética: el autor pide indicarlo explícitamente cuando se utilice.
- Licencia CC BY 4.0 para código y pesos, pero `lexicon_e.json` (y su copia en `js/g2p/`) deriva de Wiktionary y está bajo CC BY-SA 4.0, lo que impone obligaciones de compartir igual en esos componentes.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kecil-tts-yati-v0.5.0
- Modelo base: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Wheel de Python: https://huggingface.co/Suarify/kecil-tts-yati-v0.5.0/resolve/main/dist/kecil_tts-0.5.0-py3-none-any.whl
- Archivo ONNX: https://huggingface.co/Suarify/kecil-tts-yati-v0.5.0/resolve/main/onnx/model_quantized.onnx
- Créditos y licencias (NOTICE): https://huggingface.co/Suarify/kecil-tts-yati-v0.5.0/resolve/main/NOTICE
- Kokoro-82M (hexgrad): https://huggingface.co/hexgrad/Kokoro-82M
- Chatterbox Multilingual (Resemble AI): https://huggingface.co/ResembleAI/chatterbox
