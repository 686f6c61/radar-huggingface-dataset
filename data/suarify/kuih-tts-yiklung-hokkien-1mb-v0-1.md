# Suarify/kuih-tts-yiklung-hokkien-1mb-v0.1

## Resumen

Kuih TTS · Yiklung Hokkien 1MB v0.1 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify que convierte texto en hanzi tradicional o simplificado en audio mono de 24 kHz con acento hokkien de Singapur y Malasia. Se distribuye como un único fichero ONNX de 986.248 bytes (aproximadamente 1 MB), lo que lo convierte en una alternativa extremadamente compacta frente a la voz original de 9 MB de la que deriva.

El modelo se obtiene adaptando un decodificador residual de 144 canales procedente de Kuih Yeeling 1MB, utilizando objetivos de temporización y acústicos extraídos de la voz original Yiklung sobre 740 prompts, seguido de calibración de pesos de baja precisión y limitación de picos. Su relevancia actual radica en que permite ejecutar TTS de hokkien en entornos con recursos muy limitados (dispositivos embebidos, navegador, móvil) manteniendo una fidelidad de temporización cercana a la voz original.

El repositorio incluye el frontend de pronunciación (diccionarios compartidos de 10,53 MB) y scripts de síntesis en Python, aunque las dependencias de ejecución requieren almacenamiento adicional. No se ha publicado información sobre licencia del modelo ni sobre benchmarks formales de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador residual de 144 canales (adaptado de Kuih Yeeling 1MB) |
| Parametros totales | no disponible (peso ONNX de 986.248 bytes) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | Pesos de baja precisión calibrados (low-bit weight calibration); no se detallan los formatos exactos |
| Idiomas soportados | Hokkien de Singapur y Malasia (código ISO `nan`) |
| Licencia | no disponible para el modelo; el frontend Paradee-Hokkien incluye términos upstream no comerciales |
| Formato de pesos | ONNX (fichero `kuih-tts-yiklung-hokkien-1mb-v0.1.onnx`) |

## Arquitectura y entrenamiento

El modelo emplea un decodificador residual de 144 canales adaptado a partir de Kuih Yeeling 1MB. La adaptación se realizó usando objetivos de temporización y acústicos derivados de la voz original Yiklung (9 MB) sobre un conjunto de 740 prompts. Posteriormente se aplicó calibración de pesos de baja precisión y limitación de picos (peak limiting) para reducir el tamaño del fichero ONNX hasta los 986.248 bytes sin degradar gravemente la temporización.

La entrada es texto en hanzi tradicional o simplificado y la salida es audio mono a 24 kHz. El pipeline completo incluye un frontend de pronunciación basado en Paradee-Hokkien (de Sivasubramanian Ramanathan) que aporta los diccionarios compartidos de 10,53 MB. En la validación de síntesis y amplitud sobre 60 prompts, la diferencia media absoluta de duración frente a la voz original en diez frases de demostración fue del 2,31 %, una métrica que mide únicamente temporización y no precisión de pronunciación ni naturalidad.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en hanzi tradicional o simplificado.
- Salida de audio mono a 24 kHz.
- Soporte de hokkien de Singapur y Malasia (código `nan`).
- Control de prosodia básico mediante parámetros de pitch (en semitonos), range y speed (multiplicadores).
- Ejecución local mediante ONNX Runtime con un script Python (`synth.py`).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modos de razonamiento.

## Casos de uso

- Síntesis de voz en dispositivos embebidos: con un peso ONNX de menos de 1 MB, el modelo puede integrarse en microcontroladores, Raspberry Pi o dispositivos IoT que necesiten generar avisos hablados en hokkien sin conexión a la nube.
- Aplicaciones móviles offline: el tamaño reducido permite empaquetar la voz dentro de una app Android o iOS para lectura de mensajes, notificaciones o accesibilidad en comunidades hokkien-parlantes de Singapur y Malasia.
- Audiolibros y contenido educativo en hokkien: generación por lotes de narraciones a partir de textos en hanzi tradicional o simplificado, con control de velocidad y tono para adaptar el ritmo al material didáctico.
- Atención al cliente y avisos automatizados: locuciones pregrabadas dinámicamente para menús telefónicos o anuncios en comercios dirigidos a hablantes de hokkien, donde la latencia y el coste de cómputo son críticos.
- Doblaje y localización de contenido corto: generación de voces para vídeos, podcasts o anuncios en hokkien malasio y singapurense a partir de guiones en hanzi.
- Investigación en TTS de lenguas de bajos recursos: el modelo sirve como referencia reproducible para estudiar compresión extrema de voces neuronales y su impacto en la temporización y la inteligibilidad.
- Integración en navegador mediante ONNX Web: al ser un fichero ONNX pequeño, puede ejecutarse en el cliente con WebAssembly/WebGPU para aplicaciones web de lectura en voz alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas internas de validación:

