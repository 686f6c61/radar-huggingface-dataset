# Suarify/kuih-tts-yiklung-hokkien-1mb-v0.1

## Resumen

Kuih TTS · Yiklung Hokkien 1MB v0.1 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify que convierte texto en hanzi tradicional o simplificado en audio hablado en hokkien de Singapur y Malasia. Es una variante compacta del modelo original Yiklung Hokkien de 9 MB: el peso ONNX ocupa exactamente 986.248 bytes, aunque los diccionarios de pronunciación compartidos añaden 10,53 MB adicionales.

El modelo se ha obtenido adaptando un decodificador residual de 144 canales procedente de Kuih Yeeling 1MB, entrenando con objetivos de temporización y acústicos extraídos del modelo original Yiklung sobre 740 prompts. Su relevancia radica en ofrecer una voz hokkien funcional en un paquete de menos de 1 MB de pesos, apta para entornos con restricciones de almacenamiento o despliegue en dispositivos, y con salida de audio mono a 24 kHz.

La licencia publicada es Apache-2.0 para pesos y código de ejecución, si bien el aviso de terceros recoge términos no comerciales de componentes upstream (Paradee-Hokkien) y la naturaleza derivada del modelo profesor MERaLiON-OmniVoice-Hokkien-TTS de A*STAR.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador residual de 144 canales (TTS neuronal, adaptado de Kuih Yeeling 1MB) |
| Parametros totales | No disponible (peso ONNX de 986.248 bytes) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo text-to-speech) |
| Tipos de cuantizacion | No disponible (calibración de pesos de baja precisión aplicada; el artefacto es ONNX) |
| Idiomas soportados | Hokkien (hokkien de Malasia y de Singapur; código `nan`) |
| Licencia | Apache-2.0 (con términos upstream no comerciales declarados en avisos de terceros) |
| Formato de pesos | ONNX (`kuih-tts-yiklung-hokkien-1mb-v0.1.onnx`), sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de un decodificador residual de 144 canales tomado de Kuih Yeeling 1MB y se adapta con objetivos de temporización y acústicos generados por la voz original Yiklung Hokkien (un modelo de 9 MB del mismo autor). El entrenamiento se realizó sobre 740 prompts, y posteriormente se aplicaron calibración de pesos de baja precisión y limitación de picos (peak limiting) para reducir el tamaño y controlar la amplitud de salida.

