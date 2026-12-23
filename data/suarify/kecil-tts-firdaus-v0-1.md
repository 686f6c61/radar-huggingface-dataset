# Suarify/kecil-tts-firdaus-v0.1

## Resumen

Kecil-TTS Firdaus v0.1 es un modelo de síntesis de voz (text-to-speech) en bahasa melayu (Malasia) con voz masculina, desarrollado por Suarify. Se trata de un modelo extremadamente ligero: 7,9 millones de parámetros y un único archivo ONNX cuantizado en int8 de 8,47 MB, lo que permite ejecutarlo íntegramente en el navegador mediante transformers.js (WebGPU o WASM) o en un solo hilo de CPU en Python, sin conexión a red ni coste de servidor.

El modelo deriva de `sahilmahendrakar/Paradee-8M-v1.3` y se distribuye bajo licencia CC BY 4.0. Su relevancia radica en la combinación de tamaño mínimo, despliegue offline y soporte nativo para el ecosistema web (ONNX + transformers.js), lo que lo hace adecuado para aplicaciones donde la privacidad y la ausencia de infraestructura son prioritarias. Es una versión temprana y rough: el propio autor advierte de que la voz suena robótica y publica métricas de calidad objetivas que lo sitúan por debajo de otras voces de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz (text-to-speech) de tipo tiny, basada en el modelo Paradee-8M-v1.3; detalles internos no disponibles |
| Parametros totales | 7,9 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (archivo `onnx/model_quantized.onnx`, 8,47 MB) |
| Idiomas soportados | Bahasa Melayu (Malasia), código `ms` |
| Licencia | CC BY 4.0 (el léxico `lexicon_e.json` derivado de Wiktionary es CC BY-SA 4.0) |
| Formato de pesos | ONNX (un único archivo, sin operaciones float64, parcheado para WebGPU) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de que se trata de un modelo de text-to-speech de 7,9 M de parámetros derivado de `sahilmahendrakar/Paradee-8M-v1.3`. La model card menciona un "log-F0 head" que re-centra la frecuencia fundamental en el rango de voz masculina (aproximadamente 122 Hz, frente a los ~200 Hz de la voz Yati de la misma familia), lo que indica que el modelo predice explícitamente el contorno de F0 junto con la señal de audio.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo se distribuye como un único archivo ONNX cuantizado en int8, con 0 operaciones float64 y parcheado para WebGPU, lo que permite ejecución en navegador y en CPU de un solo hilo. La salida es audio mono a 24 kHz. El modelo acepta dos entradas: `input_ids` (int64, forma `[1,T]`) y `speed` (float32, forma `[1]`).

## Capacidades

- Síntesis de voz (text-to-speech) en bahasa melayu (Malasia) con voz masculina.
- Salida de audio mono a 24 kHz.
- Control de velocidad mediante la entrada `speed`.
- Ejecución offline en navegador mediante transformers.js (WebGPU o WASM).
- Ejecución en Python sobre CPU de un solo hilo mediante ONNX Runtime.
- Distribución en un único archivo ONNX de 8,47 MB, sin dependencias de servidor ni API.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz offline en navegador: integración vía transformers.js con WebGPU o WASM para leer texto en bahasa melayu sin enviar datos a ningún servidor, gracias a que el modelo pesa 8,47 MB y no requiere conexión.
- Aplicaciones web de accesibilidad: lectura de contenido en bahasa melayu para usuarios con discapacidad visual, ejecutándose íntegramente en el dispositivo del usuario y sin coste de infraestructura.
- Sistemas embebidos y dispositivos con recursos limitados: el modelo cabe en un único hilo de CPU y en 8,47 MB de almacenamiento, lo que permite desplegarlo en Raspberry Pi o dispositivos similares.
- Prototipado rápido de interfaces de voz en malayo: la instalación en Python se reduce a un `pip install` del wheel y una llamada `KecilTTS.from_pretrained`, lo que acelera la validación de ideas.
- Mensajes de voz sintéticos en aplicaciones de mensajería o kioscos: generación de avisos y respuestas pregrabadas en bahasa melayu con control de velocidad, sin depender de servicios en la nube.
- Evaluación comparativa de voces TTS en malayo: el modelo publica métricas UTMOS y de salud de F0 que permiten compararlo con otras voces de la familia (Yati, Nicole, Michael) en experimentos de investigación.
- Generación de audio para pruebas automatizadas: al ser determinista y offline, puede usarse en pipelines de test para validar integraciones de audio sin red.

