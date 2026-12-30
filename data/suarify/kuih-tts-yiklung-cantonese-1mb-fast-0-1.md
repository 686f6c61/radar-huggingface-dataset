# Suarify/kuih-tts-yiklung-cantonese-1mb-fast-0.1

## Resumen

Yiklung · Cantonese · Kuih TTS 1MB Fast 0.1 es un modelo de síntesis de voz (text-to-speech) en formato ONNX de 987.449 bytes, desarrollado por Suarify, especializado exclusivamente en cantonés (yue) con entrada en chino tradicional o simplificado. Su nombre refleja el objetivo: un generador de voz compacto de aproximadamente 1 MB que produce audio mono a 24 kHz, pensado para entornos donde el tamaño del modelo es crítico.

El modelo deriva de la base "Yiklung Cantonese 1 MB v0.1" (paso de decodificador 1.200), adaptada a su vez del modelo fuente de 9 MB del mismo autor. La variante Fast 0.1 mantiene los pesos del hablante y sustituye el banco armónico explícito por una suma de forma cerrada, además de precalcular la normalización de solapamiento y simplificar la interpolación del limitador. Es relevante porque demuestra que es posible generar voz neural en cantonés con menos de 1 MB de pesos, lo que abre la puerta a despliegues en dispositivos con memoria muy limitada.

