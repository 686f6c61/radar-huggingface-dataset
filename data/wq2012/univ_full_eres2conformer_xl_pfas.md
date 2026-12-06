# wq2012/univ_full_eres2conformer_xl_pfas

## Resumen

`univ_full_eres2conformer_xl_pfas` es un modelo de reconocimiento de hablante (speaker verification) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementación desde cero en JAX/Flax de algoritmos publicados de verificación de hablante. No es un modelo generativo: su función es extraer embeddings de voz de 1280 dimensiones y puntuar la similitud entre dos grabaciones para determinar si pertenecen al mismo hablante. Se distribuye bajo licencia Apache 2.0 y con 77 millones de parámetros de inferencia (encoder más cabezas de scoring), lo que lo sitúa en un rango de tamaño manejable para despliegue en producción.

El modelo combina un backbone ERes2Conformer en configuración "xl" con pooling temporal híbrido PFAS, un objetivo de entrenamiento de Extended-Set Softmax mezclado y un scorer de verificación que combina coseno y PFAS-SN con alpha 0.4066. Ha sido entrenado sobre un pool universal multi-corpus que agrega VoxCeleb1/2, CN-Celeb 1+2 y LibriSpeech 960h, totalizando 12.193 hablantes y 1.708.852 utterances limpias, expandidas mediante perturbación de velocidad y aumentación MUSAN/RIR.

Es relevante ahora porque ofrece un checkpoint abierto y reproducible (con huellas de loss verificables en el paso 0) para una tarea clásica de biometría de voz, en un ecosistema JAX/Flax que hasta hace poco carecía de alternativas abiertas equivalentes a las implementaciones de PyTorch. Su orientación multi-dominio (inglés y chino, múltiples corpus) lo hace útil para evaluar sistemas de verificación sin depender de infraestructura propietaria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ERes2Conformer (variante xl) con pooling temporal híbrido PFAS |
| Parámetros totales | 77.159.512 (según safetensors); 77.049.960 de inferencia (encoder + cabezas de scoring, excluye clasificador de entrenamiento) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; entrenado con crops variables de 168 a 240 frames) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado con corpus en inglés y chino: VoxCeleb, CN-Celeb, LibriSpeech) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y flax_model.msgpack (Flax nativo) |

## Arquitectura y entrenamiento

El backbone es un ERes2Conformer en tamaño "xl", una arquitectura que combina bloques convolucionales con atención tipo Conformer para modelar secuencias de audio. Sobre las representaciones del encoder se aplica un pooling temporal híbrido PFAS (Parameter-Free Attentive Scoring) que produce un embedding de 1280 dimensiones. El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face, sino un componente propio de FlaxSpeaker: Mel de 80 dimensiones en escala logarítmica natural a 16 kHz, VAD a nivel de frame y CMVN.

El entrenamiento usó 24.000 pasos de gradiente con batch de 512 utterances (semilla 42, unas 7,19 épocas), calentamiento de 400 pasos y crops variables U(168, 240) frames con máscara de validez exacta. El objetivo es un Extended-Set Softmax mezclado (0,50 row-softmax + 0,50 extended-set con desplazamiento de logit -log N), que no coincide con la ecuación 2 del paper original. El pool de datos cubre VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h, con 12.193 hablantes y 1.708.852 utterances limpias, expandidas con perturbación de velocidad a tres vías y aumentación MUSAN/RIR, sin solapamiento de hablantes con los conjuntos de evaluación. El scorer de verificación combina coseno de 256 dimensiones con PFAS-SN (8 claves de 32 + 96) mediante alpha 0,4066.

## Capacidades

- Extracción de embeddings de hablante de 1280 dimensiones a partir de audio.
- Verificación de hablante uno a uno (enroll vs. test) con puntuación de similitud.
- Reconocimiento de hablante en modo zero-shot sobre conjuntos de evaluación no vistos.
- Evaluación multi-dominio: inglés (VoxCeleb, LibriSpeech) y chino (CN-Celeb).
- Soporte de scoring con AS-Norm y QMF (quality measurement fusion) según la model card.
- Integración con la librería `flaxspeaker >= 0.8.0` mediante API Python y CLI.
- No soporta tool calling, agentes, generación de texto ni visión: es un extractor de features de audio.

