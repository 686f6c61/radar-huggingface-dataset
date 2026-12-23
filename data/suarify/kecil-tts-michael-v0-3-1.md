# Suarify/kecil-tts-michael-v0.3.1

## Resumen

Kecil-TTS Michael v0.3.1 es un modelo de síntesis de voz (text-to-speech) en bahasa melayu con voz masculina, desarrollado por Suarify. Se trata de un modelo extremadamente compacto: 7,9 millones de parámetros en un único archivo ONNX cuantizado a int8 de 8,47 MB, derivado del modelo base sahilmahendrakar/Paradee-8M-v1.3. Su propuesta principal es la eficiencia: funciona en una pestaña de navegador mediante transformers.js (WebGPU o WASM) o en un solo hilo de CPU en Python, sin enviar datos fuera del dispositivo.

La relevancia de este modelo radica en su perfil de despliegue: inferencia completamente offline, coste cero de servidor y velocidad de aproximadamente 19 veces tiempo real en CPU y 4,5 veces tiempo real en navegador con WebGPU. La versión v0.3.1 mantiene los pesos de v0.3.0 y elimina el límite temporal (clamp) que ralentizaba el habla un 22 %, usando las duraciones propias del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS derivado de Paradee-8M-v1.3) |
| Parametros totales | 7,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: `input_ids` int64 [1,T] y `speed` float32 [1]) |
| Tipos de cuantizacion | int8 (archivo `onnx/model_quantized.onnx`, 8,47 MB) |
| Idiomas soportados | ms (bahasa melayu de Malasia, con palabras inglesas comunes) |
| Licencia | CC BY 4.0 (léxico derivado de Wiktionary bajo CC BY-SA 4.0) |
| Formato de pesos | ONNX (un único archivo) |
| Frecuencia de salida | 24 kHz mono |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo en la información proporcionada. Se sabe que deriva del modelo base sahilmahendrakar/Paradee-8M-v1.3 y que la exportación a ONNX se realizó en precisión completa en v0.3.0 para corregir distorsiones temporales: el modelo de texto genera fonemas de 1 a 8 frames, mientras que reconstrucciones anteriores producían vocales sostenidas de 16 frames (400 ms).

El camino de sonido (sin cambios desde v0.2.2) emplea 128 armónicos, ruido de respiración enmascarado entre parciales, un hangover de ráfaga de 22 ms para consonantes, suavizado de ganancia de ruido de 3 frames y un estante de aire de +3 dB por encima de 6,5 kHz. En v0.3.1 se eliminó el procesado posterior (gap-masking, burst gating, gain smoothing, air shelf) y se usa la salida cruda del vocoder, que en pruebas de escucha resultó más limpia. No se han publicado datos sobre tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Síntesis de voz en bahasa melayu con voz masculina sintética, a 24 kHz mono.
- Control de velocidad mediante el parámetro de entrada `speed`.
- Ejecución en navegador mediante transformers.js con WebGPU o WASM.
- Ejecución en Python con onnxruntime en un solo hilo de CPU.
- Funcionamiento completamente offline: un único archivo ONNX, sin necesidad de conexión tras la primera carga en navegador.
- Reconocimiento de palabras inglesas comunes presentes en el habla malasia.
- No dispone de control de emoción ni de estilo.
- No dispone de tool calling, capacidades de agente, visión ni audio de entrada.

## Casos de uso

- Atención al cliente en bahasa melayu: el modelo puede generar respuestas habladas en tiempo real en el propio dispositivo del usuario, sin coste de API ni envío de datos a servidores, adecuado para aplicaciones de privacidad estricta.
- Lectura de textos en aplicaciones web: integrado mediante transformers.js en una pestaña de navegador, permite leer notificaciones, artículos o formularios en voz alta con una carga inicial de 7 a 10 segundos y ejecución posterior desde caché.
- Sistemas embebidos y dispositivos de bajo recursos: con 8,47 MB y ~19 veces tiempo real en un hilo de CPU, es viable en Raspberry Pi, routers o dispositivos IoT para avisos hablados.
- Accesibilidad para personas con discapacidad visual: lectura de contenido en pantalla en malayo dentro de aplicaciones de escritorio o móviles sin dependencia de servicios en la nube.
- Generación de audiolibros o contenido educativo offline: síntesis por lotes en Python con onnxruntime, sin coste de inferencia (RM 0), para materiales en bahasa melayu.
- Prototipado rápido de interfaces de voz: al no requerir GPU ni servidor, permite iterar en el diseño de asistentes conversacionales en malayo antes de escalar a modelos mayores.
- Kioscos y terminales de autoservicio: avisos y guías habladas en malayo con funcionamiento offline garantizado, sin latencia de red.

## Benchmarks y rendimiento

Reconocimiento con Whisper large-v3 (tasa de error de caracteres, CER; menor es mejor). Los pesos de v0.3.0 fueron evaluados; v0.3.1 solo cambia el timing, por lo que se espera que los números se mantengan en este rango.

