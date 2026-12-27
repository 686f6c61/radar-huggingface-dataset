# zhangyvjing/tiny-zh-tts

## Resumen

TinyZhTTS v0.2.0 es un modelo de síntesis de voz (text-to-speech) en mandarín de código abierto, publicado por el usuario zhangyvjing y destilado del modelo docente hexgrad/Kokoro-82M-v1.1-zh (voz `zf_001`). Su principal particularidad es el tamaño: 828.749 parámetros, es decir, 99 veces menos que el modelo original, lo que da lugar a pesos inferiores a 1 MB (1.004,5 KB en ONNX INT8 y 855,6 KB en el formato propio `.tzts` para navegador).

El modelo genera audio a 24 kHz y está pensado para despliegue en el borde (edge AI), incluyendo inferencia íntegramente en JavaScript en el navegador, sin dependencias como onnxruntime-web ni WASM. Se distribuye con pesos ONNX cuantizados en INT8, un léxico de pronunciación y polifonía en chino (`zh_lexicon.json`, 107 KB) y scripts de entrenamiento en GitHub.

Su relevancia actual radica en que demuestra que una síntesis de voz en mandarín de calidad utilizable cabe en menos de un megabyte, con una velocidad reportada de 377,3× tiempo real en un núcleo de CPU (ONNX INT8) y 13,1× en JavaScript puro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vocos con backbone ConvNeXt GELU, salida directa compleja `iSTFT(1024, 300)` y acondicionamiento de tono por capa AdaLN/FiLM con un `PitchPredictor` de 2 capas |
| Parametros totales | 828.749 (modelo destilado); modelo docente: 82.000.000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; la duración se modela por unidades `pred_dur` con `hop_length=300` a 24 kHz) |
| Tipos de cuantizacion | INT8 (ONNX); pesos `.tzts` para navegador |
| Idiomas soportados | Chino (mandarín) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX INT8 (`encoder_int8.onnx`, `decoder_int8.onnx`), `.tzts` (single-file para navegador), JSON de configuración y léxico |

## Arquitectura y entrenamiento

El modelo emplea un vocoder de tipo Vocos con un backbone ConvNeXt GELU que produce directamente la salida compleja para una `iSTFT` con parámetros `(1024, 300)`. La prosodia se modela mediante acondicionamiento AdaLN/FiLM por capa, alimentado por un `PitchPredictor` de dos capas con una pérdida de prosodia `ΔF0`. La alineación temporal se resuelve de forma exacta: `hop_length=300` a 24 kHz hace que una unidad `pred_dur` de Kokoro equivalga a exactamente 2 frames, lo que evita la deriva en frases largas (desalineación de 0 ms).

El entrenamiento es una destilación desde `hexgrad/Kokoro-82M-v1.1-zh` (voz `zf_001`). Se aplicó un refinamiento con EMA de baja tasa de aprendizaje (0,9995), usando un discriminador STFT complejo a 5 escalas y un MPD de 5 periodos con suavizado EMA para eliminar artefactos metálicos de alta frecuencia. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset. El frontend de texto en chino sustituye a `misaki[zh]` + `jieba` por un léxico autónomo propio (`zh_lexicon.json`, 107 KB en bruto / 24,2 KB en br11) que cubre pronunciación y polifonía.

## Capacidades

- Síntesis de voz en mandarín a 24 kHz a partir de texto.
- Conciencia de prosodia y tono mediante el `PitchPredictor` y la pérdida `ΔF0`.
- Tratamiento de polifonía china (caracteres con varias lecturas) mediante el léxico `zh_lexicon.json`.
- Inferencia offline en navegador con JavaScript puro y TypedArrays, sin WASM ni dependencias externas.
- Inferencia en Python sin PyTorch, solo con `onnxruntime`, `numpy` y `soundfile`.
- Alineación temporal exacta (sin deriva en frases largas).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Lectura de texto en aplicaciones web offline: el modelo puede sintetizar texto en mandarín directamente en el navegador (formato `.tzts` en JS puro) sin enviar datos al servidor, lo que resulta adecuado para aplicaciones de accesibilidad o lectura de contenido en entornos sin conectividad.
- Asistentes embebidos en dispositivos IoT: con menos de 1 MB de pesos ONNX INT8 y 377,3× tiempo real en un núcleo de CPU, puede integrarse en firmware o dispositivos con recursos muy limitados para avisos de voz locales.
- Aplicaciones de aprendizaje de idiomas: la salida a 24 kHz y el soporte de polifonía permiten generar locuciones de vocabulario y frases en mandarín bajo demanda en aplicaciones móviles o de escritorio.
- Generación de audio para contenido educativo: al poder desplegarse en CPU sin GPU y en Python con `onnxruntime`, encaja en pipelines de producción de narraciones por lotes (audiolibros cortos, contenidos de e-learning) con bajo coste de infraestructura.
- Puntos de atención y alertas en sistemas domóticos: el tamaño reducido y la velocidad de inferencia permiten emitir mensajes de voz dinámicos en dispositivos domésticos con recursos restringidos.
- Prototipado e investigación en destilación de modelos de voz: el repositorio incluye scripts de entrenamiento y muestras A/B, por lo que sirve como base reproducible para experimentar con destilación de TTS y vocoders ligeros.
- Aplicaciones de privacidad por diseño: al soportar inferencia local sin llamadas externas, puede usarse en escenarios donde el texto del usuario no debe salir del dispositivo, como herramientas de lectura en entornos empresariales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí incluye métricas de eficiencia comparadas con el modelo docente:

