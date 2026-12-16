# uabbas79/mutqin-phoneme

## Resumen

Mutqin (مُتقِن) es un modelo de reconocimiento fonemico para recitacion del Coran (tradicion Hafs 'an 'Asim) desarrollado por el usuario uabbas79. Se construye sobre el encoder `facebook/wav2vec2-xls-r-1b` (48 capas Transformer, anchura 1280) con una cabeza CTC que emite 43 simbolos fonemicos a una tasa de un frame cada 40 ms. El modelo transcribe los sonidos recitados (vocales cortas, longitud vocalica y sukun) sin recibir el texto del aleya, y cuando se le proporciona el texto puede senalar la palabra recitada de forma distinta a las lecturas legales.

La version v0.6 es una release de investigacion que anade un cuarto modelo (`add_h1c/`) capaz de marcar un error de vocal o de longitud en grabaciones donde los demas modelos no detectan nada. El conjunto completo ocupa unos 12,6 GB en fp32 y requiere GPU con al menos 16 GB de VRAM para grabaciones largas. Es relevante para el nicho de evaluacion automatica de tajweed y correccion de recitacion, donde los modelos ASR genericos no resuelven la granularidad fonemica ni la deteccion de errores de pronunciacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (XLS-R 1B) con cabeza CTC; 48 capas Transformer, anchura 1280 |
| Parametros totales | 967.470.251 (encoder + cabeza CTC) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana dependiente de la duracion del audio; frames de 20 ms) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | arabe (recitacion coranica, Hafs 'an 'Asim) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32, 3,9 GB por modelo) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/wav2vec2-xls-r-1b` (Apache-2.0) y anade una cabeza CTC: los frames de 20 ms del encoder pasan por una convolucion con stride hasta 40 ms, seguida de GELU, LayerNorm, dropout 0.1 y una capa lineal de 43 salidas. La entrada es audio mono a 16 kHz normalizado por clip (media cero, varianza unidad). La salida son 43 simbolos fonemicos del vocabulario de `obadx/muaalem-model-v3_2` (`vocab.json`, blank = `[PAD]` = 0), un frame cada 40 ms, con las vocales largas representadas como letra madd repetida.

El entrenamiento utiliza los datasets `obadx/muaalem-annotated-v3`, `tarteel-ai/tlog` y `fawazahmed0/quran-audio`. El repo incluye cuatro modelos: el principal (`model.safetensors`, 3,9 GB, identico a v0.2), `phone/` (fine-tune telefonico, misma arquitectura, 3,9 GB), `phone_v422/` (w2v-BERT 2.0, 606M, 2,4 GB, MIT, de `uabbas79/quran-phoneme-w2v-bert` v4.2.2) y `add_h1c/` (fine-tune de v4.2.2 para flags de vocal/longitud, nuevo en v0.6). El enrutado telefonico usa la regla `log10(E above 4 kHz / E 0.1-4 kHz) < -3.47` para decidir si una grabacion se puntua con el ensemble telefonico; cada palabra se puntua centrando cada modelo en su propio umbral (Mutqin phone 0.108, v4.2.2 0.078) y tomando el menor, con un desplazamiento final de +0.025 + 0.06 y umbral unico de 0.06.

## Capacidades

- Transcripcion fonemica de recitacion coranica (Hafs 'an 'Asim) sin necesidad de conocer el texto del aleya.
- Representacion explicita de vocales cortas, longitud vocalica (madd) y sukun.
- Deteccion de errores de recitacion: dado el texto del aleya, senala la palabra recitada de forma distinta a las lecturas legales.
- Clasificacion por canal: etiqueta cada linea de salida como `"channel": "studio"` o `"channel": "phone"`.
- Enrutado automatico entre modo estudio y modo telefonico segun la energia por encima de 4 kHz.
- Ensemble de dos modelos para audio de banda telefonica y tercer modelo para grabaciones sin flag.
- Deteccion adicional de errores de vocal o longitud (flag unico) en v0.6 via `add_h1c/`.
- No soporta tool calling, agentes, vision ni audio generativo; es un modelo ASR/CTC puro.

## Casos de uso

- Evaluacion automatica de tajweed en plataformas de aprendizaje: el modelo transcribe los fonemas recitados y, comparando con el texto del aleya, identifica la palabra con error, lo que permite dar feedback granular al estudiante sin revision humana.
- Correccion de recitacion en tiempo casi real: con frames de 40 ms y un modelo de 967M, se puede procesar audio en streaming por segmentos y marcar errores de vocal o longitud antes de que el alumno termine el aleya.
- Control de calidad en grabaciones de recitadores: el enrutado estudio/telefono y el ensemble permiten auditar grabaciones de estudio y de llamada telefonica con umbrales calibrados por canal.
- Deteccion de errores en audio de baja calidad (telefono): el ensemble de dos modelos (`phone/` y `phone_v422/`) reduce falsos positivos en grabaciones de banda limitada, util en apps de recitacion por llamada.
- Investigacion en fonetica arabe y tajweed: la salida de 43 simbolos con marcas de madd y sukun sirve como anotacion fonemica automatica para corpus de recitacion.
- Integracion en pipelines de datos: el script `inference.py` y los flags `--no_phone`, `--no_ensemble`, `--ft_transcript`, `--mutqin_transcript` y `--no_add` permiten reproducir el comportamiento de versiones anteriores (v0.2 a v0.4.2) para comparativas controladas.
- Prototipado de tutores de Coran: combinando la transcripcion fonemica con el texto del aleya se puede construir un corrector que indique que palabra y que tipo de error (vocal, longitud) se ha cometido.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Modelo | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| mutqin-phoneme v0.6 | Quran phoneme recognition | Quran Tajweed Benchmark, correct_t1p_test | Phoneme error rate (%) | 0,54 |

Datos adicionales reportados en la model card (v0.6 frente a v0.4.2):

| Metrica | v0.6 | v0.4.2 |
|---|---|---|
| Tajweed Value estudio (QuranMB test) | 48,71 | 48,78 |
| Phone estudio | 41,70 | 41,39 |
| Unseen phone estudio | 39,52 | 39,28 |
| Falsos positivos en recitaciones correctas (estudio) | 7,98 % | 7,75 % |
| Falsos positivos phone | 8,43 % | 7,87 % |
| Falsos positivos unseen phone | 10,62 % | 9,83 % |

El autor indica que el proxy de errores plantados (Tajweed Value +12,1, intervalo 95 % +10,9 a +13,3) favorece a v0.6 porque el nuevo modelo se entreno con errores plantados del mismo modo, y que la seleccion de v0.6 fue post-hoc sobre las mismas grabaciones de test.

## Requisitos de hardware

- VRAM estimada: al menos 16 GB para el conjunto completo en fp32 (cuatro modelos, unos 12,6 GB de pesos); grabaciones largas requieren mas.
- GPU recomendadas: A100, H100 o GPUs de 24 GB o mas para el ensemble completo; una RTX 4090 (24 GB) es suficiente para el conjunto.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) o similar; el modelo principal solo (3,9 GB) cabe en GPUs de 8 GB.
- Opciones de despliegue: `transformers>=4.46` con `torch`, `torchaudio`, `soundfile`, `numpy` y `huggingface_hub`; el repo incluye `inference.py` y `enc_ctc.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo CTC de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mutqin-phoneme v0.6 | 967M (principal) + 606M (v4.2.2) + 606M (add_h1c) + 967M (phone) | no disponible | PER 0,54 % en correct_t1p_test; Tajweed Value 48,71 | Apache-2.0 | Hugging Face, 84 descargas |
| uabbas79/quran-phoneme-w2v-bert v4.2.2 | 606M (w2v-BERT 2.0) | no disponible | Tajweed Value 47,10 (estudio); board score 74,80 | MIT | Hugging Face |
| facebook/wav2vec2-xls-r-1b | 1B | no disponible | modelo base multilingue, no especifico de tajweed | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Release de investigacion: el autor advierte que la seleccion de v0.6 fue post-hoc sobre las mismas grabaciones de test, por lo que sus numeros de test son evidencia mas debil que una primera lectura.
- Solo cubre recitacion Hafs 'an 'Asim y arabe coranico; no es un ASR general de arabe.
- Tasa de falsos positivos en recitaciones correctas del 7,98 % (estudio), 8,43 % (phone) y 10,62 % (unseen phone), relevante para produccion.
- El proxy de errores plantados favorece a v0.6 por construccion; no debe interpretarse como mejora en errores reales (QuranMB test casi sin cambios).
- Requiere GPU de al menos 16 GB para el conjunto completo; el modelo principal solo necesita menos.
- Licencia Apache-2.0 para el modelo principal; los componentes `phone_v422/` y `add_h1c/` son w2v-BERT 2.0 bajo MIT, a verificar en despliegue.
- Riesgo de alucinacion fonemica en audio ruidoso o fuera de dominio; el enrutado telefonico depende de un umbral de energia fijo.
- No disponible: cuantizaciones oficiales, latencia, throughput y contexto maximo documentado.

## Enlaces

- Hugging Face: https://huggingface.co/uabbas79/mutqin-phoneme
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-1b
- Modelo relacionado (w2v-BERT v4.2.2): https://huggingface.co/uabbas79/quran-phoneme-w2v-bert
- Vocabulario fonemico: https://huggingface.co/obadx/muaalem-model-v3_2
- Dataset: https://huggingface.co/datasets/obadx/muaalem-annotated-v3
- Dataset: https://huggingface.co/datasets/tarteel-ai/tlog
- Dataset: https://huggingface.co/datasets/fawazahmed0/quran-audio
- Benchmark: https://huggingface.co/datasets/Quran-Lab/quran-tajweed-benchmark
