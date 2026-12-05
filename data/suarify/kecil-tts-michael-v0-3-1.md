# Suarify/kecil-tts-michael-v0.3.1

## Resumen

Kecil-TTS Michael v0.3.1 es un modelo de síntesis de voz (text-to-speech) para bahasa Melayu (malayo de Malasia) con voz masculina, desarrollado por Suarify. Se trata de un modelo extremadamente compacto: 7,9 millones de parámetros y un único archivo ONNX de 8,47 MB con pesos en int8. Deriva del modelo Paradee-8M-v1.3 de sahilmahendrakar, del que hereda la arquitectura de estudiante destilado, y se distribuye empaquetado para transformers.js, lo que permite ejecutarlo directamente en una pestaña del navegador mediante WebGPU o WASM, o en un solo hilo de CPU en Python.

El modelo resuelve un problema muy concreto: TTS offline, sin servidor ni API, para malayo con voz masculina. Con un coste de inferencia nulo y funcionamiento sin conexión, está pensado para aplicaciones web y embebidas donde no se puede depender de servicios en la nube. La versión 0.3.1 corrige el problema de temporización de la 0.3.0 (elimina el clamp que ralentizaba el habla un 22 %) manteniendo los mismos pesos, el mismo tamaño y las mismas métricas de reconocimiento.

