# Suarify/kuih-tts-yeelian-hokkien-1mb-v0.1

## Resumen

Kuih TTS · Yeelian Hokkien 1MB v0.1 es un modelo de síntesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify, orientado a la variante hokkien de Singapur y Malasia. El modelo convierte texto en hanzi tradicional o simplificado en audio mono de 24 kHz, y su peso principal ocupa 986.120 bytes (menos de 1 MB), lo que lo convierte en una propuesta de despliegue muy ligero.

Se trata de una adaptación de un decodificador residual de 144 canales derivado de Kuih Yeeling 1MB, entrenado con objetivos de temporización y acústicos extraídos de la voz original Yeelian Hokkien 9MB sobre 740 prompts. El modelo se publica bajo licencia Apache-2.0 y es de acceso público sin necesidad de token de Hugging Face.

Su relevancia radica en la combinación de tamaño mínimo y soporte de una lengua regional de bajos recursos (hokkien de Singapur y Malasia) con un pipeline ONNX ejecutable localmente, aunque la propia model card advierte que la calidad de pronunciación y naturalidad requiere revisión auditiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador residual de 144 canales (adaptado de Kuih Yeeling 1MB), formato ONNX |
| Parametros totales | No disponible (peso del archivo ONNX: 986.120 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-speech) |
| Tipos de cuantizacion | Calibracion de pesos de baja precision (low-bit weight calibration) |
| Idiomas soportados | Hokkien de Singapur y Malasia (etiqueta de idioma: nan) |
| Licencia | Apache-2.0 (con terminos upstream no comerciales en la libreria frontend Paradee-Hokkien) |
| Formato de pesos | ONNX (`kuih-tts-yeelian-hokkien-1mb-v0.1.onnx`) |

## Arquitectura y entrenamiento

El modelo adapta un decodificador residual de 144 canales procedente de Kuih Yeeling 1MB. El entrenamiento utilizo objetivos de temporización y acústicos extraídos de la voz original Yeelian Hokkien 9MB sobre un conjunto de 740 prompts. Posteriormente se aplico calibracion de pesos de baja precision y limitacion de picos (peak limiting).

El texto de entrada se procesa mediante un frontend que incluye el componente Paradee-Hokkien de Sivasubramanian Ramanathan, junto con diccionarios de pronunciacion compartidos que anaden 10,53 MB. La salida es audio mono a 24 kHz. Las comprobaciones de sintesis y amplitud cubrieron 60 prompts; en diez frases de demostracion, la diferencia media absoluta de duracion respecto al modelo original fue del 2,87%, metrica que mide solo la temporizacion y no la precision de pronunciacion ni la naturalidad.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de hanzi tradicional o simplificado.
- Soporte de las variantes de hokkien de Singapur y Malasia.
- Generacion de audio mono a 24 kHz.
- Control de prosodia mediante parametros de pitch (en semitonos), range y speed (multiplicadores).
- Ejecucion local mediante ONNX con script de sintesis (`synth.py`).
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Síntesis de voz para aplicaciones de accesibilidad en hokkien: el modelo permite leer texto en hanzi en voz alta para usuarios de Singapur y Malasia dentro de una aplicacion movil o de escritorio, con un peso inferior a 1 MB que facilita la distribucion integrada.
- Asistentes de voz en dispositivos con recursos limitados: al ocupar 986.120 bytes el archivo ONNX principal, puede desplegarse en entornos embebidos o moviles donde un modelo TTS convencional no cabria.
- Contenido educativo para aprendizaje de hokkien: la generacion de audio a partir de hanzi tradicional o simplificado permite crear material de practica auditiva y pronunciacion.
- Doblaje o locucion de bajo coste: el control de pitch, range y speed permite ajustar la locucion de frases concretas para demos, anuncios o audios internos.
- Prototipado de interfaces conversacionales multilingues: integrable en pipelines ONNX junto a modulos de reconocimiento de voz para probar flujos de conversacion en hokkien.
- Generacion de muestras de audio para investigacion linguistica: la model card incluye archivos de comparacion A/B y diez muestras compactas que sirven como referencia para evaluar la temporizacion frente al modelo original de 9 MB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la diferencia media absoluta de duracion del 2,87% frente a la voz original en diez frases de demostracion, que mide temporizacion y no calidad percibida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el archivo ONNX principal ocupa 986.120 bytes y los diccionarios compartidos 10,53 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponibles ni documentadas; el formato ONNX permite ejecucion en CPU y en GPU compatibles con ONNX Runtime.
- Compatibilidad con GPU de consumo: previsiblemente si en cualquier GPU de consumo actual gracias al tamano del modelo, aunque no hay datos oficiales.
- Opciones de despliegue: ONNX Runtime mediante el script `synth.py` incluido en el repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yeelian Hokkien 1MB v0.1 | 986.120 bytes (ONNX) + 10,53 MB diccionarios | Hokkien de Singapur y Malasia | ONNX | Apache-2.0 (con terminos upstream no comerciales en frontend) | Publico en Hugging Face |
| Kuih TTS Yeelian Hokkien 9MB v0.1 | 9 MB (segun model card) | Hokkien de Singapur y Malasia | No disponible | No disponible en la informacion | Publico en Hugging Face |
| MERaLiON-OmniVoice-Hokkien-TTS | No disponible | Hokkien | No disponible | No disponible en la informacion | Publico en Hugging Face (A*STAR I2R) |

## Limitaciones y advertencias

- La model card indica explicitamente que la precision de pronunciacion y la naturalidad requieren revision auditiva, especialmente en tonos y finales de silaba.
- La metrica reportada (2,87% de diferencia de duracion) mide solo temporizacion, no calidad acustica ni inteligibilidad.
- Sesgos conocidos: no documentados.
- Riesgo de alucinacion: no documentado; al ser un modelo TTS, el riesgo se traduce en errores de pronunciacion o entonacion no verificados.
- Cobertura linguistica limitada al hokkien de Singapur y Malasia; el campo de idioma aparece como `nan`.
- Restricciones de licencia: aunque los pesos y el codigo de ejecucion son Apache-2.0, la model card advierte de terminos upstream no comerciales en el frontend Paradee-Hokkien y de licencias como CC BY-SA 4.0 (Wiktionary, lexicos de hokkien) o CC BY 4.0 (fuentes de cantonés), que deben revisarse antes de uso comercial.
- El repositorio figura con tamano de 0.0 GB en Hugging Face, dato que no coincide con el peso del archivo ONNX descrito en la model card.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-1mb-v0.1
- Voz original Kuih TTS Yeelian Hokkien 9MB: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-9mb-v0.1
- MERaLiON-OmniVoice-Hokkien-TTS: https://huggingface.co/MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Avisos de terceros del frontend: frontend/vendor/paradee_hokkien/NOTICE
- Licencia del frontend: frontend/vendor/paradee_hokkien/LICENSE
