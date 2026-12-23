# Suarify/kuih-tts-yeelian-hokkien-1mb-v0.1

## Resumen

Kuih TTS Yeelian Hokkien 1MB v0.1 es un modelo de síntesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify, orientado específicamente al hokkien de Malasia y Singapur. El modelo recibe texto en hanzi tradicional o simplificado y genera audio mono a 24 kHz. Su rasgo más distintivo es el tamaño extremadamente reducido del peso de la voz: 986.120 bytes (aproximadamente 1 MB), lo que lo hace apto para despliegues con restricciones severas de almacenamiento y memoria.

La arquitectura se basa en un decodificador residual de 144 canales adaptado a partir de Kuih Yeeling 1MB, entrenado con objetivos de temporización y acústicos derivados de la voz original Yeelian Hokkien 9MB sobre 740 prompts. El repositorio incluye además un frontend con diccionarios de pronunciación compartidos (10,53 MB adicionales) y scripts de síntesis en Python.

Es relevante porque demuestra que es posible comprimir una voz TTS de 9 MB a menos de 1 MB manteniendo una diferencia media absoluta de duración del 2,87 % en diez frases de demostración, lo que abre la puerta a TTS de bajo recurso en dispositivos embebidos o aplicaciones móviles para una lengua de bajos recursos como el hokkien.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador residual de 144 canales (adaptado de Kuih Yeeling 1MB) |
| Parametros totales | No disponible (peso ONNX de 986.120 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Calibración de pesos de baja precisión (low-bit weight calibration) aplicada tras el entrenamiento |
| Idiomas soportados | Hokkien de Malasia y Singapur (código `nan`) |
| Licencia | No disponible (el frontend incluye términos no comerciales de terceros) |
| Formato de pesos | ONNX (`kuih-tts-yeelian-hokkien-1mb-v0.1.onnx`) |

## Arquitectura y entrenamiento

El modelo emplea un decodificador residual de 144 canales adaptado de Kuih Yeeling 1MB. El entrenamiento partió de objetivos de temporización y acústicos extraídos de la voz original Yeelian Hokkien 9MB sobre 740 prompts. Posteriormente se aplicó calibración de pesos de baja precisión y limitación de picos (peak limiting) para reducir el tamaño del peso a 986.120 bytes sin degradar excesivamente la señal.

Las comprobaciones de síntesis y amplitud cubrieron 60 prompts. En diez frases de demostración, la diferencia media absoluta de duración respecto a la voz original fue del 2,87 %, una métrica que mide únicamente temporización y no precisión de pronunciación ni naturalidad. El pipeline original de la voz de referencia utilizó MERaLiON-OmniVoice-Hokkien-TTS de MERaLiON (A*STAR I2R), y el frontend incorpora Paradee-Hokkien de Sivasubramanian Ramanathan.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de hanzi tradicional o simplificado.
- Salida de audio mono a 24 kHz.
- Soporte de hokkien de Malasia y Singapur.
- Control de prosodia mediante parámetros de pitch (en semitonos), range (multiplicador) y speed (multiplicador).
- Ejecución local mediante ONNX y un script Python (`synth.py`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura de textos en hokkien en aplicaciones móviles: el peso de 986 KB permite empaquetar la voz dentro de una app sin inflar el tamaño del binario, útil para comunidades hokkien-parlantes de Malasia y Singapur.
- Dispositivos embebidos con almacenamiento limitado: el modelo cabe en microcontroladores o placas con pocos megabytes de flash, generando audio a 24 kHz para avisos, menús o narración.
- Accesibilidad para personas con discapacidad visual: conversión de texto en hanzi a voz en hokkien para lectores de pantalla en dispositivos de bajo coste.
- Aprendizaje de idiomas: reproducción de frases en hokkien con control de velocidad y tono para practicar pronunciación y entonación.
- Sistemas de megafonía o kioscos: generación de anuncios pregrabados dinámicamente en hokkien sin depender de servicios en la nube.
- Prototipado de investigación en TTS de bajos recursos: base compacta para experimentar con calibración de pesos, cuantización y adaptación a otras variantes del hokkien.
- Integración en pipelines offline: al ser ONNX y ejecutarse localmente con Python, puede incorporarse a flujos sin conexión donde no se permite enviar texto a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo reportado es la diferencia media absoluta de duración del 2,87 % en diez frases de demostración respecto a la voz original de 9 MB, que mide temporización y no calidad perceptual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el peso de la voz ocupa 986.120 bytes y los diccionarios de pronunciación 10,53 MB, por lo que el consumo de memoria es muy bajo.
- GPU recomendadas: no se especifican; el modelo está en formato ONNX y puede ejecutarse en CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU; no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime mediante el script `synth.py` incluido en el repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yeelian Hokkien 1MB v0.1 | Peso ONNX de 986.120 bytes | No disponible | Diferencia de duración del 2,87 % frente a la voz de 9 MB | No disponible | Hugging Face (Suarify) |
| Kuih TTS Yeelian Hokkien 9MB v0.1 | Voz de 9 MB | No disponible | Voz original de referencia | No disponible | Hugging Face (Suarify) |
| MERaLiON-OmniVoice-Hokkien-TTS | No disponible | No disponible | Usado en el pipeline de la voz original | No disponible | Hugging Face (MERaLiON) |
| Paradee-Hokkien (frontend) | No disponible | No disponible | Componente de pronunciación del frontend | Términos no comerciales en upstream | Incluido en el repositorio |

## Limitaciones y advertencias

- La precisión de pronunciación y la naturalidad no han sido evaluadas formalmente; el autor indica que requieren revisión auditiva, especialmente en tonos y finales de sílaba.
- La licencia del modelo no está disponible, lo que impide confirmar si se permite uso comercial.
- El frontend incorpora Paradee-Hokkien con términos no comerciales en upstream, lo que puede restringir el uso comercial del conjunto.
- El alcance lingüístico se limita al hokkien de Malasia y Singapur; no se documenta soporte para otras variedades ni para otros idiomas.
- No se documentan mecanismos de mitigación de sesgos ni evaluación de alucinaciones (en TTS, errores de pronunciación o entonación).
- El tamaño del repositorio aparece como 0.0 GB en los metadatos, aunque la model card describe archivos de audio de muestra y diccionarios; conviene verificar el contenido real antes de desplegar.
- No se especifican requisitos de versión de ONNX Runtime ni de Python más allá de `requirements.txt`.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-1mb-v0.1
- Voz original de referencia: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-9mb-v0.1
- MERaLiON-OmniVoice-Hokkien-TTS: https://huggingface.co/MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS
- Muestras de audio y validación: `samples/Yeelian_AB.wav`, `samples/Yeelian_1MB.wav`, `validation.json` (dentro del repositorio)
- Avisos y licencia del frontend: `frontend/vendor/paradee_hokkien/NOTICE` y `frontend/vendor/paradee_hokkien/LICENSE` (dentro del repositorio)
