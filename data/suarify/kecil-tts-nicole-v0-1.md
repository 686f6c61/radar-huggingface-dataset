# Suarify/kecil-tts-nicole-v0.1

## Resumen

Kecil-TTS Nicole v0.1 es un modelo de síntesis de voz (text-to-speech) en bahasa melayu (malasio) con voz femenina, desarrollado por Suarify. Se trata de un modelo destilado extremadamente pequeño: 7,9 millones de parámetros y un único archivo ONNX de 8,47 MB con pesos cuantizados a int8. Su propuesta principal es la eficiencia: cabe en una pestaña del navegador mediante transformers.js (WebGPU o WASM) o se ejecuta en un solo hilo de CPU en Python a aproximadamente 19 veces el tiempo real, sin enviar datos a ningún servidor.

El modelo deriva de Paradee-8M-v1.3 (Sahil Mahendrakar) y se entrenó sobre 948 clips generados por conversión de voz a partir de la voz limpia Yati v0.4.1, convertida a la referencia `af_nicole`. El texto y el decodificador se entrenaron durante 12.000 pasos sobre esos clips. La salida es audio mono a 24 kHz y la entrada son `input_ids` (int64, `[1,T]`) más un parámetro `speed` (float32, `[1]`).

Es relevante ahora porque demuestra que es viable desplegar TTS neuronal de calidad comprensible en entornos con recursos mínimos y completamente offline, a coste cero de inferencia. No obstante, el propio autor lo etiqueta como una versión temprana: persiste una textura ligeramente "aguada" o con fase en algunas palabras y aún no hay métricas publicadas de tasa de error de caracteres (CER).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS destilado de Paradee-8M-v1.3; detalles de capas no publicados) |
| Parametros totales | 7,9 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (archivo `onnx/model_quantized.onnx`) |
| Idiomas soportados | Bahasa Melayu (Malasia), con palabras inglesas comunes en el habla malasia |
| Licencia | CC BY 4.0 (el lexicon derivado de Wiktionary es CC BY-SA 4.0) |
| Formato de pesos | ONNX (un único archivo de 8,47 MB); distribución adicional como wheel de Python |
| Frecuencia de salida | 24 kHz mono |
| Entradas | `input_ids` (int64 `[1,T]`), `speed` (float32 `[1]`) |
| Velocidad en CPU | ~19x tiempo real (1 hilo de onnxruntime) |
| Soporte en navegador | WebGPU y WASM vía transformers.js |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (número de capas, tipo de atención o composición del codificador de texto y decodificador). Se sabe que el modelo base es Paradee-8M-v1.3 y que Kecil-TTS se construye como un estudiante pequeño destilado de habla sintética: el lado del texto y el decodificador se entrenaron 12.000 pasos sobre 948 clips.

Los clips de entrenamiento se generaron con Chatterbox Multilingual (Resemble AI, MIT) leyendo frases malayas de Tatoeba, Wikipedia en malayo y plantillas propias, en una voz de referencia sintética de Kokoro. Para esta voz, los clips se obtuvieron por conversión de voz desde Yati v0.4.1 a la referencia `af_nicole` (denominada "Path B"). No se usaron grabaciones de personas reales. La exportación incorpora colocación de ruido "FIX H", suavizado de ganancia y un estante de agudos ("air shelf") de +6 dB. El módulo de marca de agua Perth de Resemble AI se desactivó en el entorno de generación, por lo que el audio de entrenamiento podría no llevarla.

## Capacidades

- Síntesis de voz a partir de texto en bahasa melayu, con voz femenina única (`af_nicole`).
- Control de velocidad mediante el parámetro `speed`.
- Manejo de palabras inglesas comunes integradas en el habla malasia.
- Inferencia totalmente offline en un único archivo ONNX.
- Ejecución en navegador con transformers.js (WebGPU o WASM) y en Python con onnxruntime.
- Salida de audio mono a 24 kHz.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de razonamiento; es exclusivamente TTS.

## Casos de uso

