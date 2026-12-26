# wq2012/univ_ecapa_tdnn_small_ge2e

## Resumen

`univ_ecapa_tdnn_small_ge2e` es un extractor de embeddings de locutor (speaker embeddings) de 192 dimensiones, implementado en JAX/Flax dentro de la librería `flaxspeaker` por el autor `wq2012`. No es un modelo de generación de texto: su tarea es la verificación e identificación de hablantes a partir de audio de 16 kHz, produciendo un vector por segmento que se compara con similitud coseno. La arquitectura es un ECAPA-TDNN en su variante "small", con pooling temporal atencional (`asp`) y entrenado con una pérdida GE2E softmax.

El checkpoint tiene 1.684.418 parámetros de inferencia (encoder más cabezas de scoring, excluyendo pesos de clasificación solo de entrenamiento) y se distribuye en SafeTensors, Msgpack de Flax y exportaciones TFLite (fp32 e int8) del encoder. Es relevante para desarrolladores que quieran un pequeño modelo de verificación de locutor reproducible y autocontenido, ejecutable en CPU, y que comprendan su naturaleza de benchmark de corpus reducido: se entrenó sobre 381 locutores y 9.447 enunciados, no sobre VoxCeleb2-dev.

Es importante señalar que el autor declara explícitamente que no es un producto oficial de Google y que es una reimplementación desde cero de los algoritmos publicados (GE2E, Dr-Vectors, ATP, PFAS) sin código ni datos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (variante `small`) con pooling temporal atencional (`asp`) |
| Parametros totales | 1.690.176 (metadatos del Hub); 1.684.418 parámetros de inferencia (encoder + cabezas de scoring, excluye clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica: modelo de audio; el frontend depende de recorte de frames (entrenamiento con recortes variables U(90, 180) frames; exportación TFLite con 180 frames fijos = 1,8 s) |
| Tipos de cuantizacion | FP32 (safetensors/msgpack) y exportación TFLite INT8 del encoder |
| Idiomas soportados | no disponible (modelo acústico independiente del idioma en principio; entrenado con corpus en inglés, chino y multi-locutor) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, flax_model.msgpack, model_fp32.tflite, model_int8.tflite |

## Arquitectura y entrenamiento

ECAPA-TDNN con bloque de pooling atencional (`asp`), dimensión de embedding de 192 y función objetivo GE2E softmax con centroides leave-one-out exactos. El scorer de verificación es similitud coseno. El frontend de audio es un extractor de 80 dimensiones Mel en escala logarítmica natural a 16 kHz, con VAD a nivel de frame y normalización CMVN, implementado en `flaxspeaker.AudioFrontend` (no es un `AutoFeatureExtractor` de Hugging Face).

El entrenamiento se realizó sobre un pool controlado de tres dominios: LibriSpeech + CN-Celeb2 + VoxCeleb1, con 381 locutores y 9.447 enunciados (hasta 25 enunciados por locutor). Se ejecutaron 4.600 pasos de gradiente con lotes de 32 enunciados (8 locutores x 4 enunciados), equivalentes a ~15,58 épocas, con warmup de 460 pasos y semilla 42, en una estación de trabajo CPU. El autor indica que el EER agrupado universal evolucionó de 28,32 % (1 utt) / 25,27 % (3 utt) en el paso 400 a 17,62 % (1 utt) / 14,07 % (3 utt) en el paso 4.600. La desviación estándar entre semillas 0-2 del EER 1-utt es de 0,08-0,41 % absoluto, con un intervalo bootstrap del 95 % de aproximadamente 0,8 %.

## Capacidades

- Extracción de embeddings de locutor de 192 dimensiones por segmento de audio.
- Verificación de hablantes 1:1 mediante similitud coseno entre embeddings.
- Identificación de hablantes 1:N comparando el embedding de consulta contra una base de embeddings de referencia.
- Procesamiento de audio de 16 kHz con VAD y CMVN integrados en el frontend.
- Inferencia en CPU viables: el modelo es de 1,68 M de parámetros y las exportaciones TFLite no requieren GPU.
- Exportaciones int8 para despliegue en dispositivos con recursos limitados.
- No ofrece generación de texto, razonamiento, tool calling, agentes ni capacidades multilingües de texto.

## Casos de uso

- Verificación biométrica de voz en aplicaciones de acceso: se compara el embedding de la frase pronunciada contra el embedding de referencia del usuario con un umbral de similitud coseno. Adecuado por su tamaño reducido y ejecución en CPU.
- Autenticación adicional en centros de atención telefónica: como factor secundario que confirme la identidad declarada antes de conceder acceso a datos sensibles.
- Segmentación y diarización básica: agrupar segmentos de una grabación por similitud de embeddings para separar interlocutores en llamadas o reuniones.
- Deduplicación de locutores en corpus de audio: detectar si dos ficheros de un dataset corresponden a la misma persona para depurar colecciones de entrenamiento.
- Moderación y pruebas anti-suplantación en entornos controlados: señalizar posibles discrepancias entre la voz esperada y la recibida, siempre como indicio complementario y no como decisión final.
- Evaluación comparativa reproducible en investigación: el modelo sirve como línea base ligera en benchmarks de verificación de locutor con presupuestos de cómputo mínimos, sobre todo para comparar arquitecturas ECAPA-TDNN pequeñas.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible corresponden al propio benchmark controlado del autor, no comparables directamente con resultados de VoxCeleb1-O completos de modelos industriales:

| Metrica | Valor |
|---|---|
| EER universal agrupado, 1 utterance (paso 4.600) | 17,62 % |
| EER universal agrupado, 3 utterances (paso 4.600) | 14,07 % |
| EER universal agrupado, 1 utterance (paso 400) | 28,32 % |
| EER universal agrupado, 3 utterances (paso 400) | 25,27 % |
| Desviación entre semillas 0-2 (EER 1-utt) | 0,08-0,41 % absoluto |
| IC bootstrap 95 % (8.000 réplicas) | ~0,8 % de semiancho |
| ROC-AUC, minDCF, subconjunto VoxCeleb1-O de 10 locutores | publicados en `eval_results.json`, valores numéricos no disponibles en la información proporcionada |

Como referencia, el autor cita que sistemas ECAPA-TDNN publicados entrenados sobre VoxCeleb2-dev rondan el 0,9 % EER en la lista completa de VoxCeleb1-O, y sistemas por debajo del millón de parámetros alrededor del 2 %. Este checkpoint no alcanza esos valores por su corpus de entrenamiento mucho menor (381 locutores frente a 5.994 y ~1,1 M de enunciados).

## Requisitos de hardware

- VRAM estimada: el modelo tiene 1,69 M de parámetros; en FP32 ocupa aproximadamente 6,8 MB de pesos, más activaciones del encoder. No requiere GPU.
- GPU recomendadas: cualquiera de gama consumer (RTX 3060, RTX 4090) sirve para lotes grandes, pero no es necesaria; el propio autor entrenó y evaluó en CPU.
- Cabida en GPU consumer: sí, con amplio margen; también en dispositivos móviles vía exportaciones TFLite fp32/int8.
- Despliegue: JAX/Flax con la librería `flaxspeaker`, exportaciones TFLite con `jax2tf` (el encoder exportado usa 180 frames fijos sin máscara), y carga de pesos en SafeTensors. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI, que son herramientas orientadas a modelos de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_ecapa_tdnn_small_ge2e` | 1,69 M | Audio, recortes U(90,180) frames en entrenamiento; 180 frames en TFLite | 17,62 % EER (1 utt) en benchmark propio de 381 locutores | Apache-2.0 | Hugging Face, GitHub, PyPI |
| ECAPA-TDNN publicado sobre VoxCeleb2-dev (Desplanques et al., 2020) | Órdenes de magnitud mayor | VoxCeleb1-O completo | ~0,9 % EER | Según implementación | Referencia bibliográfica; pesos no distribuidos en la información disponible |
| EfficientTDNN sub-1M (Wang et al., 2022) | < 1 M | VoxCeleb | ~2 % EER | Según implementación | Referencia bibliográfica; pesos no distribuidos en la información disponible |

La comparativa directa de rendimiento no es posible porque los datos de entrenamiento y las listas de evaluación difieren; las cifras citadas sirven solo para dimensionar la brecha.

## Limitaciones y advertencias

- El modelo se entrenó sobre 381 locutores y 9.447 enunciados; su EER absoluto está muy lejos del de sistemas entrenados sobre miles de locutores, por lo que no debe usarse como sistema biométrico de producción sin reentrenamiento.
- El autor lo describe como un checkpoint de benchmark de corpus reducido; la reproducción no sigue el presupuesto de entrenamiento de los papers originales.
- Potencial sesgo acústico derivado del corpus: LibriSpeech (inglés de lectura), CN-Celeb2 (chino) y VoxCeleb1 (celebridades) no representan la población general ni todas las condiciones de micrófono y ruido.
- Riesgo de confusión en audio degradado: no se han publicado datos de evaluación en condiciones de ruido real, por lo que se recomienda validar con datos propios antes de cualquier uso.
- El frontend no es un `AutoFeatureExtractor` estándar de Hugging Face; hay que usar `flaxspeaker.AudioFrontend`, lo que complica la integración en pipelines habituales.
- Las exportaciones TFLite del encoder tienen 180 frames fijos sin máscara de validez; los recortes más cortos o más largos requieren adaptación manual.
- Licencia Apache-2.0: permite uso comercial, pero el autor indica que no es un producto oficial de Google y no hay soporte.
- La variabilidad entre semillas y la incertidumbre bootstrap (mitad de anchura ~0,8 %) implican que diferencias de EER inferiores al 1 % absoluto en este benchmark no son estadísticamente sólidas.

## Enlaces

- [Repositorio de Hugging Face](https://huggingface.co/wq2012/univ_ecapa_tdnn_small_ge2e)
- [Colección FlaxSpeaker en Hugging Face](https://huggingface.co/collections/wq2012/flaxspeaker)
- [Repositorio GitHub flaxspeaker](https://github.com/wq2012/FlaxSpeaker)
- [Paquete PyPI flaxspeaker](https://pypi.org/project/flaxspeaker/)
- [GE2E: Generalized End-to-End Loss for Speaker Verification (arXiv:1710.10467)](https://arxiv.org/abs/1710.10467)
- [Dr-Vectors: Decision Residual Networks and an Improved Loss for Speaker Recognition (arXiv:2104.01989)](https://arxiv.org/abs/2104.01989)
- [ATP: Attentive Temporal Pooling for Conformer-based Streaming Language Identification (arXiv:2202.12163)](https://arxiv.org/abs/2202.12163)
- [PFAS: Parameter-Free Attentive Scoring for Speaker Verification (arXiv:2203.05642)](https://arxiv.org/abs/2203.05642)
