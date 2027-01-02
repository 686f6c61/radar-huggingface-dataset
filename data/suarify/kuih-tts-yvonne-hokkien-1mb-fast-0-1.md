# Suarify/kuih-tts-yvonne-hokkien-1mb-fast-0.1

## Resumen

kuih-tts-yvonne-hokkien-1mb-fast-0.1 es un modelo de síntesis de voz (text-to-speech) en hokkien, desarrollado por Suarify, que sintetiza una voz femenina («Yvonne») a partir de caracteres chinos —tradicionales o simplificados— con una salida de audio mono de 24 kHz. El modelo se distribuye como un único archivo ONNX de 992 KB, por lo que cabe en cualquier entorno, incluidos navegadores y dispositivos de baja capacidad.

Técnicamente es un sistema ligero con brains separados: una parte «de sonido» (0.57M parámetros) y una parte «de texto» (0.52M parámetros) que comparten las mismas coge como la versión 1 MB v0.1 de la misma familia, pero con cerca del doble de velocidad en un solo hilo de CPU (67x tiempo real en Ryzen 7 7730U). Es relevante porque demuestra que es posible una TTS específica de hokkien —una lengua con pocos recursos digitales— con menos de 1 MB de pesos, licencia Apache-2.0 y sin dependencias de token privado de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal ligera de dos componentes (parte de texto ~0.52M parámetros y parte de sonido ~0.57M parámetros), pesos cuantizados a 4-8 bits empaquetados |
| Parametros totales | ~1.09M (~1.1M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos empaquetados a 8 bits (parte de sonido) y mayoritariamente a 4 bits (parte de texto), desempaquetados al cargar el archivo |
| Idiomas soportados | hokkien exclusivamente (etiqueta de idioma "nan"); entrada en caracteres chinos tradicionales o simplificados |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (archivo único de 992 KB) |

Parámetros adicionales relevantes: la inferencia usa ONNXRuntime y la entrada del modelo son `input_ids` (int64, `[1,T]`, IDs del vocabulario de Kokoro v1.1 ubicados en `frontend/`), `speed` (float32, `[1]`, 1 = normal), `pitch` (float32, `[1]`, semitonos) y `range` (float32, `[1]`, movimiento de tono: 1 normal, 0.5 más plano, 1.5 más vivo).

## Arquitectura y entrenamiento

El modelo sigue la estirpe de las TTS ligeras tipo Kokoro: un frontend de texto que convierte caracteres chinos en IDs de vocabulario (Kokoro v1.1), un componente de texto que predice timing, tono y características acústicas, y un componente de sonido que sintetiza la forma de onda final. La novedad de la variante «Fast» está en la parte de sonido: sustituye el cálculo de 64 ondas seno por una fórmula cerrada y emplea una transformada de Fourier en dos pasos, lo que reduce el coste aritmético sin cambiar los pesos resultantes respecto a 1 MB v0.1.

El entrenamiento se apoyó en la versión hokkien de 9 MB de la misma familia: la parte de sonido (0.57M) partió de la voz «Yvonne 1 MB» (Singlish, v0.2) y se trasladó a esta voz con unas 600 líneas leídas por el modelo de 9 MB; la parte de texto (0.52M) aprendió el timing, el tono y las características del modelo de 9 MB con 6.000 líneas. No se documenta número total de tokens, composición de dataset ni fases de RLHF/DPO. Los datos de audio de «teacher» proceden de MERaLiON-OmniVoice-Hokkien-TTS (construido sobre OmniVoice), y la verificación se realizó con MERaLiON-3-3B-ASR. El G2P de hokkien proviene de `paradee-hokkien-tts` (Apache-2.0) con diccionario de Taiwán MoE (CC BY-SA 4.0).

## Capacidades

- Síntesis de voz en hokkien a partir de texto en caracteres chinos tradicionales o simplificados.
- Voz femenina única («Yvonne»), con control de velocidad (`speed`), tono (`pitch` en semitonos) y variación de tono (`range`).
- Salida de audio mono a 24 kHz en ONNX, ejecutable con `onnxruntime` y utilidades mínimas (`soundfile`, `numpy`, `opencc-python-reimplemented`).
- Ejecución en CPU a 67x tiempo real en un solo hilo, sin GPU.
- No soporta tool calling, function calling, agentes, visión, audio de entrada ni capacidades multimodales: es exclusivamente una TTS.
- No tiene modo «thinking» ni etiquetas think.
- No hay soporte multilingüe: solo hokkien.

## Casos de uso

- Locución de contenido educativo en hokkien: el modelo puede leer frases en caracteres chinos (tradicionales o simplificados) para material didáctico de lenguas min nan, con la ventaja de que el archivo de 992 KB se despliega en cualquier servidor o dispositivo sin GPU.
- Señales y avisos en aplicaciones móviles o kioscos: al ser un ONNX de menos de 1 MB y 67x tiempo real en un hilo de CPU, es viable incrustar mensajes hablados en aplicaciones con recursos muy limitados.
- Prototipado rápido de asistentes de voz para comunidades hokkienhablantes: la API de cuatro entradas (`input_ids`, `speed`, `pitch`, `range`) permite experimentar con prosodia en minutos.
- Doblaje o previsualización de guiones cortos: el script `synth.py` acepta una frase y genera un WAV en un paso, lo que facilita validar pronunciación antes de producir audio de mayor calidad con el modelo de 9 MB.
- Accesibilidad y alfabetización digital: lectura en voz alta de textos cortos en hokkien en dispositivos con ARM o navegador, dado el tamaño reducido del modelo (aunque la velocidad en navegador no se ha medido).
- Investigación en lenguas de bajos recursos: el modelo sirve como referencia reproducible —pesos y código bajo Apache-2.0, sin token de HF— para comparar cuantización de 4-8 bits en TTS y medir impacto en calidad (UTMOS22 2.91 frente a 2.92 de la versión no-Fast).

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 125 líneas de hokkien no usadas en entrenamiento:

| Metrica | 1 MB Fast 0.1 | 1 MB v0.1 | 9 MB |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 2.91 | 2.92 | 2.98 |
| Similitud de voz con el modelo de 9 MB (1 = igual) | 0.94 | 0.94 | 1 |
| Lineas entendidas por MERaLiON-3-3B-ASR (error de caracter <= 35%) | 28 de 42 | no ejecutado | 21 de 42 |
| Error medio de caracter, mismas lineas | 50% | no ejecutado | 47% |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 67x tiempo real | 30x | 23x |
| Tamano de archivo | 992 KB | 985 KB | 9.3 MB |

Notas del autor: el reconocedor confunde a menudo hokkien con otro idioma y la prueba es pequeña, por lo que las dos columnas son aproximadamente equivalentes; UTMOS mide calidad de sonido, no acento ni tonos; la velocidad en navegador no se ha medido.

## Requisitos de hardware

- VRAM para inferencia: no aplica, el modelo se ejecuta en CPU con ONNXRuntime y el archivo pesa 992 KB.
- GPU recomendadas: innecesarias. El autor mide 67x tiempo real en un solo hilo de un Ryzen 7 7730U.
- Encaje en GPU de consumo: no se requiere GPU; cabe sobradamente en cualquier entorno de consumo y en dispositivos embebidos.
- Opciones de despliegue: ONNXRuntime (vía Python o navegador), con dependencias `onnxruntime`, `soundfile`, `numpy`, `opencc-python-reimplemented`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no procede para una TTS).
- Latencia y throughput: 67x tiempo real en un hilo de CPU (Ryzen 7 7730U); velocidad en navegador no medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (UTMOS22) | Velocidad (1 hilo CPU)* | Licencia |
|---|---|---|---|---|---|
| kuih-tts-yvonne-hokkien-1mb-fast-0.1 | ~1.09M | no disponible | 2.91 | 67x | Apache-2.0 |
| kuih-tts-yvonne-hokkien-1mb-v0.1 | ~1.09M | no disponible | 2.92 | 30x | Apache-2.0 |
| kuih-tts-yvonne-hokkien-9mb-v0.1 | no disponible | no disponible | 2.98 | 23x | no disponible en la información |