El modelo es, por tanto, un derivado destilado del pipeline original de MERaLiON-OmniVoice-Hokkien-TTS de A*STAR. El frontend de texto incorpora el sistema Paradee-Hokkien de Sivasubramanian Ramanathan para la conversión de hanzi a pronunciación. La salida es audio mono a 24 kHz y el conjunto completo de diccionarios compartidos añade 10,53 MB. No se documenta el número de tokens ni la composición del dataset, ni se menciona RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) de hokkien de Singapur y Malasia a partir de hanzi tradicional o simplificado.
- Salida de audio mono a 24 kHz.
- Control de prosodia básico en inferencia: tono en semitonos (`--pitch`), rango y velocidad como multiplicadores (`--range`, `--speed`).
- Ejecución local mediante script Python (`synth.py`) y dependencias listadas en `requirements.txt`.
- Inferencia con ONNX Runtime; el artefacto puede integrarse en entornos que solo admitan ONNX.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Sistemas embebidos y dispositivos con almacenamiento reducido: el peso ONNX de menos de 1 MB permite empaquetar la voz hokkien junto a diccionarios de 10,53 MB en dispositivos con restricciones de espacio donde un modelo de 9 MB resultaría excesivo.
- Aplicaciones de accesibilidad para comunidades hokkien de Singapur y Malasia: lectura en voz alta de texto en hanzi tradicional o simplificado, por ejemplo avisos, menús o narrativas en hokkien.
- Narración multimedia y locuciones cortas: generación de clips de audio mono a 24 kHz para vídeos, podcasts o contenidos educativos en hokkien, con control de tono y velocidad para ajustar la locución.
- Prototipado rápido de interfaces de voz en Python: el script `synth.py` con los parámetros `--pitch`, `--range` y `--speed` permite iterar sobre la prosodia sin reentrenar.
- Asistentes y chatbots con componente de voz: como motor TTS de una cadena mayor donde la generación de texto la realice otro modelo y esta voz se invoque para la respuesta hablada.
- Investigación sobre TTS de bajo coste y destilación: sirve como referencia reproducible para estudiar adaptación y calibración de pesos de baja precisión a partir de un modelo profesor (`Yiklung 9 MB` y `MERaLiON-OmniVoice-Hokkien-TTS`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos declarados son de temporización: sobre diez frases de demostración, la diferencia media absoluta de duración respecto al modelo original es del 2,31 %, y las comprobaciones de síntesis y amplitud cubrieron 60 prompts. El propio autor advierte de que esta métrica mide solo temporización y que la precisión de pronunciación y la naturalidad requieren revisión auditiva, especialmente en tonos y finales de sílaba.

## Requisitos de hardware

- Peso del modelo: 986.248 bytes en ONNX; los diccionarios de pronunciación añaden 10,53 MB; se necesita además espacio para Python y la librería ONNX Runtime.
- VRAM: no disponible en la documentación; por el tamaño del artefacto, la ejecución cabe en CPU, sin necesidad de GPU.
- GPU recomendadas: no disponible; no se declara requisito de GPU.
- Compatibilidad con GPU de consumo: previsiblemente innecesaria dado el tamaño; no se documenta soporte explícito de CUDA.
- Despliegue: ONNX Runtime mediante `synth.py`; no se menciona vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Peso | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yiklung Hokkien 1MB v0.1 | TTS ONNX (decodificador residual 144 canales) | ~986 KB | Hokkien de Singapur y Malasia | Apache-2.0 (con avisos upstream) | Hugging Face, público |
| Kuih TTS Yiklung Hokkien 9MB v0.1 | TTS (voz original del mismo autor) | 9 MB (según el título y el README) | Hokkien de Singapur y Malasia | No disponible en la información | Hugging Face, público |
| MERaLiON OmniVoice Hokkien TTS (A*STAR) | TTS profesor de la cadena original | No disponible | Hokkien | MERaLiON Public Licence v3 | Hugging Face, público |

No se ha encontrado información adicional para completar la comparativa con otros modelos de la misma categoría.

## Limitaciones y advertencias

- La evaluación de naturalidad y pronunciación es parcial: solo se midió temporización (2,31 % de diferencia media) y el autor recomienda revisión auditiva, en especial de tonos y finales de sílaba.
- Calidad derivada de la destilación y de la calibración de pesos de baja precisión: es previsible que la fidelidad acústica sea inferior a la del modelo original de 9 MB.
- Cobertura lingüística limitada: solo hokkien de Singapur y Malasia; no se declaran otros idiomas.
- Sesgos: no se documentan sesgos conocidos, pero tampoco se ha realizado auditoría declarada.
- Riesgo de alucinación/acústica: no aplicable a generación de texto, pero la pronunciación de caracteres fuera del diccionario puede ser imprecisa.
- Licencias: aunque las etiquetas indican Apache-2.0, el aviso de terceros señala términos no comerciales de Paradee-Hokkien y el modelo es obra derivada de MERaLiON-OmniVoice-Hokkien-TTS bajo MERaLiON Public Licence v3; el uso comercial debe revisarse en `LICENSE` y `NOTICE` del repositorio `suarify/kuih-tts`.
- El modelo se suministra "AS IS", sin garantías, y los creadores no asumen responsabilidad por reclamaciones derivadas de su uso.
- Repositorio en estado muy reciente (creado el 23 de diciembre de 2026, actualizado el 28 de diciembre de 2026) con 0 descargas y 0 likes: falta validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-v0.1
- Voz original Yiklung Hokkien 9MB: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-9mb-v0.1
- Modelo profesor MERaLiON-OmniVoice-Hokkien-TTS: https://huggingface.co/MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS
- Licencia MERaLiON Public Licence v3: https://huggingface.co/MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS/resolve/main/MERaLiON-Public-Licence-v3.pdf
- Repositorio GitHub suarify/kuih-tts: https://github.com/suarify/kuih-tts
