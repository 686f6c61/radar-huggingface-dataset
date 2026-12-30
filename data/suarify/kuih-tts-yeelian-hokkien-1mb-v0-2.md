# Suarify/kuih-tts-yeelian-hokkien-1mb-v0.2

## Resumen

Kuih TTS, Yeelian Hokkien 1 MB v0.2 es un modelo de sintesis de voz (text-to-speech) en hokkien, desarrollado por el autor de Hugging Face Suarify, empaquetado en un unico archivo ONNX de 985 KB y ejecutable en CPU sin GPU. El modelo genera una voz femenina a 24 kHz en mono y acepta como entrada caracteres chinos, tanto tradicionales como simplificados. El repositorio tiene un tamano de 0,0 GB (el propio archivo de pesos ocupa 985 KB) y se publica bajo licencia Apache-2.0.

El modelo se construye en dos partes: una parte de «sonido» o acustica de 0,57 millones de pesos, derivada de Yeeling 1 MB y adaptada a esta voz con unas 600 lineas leidas por el modelo de 9 MB (kuih-tts-yeelian-hokkien-9mb-v0.1), y una parte de «texto» de 0,52 millones de pesos que aprendio el timing, el pitch y las caracteristicas del modelo de 9 MB a partir de 6.000 lineas. Los pesos se empaquetan a 8 bits (parte de sonido) y mayoritariamente 4 bits (parte de texto) y se descomprimen una sola vez al cargar el archivo.

El modelo es relevante por su tamano extremadamente reducido y su velocidad: alcanza 32 veces el tiempo real en un solo hilo de CPU (Ryzen 7 7730U), lo que lo hace adecuado para entornos sin GPU, dispositivos embebidos o despliegues de bajo consumo. Es un modelo especializado en un unico idioma y con calidad limitada, orientado a experimentacion y sintesis de hokkien mas que a produccion de alta fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de sintesis de voz en dos partes: parte acustica (0,57 M pesos) y parte de texto (0,52 M pesos); formato ONNX con pesos empaquetados (8 bits acustica, mayoritariamente 4 bits texto) |
| Parametros totales | ~1,09 millones de pesos (0,57 M + 0,52 M), segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (parte de sonido) y mayoritariamente 4 bits (parte de texto); sin cuantizaciones GGUF descritas |
| Idiomas soportados | hokkien (codigo `nan`) |
| Licencia | Apache-2.0 (salvo licencias upstream declaradas en la model card) |
| Formato de pesos | ONNX (archivo unico de 985 KB) |
| Frecuencia de muestreo | 24 kHz, mono |
| Salida | Audio WAV (mediante `soundfile`) |
| Entradas | `input_ids` int64 [1,T], `speed` float32 [1], `pitch` float32 [1], `range` float32 [1] |
| Libreria | onnxruntime |

## Arquitectura y entrenamiento

La arquitectura se divide en dos componentes de aproximadamente medio millon de pesos cada uno. La parte acustica (0,57 M pesos) parte de Yeeling 1 MB y fue adaptada a esta voz con unas 600 lineas leidas por el modelo de 9 MB, kuih-tts-yeelian-hokkien-9mb-v0.1. La parte de texto (0,52 M pesos) aprendio el timing, el pitch y las caracteristicas del modelo de 9 MB a partir de 6.000 lineas. Los pesos se empaquetan a 8 bits para el componente de sonido y mayoritariamente a 4 bits para el componente de texto, y se descomprimen una vez al cargar el archivo.

La entrada de texto se procesa a traves de un frontend de G2P (grafema a fonema) en `frontend/`, con un lexico basado en el Taiwan MoE Dictionary of Frequently-Used Taiwan Minnan (via g0v/moedict-data-twblg, CC BY-SA 4.0). Los `input_ids` usan el vocabulario Kokoro v1.1 generado por el frontend. El modelo dispone de controles de inferencia para velocidad (`speed`), tono en semitonos (`pitch`) y variacion de tono (`range`), lo que permite ajustar prosodia en tiempo de inferencia. La verificacion de calidad se realizo con MERaLiON-3-3B-ASR y la evaluacion de naturalidad con UTMOS22.

## Capacidades

- Sintesis de voz femenina en hokkien a 24 kHz en mono.
- Entrada en caracteres chinos tradicionales o simplificados (el frontend aplica conversion y G2P al hokkien).
- Control de velocidad de sintesis (`speed`), tono en semitonos (`pitch`) y rango de movimiento de tono (`range`).
- Ejecucion en CPU sin GPU (un archivo ONNX de 985 KB).
- Inferencia muy rapida: 32 veces el tiempo real en un solo hilo de CPU.
- No incluye tool calling, razonamiento, codigo ni vision: es exclusivamente un modelo TTS.
- No es un modelo multilingue: habla unicamente hokkien.

## Casos de uso