- Lectura por voz en aplicaciones web malayas: integración vía transformers.js para narrar contenido en el navegador sin backend, aprovechando WebGPU o WASM y el tamaño de 8,47 MB.
- Asistentes de voz embebidos en dispositivos de bajos recursos: al ejecutarse en un solo hilo de CPU a ~19x tiempo real, es apto para Raspberry Pi o móviles sin GPU.
- Accesibilidad para hablantes de malayo: conversión de texto a voz para lectores de pantalla o interfaces de accesibilidad, con inferencia local que preserva la privacidad.
- Prototipado rápido de productos de voz: el wheel de Python y la API `KecilTTS.from_pretrained` permiten generar muestras en pocas líneas para validar ideas antes de invertir en modelos mayores.
- Sistemas de anuncios o notificaciones offline: generación de avisos pregrabados o dinámicos en kioscos y terminales sin conexión a internet.
- Investigación en destilación de TTS: sirve como referencia de modelo estudiante ultrapequeño para experimentos de compresión y despliegue en el borde.
- Aplicaciones educativas de aprendizaje de malayo: reproducción de frases con control de velocidad para práctica de pronunciación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no existe todavía un número de CER para esta versión y que la evaluación con Whisper large-v3 está pendiente; advierte de que la tabla de CER de v0.4.1 no es aplicable a esta voz.

| Metrica | Nicole v0.1 | Yati v0.4.1 |
|---|---|---|
| Tamano del archivo | 8,47 MB | 8,46 MB |
| Parametros | 7,9 M | 7,9 M |
| Velocidad en CPU (1 hilo) | ~19x tiempo real | ~21x tiempo real |
| Navegador (WebGPU/WASM) | Soportado | Soportado |
| CER publicado | No disponible | No aplicable a esta voz |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo opera en CPU. En navegador puede usar WebGPU si está disponible.
- GPU recomendadas: no aplica; cualquier GPU compatible con WebGPU puede acelerar la inferencia en navegador, pero no es un requisito.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU: el archivo es de 8,47 MB y los pesos son int8.
- Opciones de despliegue: onnxruntime en Python (vía el paquete `kecil_tts`), transformers.js en navegador (WebGPU o WASM).
- Latencia y throughput: aproximadamente 19x tiempo real en un solo hilo de onnxruntime; el coste de inferencia es cero en servidor (sin API).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/idioma | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Kecil-TTS Nicole v0.1 | 7,9 M | Malayo (ms) | CC BY 4.0 | ONNX, navegador, CPU | Voz única, versión temprana, sin CER publicado |
| Kecil-TTS Yati v0.4.1 | 7,9 M | Malayo (ms) | No disponible en la informacion | ONNX, navegador, CPU | Mismo linaje; ~21x tiempo real; CER de referencia del proyecto |
| Paradee-8M-v1.3 | ~8 M (por nombre) | No disponible | No disponible en la informacion | No disponible | Modelo base del que deriva Kecil-TTS |
| Kokoro-82M | 82 M | Multilingüe (no confirmado aquí) | No disponible en la informacion | No disponible | Usado como referencia de voz sintética en el pipeline de datos |

No se dispone de datos de rendimiento comparativo (CER, MOS) para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Versión temprana: el autor reconoce una textura ligeramente "aguada" o con fase en algunas palabras; la calidad aún no iguala al audio docente de origen.
- Sin métrica de calidad publicada: no hay CER ni MOS para esta versión; no debe asumirse la validez de tablas de versiones anteriores.
- Una sola voz y un solo idioma: únicamente voz femenina `af_nicole` en malayo; no es multilingüe más allá de palabras inglesas comunes.
- Riesgo de alucinación acústica: como todo TTS generativo, puede producir artefactos o pronunciaciones incorrectas en texto fuera de dominio.
- Sesgos: al entrenarse con habla sintética generada por otros modelos, puede heredar sesgos de pronunciación o prosodia de esos sistemas; no se documentan sesgos específicos.
- Licencia: CC BY 4.0 exige atribución; el lexicon derivado de Wiktionary es CC BY-SA 4.0, lo que impone condiciones de compartir igual sobre ese componente.
- Marca de agua: el módulo Perth se desactivó en la generación de datos, por lo que la salida podría no llevar marca de agua; se recomienda disclosar que es voz sintética.
- Sin soporte de tool calling, agentes ni otras modalidades; su uso en producción debe limitarse a síntesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kecil-tts-nicole-v0.1
- Modelo base: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Voz de origen Yati v0.4.1: https://huggingface.co/Suarify/kecil-tts-yati-v0.4.1
- Wheel de Python: https://huggingface.co/Suarify/kecil-tts-nicole-v0.1/resolve/main/dist/kecil_tts-0.1.0-py3-none-any.whl
