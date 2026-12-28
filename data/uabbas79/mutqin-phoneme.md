# uabbas79/mutqin-phoneme

## Resumen

Mutqin (مُتقِن) es un modelo de reconocimiento fonético del Corán basado en `facebook/wav2vec2-xls-r-1b` y entrenado con CTC para transcribir la recitación coránica (lectura Hafs 'an 'Asim) en forma de fonemas, incluyendo vocales cortas, longitud vocálica y sukun, sin necesidad de conocer previamente la aleya. Lo desarrolla el usuario `uabbas79` y se publica como versión de investigación v0.10 bajo licencia Apache-2.0.

El modelo resuelve un problema muy específico: detectar errores de tajweed (reglas de recitación) en grabaciones de audio coránico y señalar la palabra probablemente recitada de forma incorrecta cuando se le proporciona el texto de la aleya. Con unos 967 millones de parámetros (encoder más cabeza CTC), su ventana de contexto de audio no está indicada en la información disponible, pero la arquitectura wav2vec2 procesa tramas de 20 ms convertidas a 40 ms.

Su relevancia actual radica en que la versión v0.10 incorpora dos comprobaciones opcionales de tajweed (madd y ghunna) y una "segunda opinión" para grabaciones sin bandera, construidas sobre la salida `phone_v422/` sin nuevos pesos. El conjunto completo de pesos ocupa aproximadamente 12,6 GB en fp32 para los cuatro modelos que intervienen en el pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (base `facebook/wav2vec2-xls-r-1b`): 48 capas Transformer, anchura 1280, cabeza CTC |
| Parametros totales | 967.470.251 (encoder + cabeza CTC) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos publicados están en fp32) |
| Idiomas soportados | árabe (recitación coránica, Hafs 'an 'Asim) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Detalles adicionales de la cabeza: trama del encoder de 20 ms, convolución con stride a 40 ms, GELU, LayerNorm, dropout 0,1 y capa lineal de 43 salidas.

## Arquitectura y entrenamiento

Mutqin es un fine-tuning de `facebook/wav2vec2-xls-r-1b` (Apache-2.0), un encoder Transformer de 48 capas y anchura 1280, con una cabeza CTC de 43 salidas sobre tramas de audio de 40 ms derivadas de las tramas de 20 ms del encoder. El modelo no está diseñado para transcribir texto árabe estándar, sino fonemas de la recitación coránica: emite sonidos (vocales cortas, longitud vocálica, sukun) y, cuando se le facilita el texto de la aleya, puede señalar la palabra cuyo sonido difiere de las lecturas legales.

No se detalla en la información disponible el número exacto de tokens de audio ni la composición completa del dataset; sí se citan como fuentes `obadx/muaalem-annotated-v3`, `tarteel-ai/tlog` y `fawazahmed0/quran-audio`. No se menciona RLHF ni DPO. Las innovaciones técnicas destacadas en la model card son incrementales: v0.4 introduce un ensemble para audio de banda telefónica (detección de energía por encima de 4 kHz, combinación de `phone/` y `phone_v422/`), v0.6 añade un cuarto modelo `add_h1c/` para proponer una bandera adicional de vocal élo longitud cuando el resto no señala nada, v0.8 incorpora reubicación de banderas (una cabeza sobre capas medias de `phone_v422/` y un modelo logístico de 10 características) y v0.9 una "segunda opinión" con una copia fine-tuneada de la mitad superior de `phone_v422/`. v0.10 añade las banderas de madd y ghunna reutilizando la salida `phone_v422/`.

## Capacidades

- Transcripción fonética de recitación coránica sin necesidad de conocer la aleya previa.
- Señalado de la palabra recitada de forma incorrecta cuando se proporciona el texto de la aleya.
- Manejo de audio de banda telefónica mediante ensemble de dos modelos y detección de energía en alta frecuencia.
- Verificación opcional de longitudes vocálicas (madd) y de la nasalización en nun y mim con shadda (ghunna).
- Segunda opinión para grabaciones sin bandera clara.
- Reubicación de banderas para acercar la marca al error probable.
- Salida de fonemas en tramas de 40 ms (cabeza CTC de 43 clases).

No se indica soporte de tool calling, agentes, visión, audio multimodal ni razonamiento en varios pasos; el modelo es un sistema de reconocimiento fonético específico.

## Casos de uso