| Metrica | Valor | Notas |
|---|---|---|
| Diferencia media absoluta de duración (10 frases de demo) | 2,31 % | Mide solo temporización frente a la voz original de 9 MB |
| Prompts de entrenamiento | 740 | Adaptación desde la voz original Yiklung |
| Prompts de validación de síntesis y amplitud | 60 | Comprobaciones internas del autor |
| Tamano del fichero ONNX | 986.248 bytes | Voz compacta |
| Tamano de diccionarios compartidos | 10,53 MB | Frontend de pronunciación |

No hay datos de MMLU, HumanEval, GSM8K ni métricas perceptuales (MOS, WER) publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el peso ONNX ocupa menos de 1 MB y el frontend de pronunciación añade 10,53 MB en disco.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (GTX, RTX) o acelerador ONNX Runtime (CUDA, DirectML, CoreML) acelera la síntesis.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU dedicada, incluidos Raspberry Pi y móviles.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java, JavaScript/Web), integración en apps móviles vía ONNX Runtime Mobile y en navegador mediante ONNX Web.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor no publica mediciones de tiempo real ni de factor de tiempo real (RTF).

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yiklung Hokkien 1MB v0.1 | ONNX de 986.248 bytes + 10,53 MB de diccionarios | Texto en hanzi (tradicional o simplificado) | Hokkien de Singapur y Malasia (`nan`) | no disponible (frontend con términos no comerciales) | Hugging Face (Suarify) |
| Kuih TTS Yiklung Hokkien 9MB v0.1 | Voz original de 9 MB | Texto en hanzi | Hokkien de Singapur y Malasia | no disponible | Hugging Face (Suarify) |
| MERaLiON-OmniVoice-Hokkien-TTS | no disponible | Texto | Hokkien | no disponible | Hugging Face (MERaLiON, A*STAR I2R) |
| Kuih Yeeling 1MB | Decodificador residual de 144 canales | Texto | no disponible | no disponible | Hugging Face (Suarify) |

La ventaja principal del modelo frente a la voz original de 9 MB es el tamaño (reducción de aproximadamente 9x) con una diferencia de temporización del 2,31 % en las frases de demostración. Frente a MERaLiON-OmniVoice-Hokkien-TTS, del que deriva el pipeline original, el modelo de Suarify es mucho más compacto pero no se han publicado comparativas de calidad perceptual.

## Limitaciones y advertencias

- La métrica de validación del 2,31 % mide solo temporización; la precisión de pronunciación y la naturalidad requieren revisión auditiva, especialmente en tonos y finales de sílaba.
- No se ha publicado la licencia del modelo; el frontend Paradee-Hokkien incluye términos upstream no comerciales, lo que puede restringir el uso comercial del pipeline completo.
- El modelo solo cubre hokkien de Singapur y Malasia (`nan`); no está entrenado para otros dialectos min ni para mandarín.
- Riesgo de alucinación acústica y errores de pronunciación en hanzi poco frecuentes o polifónicos, dado el conjunto de adaptación de 740 prompts.
- No se han publicado benchmarks perceptuales (MOS, WER) ni comparativas formales con otras voces hokkien.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de 0.0 GB en la ficha de Hugging Face, lo que sugiere que los artefactos pueden no estar completamente subidos o que la métrica no refleja el contenido real.
- Las dependencias de Python y del runtime ONNX requieren almacenamiento adicional más allá del peso del modelo.
- El campo de idioma aparece como `nan`, que corresponde al código ISO del min nan (hokkien), no a un valor NaN; conviene tenerlo en cuenta al filtrar por idioma en pipelines.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-v0.1
- Voz original Yiklung 9MB: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-9mb-v0.1
- MERaLiON-OmniVoice-Hokkien-TTS (A*STAR I2R): https://huggingface.co/MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS
- Aviso de terceros del frontend Paradee-Hokkien: `frontend/vendor/paradee_hokkien/NOTICE` (dentro del repositorio)
- Licencia del frontend Paradee-Hokkien: `frontend/vendor/paradee_hokkien/LICENSE` (dentro del repositorio)
- Muestras de audio: `samples/Yiklung_AB.wav` y `samples/Yiklung_1MB.wav` (dentro del repositorio)
- Fichero de validación: `validation.json` (dentro del repositorio)
