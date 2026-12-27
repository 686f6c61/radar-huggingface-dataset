# Suarify/kuih-tts-yiklung-hokkien-1mb-v0.1

## Resumen
Kuih TTS Yiklung Hokkien 1MB v0.1 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify que convierte texto en hanzi tradicional o simplificado en audio mono a 24 kHz con voz en hokkien de Singapur y Malasia. Se trata de una versión compacta de la voz Yiklung original (9 MB), reducida a un archivo ONNX de 986.248 bytes mediante calibración de pesos de baja precisión y limitación de picos. La iniciativa es relevante porque demuestra que es posible comprimir una voz TTS hasta menos de 1 MB manteniendo la temporada temporal con una diferencia media absoluta de duración del 2,31 % frente al modelo original en diez frases de demostración. La arquitectura se describe como un decodificador residual de 144 canales adaptado de Kuih Yeeling 1MB, y el modelo se distribuye bajo licencia Apache-2.0 con pesos en formato ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador residual de 144 canales (adaptado de Kuih Yeeling 1MB) |
| Parametros totales | No disponible (el archivo ONNX pesa 986.248 bytes) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo TTS; no se especifica ventana de texto de entrada) |
| Tipos de cuantizacion | Calibracion de pesos de baja precision (el autor no detalla el esquema exacto) |
| Idiomas soportados | Hokkien de Singapur y Malasia (hanzi tradicional y simplificado) |
| Licencia | Apache-2.0 (con terminos no comerciales de terceros en el frontend Paradee-Hokkien) |
| Formato de pesos | ONNX (archivo `kuih-tts-yiklung-hokkien-1mb-v0.1.onnx`) |

## Arquitectura y entrenamiento
El modelo emplea un decodificador residual de 144 canales adaptado a partir de Kuih Yeeling 1MB. Para el entrenamiento se tomaron objetivos temporales y acústicos de la voz Yiklung original (9 MB) sobre 740 prompts, tras lo cual se aplicó una calibración de pesos de baja precisión y limitación de picos para reducir el tamaño del modelo hasta menos de 1 MB. El autor no especifica el número total de tokens de entrenamiento ni detalles sobre la composición del dataset más allá de los 740 prompts mencionados.

La verificación se realizó sobre 60 prompts de síntesis y control de amplitud. En diez frases de demostración, la diferencia media absoluta de duración frente al modelo original fue del 2,31 %, una métrica que mide únicamente la temporada y no la precisión de pronunciación ni la naturalidad. El pipeline original en el que se basa esta voz utiliza MERaLiON-OmniVoice-Hokkien-TTS, y el frontend incorpora Paradee-Hokkien de Sivasubramanian Ramanathan.

## Capacidades
- Síntesis de voz (text-to-speech) en hokkien de Singapur y Malasia a partir de hanzi tradicional o simplificado.
- Salida de audio mono a 24 kHz.
- Control de prosodia en tiempo de síntesis: tono en semitonos (`--pitch`), rango (`--range`) y velocidad (`--speed`) como multiplicadores.
- Ejecución local mediante script Python (`synth.py`) y dependencias declaradas en `requirements.txt`.
- Inferencia a través de un archivo ONNX de 986.248 bytes, con diccionarios de pronunciación compartidos de 10,53 MB.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso
- Audiolibros y narración en hokkien: el modelo convierte texto en hanzi a audio de 24 kHz, lo que permite generar narraciones locales para comunidades de Singapur y Malasia sin depender de servicios en la nube.
- Aplicaciones de aprendizaje de idioma: con control de velocidad y tono, se pueden producir repeticiones de frases en hokkien para material didáctico accesible.
- Sistemas de megafonía y avisos en comercios: el pequeño tamaño del archivo ONNX (menos de 1 MB) facilita el despliegue en dispositivos con almacenamiento limitado.
- Integración en asistentes de voz locales: al ejecutarse mediante ONNX y Python, puede incorporarse en pipelines de voz sin conexión para responder en hokkien.
- Preservación lingüística: la síntesis de hanzi a voz ayuda a documentar y difundir variantes de hokkien con menos hablantes.
- Prototipado de interfaces de voz para investigación: los pesos compactos y la licencia Apache-2.0 permiten experimentar con prosodia (pitch, range, speed) en entornos de desarrollo.
- Generación de muestras de audio para validación cualitativa: el repositorio incluye archivos de comparación A/B y diez muestras compactas, útiles para revisar la calidad antes de integrar el modelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