El repositorio no incluye el runtime ni los recursos de pronunciación, que requieren almacenamiento adicional. El modelo está liberado bajo licencia Apache-2.0 y es de acceso público sin necesidad de token ni login.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (grafo ONNX de TTS neuronal; el autor indica que sustituye un banco armonico explicito por una suma de forma cerrada) |
| Parametros totales | No disponible (peso del archivo ONNX: 987.449 bytes; no se declara el numero de parametros) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (es un modelo TTS, no de contexto en tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Cantonés (yue), con entrada en chino tradicional o simplificado |
| Licencia | Apache-2.0 (con excepciones de licencias upstream: CC BY 4.0 para fuentes cantonés, CC BY-SA 4.0 para Wiktionary o lexicos hokkien) |
| Formato de pesos | ONNX (un unico archivo `kuih-tts-yiklung-cantonese-1mb-fast-0.1.onnx`) |

## Arquitectura y entrenamiento

El modelo se presenta como un grafo ONNX de síntesis de voz derivado del modelo compacto Yiklung Cantonese 1 MB v0.1 (paso de decodificador 1.200), que a su vez procede del modelo de 9 MB del mismo autor. La innovación principal de la versión Fast 0.1 reside en la optimización del grafo: conserva los pesos del hablante, reemplaza el banco armónico explícito por una suma de forma cerrada, precalcula la normalización de solapamiento y simplifica la interpolación del limitador. El número de versión de la variante Fast es independiente de la versión de entrenamiento. El modelo sintetiza audio mono a 24 kHz.

En cuanto a los datos de entrenamiento, el audio del modelo profesor proviene de `k2-fsa` y se utilizó SenseVoiceSmall (FunAudioLLM) como modelo de comprobación. El texto de entrenamiento proviene del corpus Multi-purpose Cantonese life-scenarios (`leeduckgo/cantonese-life-scenarios-corpus`, CC-BY-4.0) y se emplearon herramientas de fonemas en jyutping (Cantonese phoneme tools) junto con herramientas de conversión entre tradiciones de escritura. No se especifica el número de tokens, la composición detallada del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de voz en cantonés (yue) a partir de texto en chino tradicional o simplificado.
- Salida de audio mono a 24 kHz en formato de archivo WAV.
- Control de prosodia mediante parámetros expuestos en la CLI: `--pitch` en semitonos, `--range` para escalar el movimiento tonal y `--speed` para variar la velocidad de lectura.
- Ejecución local mediante un script de Python (`synth.py`) con dependencias en `requirements.txt`.
- Incluye muestras de audio de validación: `samples/preview.wav` y `samples/comparison.wav` (cuatro pares de comparación entre el modelo compacto y la variante Fast), con transcripciones y hashes en `validation.json`.
- No se declaran capacidades adicionales: no hay tool calling, agentes, multilingüismo más allá del cantonés, ni modos de razonamiento o think.

## Casos de uso

- Aplicaciones móviles o embebidas con restricciones de disco y memoria: con 987.449 bytes, el modelo entra en dispositivos donde un TTS convencional de decenas o cientos de MB no cabe; se invocaría vía runtime ONNX embebido en la app.
- Asistentes de voz para usuarios de cantonés: conversión de frases en chino tradicional o simplificado a audio en tres variantes locales (粤语), útil en escenarios de lectura de texto o interacción hablada.
- Lectura de menús, documentos o notificaciones en cantonés: el soporte de pitch, range y speed permite ajustar la locución a la longitud y urgencia del mensaje.
- Sistemas de anuncios automáticos en transporte, comercio o servicios públicos en regiones de habla cantonesa, generando avisos a partir de plantillas de texto.
- Preprocesado o aumento de datos para proyectos de ASR en cantonés: al generar audio sintético controlado (con variaciones de pitch y velocidad), se puede complementar corpus de entrenamiento escasos en este idioma.
- Prototipado y demos educativas de síntesis de voz neuroral en entornos sin GPU ni acceso a modelos pesados, aprovechando que el repo es descargable sin login y ejecutable desde Python.
- Validación de pipelines de audio en CI: las comprobaciones de 60 síntesis descritas en la model card (salida finita, no silenciosa y por debajo de la escala máxima) sirven como base para tests de regresión de un runtime ONNX en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única validación reportada por el autor consiste en 60 comprobaciones de síntesis que produjeron salida finita, no silenciosa y por debajo del nivel máximo, con longitudes de demostración coincidentes con el modelo fuente compacto. El propio autor advierte que estas comprobaciones no establecen precisión de pronunciación, equivalencia perceptiva ni velocidad específica por dispositivo.

## Requisitos de hardware

- El archivo de pesos ONNX ocupa 987.449 bytes; el runtime y los recursos de pronunciación requieren almacenamiento adicional no cuantificado en la model card.
- Al ser un modelo de alrededor de 1 MB, cabe sin dificultad en cualquier GPU de consumo y también en despliegue exclusivamente en CPU.
- No se especifican GPUs recomendadas (A100, H100, RTX 4090, etc.) ni se declara el framework de ejecución exacto (se indica ONNX e `onnxruntime` dentro de `requirements.txt`).
- Opciones de despliegue: ejecución local con `python synth.py` desde la raíz del repositorio, tras instalar `requirements.txt`; también se menciona una demo de navegador que gestiona el streaming por separado.
- Latencia y throughput: no disponibles; el autor indica explícitamente que no se ha establecido la velocidad específica por dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yiklung Cantonese 1MB Fast 0.1 | 987.449 bytes de pesos ONNX | Cantonés (yue) | ONNX | Apache-2.0 (con condiciones upstream) | Público en Hugging Face |
| Kuih TTS Yiklung Cantonese 9 MB v0.1 (fuente) | 9 MB (segun el autor) | Cantonés (yue) | No disponible | Apache-2.0 (segun el card) | Público en Hugging Face |
| Kuih TTS Yiklung Cantonese 1 MB v0.1 (base) | Aproximadamente 1 MB (derivado del de 9 MB) | Cantonés (yue) | No disponible | Apache-2.0 (segun el card) | Publicado por el mismo autor |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con estos modelos. Tampoco se han identificado en la información proporcionada otros modelos comparables de TTS en cantonés.

## Limitaciones y advertencias

- Solo admite cantonés (yue). No soporta otros idiomas.
- La validación publicada no acredita precisión de pronunciación ni equivalencia perceptiva con el modelo fuente; es un caveat relevante antes de usar el modelo en producción.
- El runtime y los recursos de pronunciación no están incluidos y requieren almacenamiento adicional; sin ellos el modelo no funciona por sí solo.
- La demo de navegador gestiona el streaming de forma independiente; el comportamiento del grafo ONNX en streaming no está garantizado por las pruebas locales.
- La puntuación de pitch y velocidad se expresa en semitonos y escalas relativas; no se documentan rangos seguros ni límites numéricos.
- Licencia Apache-2.0 para pesos y código, pero con excepciones: las fuentes upstream pueden imponer CC BY 4.0 (corpus cantonés) o CC BY-SA 4.0 (lexicones hokkien, Wiktionary). Es necesario revisar `LICENSE` y `NOTICE` en el repositorio de GitHub `suarify/kuih-tts` antes de un uso comercial.
- El autor declara explícitamente que el modelo y sus salidas se proporcionan "AS IS", sin garantía de ningún tipo ni cobertura de responsabilidad.
- No se han publicado benchmarks objetivos (MOS, WER, tiempos de inferencia), por lo que no hay evidencia pública de calidad perceptual frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El simulador de calidad de voz puede presentar sesgos o artefactos no documentados; el autor no describe análisis de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-1mb-fast-0.1
- Modelo fuente de 9 MB: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-9mb-v0.1
- Repositorio de runtime en GitHub: https://github.com/suarify/kuih-tts
- Corpus de texto de entrenamiento: https://huggingface.co/datasets/leeduckgo/cantonese-life-scenarios-corpus
- Modelo de comprobación: SenseVoiceSmall (FunAudioLLM), en https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Archivo de validación: `validation.json` (dentro del repositorio del modelo)
- Muestras de audio: `samples/preview.wav` y `samples/comparison.wav` (dentro del repositorio del modelo)
- Modelo profesor: `k2-fsa` (sin URL concreta en la información proporcionada)