\*Medido por el autor en Ryzen 7 7730U. Alternativas externas de la misma categoría (TTS de hokkien con menos de 10 MB): no disponible.

## Limitaciones y advertencias

- Habla exclusivamente hokkien; no acepta texto en otros idiomas ni cambia de voz y género.
- Frases cortas y palabras poco frecuentes pueden salir poco inteligibles (error medio de caracter del 50% en la muestra de 125 líneas; 28 de 42 líneas entendidas por el ASR).
- El modelo aún no ha sido validado por un hablante nativo de hokkien.
- UTMOS22 de 2.91-2.98 sobre 5 mide calidad de sonido, no acento ni tonos; la comparación solo es válida dentro de la tabla del autor.
- Los números del ASR dependen de líneas de prueba pequeñas y el reconocedor confunde a menudo hokkien con otros idiomas.
- El vocabulario de entrada depende del frontend Kokoro v1.1; sin el código de `frontend/` no es posible construir `input_ids`.
- Licencia Apache-2.0 para pesos y código, con atribuciones de terceros (audio teacher de MERaLiON-OmniVoice-Hokkien-TTS, G2P de `paradee-hokkien-tts` Apache-2.0, diccionario de Taiwán MoE CC BY-SA 4.0) recogidas en el repositorio de GitHub (`LICENSE` y `NOTICE`).
- Sin garantía explícita ni implícita: el autor declara el modelo «AS IS» y no cubre responsabilidad por uso.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonne-hokkien-1mb-fast-0.1
- Modelo 1 MB v0.1: https://huggingface.co/Suarify/kuih-tts-yvonne-hokkien-1mb-v0.1
- Modelo 9 MB: https://huggingface.co/Suarify/kuih-tts-yvonne-hokkien-9mb-v0.1
- Modelo Singlish 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-1mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Frontend G2P de hokkien: https://github.com/sivasub987/paradee-hokkien-tts
- Diccionario MoE de Taiwán Minnan: https://github.com/g0v/moedict-data-twblg