- Sintesis en dispositivos embebidos y sistemas de bajo consumo: al ocupar 985 KB y ejecutarse en CPU, cabe en dispositivos con memoria limitada para generar avisos o respuestas habladas en hokkien sin red ni GPU.
- Prototipado de interfaces de voz en hokkien: desarrolladores que necesitan generar audio rapidamente (32x tiempo real) para probar flujos conversacionales antes de invertir en un modelo mayor.
- Generacion de materiales educativos de aprendizaje de hokkien: convertir frases escritas en chino tradicional o simplificado a audio para ejercicios de escucha y pronunciacion.
- Accesibilidad y lectura de textos: locucion de frases cortas para aplicaciones de lectura asistida en comunidades hablantes de hokkien.
- Sistemas de anuncios publicos y avisos: sintesis de mensajes en hokkien para comercios, transporte o eventos, donde la velocidad y el bajo coste computacional son prioritarios.
- Investigacion en TTS de baja huella: uso como referencia de linea base para comparar modelos de sintesis en idiomas minoritarios o con recursos limitados.
- Integracion como componente de un pipeline de voz: aprovechar el control de `pitch` y `range` para ajustar la prosodia en sistemas de respuesta hablada.
- Generacion de corpus sintetico de audio hokkien: produccion rapida de muestras de audio para entrenar o evaluar modelos de ASR u otros sistemas.

## Benchmarks y rendimiento

La model card presenta los siguientes resultados, obtenidos con 125 lineas de hokkien no usadas en entrenamiento. El chequeo de reconocimiento se ejecuto sobre la variante Fast; el archivo estandar contiene los mismos pesos.

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 (este modelo) | 9 MB |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 1,79 | 1,79 | 1,71 |
| Correspondencia de voz con el 9 MB (1 = igual) | 0,95 | 0,95 | 1 |
| Lineas entendidas por MERaLiON-3-3B-ASR (error de caracteres <= 35%) | 22 de 42 | no ejecutado | 18 de 42 |
| Error medio de caracteres, mismas lineas | 67% | no ejecutado | 77% |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 56x tiempo real | 32x | 22x |
| Tamano del archivo | 992 KB | 985 KB | 9,3 MB |

Nota: la model card advierte que el reconocedor confunde a menudo el hokkien con otro idioma y que la prueba es pequena, por lo que deben tratarse ambas columnas como equivalentes. UTMOS mide calidad del sonido, no acento ni tonos. Las puntuaciones dependen de las lineas de prueba y solo deben compararse dentro de esta tabla. La velocidad en navegador no se ha medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para CPU y el archivo de pesos ocupa 985 KB.
- GPU recomendadas: no disponibles; no requiere GPU. No se documentan requisitos de memoria RAM mas alla de cargar onnxruntime y los pesos.
- Cabe en GPU de consumo: si, aunque no es necesario; funciona en CPU.
- Opciones de despliegue: onnxruntime (ejecucion local), con reglas de entorno basadas en `pip install onnxruntime soundfile numpy opencc-python-reimplemented`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS ONNX.
- Latencia y throughput estimados: 32 veces el tiempo real en un hilo de CPU Ryzen 7 7730U (modelo estandar); 56 veces en la variante Fast. La velocidad en navegador no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Velocidad 1 hilo CPU | UTMOS22 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kuih-tts-yeelian-hokkien-1mb-v0.2 (este) | ~1,09 M | ONNX, 985 KB | 32x tiempo real | 1,79 | Apache-2.0 | Hugging Face, abierto |
| kuih-tts-yeelian-hokkien-1mb-fast-0.2 | ~1,09 M (mismos pesos) | ONNX, 992 KB | 56x tiempo real | 1,79 | Apache-2.0 | Hugging Face, abierto |
| kuih-tts-yeelian-hokkien-9mb-v0.1 | no disponible | ONNX, 9,3 MB | 22x tiempo real | 1,71 | no disponible en la informacion | Hugging Face, abierto |
| MERaLiON-OmniVoice-Hokkien-TTS (profesor) | no disponible | no disponible | no disponible | no disponible | no disponible | uso como audio profesor en este modelo |

## Limitaciones y advertencias

- Solo habla hokkien; no soporta otros idiomas.
- Las frases cortas y las palabras poco frecuentes pueden sonar poco claras.
- El modelo no ha sido revisado todavia por un hablante nativo de hokkien.
- UTMOS bajo (1,79) incluso en el modelo de 9 MB, lo que indica una calidad natural limitada.
- La evaluacion de reconocimiento se hizo sobre la variante Fast; la variante estandar (este modelo) no fue evaluada con el reconocedor.
- El reconocedor de errores (MERaLiON-3-3B-ASR) confunde a menudo el hokkien con otro idioma, por lo que las metricas de inteligibilidad son poco fiables.
- La velocidad en navegador no se ha medido; solo hay datos de CPU de escritorio (Ryzen 7 7730U).
- Restricciones de licencia: licencia Apache-2.0 para pesos y codigo de ejecucion, pero el audio profesor procede de MERaLiON-OmniVoice-Hokkien-TTS (el propietario confirmo el uso de la licencia el 2026-12-23) y el lexico G2P proviene del Taiwan MoE Dictionary via g0v/moedict-data-twblg (CC BY-SA 4.0), con avisos en `frontend/vendor/paradee_hokkien/NOTICE`.
- UTMOS mide calidad del sonido, no acento ni tonos; las puntuaciones dependen de las lineas de prueba y no son comparables fuera de la tabla de la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-1mb-v0.2
- Variante Fast 0.2: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-1mb-fast-0.2
- Modelo de 9 MB (profesor de voz): https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-9mb-v0.1
- Modelo Yeeling 1 MB (base de la parte acustica): https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-v0.2
- Repositorio GitHub de kuih-tts: https://github.com/suarify/kuih-tts
- Frontend G2P de hokkien (paradee): https://github.com/sivasub987/paradee-hokkien-tts
- Lexico Taiwan MoE Dictionary (moedict-data-twblg): https://github.com/g0v/moedict-data-twblg
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-1mb-v0.2/tree/main/samples