| Metrica | Docente (Kokoro-82M-v1.1-zh) | TinyZhTTS v0.2.0 INT8 (ONNX) | TinyZhTTS v0.2.0 (`.tzts` navegador) |
|---|---:|---:|---:|
| Parametros | 82.000.000 | 828.749 | 828.749 |
| Tamano de pesos | 325 MB | 1.004,5 KB (0,981 MiB) | 855,6 KB (0,836 MiB) |
| Tamano Brotli-11 | No disponible | 700,4 KB | 773,5 KB |
| Frontend chino (`zh_lexicon.json`) | `misaki[zh]` + `jieba` | 107 KB en bruto (24,2 KB br11) | 24,2 KB br11 |
| Frecuencia de muestreo | 24 kHz | 24 kHz | 24 kHz |
| Velocidad | No disponible | 377,3× tiempo real (1 núcleo de CPU) | 13,1× tiempo real (JS puro, TypedArrays) |

## Requisitos de hardware

- VRAM estimada: no se reporta; al ser un modelo de menos de 1 MB en INT8, puede ejecutarse íntegramente en CPU y en memoria RAM convencional.
- GPU recomendadas: no se especifican; no requiere GPU. Cualquier CPU de un solo núcleo basta para la inferencia ONNX (377,3× tiempo real).
- Cabe en GPU de consumo: sí, trivialmente; también en navegadores y dispositivos embebidos sin acelerador.
- Opciones de despliegue: `onnxruntime` en Python (sin PyTorch obligatorio), JavaScript puro en navegador con los pesos `.tzts` y el léxico JSON, y peso único `.tzts` para distribución compacta. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tamaño).
- Latencia y throughput: 377,3× tiempo real en 1 núcleo de CPU con ONNX INT8; 13,1× tiempo real en JavaScript puro. No se detallan latencias absolutas ni hardware de referencia concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| TinyZhTTS v0.2.0 | 828.749 | No disponible (24 kHz, alineacion exacta por `hop_length=300`) | Chino (mandarin) | Apache-2.0 | ONNX INT8, JS en navegador |
| hexgrad/Kokoro-82M-v1.1-zh (docente) | 82.000.000 | No disponible (24 kHz) | Chino (mandarin) | Apache-2.0 | Requiere framework TTS completo; frontend `misaki[zh]` + `jieba` |
| Otros TTS ligeros en chino | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparativa con datos es frente a su modelo docente: TinyZhTTS reduce los parámetros 99× (828.749 frente a 82.000.000) y el tamaño de pesos de 325 MB a ~1 MB, manteniendo 24 kHz de frecuencia de muestreo. No se dispone de datos objetivos de calidad auditiva (MOS u otras métricas) ni de benchmarks frente a alternativas de terceros.

## Limitaciones y advertencias

- Solo soporta chino mandarín; no hay evidencia de cobertura de otros idiomas ni de dialectos.
- No se publican métricas de calidad subjetiva (MOS) ni comparativas perceptuales frente al docente; las valoraciones de fidelidad deben verificarse con las muestras A/B incluidas.
- La destilación puede introducir artefactos o pérdida de prosodia frente al docente; el refinamiento con discriminador STFT y MPD está orientado a reducir artefactos metálicos, pero no garantiza calidad equivalente en todos los textos.
- El tratamiento de polifonía depende exclusivamente de `zh_lexicon.json`; caracteres fuera del léxico pueden recibir lecturas incorrectas.
- El repositorio tiene 0 descargas y estado de creación reciente, lo que implica poca validación de la comunidad.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribución y el origen del modelo docente, igualmente Apache-2.0.
- Uso responsable: como todo TTS, puede emplearse para suplantación de voz; no se documenta ningún mecanismo de marca de agua ni de detección de audio sintético.
- No se especifican limitaciones de contexto textual; la entrada es texto en chino, y la duración de la salida depende de la longitud de la frase (con alineación exacta reportada, aunque sin datos publicados sobre frases muy largas).

## Enlaces

- Hugging Face: https://huggingface.co/zhangyvjing/tiny-zh-tts
- Modelo docente (Kokoro-82M-v1.1-zh): https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- Código fuente y scripts de entrenamiento: https://github.com/Vist233/tiny-zh-tts
- Demo en navegador 100 % offline: https://tts.zhangyvjing.com/
- Archivos incluidos en el repo: `models/tiny_zh_tts.tzts`, `models/encoder_int8.onnx`, `models/decoder_int8.onnx`, `models/zh_lexicon.json`, `models/config.json`, `models/metrics.json`, `samples/*.wav` (muestras A/B a 24 kHz)
