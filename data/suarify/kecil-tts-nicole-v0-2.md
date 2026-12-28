# Suarify/kecil-tts-nicole-v0.2

## Resumen

Kecil-TTS Nicole v0.2 es un modelo de síntesis de voz (text-to-speech) en bahasa Melayu (Malasia) con voz femenina, desarrollado por Suarify. Se distribuye como un único fichero ONNX cuantizado en int8 de 8,47 MB, lo que lo hace apto para ejecutarse íntegramente en un navegador (transformers.js con WebGPU o WASM) o en un solo hilo de CPU en Python, sin dependencias de servidor ni coste de API.

El modelo tiene 7,9 millones de parámetros, envía audio mono a 24 kHz y deriva del modelo base `sahilmahendrakar/Paradee-8M-v1.3`. La versión v0.2 incorpora una ganancia de volumen del +25% integrada en la salida para corregir la baja sonoridad de v0.1.

Es relevante porque demuestra que es posible ofrecer TTS neuronal de idiomas poco representados con un tamaño inferior a 10 MB y ejecución 100% local en el dispositivo, lo que abre la puerta a aplicaciones web y móviles sin conexión. Su licencia CC BY 4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS derivado de Paradee-8M-v1.3; pesos exportados a ONNX) |
| Parametros totales | 7,9 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (fichero `onnx/model_quantized.onnx`, 8,47 MB) |
| Idiomas soportados | Bahasa Melayu (Malasia), código `ms` |
| Licencia | CC BY 4.0 (los lexicones derivados de Wiktionary son CC BY-SA 4.0) |
| Formato de pesos | ONNX (compatible con transformers.js; WebGPU-parcheado) |
| Frecuencia de salida | 24 kHz mono |
| Entradas | `input_ids` (int64 `[1,T]`) y `speed` (float32 `[1]`) |
| Tamano del repositorio | 0,0 GB (reportado; fichero ONNX de 8,47 MB) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento en la información proporcionada. El modelo deriva del modelo base `sahilmahendrakar/Paradee-8M-v1.3` y se exporta a un único fichero ONNX cuantizado en int8 de 8,47 MB. La model card indica que el fichero está parcheado para WebGPU y que no contiene operaciones en float64, lo que facilita su ejecución en navegador.

La versión v0.2 Lleva incorporada una ganancia de volumen del +25% aplicada en la salida (elevando el RMS de ~0,02–0,035 en v0.1 a ~0,052–0,072 en v0.2). También se reporta una mejora en la tasa de caída de F0 en voz sonora, que baja al 28% (frente al 33% de la ejecución hermana con voz masculina). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz femenina en bahasa Melayu (Malasia) a 24 kHz mono.
- Ejecución en navegador mediante transformers.js, con soporte de WebGPU y WASM.
- Ejecución en Python con ONNX Runtime en un único hilo de CPU, sin conexión a red.
- Control de velocidad mediante la entrada `speed` (float32).
- Empaquetado ligero (8,47 MB, un único fichero ONNX), apto para distribución web y aplicaciones móviles.
- Sin coste de servidor ni llamadas a API (todo ocurre en el dispositivo).

## Casos de uso

- **Asistentes de voz en navegador sin conexión**: integración con transformers.js para leer respuestas en bahasa Melayu directamente en el cliente, sin enviar texto ni audio a un servidor. El tamaño de 8,47 MB permite cargarlo en conexiones móviles lentas.
- **Lectores de pantalla y accesibilidad web**: un lector en bahasa Melayu para aplicaciones web que muestre texto en voz alta con WebGPU o WASM, sin requerir instalación nativa ni servicios de pago.
- **Aplicaciones móviles offline en Malasia**: dado el coste nulo de API (RM 0) y la ejecución en un solo hilo de CPU, encaja en apps de kiosco, educación o transporte que operan sin conectividad.
- **Atención al cliente automatizada local**: generar locuciones predefinidas o respuestas habladas en centros de contacto con requisitos de privacidad estrictos, aprovechando que nada sale del dispositivo.
- **Contenido educativo y de aprendizaje de idiomas**: producir audios de frases en bahasa Melayu para ejercicios de pronunciación o dictado en plataformas de e-learning, controlando la velocidad con la entrada `speed`.
- **Generación de avisos y notificaciones de voz en dispositivos IoT**: integrar el modelo en altavoces inteligentes o paneles con recursos limitados para anunciar mensajes en bahasa Melayu sin depender de la nube.
- **Prototipado rápido de productos de voz**: un desarrollador puede validar flujos de TTS en bahasa Melayu en minutos, sin contratos con proveedores ni cuotas de API.

## Benchmarks y rendimiento