Es relevante ahora por su combinación de tamaño (menos de 10 MB), velocidad (unas 19 veces tiempo real en un hilo de CPU) y despliegue en navegador, una combinación poco habitual en TTS de calidad aceptable. No obstante, es un modelo de un solo hablante, sin control de emoción ni estilo, y con debilidades documentadas en palabras en inglés y frases largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Estudiante destilado de Paradee-8M-v1.3 (modelo base sahilmahendrakar/Paradee-8M-v1.3); front end fonético basado en reglas y vocoder de harmónicos; exportado a ONNX |
| Parametros totales | 7,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por frase; no se documenta ventana de contexto) |
| Tipos de cuantizacion | int8 (archivo `onnx/model_quantized.onnx`, 8,47 MB); no se documentan otras variantes |
| Idiomas soportados | Bahasa Melayu (Malasia), con palabras inglesas comunes del habla malasia |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`); compatible con transformers.js |
| Frecuencia de salida | 24 kHz mono |
| Entradas | `input_ids` (int64 `[1,T]`) y `speed` (float32 `[1]`) |
| Vocabulario fonético | 178 símbolos (vocabulario Kokoro) |
| Tamano del repo | 0,0 GB (archivo de modelo de 8,47 MB) |

## Arquitectura y entrenamiento

El modelo es un estudiante de 7,9 M de parámetros derivado de Paradee-8M-v1.3, con un front end fonético basado en reglas para malayo (implementado en `kecil_tts/` y portado a `js/`) que convierte el texto en fonemas dentro del vocabulario de 178 símbolos de Kokoro. La síntesis se realiza mediante un vocoder de harmónicos (128 armónicos, ruido de respiración enmascarado entre parciales, hangover de 22 ms para consonantes, suavizado de ganancia de ruido de 3 tramas y un estante de aire de +3 dB por encima de 6,5 kHz). La salida es audio mono a 24 kHz.

Los datos de entrenamiento consisten en 1.261 clips en malayo (87 minutos) generados con Chatterbox Multilingual y convertidos a la voz masculina; 767 de ellos se regeneraron dos veces con selección basada en CER. El entrenamiento se realizó en una T4: el decodificador alcanzó 16.000 pasos (4.000 adicionales en esta versión) y el lado de texto 4.500 pasos adicionales, con una pérdida espectral retenida que bajó de 2,545 a 2,497. La versión 0.3.0 se exportó desde los checkpoints reales de entrenamiento en precisión completa (las versiones anteriores se reconstruían desde el ONNX int8, lo que distorsionaba la temporización); la 0.3.1 mantiene esos pesos y elimina el clamp de temporización de 75–200 ms por fonema. El coste de entrenamiento declarado es de unos 15 minutos de T4 para la continuación y unos 35 minutos para la ejecución base de 12.000/7.500 pasos.

## Capacidades

- Síntesis de voz en bahasa Melayu (Malasia) con voz masculina sintética, cercana a `am_michael` de Kokoro.
- Procesamiento de palabras inglesas comunes en el habla malasia, aunque con peor precisión que en malayo.
- Control de velocidad mediante la entrada `speed` (float32).
- Ejecución en navegador con transformers.js (WebGPU o WASM) y en Python/Node con onnxruntime.
- Funcionamiento completamente offline una vez cargado el archivo (en navegador, tras la primera carga en caché).
- Salida de audio a 24 kHz mono.
- No dispone de tool calling, function calling, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento: es exclusivamente un modelo TTS.
- No dispone de control de emoción, estilo ni de múltiples hablantes.

## Casos de uso

- Lectura por voz en aplicaciones web offline: el modelo se carga en la pestaña del navegador vía transformers.js y WebGPU y sintetiza texto malayo sin enviar datos a ningún servidor, adecuado para privacidad y para entornos sin conectividad.
- Asistentes de voz embebidos en dispositivos de bajos recursos: con 8,47 MB y ~19× tiempo real en un solo hilo de CPU, cabe en Raspberry Pi o móviles y permite respuestas habladas locales.
- Accesibilidad para hablantes de malayo: conversión de texto a voz en lectores de pantalla o interfaces para personas con discapacidad visual, con voz masculina consistente y sin coste de API.
- Sistemas de megafonía o anuncios automatizados en malayo: generación de avisos pregrabados o dinámicos en comercios, transporte o edificios públicos, con despliegue en hardware barato y sin dependencia de red.
- Prototipado rápido de interfaces conversacionales en malayo: integración en demos y pruebas de usuario con el Space web o los ejemplos de streaming (`stream_python.py`, `stream_node.mjs`), sin infraestructura de GPU.
- Aplicaciones educativas de aprendizaje de malayo: reproducción de frases y vocabulario con una voz masculina nativa, con control de velocidad para adaptarse al nivel del estudiante.
- Generación de audio para contenidos localizados: doblaje o narración de textos malayos en vídeos y tutoriales donde se requiere una voz masculina y no se justifica un servicio TTS comercial.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos sobre los pesos del checkpoint C4 del que continúa esta versión; los pesos exactos de la 0.3.0 no se han re-evaluado a fecha de 2026-11-17).

Reconocimiento con Whisper large-v3, tasa de error de caracteres (CER, menor es mejor; mediana / media truncada):

| Modelo | Test (200 frases) | Held-out (60 frases) | Frases con CER ≤ 8 % (test) |
|---|---|---|---|
| Michael v0.2 (antes de datos C4) | 8,7 % / 14,3 % | 7,1 % / 14,3 % | 49 % |
| Michael C4 → v0.3.0 | 6,9 % / 10,6 % | 2,2 % / 8,2 % | 55 % |
| Yati v0.4 (femenina, referencia) | 5,5 % / 9,5 % | 4,8 % / 8,5 % | 68 % |

El propio reconocedor confunde aproximadamente el 9 % de los caracteres de los clips de entrenamiento, por lo que ningún modelo alcanza 0.

Textura sonora (mismas 6 frases):

| Métrica | Objetivos Chatterbox | Yati v0.4.1 | Michael v0.2.2 | Michael v0.3.0 |
|---|---|---|---|---|
| Periodicidad (claridad de tono) | 0,699 | 0,751 | 0,634 | 0,662 |
| Planitud espectral 2–6 kHz | 0,621 | 0,597 | 0,470 | 0,440 |
| Energía por encima de 4 kHz | 0,080 | 0,025 | 0,095 | 0,091 |
| Energía por encima de 7 kHz | — | 0,003 | 0,043 | 0,043 |

Tamano y velocidad:

| Métrica | Michael v0.3.0 | Yati v0.4.1 |
|---|---|---|
| Archivo del modelo | 8,47 MB | 8,46 MB |
| Parámetros | 7,9 M | 7,9 M |
| Velocidad en CPU (1 hilo onnxruntime) | ~19× tiempo real | ~21× tiempo real |
| Velocidad en navegador (WebGPU) | ~4,5× tiempo real | ~4–5× tiempo real |
| Primera carga en navegador | ~7–10 s (luego caché) | ~7–10 s |
| Coste de inferencia | 0 (sin servidor ni API) | 0 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB; el modelo int8 de 8,47 MB puede ejecutarse en memoria de sistema sin GPU dedicada.
- GPU recomendadas: no requiere GPU; funciona en CPU con onnxruntime. En navegador, WebGPU acelera la inferencia (~4,5× tiempo real); WASM es la alternativa sin GPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, integradas) e incluso en dispositivos sin GPU; no hay requisitos de VRAM relevantes.
- Opciones de despliegue: onnxruntime en Python (con `kecil_tts`), transformers.js en navegador o Node, y el Space web del autor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un TTS de este tamano).
- Latencia y throughput: ~19× tiempo real en un hilo de CPU; ~4,5× tiempo real en navegador con WebGPU; primera carga en navegador de ~7–10 s y posteriormente desde caché.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / idioma | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Kecil-TTS Michael v0.3.1 | 7,9 M | Malayo (ms) | CC-BY-4.0 | ONNX, navegador, CPU | Voz masculina única, 8,47 MB |
| Kecil-TTS Yati v0.4.1 | 7,9 M | Malayo (ms) | no disponible en la información | ONNX, navegador, CPU | Voz femenina, mejor CER (5,5 % / 9,5 % en test) y mayor periodicidad |
| Paradee-8M-v1.3 (modelo base) | ~8 M | no disponible | no disponible | no disponible | Checkpoint del que deriva Michael; sin datos de rendimiento en la información |
| Kokoro (referencia de voz `am_michael`) | no disponible | Inglés y otros | no disponible | no disponible | Voz de referencia para el timbre; sin comparativa de métricas en la información |

## Limitaciones y advertencias

- La temporización de fonemas muy cortos está limitada (clamp de 75 ms); para un habla más rápida debe usarse la entrada `speed`.
- Las palabras en inglés y las frases largas son los puntos débiles, con mayor CER según la tabla publicada.
- El timbre conserva el carácter de doble conversión de voz del audio de entrenamiento (ligeramente apagado en vocales largas); la periodicidad (0,662) es inferior a la de Yati (0,751).
- Un solo hablante masculino sintético, sin control de emoción ni de estilo.
- Es habla sintética: el autor pide indicarlo explícitamente cuando se use.
- Licencia CC-BY-4.0: permite uso comercial con atribución; deben respetarse las condiciones de la licencia.
- El reconocedor de referencia comete ~9 % de errores de carácter sobre los clips de entrenamiento, lo que limita la interpretación de las métricas CER.
- Riesgo de alucinación no aplicable en el sentido de generación de texto; el riesgo es de pronunciación incorrecta o inteligibilidad reducida en entradas fuera de dominio.
- No se documentan sesgos específicos más allá de la limitación a un único idioma y voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kecil-tts-michael-v0.3.1
- Modelo hermano (voz femenina): https://huggingface.co/Suarify/kecil-tts-yati-v0.4.1
- Modelo base: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Space web del autor: no disponible (mencionado en la model card sin URL)
- Ejemplos de streaming (`stream_python.py`, `stream_node.mjs`): incluidos en el repositorio del modelo