| Modelo | Conjunto de test (200 frases) | Held-out (60 frases) | Proporción ≤ 8 % CER (test) |
|---|---|---|---|
| Michael v0.2 (pesos anteriores) | 8,7 % / 14,3 % | 7,1 % / 14,3 % | 49 % |
| Michael v0.3.0 | 6,9 % / 10,6 % | 2,2 % / 8,2 % | 55 % |
| Yati v0.4 (femenina, referencia) | 5,5 % / 9,5 % | 4,8 % / 8,5 % | 68 % |

Mediana / media acotada. El propio reconocedor comete errores en algunas entradas, por lo que ningún modelo obtiene 0.

Textura sonora (mismas 6 frases, sesión de esta versión):

| Métrica | Yati v0.4.1 | Michael v0.2.2 | Michael v0.3.0 |
|---|---|---|---|
| Periodicidad (claridad de tono) | 0,751 | 0,634 | 0,662 |
| Planitud espectral 2–6 kHz | 0,597 | 0,470 | 0,440 |
| Proporción de energía > 4 kHz | 0,025 | 0,095 | 0,091 |
| Proporción de energía > 7 kHz | 0,003 | 0,043 | 0,043 |

Michael es más brillante y articulado que Yati (más energía en altas frecuencias y consonantes) pero menos periódico.

Tamano, velocidad y coste:

| | Michael v0.3.0 | Yati v0.4.1 |
|---|---|---|
| Archivo del modelo | 8,47 MB | 8,46 MB |
| Parámetros | 7,9 M | 7,9 M |
| Velocidad en CPU (1 hilo onnxruntime) | ~19× tiempo real | ~21× tiempo real |
| Velocidad en navegador (transformers.js, WebGPU) | ~4,5× tiempo real | ~4–5× tiempo real |
| Primera carga en navegador | ~7–10 s (en caché después) | ~7–10 s |
| Coste de inferencia | RM 0 (sin servidor ni API) | RM 0 |
| Offline | sí (un archivo, sin internet en Python/Node; en navegador cachea tras la primera carga) | sí |

## Requisitos de hardware

- VRAM estimada: no requiere GPU. El modelo cabe en RAM de cualquier dispositivo (archivo de 8,47 MB; el uso de memoria en ejecución es del orden de decenas de MB con onnxruntime).
- GPU recomendadas: no aplica; no necesita GPU. En navegador puede aprovechar WebGPU para ~4,5× tiempo real, pero funciona igualmente con WASM.
- Cabe en cualquier GPU de consumo y en CPU de un solo hilo; no se requiere hardware especializado.
- Opciones de despliegue: onnxruntime en Python (un hilo de CPU), transformers.js en navegador (WebGPU o WASM) y Node.js. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS ONNX).
- Latencia y throughput: ~19× tiempo real en CPU con un hilo de onnxruntime; ~4,5× tiempo real en navegador con WebGPU; primera carga en navegador de ~7–10 s, posteriormente desde caché.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Michael v0.3.1 (este modelo) | 7,9 M | `input_ids` + `speed` | CER 6,9 % / 10,6 % (test); ~19× RT CPU | CC BY 4.0 | Hugging Face (ONNX) |
| Yati v0.4.1 (femenina, mismo autor) | 7,9 M | `input_ids` + `speed` | CER 5,5 % / 9,5 % (test); ~21× RT CPU | CC BY 4.0 | Hugging Face (ONNX) |
| Michael v0.2 (versión anterior) | no disponible | no disponible | CER 8,7 % / 14,3 % (test) | CC BY 4.0 | Hugging Face |
| Paradee-8M-v1.3 (modelo base) | ~8 M (por nombre) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El timing está limitado (clamp): los fonemas muy cortos duran 75 ms; usar el parámetro `speed` para un habla más rápida. En v0.3.1 se eliminó el clamp de v0.3.0, pero la model card mantiene la advertencia sobre duraciones mínimas.
- Las palabras en inglés y las frases largas son los puntos débiles (ver tabla de CER).
- El timbre puede sonar ligeramente apagado en vocales largas.
- Una sola voz masculina sintética, sin control de emoción ni de estilo.
- Es habla sintética: debe indicarse al usuario cuando se utilice.
- El léxico `kecil_tts/lexicon_e.json` y `js/g2p/lexicon_e.json` derivan de datos de Wiktionary y están bajo CC BY-SA 4.0, con obligaciones de atribución adicionales (ver `NOTICE`).
- La licencia CC BY 4.0 permite uso comercial con atribución; no hay restricciones adicionales conocidas.
- No se dispone de información sobre sesgos del modelo más allá de las limitaciones de idioma y voz indicadas.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kecil-tts-michael-v0.3.1
- Modelo hermano (voz femenina): https://huggingface.co/Suarify/kecil-tts-yati-v0.4.1
- Modelo base: sahilmahendrakar/Paradee-8M-v1.3 (referenciado en la model card; no se proporciona URL directa)
- Web Space y ejemplos (`examples/stream_python.py`, `examples/stream_node.mjs`) mencionados en la model card, sin URL directa disponible.
