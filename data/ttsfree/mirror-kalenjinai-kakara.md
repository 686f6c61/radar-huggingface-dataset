# ttsfree/mirror-kalenjinai-kakara

## Resumen

`ttsfree/mirror-kalenjinai-kakara` es un espejo sin modificar del repositorio `KalenjinAI/kakara`, un modelo de texto a voz (TTS) especializado en kalenjin, una lengua nilótica hablada en Kenia. El modelo original lo desarrolla KalenjinAI y se basa en Kokoro-82M (82 millones de parámetros, licencia Apache-2.0), afinado con aproximadamente 290 horas de audio en kalenjin. El espejo lo mantiene TTSFree4U para garantizar que las voces sigan funcionando si el repositorio de origen cambia de ubicación o desaparece.

La relevancia de este modelo radica en su relación entre calidad y coste computacional: se ejecuta más rápido que en tiempo real en la CPU de un portátil convencional con ONNX Runtime, sin GPU y sin PyTorch, y produce audio WAV a 24 kHz. Incluye tres voces (femenina, masculina y una mezcla promediada de varios hablantes) y un conversor grafema-fonema por reglas específico para kalenjin, con reconocimiento de préstamos del inglés. El repositorio ocupa 0,3 GB y su licencia declarada en la model card es Apache-2.0.

Este espejo resulta relevante ahora porque documenta de forma explícita las condiciones de uso y atribución de un modelo de voz de bajo recurso lingüístico, un caso frecuente en despliegues de TTS multilingüe donde la trazabilidad de licencias (datos de entrenamiento sobre ANV Kalenjin, base Kokoro-82M, léxico derivado de misaki) condiciona el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS neuronal basada en StyleTTS2 (Kokoro-82M), exportada a ONNX |
| Parámetros totales | 82 millones (modelo base Kokoro-82M); tamaño del archivo ONNX: 325.503.295 bytes |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de texto a voz, sin ventana de contexto textual) |
| Tipos de cuantización | no disponible (se distribuye en ONNX float sin cuantización declarada) |
| Idiomas soportados | Kalenjin (código `kln`), con préstamos del inglés reconocidos y pronunciados en inglés |
| Licencia | Apache-2.0 (según la model card del origen) |
| Formato de pesos | ONNX (`kakara.onnx`), más `kakara.pth` para usuarios de PyTorch; voces en `.npy` |

## Arquitectura y entrenamiento

El modelo es Kokoro-82M (arquitectura StyleTTS2 con 82 M de parámetros), afinado sobre aproximadamente 290 horas de voz en kalenjin. La inferencia se realiza mediante ONNX Runtime, lo que elimina la dependencia de PyTorch y permite ejecutarlo en CPU. La segmentación de texto a fonemas se hace por reglas con `kln_g2p.py`, los préstamos del inglés se detectan con `kln_english.py` y los números se leen en kalenjin; no se requiere espeak. Los recursos auxiliares incluidos son `en_lexicon.json` (léxico inglés derivado de misaki, Apache-2.0), `kln_words.txt` y `not_english.txt`.

El conjunto de datos de entrenamiento procede de Anv-ke/Kalenjin (datos ANV Kalenjin), cuya tarjeta de la model card original declara CC BY 4.0, aunque según las notas del espejo esa licencia no está verificada en la tarjeta del dataset, que está restringida. No consta información sobre fases de RLHF o DPO ni sobre la composición detallada del corpus, más allá de las 290 horas de habla. Los archivos se verifican por SHA-256 contra la revisión fijada `0d9262cc95ff79e3c97641b274863fccf64b12ca` del repositorio original.

## Capacidades

- Síntesis de voz (texto a audio) en kalenjin con salida WAV a 24 kHz.
- Tres voces: femenina (`voices/female.npy`), masculina (`voices/male.npy`) y mezcla promedio de varios hablantes.
- Conversión grafema-fonema por reglas para kalenjin, sin dependencia de espeak.
- Reconocimiento de préstamos del inglés y pronunciación de estos como inglés (code-switching).
- Lectura de números en kalenjin.
- Inferencia en CPU con ONNX Runtime, más rápida que el tiempo real en un portátil; también usable desde PyTorch con `kokoro.KModel`.
- Interfaz de línea de comandos (`python kakara.py "texto" --voice male --out out.wav`) y API Python (`Kakara(path)` con `.save()` y `__call__`).
- No dispone de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo de TTS.

