# Suarify/kecil-tts-nicole-v0.1

## Resumen

Kecil-TTS Nicole v0.1 es un modelo de síntesis de voz (text-to-speech) en bahasa melayu (malayo de Malasia) con voz femenina, desarrollado por Suarify. Se trata de un modelo extremadamente compacto: 7,9 millones de parámetros y un único fichero ONNX de 8,47 MB con pesos cuantizados a int8. Su propuesta de valor es la inferencia totalmente local: funciona en una pestaña del navegador mediante transformers.js (WebGPU o WASM) o en un solo hilo de CPU en Python, sin enviar datos a ningún servidor.

El modelo deriva de Paradee-8M-v1.3 de Sahil Mahendrakar y se ha especializado mediante conversión de voz: se generaron 948 clips a partir del modelo limpio Yati v0.4.1, convertidos a la referencia de voz `af_nicole`, y sobre ellos se entrenaron durante 12.000 pasos la parte textual y el decodificador. La salida es audio mono a 24 kHz y la entrada son `input_ids` (int64) más un parámetro escalar `speed` (float32).

Es relevante por su perfil de despliegue: un TTS de 8,5 MB que corre offline en el dispositivo abre la puerta a interfaces web accesibles, aplicaciones de asistencia sin conectividad y prototipos de bajo coste en malayo, un idioma con poca cobertura en el ecosistema TTS abierto. El autor lo describe explícitamente como una versión temprana con artefactos de calidad pendientes de corregir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS derivado de Paradee-8M; detalles de capas no publicados) |
| Parametros totales | 7,9 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de texto `input_ids` de longitud variable `[1,T]`) |
| Tipos de cuantizacion | int8 (pesos cuantizados en el fichero ONNX distribuido) |
| Idiomas soportados | Bahasa Melayu (Malasia), con palabras inglesas de uso comun en el habla malasia |
| Licencia | CC BY 4.0 (el lexico `lexicon_e.json` es CC BY-SA 4.0) |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 8,47 MB) |
| Muestreo de salida | 24 kHz mono |
| Entradas | `input_ids` (int64 `[1,T]`) y `speed` (float32 `[1]`) |
| Libreria | transformers.js |
| Tarea | text-to-speech |

## Arquitectura y entrenamiento

La información pública no detalla la arquitectura interna más allá de su linaje: el modelo base es Paradee-8M-v1.3, un TTS de 8 millones de parámetros, y el modelo se distribuye como un único grafo ONNX con pesos int8. La model card menciona que se entrenaron "la parte textual y el decodificador" durante 12.000 pasos, lo que sugiere una arquitectura en dos etapas (codificación de texto y decodificación de audio) típica de los TTS neuronales ligeros, aunque no se especifica si emplea difusión, autoregresión o un vocoder neuronal.

El proceso de creación de datos es destacable: 948 clips sintéticos generados por conversión de voz desde Yati v0.4.1 hacia la referencia `af_nicole` (lo que la card llama "Path B"). Es decir, el modelo no se entrenó sobre grabaciones humanas directas, sino sobre audio derivado de otro modelo TTS. La exportación incorpora correcciones concretas: colocación de ruido "FIX H", suavizado de ganancia y un shelf de agudos de +6 dB. No se documentan fases de RLHF ni DPO, algo esperable en un TTS.

## Capacidades

- Síntesis de voz femenina en bahasa melayu a partir de texto, con salida mono a 24 kHz.
- Control de velocidad mediante el parámetro de entrada `speed`.
- Manejo de palabras inglesas comunes en el habla malasia.
- Inferencia en navegador mediante transformers.js con backend WebGPU o WASM.
- Inferencia en CPU con onnxruntime, aproximadamente 19 veces más rápido que tiempo real en un solo hilo.
- Funcionamiento totalmente offline: un único fichero, sin llamadas a servidor ni API.
- Distribución como paquete Python instalable (`kecil_tts`) además del uso vía transformers.js.
- No soporta tool calling, agentes, visión, audio de entrada ni modo de razonamiento; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura por voz de contenido web en malayo: integrado con transformers.js, el modelo puede narrar artículos o interfaces directamente en el navegador del usuario, sin enviar el texto a un servidor y con un coste de inferencia nulo.
- Asistentes de voz offline en aplicaciones móviles o de escritorio: al ocupar 8,47 MB y correr en CPU, cabe en dispositivos con recursos limitados y funciona sin conectividad, útil en zonas con cobertura intermitente.
- Accesibilidad para personas con discapacidad visual: lectura de pantalla en malayo con una voz femenina comprensible, ejecutada localmente para preservar la privacidad del contenido leído.
- Prototipado rápido de productos de voz: el paquete Python permite generar muestras en segundos durante el desarrollo de un asistente conversacional antes de invertir en un TTS de mayor calidad.
- Señalización y avisos en aplicaciones de transporte o comercio: anuncios cortos y preguntas de atención al cliente ("Selamat pagi, boleh saya bantu encik hari ini?") generados en el dispositivo, sin coste por petición.
- Investigación y docencia sobre TTS de bajo coste: su tamaño y licencia permisiva lo hacen útil para experimentar con conversión de voz, destilación y despliegue en navegador en un contexto académico.
- Demos web interactivas: al soportar WebGPU y WASM, puede incrustarse en una página estática sin backend, lo que simplifica la publicación de demostraciones de voz en malayo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que todavía no existe una cifra de CER (character error rate) para esta versión y que la evaluación con Whisper large-v3 está pendiente; advierte explícitamente de que la tabla CER de Yati v0.4.1 no es aplicable a esta voz.

