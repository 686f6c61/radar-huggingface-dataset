# Suarify/kuih-tts-yeeling-cantonese-1mb-v0.1

## Resumen

Kuih TTS Yeeling Cantonese 1MB v0.1 es un modelo de síntesis de voz (text-to-speech) en cantonés (código de idioma `yue`) distribuido en formato ONNX por el usuario Suarify. Se trata de una versión comprimida del modelo original Yeeling Cantonese de 9 MB: el checkpoint ONNX ocupa 986.120 bytes, un 89,4 % menos que el original de 9.270.946 bytes. El modelo está diseñado exclusivamente para cantonés y acepta texto en caracteres chinos tradicionales o simplificados.

La versión compacta se obtuvo ajustando un predictor de duración compacto y un decodificador acústico residual de 144 canales sobre 740 prompts, con el checkpoint 600 del decodificador. La salida es audio WAV mono a 24 kHz, con control de velocidad, rango de tono y tono (en semitonos). El repositorio tiene un tamaño de 0,0 GB y no registra descargas ni likes en el momento de la consulta.

Su relevancia radica en el tamaño extremadamente reducido del modelo de voz, que permite despliegues en entornos con recursos muy limitados, siempre que se asuma la dependencia de ONNX Runtime y de las librerías de pronunciación en Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS con predictor de duración compacto y decodificador acústico residual de 144 canales) |
| Parametros totales | No disponible (el archivo ONNX de voz ocupa 986.120 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato ONNX; no se detallan cuantizaciones) |
| Idiomas soportados | Cantonés (`yue`) únicamente |
| Licencia | No disponible (la model card cita que el modelo original es CC BY 4.0) |
| Formato de pesos | ONNX (`kuih-tts-yeeling-cantonese-1mb-v0.1.onnx`) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es una adaptación comprimida del modelo Yeeling Cantonese 9 MB v0.1 de Suarify. La versión de 1 MB incorpora un predictor de duración compacto y un decodificador acústico residual de 144 canales, ajustados sobre 740 prompts. Se utilizó el checkpoint 600 del decodificador y el entrenamiento se detuvo de forma temprana tras un bloque de telemetría local.

El pipeline de entrenamiento original, según la model card, empleó audio docente de OmniVoice (`k2-fsa/OmniVoice`), un modelo de comprobación SenseVoiceSmall (FunAudioLLM), el corpus de texto `leeduckgo/cantonese-life-scenarios-corpus` (CC BY 4.0), ToJyutping para la conversión a jyutping y OpenCC para la conversión de escritura. No se especifican el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz en cantonés a partir de texto en caracteres chinos tradicionales o simplificados.
- Salida de audio en WAV mono a 24 kHz.
- Control de velocidad mediante multiplicador (`--speed`).
- Control de rango de tono mediante multiplicador (`--range`).
- Control de tono en semitonos (`--pitch`).
- Ejecución mediante ONNX Runtime en Python, con dependencias de pronunciación adicionales.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo más allá del cantonés.
- No se documentan modos de pensamiento, visión ni audio de entrada.

## Casos de uso

- Lectura de texto en cantonés en aplicaciones de accesibilidad: el modelo convierte texto en caracteres chinos a voz a 24 kHz, adecuado para lectores de pantalla en entornos con recursos limitados gracias a su tamaño de menos de 1 MB.
- Generación de avisos y locuciones para aplicaciones locales: integrable en scripts de Python con ONNX Runtime para producir mensajes de voz en cantonés en sistemas embebidos o de bajo consumo.
- Prototipado de asistentes conversacionales en cantonés: permite generar respuestas habladas en pruebas de concepto sin necesidad de GPU ni de modelos de varios GB.
- Producción de contenido educativo en cantonés: síntesis de frases de ejemplo para materiales de aprendizaje de idioma, con control de velocidad y tono para ajustar la locución.
- Pruebas de doblaje y maquetas de audio: generación rápida de pistas de voz para validar guiones antes de una grabación profesional.
- Investigación en compresión de modelos TTS: el modelo sirve como referencia reproducible de compresión (89,4 % de reducción) con validación de duración y audio finito en 60 prompts de validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta validaciones técnicas: los 60 prompts de validación produjeron audio finito y no silencioso por debajo del nivel máximo, y la diferencia media absoluta de duración en diez frases de demostración separadas fue del 3,45 %. La propia model card advierte de que estas pruebas no miden precisión tonal, inteligibilidad ni naturalidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el archivo de voz ONNX ocupa 986.120 bytes, por lo que el modelo en sí es muy pequeño, pero se requiere espacio adicional para Python, ONNX Runtime y las dependencias de pronunciación.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del modelo sugiere que puede ejecutarse en CPU, pero no se confirma en la documentación.
- Opciones de despliegue: ONNX Runtime en Python, mediante el script `synth.py` incluido en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos comparables.

## Limitaciones y advertencias

- El modelo está restringido exclusivamente al cantonés (`yue`); no se documenta soporte para otros idiomas.
- La licencia del modelo no está disponible en la información proporcionada, lo que impide confirmar las condiciones de uso comercial; la model card indica que el modelo original es CC BY 4.0.
- Las pruebas de validación no miden precisión tonal, inteligibilidad ni naturalidad, por lo que la calidad perceptiva del audio no está verificada.
- El entrenamiento se detuvo de forma temprana tras un bloque de telemetría local, lo que puede afectar a la convergencia.
- El modelo depende de Python, ONNX Runtime y librerías de pronunciación adicionales, por lo que el despliegue real requiere más espacio que el archivo de voz.
- Riesgo de alucinación y sesgos: no disponible; no se documentan.
- No se especifican limitaciones de longitud de contexto ni de entrada de texto.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-1mb-v0.1
- Modelo original Yeeling Cantonese 9 MB v0.1: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1
- Muestras de audio: `samples/Yeeling_Cantonese_1MB.wav` y `samples/Yeeling_Cantonese_AB.wav` (rutas dentro del repositorio)
- Validación: `validation.json` (dentro del repositorio)
- OmniVoice: `k2-fsa/OmniVoice`
- SenseVoiceSmall: FunAudioLLM
- Corpus de texto: `leeduckgo/cantonese-life-scenarios-corpus` (CC BY 4.0)