## Benchmarks y rendimiento

La model card publica métricas de calidad subjetiva y objetiva de la voz. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un modelo TTS.

| Modelo | UTMOS mean / p10 |
|---|---|
| Yati v0.5 | 2,275 / 1,793 |
| Nicole v0.1 | 2,180 / 1,765 |
| Firdaus v0.1 (este modelo) | 1,843 / 1,465 |
| Michael v0.3.1 | 1,813 / 1,445 |

Métricas de salud de F0 en filas retenidas (held rows):

| Métrica | Firdaus v0.1 | Yati v0.5 |
|---|---|---|
| Voiced dropout | 33 % | 18 % |
| Error V/UV | 36 % | 28 % |
| Ratio de span 10–90 | 2,35 | 3,35 |

El autor indica que el log-F0 head se re-centra correctamente en el rango de voz masculina (~122 Hz frente a ~200 Hz de Yati), por lo que el comportamiento es del propio modelo y no un fallo de configuración. No hay cifra de CER publicada para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB; el archivo ONNX cuantizado en int8 ocupa 8,47 MB y el modelo tiene 7,9 M de parámetros.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU de un solo hilo. En navegador, funciona con WebGPU o WASM.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en CPU de dispositivos embebidos.
- Opciones de despliegue: transformers.js (navegador, WebGPU/WASM), ONNX Runtime en Python (vía el wheel `kecil_tts-0.1.0-py3-none-any.whl`), y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | UTMOS mean / p10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Firdaus v0.1 (este modelo) | 7,9 M | No disponible | 1,843 / 1,465 | CC BY 4.0 | Hugging Face, ONNX, transformers.js |
| Yati v0.5 | No disponible | No disponible | 2,275 / 1,793 | No disponible en la información | Misma familia (Suarify) |
| Nicole v0.1 | No disponible | No disponible | 2,180 / 1,765 | No disponible en la información | Misma familia (Suarify) |
| Michael v0.3.1 | No disponible | No disponible | 1,813 / 1,445 | No disponible en la información | Misma familia (Suarify) |

Los tres modelos comparables pertenecen a la misma familia de voces de Suarify y se citan en la model card con sus métricas UTMOS. Firdaus v0.1 supera a Michael v0.3.1 en UTMOS medio, pero queda por debajo de Yati v0.5 y Nicole v0.1. No se dispone de datos de parámetros, contexto ni licencia de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor describe esta versión como un lanzamiento temprano y rough: las pruebas de escucha encontraron que la voz suena robótica.
- Calidad objetiva inferior a otras voces de la familia: UTMOS medio de 1,843 frente a 2,275 de Yati v0.5.
- Salud de F0 degradada: 33 % de voiced dropout, 36 % de error V/UV y ratio de span 10–90 de 2,35, peores que los de Yati (18 % / 28 % / 3,35).
- No hay cifra de CER publicada, por lo que no se puede evaluar la precisión de pronunciación.
- Es voz sintética: el autor pide indicar explícitamente que el audio es generado.
- Recomendación del autor: verificar de oído nombres, números y cambios de idioma.
- Solo soporta bahasa melayu (Malasia); no se documentan otros idiomas.
- Restricciones de licencia: los pesos y el código son CC BY 4.0, pero `kecil_tts/lexicon_e.json` y `js/g2p/lexicon_e.json` derivan de datos de Wiktionary y son CC BY-SA 4.0; debe consultarse el archivo `NOTICE` para la atribución.
- No se documentan sesgos específicos más allá de los derivados del dataset de entrenamiento, que no se detalla.
- Riesgo de alucinación en TTS: no aplica en el sentido habitual, pero sí existe riesgo de pronunciación incorrecta en nombres propios y números.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kecil-tts-firdaus-v0.1
- Modelo base: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Wheel de Python: https://huggingface.co/Suarify/kecil-tts-firdaus-v0.1/resolve/main/dist/kecil_tts-0.1.0-py3-none-any.whl
- Archivo ONNX: https://huggingface.co/Suarify/kecil-tts-firdaus-v0.1/blob/main/onnx/model_quantized.onnx