La model card reporta evaluaciones objetivas con UTMOS22-strong a 16 kHz sobre un conjunto fijo de 80 frases (media / percentil 10):

| Modelo | UTMOS media / p10 |
|---|---|
| Yati v0.5 | 2,275 / 1,793 |
| Nicole v0.1 (anterior) | 2,180 / 1,765 |
| **Nicole v0.2 (este modelo)** | **1,939 / 1,514** |
| Firdaus v0.1 | 1,843 / 1,465 |

La propia model card advierte de que la puntuación UTMOS objetiva de v0.2 es inferior a la de v0.1; la mejora principal de esta versión es la sonoridad (RMS ~0,052–0,072 frente a ~0,02–0,035 en v0.1) y la reducción de la caída de F0 al 28% (desde el 33% en la ejecución hermana con voz masculina). No se han publicado resultados de benchmarks adicionales (WER, MOS subjetivo, latencia) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no aplica en la práctica; al tratarse de un modelo de 7,9 M de parámetros en int8 (8,47 MB), el uso de memoria es mínimo (decenas de MB incluyendo buffers de inferencia).
- **GPU recomendadas**: funciona en cualquier GPU con soporte WebGPU en navegador (por ejemplo, gráficas integradas modernas y GPUs de escritorio). No se requiere hardware de centro de datos.
- **GPU de consumo**: cabe sin problema en GPUs de consumo y en dispositivos móviles; no requiere A100, H100 ni RTX 4090.
- **CPU**: ejecutable en un solo hilo de CPU en Python con ONNX Runtime.
- **Opciones de despliegue**: transformers.js (WebGPU/WASM), ONNX Runtime en Python mediante el paquete `kecil_tts` (wheel en `dist/kecil_tts-0.2.0-py3-none-any.whl`), o directamente sobre el fichero ONNX con cualquier runtime ONNX.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kecil-TTS Nicole v0.2 | 7,9 M | No disponible | Bahasa Melayu (`ms`) | CC BY 4.0 (lexicones CC BY-SA 4.0) | Hugging Face, ONNX, transformers.js |
| Kecil-TTS Nicole v0.1 | No disponible | No disponible | Bahasa Melayu (`ms`) | CC BY 4.0 | Versión anterior de la misma familia |
| Yati v0.5 | No disponible | No disponible | Bahasa Melayu (`ms`) | No disponible en la información | Modelo de la misma familia según la model card |
| Firdaus v0.1 | No disponible | No disponible | Bahasa Melayu (`ms`) | No disponible en la información | Modelo de la misma familia según la model card |

Las alternativas listadas provienen de la propia model card (familia Kecil-TTS). No se dispone de datos de otros TTS en bahasa Melayu para comparar parámetros, contexto ni rendimiento.

## Limitaciones y advertencias

- **Calidad objetiva**: la puntuación UTMOS de v0.2 (1,939) es inferior a la de v0.1 (2,180) y a la de Yati v0.5 (2,275); la mejora respecto a v0.1 es de sonoridad, no necesariamente de calidad percibida.
- **Habla sintética**: la model card advierte de que es voz sintética y pide indicarlo en los usos; conviene revisar a oído nombres propios, números y cambios de idioma.
- **Idioma**: solo bahasa Melayu (Malasia); no se documenta soporte multilingüe.
- **Datos escasos de entrenamiento**: no se detallan dataset, número de tokens ni técnicas de alineación (RLHF/DPO), por lo que el alcance real de cobertura fonética y prosódica es desconocido.
- **Licencia**: CC BY 4.0 permite uso comercial con atribución; los lexicones (`kecil_tts/lexicon_e.json` y `js/g2p/lexicon_e.json`) derivan de Wiktionary y son CC BY-SA 4.0, con obligaciones de atribución y compartición bajo la misma licencia. Hay que revisar el fichero `NOTICE` del repositorio.
- **Sin garantías**: el modelo y sus salidas se proporcionan "AS IS", sin garantía de ningún tipo; Suarify no ofrece cobertura de responsabilidad por ningún uso.
- **Riesgo de alucinación/errores de pronunciación**: al ser TTS, el riesgo se traduce en mala pronunciación o entonación en entradas fuera de dominio; no se han publicado métricas de WER ni evaluaciones en producción.
- **Tamaño reducido**: 7,9 M de parámetros implica menor expresividad y mayor tasa de caída de F0 (28%) que modelos de mayor tamaño; validar en la aplicación final antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kecil-tts-nicole-v0.2
- Modelo base: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Paquete Python (wheel): https://huggingface.co/Suarify/kecil-tts-nicole-v0.2/resolve/main/dist/kecil_tts-0.2.0-py3-none-any.whl
- Fichero ONNX cuantizado: `onnx/model_quantized.onnx` dentro del repositorio del modelo.
