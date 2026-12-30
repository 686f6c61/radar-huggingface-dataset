# Suarify/kuih-tts-yeeling-cantonese-1mb-v0.1

## Resumen

Kuih TTS Yeeling Cantonese 1MB v0.1 es un modelo text-to-speech (TTS) en formato ONNX desarrollado por Suarify, especializado exclusivamente en cantonés (yue). Deriva del modelo Yeeling Cantonese 9 MB v0.1 del mismo autor mediante un proceso de compresión agresiva: el peso del modelo ocupa 986.120 bytes, un 89,4 % menos que el original de 9.270.946 bytes.

El modelo convierte texto en chino (tradicional o simplificado) en audio WAV mono de 24 kHz, con controles de velocidad, rango y tono (en semitonos). Su relevancia radica en la extrema compacidad (menos de 1 MB de pesos), lo que permite despliegues en entornos con recursos muy limitados, y en su licencia Apache-2.0, que habilita uso comercial y no comercial.

La compresión se logró ajustando un predictor de duración compacto y un decodificador acústico residual de 144 canales sobre 740 prompts, tomando el checkpoint 600 del decodificador. Las pruebas de validación confirman que todos los 60 prompts de validación generaron audio finito y no silencioso, con una diferencia media absoluta de duración del 3,45 % en diez frases de demostración, aunque no se midieron precisión tonal, inteligibilidad ni naturalidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS ONNX con predictor de duración compacto y decodificador acústico residual de 144 canales) |
| Parametros totales | No disponible (peso del modelo: 986.120 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato ONNX) |
| Idiomas soportados | Cantonés (yue), con texto en caracteres chinos tradicionales o simplificados |
| Licencia | Apache-2.0 (con fuentes upstream bajo CC BY 4.0 y CC BY-SA 4.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una adaptación comprimida del Yeeling Cantonese 9 MB v0.1. Para la compresión se ajustaron dos componentes: un predictor de duración compacto y un decodificador acústico residual de 144 canales, entrenados sobre 740 prompts. Se utilizó el checkpoint 600 del decodificador y el entrenamiento se detuvo de forma temprana tras un bloque de telemetría local.

La pipeline de entrenamiento original empleó audio del modelo profesor `k2-fsa/the teacher model`, con SenseVoiceSmall (FunAudioLLM) como modelo de comprobación; texto del corpus Multi-purpose Cantonese life-scenarios corpus (`leeduckgo/cantonese-life-scenarios-corpus`, CC-BY-4.0), y herramientas de fonemas y conversión de Jyutping para el cantonés. No se dispone de datos sobre número de tokens de entrenamiento, composición detallada del dataset ni uso de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en cantonés a partir de texto en caracteres chinos tradicionales o simplificados.
- Control de velocidad (multiplicador), rango tonal (multiplicador) y tono (en semitonos).
- Generación de audio WAV mono a 24 kHz.
- Ejecución mediante ONNX Runtime en Python.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Síntesis de voz en dispositivos embebidos o de recursos muy limitados: el peso de 986.120 bytes permite integrar el modelo en aplicaciones con restricciones estrictas de almacenamiento, usando ONNX Runtime.
- Generación de audios de demostración o avisos en cantonés: el modelo produce WAV a 24 kHz apto para avisos pregrabados, mensajes de navegación o anuncios en aplicaciones.
- Prototipado de interfaces de voz en cantonés: los controles de velocidad, rango y tono permiten ajustar la locución en pruebas de UX antes de pasar a un modelo mayor.
- Aplicaciones de aprendizaje de idiomas: el modelo puede generar locuciones en cantonés con distintos parámetros de velocidad y tono para ejercicios de escucha.
- Contenido accesible: conversión de texto en cantonés a audio para lectores de pantalla o ayudas de accesibilidad en contextos donde el cantonés es la lengua principal.
- Evaluación técnica y benchmarking de TTS compacto: como caso de estudio de compresión (89,4 % menos de tamaño que el original) con validación de duración incluida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al ser un modelo TTS.

Sí se incluyen métricas de validación del autor:

| Metrica | Valor |
|---|---|
| Prompts de validación con audio finito y no silencioso | 60 de 60 |
| Diferencia media absoluta de duración (10 frases de demo) | 3,45 % |
| Reducción de tamaño frente al modelo original de 9.270.946 bytes | 89,4 % |
| Checkpoint del decodificador utilizado | 600 |
| Prompts usados para el ajuste | 740 |

Advertencia del autor: estas pruebas no miden precisión tonal, inteligibilidad ni naturalidad.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, dado que el peso del modelo es de 986.120 bytes (menos de 1 MB); no se dispone de cifra oficial de VRAM, pero el modelo es compatible con ejecución en CPU mediante ONNX Runtime.
- GPU recomendadas: no se documentan GPU específicas; el tamaño permite ejecución en CPU y en cualquier GPU consumer.
- Cabe en GPU consumer: sí, por el tamaño de los pesos, aunque el requisito real lo marcan el runtime de ONNX y las dependencias de pronunciación en Python.
- Opciones de despliegue: ONNX Runtime en Python (único runtime documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yeeling Cantonese 1MB v0.1 | Peso 986.120 bytes | No disponible | Validación: 60/60 prompts con audio finito; 3,45 % de diferencia de duración | Apache-2.0 | Hugging Face, público |
| Kuih TTS Yeeling Cantonese 9 MB v0.1 (original) | Peso 9.270.946 bytes | No disponible | No disponible | CC BY 4.0 (según tarjeta origen) | Hugging Face, público |
| Otros modelos TTS en cantonés | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo es exclusivamente para cantonés; no se documenta soporte de mandarín ni de otros idiomas.
- Las pruebas de validación no miden precisión tonal, inteligibilidad ni naturalidad; no hay garantía de calidad perceptual.
- El entrenamiento se detuvo de forma temprana tras un bloque de telemetría local, lo que puede afectar a la convergencia.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en producción.
- Requiere ONNX Runtime y dependencias de pronunciación en Python, que ocupan espacio adicional más allá del peso del modelo.
- Licencia Apache-2.0 para pesos y código, pero existen fuentes upstream con licencias CC BY 4.0 y CC BY-SA 4.0 (Wiktionary, léxicos de hokkien, fuentes de cantonés) que deben respetarse según el NOTICE del repositorio.
- El autor declara que el modelo y sus salidas se proporcionan "AS IS", sin garantía de ningún tipo ni responsabilidad.
- No se dispone de información sobre sesgos, alucinaciones (no aplica de forma directa en TTS, pero sí a la pronunciación) ni límites de longitud de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-1mb-v0.1
- Modelo original Yeeling Cantonese 9 MB v0.1: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Corpus de texto: https://huggingface.co/datasets/leeduckgo/cantonese-life-scenarios-corpus
- Modelo profesor: `k2-fsa/the teacher model` (referenciado en la tarjeta)
- Modelo de comprobación: SenseVoiceSmall (FunAudioLLM) (referenciado en la tarjeta)
- Muestras de audio: `samples/Yeeling_Cantonese_1MB.wav` y `samples/Yeeling_Cantonese_AB.wav` (en el repositorio del modelo)
- Validación: `validation.json` (en el repositorio del modelo)