- Corrección de recitación coránica: el usuario recita una aleya y el modelo, con el texto de referencia, señala la palabra probablemente incorrecta, útil en aplicaciones de aprendizaje de tajweed.
- Evaluación automática en plataformas de memorización del Corán: el modelo permite dar retroalimentación inmediata sobre errores de vocales y longitudes sin revisión humana.
- Detección de errores en grabaciones de banda telefónica: el ensemble de la v0.4 hace viable el análisis de audio de baja calidad procedente de llamadas.
- Verificación de madd y ghunna en contexto de producción: las banderas opcionales `--madd` y `--ghunna` permiten auditar grabaciones completas sin nuevos pesos.
- Segmentación y anotación fonética de corpus: la salida de fonemas en tramas de 40 ms sirve para construir datasets anotados de recitación.
- Control de calidad en bibliotecas de audio coránico: revisar automáticamente colecciones procedentes de `fawazahmed0/quran-audio` y detectar recitaciones con errores.
- Investigación en reconocimiento fonético árabe: base para experimentos sobre CTC, ensembles y detección de errores en dominios muy específicos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Reconocimiento de fonemas coránicos | Quran Tajweed Benchmark, `correct_t1p_test` | Phoneme error rate (%) | 0,54 |

La model card informa de otras cifras de detección de errores (Tajweed Value 53,68 en v0.10 frente a 51,90 en v0.8; phone 45,78 frente a 43,48; unseen phone 43,60 frente a 41,42; board score 80,78 / 74,53 / 73,56 respectivamente), aunque corresponden a la detección de errores y no a benchmarks públicos estándar. No hay resultados de MMLU, HumanEval ni GSM8K por tratarse de un modelo de reconocimiento de voz.

## Requisitos de hardware

- VRAM estimada: la model card indica que cuatro modelos en fp32 ocupan unos 12,6 GB y necesitan GPU con al menos 16 GB, más para grabaciones largas. Con `--no_phone` solo se necesita el modelo principal.
- GPU recomendadas: GPU con 16 GB o más; no se especifican modelos concretos (A100, H100, RTX 4090 no se mencionan en la información disponible).
- En GPU de consumo: 16 GB permite ejecutar el pipeline completo; las tarjetas con menos VRAM podrían no soportar el ensemble de cuatro modelos, aunque no hay datos concretos para modelos de consumo.
- Opciones de despliegue: el modelo es compatible con biblioteca `transformers` (encoder CTC); el repo está marcado como compatible con endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mutqin-phoneme v0.10 | 967 M | no disponible | PER 0,54 % (correct_t1p_test) | Apache-2.0 | Hugging Face, `transformers` |
| quran-phoneme-w2v-bert (uabbas79) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| facebook/wav2vec2-xls-r-1b (base) | 967 M | no disponible | no disponible | Apache-2.0 | Hugging Face, `transformers` |

La model card compara internamente versiones de Mutqin (v0.2, v0.3, v0.4, v0.4.1, v0.4.2, v0.6, v0.8, v0.9, v0.10) y con `quran-phoneme-w2v-bert` v4.2.2, v4.5 y v4.7, pero no con modelos de terceros. No hay datos completos para comparar con alternativas externas.

## Limitaciones y advertencias

- Lanzamiento de investigación: la propia model card advierte de que los test de v0.6 se compararon post-hoc y sus números son evidencia más débil que una primera lectura.
- Sesgos y dominio: el modelo solo cubre recitación coránica en árabe (Hafs 'an 'Asim); no se ha evaluado para árabe general ni otros idiomas.
- Falsos positivos: la model card informa de que entre el 7,98 % y el 11,29 % de las recitaciones correctas reciben alguna bandera errónea, dependiendo de la condición.
- Dependencia del conjunto: el pipeline completo necesita cuatro pesos (unos 12,6 GB) y GPU de 16 GB o más; las grabaciones largas requieren más memoria.
- Alucinación: no se documenta, pero el modelo es un reconocedor CTC con salidas acotadas a 43 fonemas; el riesgo de inventar texto no aplica igual que en LLM.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar los términos de los datasets de origen (`obadx/muaalem-annotated-v3`, `tarteel-ai/tlog`, `fawazahmed0/quran-audio`), que podrían imponer sus propios términos.
- Cualquier despliegue en producción debería validarse con las banderas de v0.10 (`--madd`, `--ghunna`) desactivadas primero para reproducir el comportamiento de versiones anteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uabbas79/mutqin-phoneme
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-1b
- Modelo relacionado: https://huggingface.co/uabbas79/quran-phoneme-w2v-bert
- Dataset: https://huggingface.co/datasets/obadx/muaalem-annotated-v3
- Dataset: https://huggingface.co/datasets/tarteel-ai/tlog
- Dataset: https://huggingface.co/datasets/fawazahmed0/quran-audio
- Dataset de benchmark: https://huggingface.co/datasets/Quran-Lab/quran-tajweed-benchmark