## Casos de uso

- Verificación biométrica de acceso: el modelo compara una grabación de enrolamiento con una de prueba y devuelve una puntuación; con EER en torno a cifras de referencia de VoxCeleb1-O es adecuado para autenticación de voz en aplicaciones controladas.
- Detección de suplantación en call centers: permite comprobar si la voz de una llamada coincide con la del cliente registrado, usando el scorer híbrido coseno + PFAS-SN.
- Indexación y búsqueda de locutores en archivos audiovisuales: extraer embeddings de 1280 dimensiones por segmento y agrupar por similitud para diarización o búsqueda por voz.
- Control de calidad en datasets de voz: detectar hablantes duplicados o inconsistentes entre particiones de entrenamiento y evaluación.
- Investigación en biometría de voz: servir como baseline reproducible en JAX/Flax para comparar con implementaciones en PyTorch.
- Sistemas de personalización por voz en dispositivos: el tamaño de 77 M parámetros permite embeber el modelo en entornos con recursos limitados para identificar al usuario habitual.
- Evaluación multi-idioma: al cubrir inglés y chino, puede usarse para probar la robustez de pipelines de verificación en entornos bilingües.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks de verificación zero-shot con columnas de EER crudo, EER con AS-Norm, EER con AS-Norm + QMF, minDCF@0.01 y ROC-AUC, pero el contenido proporcionado se corta en la fila de VoxCeleb1-O y no incluye los valores numéricos. Por tanto:

No se han publicado resultados de benchmarks completos en la información disponible. La model card referencia un archivo `eval_results.json` con métricas multi-dominio (EER 1-utt y 3-utt, minDCF, ROC-AUC, intervalos de confianza bootstrap al 95 % y subconjunto de 10 hablantes de VoxCeleb1-O), pero los valores no están incluidos en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 77 M parámetros en float32 el peso de los pesos ronda los 300 MB, pero no se confirma el pico de memoria.
- GPU recomendadas: no disponible; el modelo está implementado en JAX/Flax y la model card menciona entrenamiento en TPU con bfloat16, sin especificar GPU de inferencia.
- ¿Cabe en GPU de consumo? Por tamaño de parámetros es plausible en GPUs consumer con suficiente memoria, pero no se confirma en la documentación.
- Opciones de despliegue: `flaxspeaker >= 0.8.0` (API Python y CLI `scripts/inference.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_full_eres2conformer_xl_pfas` | 77,1 M | no disponible (crops 168-240 frames) | Speaker verification | Apache 2.0 | Hugging Face + PyPI |
| ECAPA-TDNN (referencia habitual en PyTorch) | ~20 M típico | no aplica | Speaker verification | variable según implementación | Repositorios comunitarios |
| WavLM-based speaker models | ~90-300 M | no aplica | Speaker verification | variable | Hugging Face |
| ERes2Conformer original (paper) | no disponible | no aplica | Speaker verification | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a tamaño, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un producto oficial de Google; es una reimplementación desde cero basada solo en papers publicados.
- El modelo está entrenado con crops de 168 a 240 frames; entradas mucho más largas o cortas pueden degradar el rendimiento.
- El frontend de audio es propio de FlaxSpeaker y no es compatible con `AutoFeatureExtractor` de Hugging Face, lo que complica la integración con pipelines estándar.
- Requiere `flaxspeaker >= 0.8.0`; versiones anteriores no cargarán el checkpoint correctamente.
- Los idiomas soportados no están documentados formalmente; el entrenamiento cubre inglés y chino, pero no se garantiza generalización a otras lenguas.
- No se han publicado datos de sesgos ni de robustez frente a ataques de suplantación o audio adversario en la información disponible.
- Riesgo de alucinación no aplica (no es generativo), pero sí existe riesgo de falsos positivos/negativos en la verificación, con intervalos bootstrap de ~0,8 % de semi-anchura al 95 %.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara que no es un producto soportado oficialmente.
- El repositorio tiene 87 descargas y 0 likes, lo que indica adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_pfas
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub: https://github.com/wq2012/FlaxSpeaker
- PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