## Casos de uso

- Accesibilidad y lectura en voz alta en kalenjin: convertir artículos, avisos o textos educativos a audio en un portátil sin GPU, aprovechando la inferencia en CPU y la salida a 24 kHz.
- Contenido informativo en lengua kalenjin para medios locales: locución sintética de noticias o comunicados con una de las tres voces, sin necesidad de infraestructura de GPU.
- Señalética y megafonía institucional: generación de avisos pregrabados para estaciones, hospitales o transporte en una lengua de bajo recurso donde no existen locuciones comerciales.
- Educación y materiales didácticos: narración de textos escolares, incluida la lectura de números en kalenjin y la pronunciación correcta de préstamos ingleses.
- Investigación en TTS de bajo recurso: base reproducible (ONNX + `.pth` + recursos de G2P) para estudiar adaptación de Kokoro-82M a lenguas con pocos datos, con métricas publicadas por el autor.
- Prototipado de asistentes de voz regionales: integración de la API Python en un pipeline de servicios para pruebas de concepto en CPU antes de escalar a GPU.
- Línea base de evaluación: uso del modelo como referencia en comparativas de TTS kalenjin, dado que el autor publica CER, UTMOS y velocidad de habla frente a las grabaciones reales y a una versión anterior basada en F5-TTS.

## Benchmarks y rendimiento

El autor publica una evaluación sobre 20 frases retenidas (no vistas en entrenamiento) de un mismo hablante, comparadas con las grabaciones reales y con un modelo previo:

| Sistema | Judge CER ↓ | UTMOS ↑ | Velocidad de habla (fonemas/s) |
|---|---|---|---|
| Grabaciones reales (hablante retenido) | 0,129 | 2,81 | 10,7 |
| Kalenjin TTS v1 (F5-TTS) | 0,092 | 2,69 | 12,0 |
| Kakara · female | 0,075 | 3,25 | 8,7 |
| Kakara · male | 0,066 | 3,25 | 9,3 |
| Kakara · blend | 0,070 | 3,34 | 8,2 |

Notas metodológicas del autor: el Judge CER es la tasa de error de carácter de `Rekody/whisper-large-v3-turbo-kalenjin` transcribiendo el audio (más bajo significa más inteligible); las grabaciones reales puntúan peor porque son grabaciones telefónicas con ruido de sala y articulación natural. UTMOS (utmos22_strong) es una valoración predictiva de naturalidad de 1 a 5 entrenada con pruebas de escucha en inglés y japonés, por lo que refleja calidad del audio y no la naturalidad percibida por hablantes nativos. La velocidad en CPU se midió en un portátil con onnxruntime; el fragmento disponible de la model card se corta en ese punto, por lo que no se dispone de cifras concretas de latencia o throughput.

## Requisitos de hardware