El autor únicamente reporta una métrica de temporada: en diez frases de demostración, la diferencia media absoluta de duración frente al modelo original Yiklung de 9 MB fue del 2,31 %. Las comprobaciones de síntesis y amplitud cubrieron 60 prompts. Esta métrica mide solo la temporada; la precisión de pronunciación y la naturalidad, especialmente en tonos y finales de sílaba, requieren revisión auditiva.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El archivo ONNX pesa 986.248 bytes y los diccionarios de pronunciación 10,53 MB, pero no se especifican requisitos de memoria en tiempo de ejecución.
- GPU recomendadas: no disponible. Al ser un modelo ONNX de menos de 1 MB, es probable que funcione en CPU, aunque el autor no confirma esta opción ni recomienda GPU concretas.
- ¿Cabe en GPU de consumo? No disponible; por el tamaño del archivo es esperable que sí, pero no hay datos oficiales.
- Opciones de despliegue: ejecución local con Python y ONNX según el repositorio (`python -m pip install -r requirements.txt` y `python synth.py ...`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del artefacto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yiklung Hokkien 1MB v0.1 | TTS ONNX | 986.248 bytes (pesos) + 10,53 MB diccionarios | Hokkien (Singapur y Malasia) | Apache-2.0 (con términos de terceros en frontend) | Hugging Face, abierto sin login |
| Kuih TTS Yiklung Hokkien 9MB v0.1 | TTS ONNX | 9 MB (voz original) | Hokkien (Singapur y Malasia) | No especificada en la información disponible | Hugging Face |
| Kuih Yeeling 1MB | TTS ONNX | ~1 MB | No especificado en la información disponible | No especificada en la información disponible | No disponible |
| MERaLiON-OmniVoice-Hokkien-TTS | TTS (pipeline original) | No disponible | Hokkien | No especificada en la información disponible | Hugging Face |

## Limitaciones y advertencias
- La evaluación de calidad se limita a temporada (2,31 % de diferencia de duración en diez frases); la precisión de pronunciación y la naturalidad, en particular los tonos y los finales de sílaba, no están validadas y requieren revisión auditiva.
- No se documentan sesgos conocidos, pero el modelo se limita a una única voz (Yiklung) y a variedades de hokkien de Singapur y Malasia, por lo que no cubre otros dialectos del hokkien.
- Riesgo de alucinación en TTS: el autor no reporta análisis de errores de pronunciación o generación de audio fuera de texto; el repositorio solo incluye comprobaciones de síntesis y amplitud sobre 60 prompts.
- Licencia: los pesos y el código de ejecución son Apache-2.0, pero el frontend Paradee-Hokkien y fuentes de terceros (por ejemplo, Wiktionary con CC BY-SA 4.0 y fuentes de cantonés con CC BY 4.0) imponen términos adicionales, algunos no comerciales, según las notas del autor. Es necesario revisar `LICENSE` y `NOTICE` antes de un uso comercial.
- Repositorio con tamaño 0.0 GB y cero descargas en el momento de la consulta; el modelo es muy reciente (creado el 23 de diciembre de 2026) y no cuenta con validación externa.
- No se especifican requisitos de hardware ni latencia, y el autor no indica soporte para GPU ni para frameworks de servicio estándar como vLLM u Ollama.

## Enlaces
- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-v0.1
- Voz original Yiklung 9 MB: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-9mb-v0.1
- MERaLiON-OmniVoice-Hokkien-TTS: https://huggingface.co/MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS
- Repositorio GitHub suarify/kuih-tts: https://github.com/suarify/kuih-tts
