# vksbhandary/buddy-pronunciation-en

## Resumen

`buddy-pronunciation-en` es una conversión a ONNX con cuantización int8 de `nrshoudi/speech_ocean_wav2vec_mdd`, un modelo wav2vec2 (XLSR-53, en torno a 300 millones de parámetros) con cabeza CTC que transcribe habla en inglés a fonemas ARPAbet. El autor de esta versión es `vksbhandary`, y su aportación se limita al formato: exportación a ONNX y cuantización a int8, sin reentrenamiento ni ajuste fino posterior. El modelo original pertenece a `nrshoudi`.

Su propósito es la evaluación de pronunciación: no busca transcribir palabras, sino emitir puntuaciones logarítmicas por fonema que permiten calcular métricas de calidad de pronunciación (goodness-of-pronunciation, GOP) y detectar errores de pronunciación comparando la salida CTC con los fonemas esperados. Es relevante porque reduce el peso de 1,26 GB a unos 317 MB y permite inferencia en CPU a 0,045× tiempo real (4 segundos de audio en unos 0,2 segundos con cuatro hilos en un Apple M2 Max), lo que lo hace viable en dispositivos sin GPU.

La licencia es Apache-2.0, igual que el modelo fuente. El repositorio ocupa 0,3 GB y se distribuye con la librería `onnxruntime`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (XLSR-53) con cabeza CTC |
| Parametros totales | ~300M (modelo fuente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio a 16 kHz mono, normalizada por enunciado) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.int8.onnx`, ~317 MB) |

## Arquitectura y entrenamiento

El modelo es un wav2vec2 basado en XLSR-53 con una cabeza de clasificación CTC. Recibe audio mono a 16 kHz en float32, normalizado por enunciado, y produce puntuaciones CTC sobre 127 tokens por cada trama de 20 ms. El vocabulario (`vocab.json`) contiene fonemas ARPAbet con dígitos de acento, además de los símbolos especiales `*` (fonema distorsionado) y `<DEL>` (fonema eliminado); el token 124 es el blank de CTC.

Esta versión es únicamente una conversión de formato: los pesos se exportaron a ONNX y se cuantizaron a int8, sin reentrenamiento ni ajuste fino. El modelo fuente `nrshoudi/speech_ocean_wav2vec_mdd` deriva de `facebook/wav2vec2-large-xlsr-53`. El autor advierte de que los datos de entrenamiento del modelo original no están documentados; su vocabulario sigue el esquema de anotación de speechocean762, por lo que probablemente se entrenó con ese corpus, posiblemente incluyendo su conjunto de test.

## Capacidades

- Reconocimiento de fonemas en inglés con salida CTC sobre 127 tokens (ARPAbet con acentos).
- Evaluación de pronunciación mediante puntuaciones GOP: los fonemas esperados se alinean por fuerza al resultado CTC y cada fonema se puntúa por su log-posterior frente al mejor fonema competidor en sus tramas.
- Detección de errores de pronunciación (fonemas sustituidos, distorsionados o eliminados).
- Inferencia en CPU con `onnxruntime` a 0,045× tiempo real (cuatro hilos, Apple M2 Max).
- No dispone de tool calling, modo de razonamiento, visión ni capacidades de agente; es un modelo puramente acústico-fonético.
- No genera texto libre: su salida es una matriz de logits (tramas × 127) que requiere decodificación greedy o alineamiento posterior.

## Casos de uso

- Evaluación de pronunciación en aplicaciones de aprendizaje de inglés: se alinean los fonemas esperados (por ejemplo, desde el CMU Pronouncing Dictionary) con la salida CTC y se calcula una puntuación GOP por fonema para dar retroalimentación al alumno.
- Detección de errores de pronunciación en plataformas de práctica oral: el modelo señala qué fonemas se pronuncian por debajo de un umbral (por ejemplo, -1,8 o -4,0) y permite generar avisos concretos.
- Seguimiento longitudinal de un mismo hablante: comparar las puntuaciones GOP de un usuario con sus propias puntuaciones pasadas es más fiable que compararlas con una pronunciación ideal, según recomienda el autor.
- Despliegue en dispositivos sin GPU: al pesar unos 317 MB en int8 y ejecutarse en CPU a 0,045× tiempo real, es adecuado para aplicaciones de escritorio, móviles o entornos embebidos con `onnxruntime`.
- Investigación en fonética computacional: permite obtener transcripciones fonéticas y log-posteriores por trama para estudios de variación acústica en inglés.
- Integración en pipelines de evaluación automática de habla: el modelo puede combinarse con un alineador forzado para construir métricas de calidad de pronunciación en lotes sin necesidad de infraestructura GPU.
- Filtrado previo en sistemas de reconocimiento de voz: la salida de fonemas y sus puntuaciones pueden usarse para marcar segmentos con pronunciación anómala antes de un ASR de palabras.

## Benchmarks y rendimiento

Evaluación con puntuación GOP sobre speechocean762 (inglés no nativo, hablantes con mandarín como lengua materna), 600 enunciados de test aleatorios y 11.668 fonemas, frente a las puntuaciones humanas de precisión por fonema:

| Metrica | Modelo completo | Este modelo int8 |
|---|---|---|
| Correlación de Pearson a nivel de fonema | 0.588 | 0.579 |
| F1 de detección de errores de pronunciación (fonemas con puntuación inferior a 1,5) | 0.515 | 0.509 |
| Acuerdo con las puntuaciones GOP del modelo completo (correlación, 60 enunciados) | — | 0.934 |

Sobre habla nativa (54 enunciados de LibriSpeech con fonemas esperados del CMU Pronouncing Dictionary), porcentaje de fonemas correctos marcados erróneamente, con el modelo completo:

| Umbral GOP | Marcas que son errores reales (speechocean762) | Errores reales detectados | Fonemas nativos marcados erróneamente |
|---|---|---|---|
| -1.8 | 52% | 51% | 9.3% |
| -4.0 | 60% | 36% | 5.8% |
| -6.0 | 72% | 21% | 2.4% |

Velocidad: 0,045× tiempo real con cuatro hilos de CPU en un Apple M2 Max (4 segundos de habla en unos 0,2 segundos).

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el archivo int8 ocupa unos 317 MB y se ejecuta en CPU con `onnxruntime`. En GPU, el consumo sería inferior a 1 GB de VRAM.
- GPU recomendadas: no aplica; el autor solo documenta ejecución con `CPUExecutionProvider`.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y en CPU de portátiles; el ejemplo del autor usa un Apple M2 Max.
- Opciones de despliegue: `onnxruntime` (proveedor CPU documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: 0,045× tiempo real en CPU de Apple M2 Max con cuatro hilos (unos 0,2 s por cada 4 s de audio).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `buddy-pronunciation-en` (este) | ~300M (int8, ~317 MB) | audio 16 kHz mono, tramas de 20 ms | Correlación GOP 0.579 en speechocean762; F1 0.509 | Apache-2.0 | ONNX en Hugging Face |
| `nrshoudi/speech_ocean_wav2vec_mdd` (fuente) | ~300M (1,26 GB) | audio 16 kHz mono | Correlación GOP 0.588; F1 0.515 | Apache-2.0 | Pesos originales en Hugging Face |
| `facebook/wav2vec2-large-xlsr-53` (base) | ~300M | audio 16 kHz mono | ASR multilingüe, no específico de pronunciación | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos de evaluación de pronunciación en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Los datos de entrenamiento del modelo fuente no están documentados; su vocabulario sigue el esquema de speechocean762, por lo que es probable que se entrenara con ese corpus, posiblemente incluyendo su test, lo que inflaría las métricas de speechocean762.
- El corpus de evaluación es de hablantes de mandarín como lengua materna; otros acentos no se han evaluado y pueden tener rasgos legítimos marcados como errores. Se recomienda usar un umbral estricto y comparar a cada hablante con sus propias puntuaciones pasadas en lugar de con un ideal.
- El habla natural y fluida reduce palabras cortas (por ejemplo, "and" pronunciado como "n"), mientras que las pronunciaciones de diccionario no lo hacen; esto causa la mayoría de las falsas marcas en habla nativa.
- El modelo puntúa frente a los fonemas esperados: no sabe qué quiso decir el hablante.
- La cuantización int8 introduce una pequeña pérdida de precisión (correlación 0.579 frente a 0.588 del modelo completo).
- No es un modelo de ASR de palabras ni de generación de texto; su uso requiere un alineador forzado y lógica de puntuación externa.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el aviso de cambios (`NOTICE`) y la atribución al autor original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vksbhandary/buddy-pronunciation-en
- Modelo fuente: https://huggingface.co/nrshoudi/speech_ocean_wav2vec_mdd
- Modelo base original: https://huggingface.co/facebook/wav2vec2-large-xlsr-53
- Corpus speechocean762: https://www.openslr.org/101/
- CMU Pronouncing Dictionary: https://github.com/cmusphinx/cmudict
- ONNX: https://onnx.ai/