- Inferencia en CPU: el autor afirma que funciona más rápido que el tiempo real en la CPU de un portátil corriente, sin GPU y sin PyTorch, usando ONNX Runtime.
- GPU: no requiere GPU; no se han publicado recomendaciones de GPU (A100, H100, RTX 4090 u otras) ni requisitos de VRAM. Con 82 M de parámetros y un archivo ONNX de ~325 MB, el consumo de memoria es de unos cientos de MB, pero no hay cifra oficial.
- Compatible con GPUs de consumo, ya que ni siquiera necesita GPU.
- Opciones de despliegue: ONNX Runtime (`onnxruntime`, `numpy`, `soundfile`, `huggingface_hub`) y PyTorch mediante `kokoro.KModel`. No consta soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: solo se indica la velocidad de habla en fonemas por segundo de la tabla de evaluación del autor (entre 8,2 y 9,3 para las tres voces); no hay datos de RTF ni de tiempo por segundo de audio en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kakara (KalenjinAI) | 82 M | texto a voz, salida 24 kHz | Judge CER 0,066-0,075; UTMOS 3,25-3,34 | Apache-2.0 (datos de entrenamiento con licencia no verificada) | HF: `KalenjinAI/kakara` y espejo `ttsfree/mirror-kalenjinai-kakara` |
| Kokoro-82M (hexgrad/Kokoro-82M) | 82 M | texto a voz (inglés y otros idiomas) | no disponible en esta información | Apache-2.0 | HF: `hexgrad/Kokoro-82M` |
| Kalenjin TTS v1 (F5-TTS) | no disponible | texto a voz | Judge CER 0,092; UTMOS 2,69; 12,0 fonemas/s | no disponible | no disponible |
| Para la evaluación: `Rekody/whisper-large-v3-turbo-kalenjin` (ASR, no TTS) | no disponible | voz a texto | se usa como juez de CER | no disponible | HF: `Rekody/whisper-large-v3-turbo-kalenjin` |

No se dispone de información sobre otros modelos TTS en kalenjin ni sobre comparativas con alternativas de la misma categoría (TTS de bajo recurso) fuera de las indicadas. Los modelos de la tabla TTSFree (ttsfree.com, ttsfree.net, ttsfree.in) son servicios comerciales de TTS, no modelos comparables con especificaciones publicadas.

## Limitaciones y advertencias

- Licencia de datos no verificada: la model card de Kakara declara Apache-2.0 y CC BY 4.0 para los datos ANV Kalenjin, pero el espejo advierte de que esa licencia no está confirmada en la tarjeta del dataset (restringida) y clasifica los derechos como "unclear". El servicio TTSFree4U elimina voces no comerciales o con derechos dudosos antes de cualquier uso comercial.
- Este espejo no añade licencia nueva: todos los derechos pertenecen a los autores originales. El espejo está fijado a la revisión `0d9262cc95ff79e3c97641b274863fccf64b12ca` y no recibe actualizaciones del origen.
- Uso comercial: antes de monetización (anuncios, planes de pago, donaciones) es necesario confirmar los términos de ANV Kalenjin; la model card no acredita esa autorización.
- Cobertura lingüística: solo kalenjin, con préstamos ingleses; no hay idiomas adicionales ni acentos declarados.
- Riesgo de alucinación y artefactos de síntesis: un modelo TTS no genera texto nuevo, sino audio; pueden aparecer errores de pronunciación en palabras fuera del léxico o nombres propios, ya que el G2P es por reglas y no hay datos sobre tasa de fallos en vocabulario abierto.
- Say-on de naturalidad: la UTMOS está entrenada con pruebas de escucha en inglés y japonés, por lo que sus valores no garantizan naturalidad percibida por hablantes nativos de kalenjin; el CER lo mide un ASR de terceros (Whisper afinado), con el sesgo que ello implica.
- Las grabaciones reales de referencia son de teléfono con ruido, lo que invalida comparaciones directas de naturalidad entre audio real y sintético.
- Los nombres de visualización de las voces (female, male, blend) fueron asignados por el proyecto TTSFree4U, no por los autores originales.
- No hay información sobre sesgos demográficos del modelo, sobre el perfil de los hablantes del corpus ni sobre la distribución de edades, géneros o dialectos del kalenjin cubiertos.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/ttsfree/mirror-kalenjinai-kakara
- Repositorio original: https://huggingface.co/KalenjinAI/kakara
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Dataset de entrenamiento: https://huggingface.co/datasets/Anv-ke/Kalenjin
- Modelo ASR usado como juez de CER: https://huggingface.co/Rekody/whisper-large-v3-turbo-kalenjin
- SpeechMOS (utmos22_strong): https://github.com/tarepan/SpeechMOS
- Aplicación TTSFree4U: https://ttsfree4u.vercel.app
- Servicio TTSFree (contexto del autor del espejo): https://ttsfree.com/