Los únicos datos de rendimiento publicados son de velocidad:

| Metrica | Nicole v0.1 | Yati v0.4.1 |
|---|---|---|
| Tamano del fichero | 8,47 MB | 8,46 MB |
| Parametros | 7,9 M | 7,9 M |
| Velocidad en CPU (1 hilo onnxruntime) | ~19x tiempo real | ~21x tiempo real |
| Navegador (WebGPU / WASM) | soportado | soportado |
| Coste de inferencia | 0 (sin servidor ni API) | 0 |
| Offline | si (un fichero) | si |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquier configuración; el fichero de pesos ocupa 8,47 MB en int8 y el grafo ONNX es mínimo.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en cualquier GPU integrada o discreta compatible con WebGPU (por ejemplo, RTX 4090 o A100 no aportan ventaja práctica frente a CPU para este tamaño).
- Cabe en cualquier GPU de consumo e incluso en CPU de un solo núcleo; la card reporta ~19x tiempo real con un hilo de onnxruntime.
- Opciones de despliegue: onnxruntime en Python mediante el paquete `kecil_tts`, y transformers.js en navegador con WebGPU o WASM. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 19 veces más rápido que tiempo real en CPU de un hilo; no se publican cifras de latencia absoluta ni de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kecil-TTS Nicole v0.1 | 7,9 M | no disponible | ~19x tiempo real en CPU; CER no publicado | CC BY 4.0 | Hugging Face, ONNX, transformers.js |
| Kecil-TTS Yati v0.4.1 | 7,9 M | no disponible | ~21x tiempo real en CPU; tabla CER publicada (no aplicable a Nicole) | no disponible en la informacion proporcionada | Hugging Face |
| Paradee-8M-v1.3 (modelo base) | ~8 M | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada, por lo que la comparación se limita a tamaño, velocidad y licencia.

## Limitaciones y advertencias

- Calidad temprana: el autor reconoce que la voz es comprensible y con volumen adecuado, pero conserva una textura "aguada" o con fase en algunas palabras y no alcanza la fidelidad del audio profesor.
- Sin métrica objetiva de calidad: no hay CER publicado para esta versión; no debe asumirse la calidad de Yati v0.4.1.
- Datos de entrenamiento sintéticos: los 948 clips provienen de conversión de voz sobre otro TTS, lo que puede amplificar artefactos del modelo de origen.
- Cobertura lingüística limitada al malayo de Malasia, con algunos préstamos del inglés; no es un modelo multilingüe.
- Riesgo de pronunciación incorrecta en palabras no vistas, nombres propios y términos técnicos, dado el tamaño reducido del modelo y su léxico derivado.
- Licencia CC BY 4.0: permite uso comercial con atribución; el léxico `lexicon_e.json` es CC BY-SA 4.0, lo que impone condiciones de compartir igual sobre ese componente derivado de Wiktionary.
- Es voz sintética: el autor pide indicarlo explícitamente al usarla, lo que afecta a su empleo en medios y aplicaciones públicas.
- El repositorio se actualizará o sustituirá cuando llegue el plan de mejora anunciado (log-F0, predicción voiced/unvoiced, entrenamiento del decodificador guiado por profesor y etapa adversarial), por lo que conviene fijar la versión en producción.
- Sin soporte de tool calling, agentes ni otras modalidades; cualquier uso conversacional requiere orquestación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kecil-tts-nicole-v0.1
- Modelo base Paradee-8M-v1.3: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Modelo de origen de la voz (Yati v0.4.1): https://huggingface.co/Suarify/kecil-tts-yati-v0.4.1
- Paquete Python (wheel): https://huggingface.co/Suarify/kecil-tts-nicole-v0.1/resolve/main/dist/kecil_tts-0.1.0-py3-none-any.whl
