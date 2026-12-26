# wq2012/ls_transformer_small_ge2e

## Resumen

`ls_transformer_small_ge2e` es un modelo de extracción de embeddings de hablante (speaker embeddings) para tareas de verificación e identificación de locutor, desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker. Se trata de una reimplementación desde cero en JAX/Flax, basada únicamente en artículos publicados (GE2E, Dr-Vectors, ATP y PFAS), sin código ni datos propietarios.

El modelo combina un backbone transformer de tamaño pequeño con pooling temporal atencional (ATP), una cabeza de entrenamiento GE2E softmax y una puntuación de verificación por similitud coseno, produciendo representaciones de 192 dimensiones. Con 1.239.622 parámetros de inferencia (encoder más cabeza de scoring, excluyendo pesos del clasificador usados solo en entrenamiento), está pensado como *checkpoint* de referencia dentro del banco de pruebas de FlaxSpeaker, no como un sistema de nivel industrial.

Su relevancia radica en que ofrece un punto de partida reproducible, ligero y con licencia Apache 2.0 para experimentación en verificación de hablante con JAX/Flax, entrenado sobre LibriSpeech (232 hablantes, 5.788 utterances) durante 2.400 pasos (~13,27 épocas) hasta convergencia. Es importante señalar que el propio autor advierte de que no es una reproducción a gran escala de los resultados de los artículos originales, sino una referencia convergida sobre un corpus pequeño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (variante `small`) con pooling temporal atencional (ATP) |
| Parametros totales | 1.239.622 (encoder + cabeza de scoring; excluye pesos del clasificador de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio en tramas; frontend de 80 dims Mel natural-log a 16 kHz, con recortes variables U(90,180) tramas en entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors y flax_model.msgpack; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible (modelo de hablante, independiente del idioma; entrenado sobre LibriSpeech, inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |

Datos adicionales: dimensión de embedding de salida 192, objetivo GE2E softmax con centroides leave-one-out exactos, scorer coseno, frontend `flaxspeaker.AudioFrontend` (no es un `AutoFeatureExtractor` de Hugging Face), librería `flaxspeaker >= 0.9.0`.

## Arquitectura y entrenamiento

El modelo emplea un encoder transformer de tamaño `small` que procesa características de audio de 80 dimensiones Mel en log-natural a 16 kHz, tras un frontend con VAD a nivel de trama y normalización CMVN. Sobre las salidas del encoder se aplica un pooling temporal atencional (ATP, tomado de un artículo de identificación de idioma) para producir un vector de embedding de 192 dimensiones por utterance. El entrenamiento usa la pérdida GE2E softmax con centroides leave-one-out exactos (Wan et al. 2018, Eq. 6), y la verificación en inferencia se realiza por similitud coseno entre embeddings.

El entrenamiento se llevó a cabo sobre LibriSpeech únicamente (232 hablantes, 5.788 utterances), con 2.400 pasos de gradiente, mini-batches de 32 utterances (8 hablantes x 4 utterances), semilla 42, warmup de 240 pasos y ~13,27 épocas en una estación de trabajo con CPU. Los recortes variables de 90 a 180 tramas con máscara de validez exacta describen los pesos publicados. No se documenta RLHF ni DPO (no aplica a este tipo de modelo). El autor incluye un aviso explícito de que es un *checkpoint* convergido sobre corpus pequeño y no una reproducción de gran escala de GE2E, Dr-Vectors, ATP o PFAS.

## Capacidades

- Extracción de embeddings de hablante (feature-extraction) de 192 dimensiones.
- Verificación de hablante (speaker verification) mediante similitud coseno.
- Identificación de hablante (speaker recognition).
- Scoring de verificación con PFAS (Parameter-Free Attentive Scoring) y cabeza GE2E.
- Capacidad de puntuación multi-utterance (métricas de 1-utt y 3-utt documentadas).
- Robustez limitada por diversidad de hablantes reducida (232).
- No soporta tool calling, ni agentes, ni visión, ni audio generativo; es exclusivamente un modelo de representación para audio.

## Casos de uso

- Verificación de identidad en aplicaciones de acceso por voz: comparar el embedding coseno de un utterance contra el perfil del usuario; es adecuado por su ligereza (1,24 M parámetros) y bajo coste en CPU.
- Experimentación en pipelines de JAX/Flax: sirve como referencia reproducible para comparar variantes (ATP, PFAS, Dr-Vectors) dentro del banco de pruebas de FlaxSpeaker.
- Validación de infraestructura de evaluación: su `eval_results.json` con EER, minDCF y ROC-AUC permite comprobar la reproducibilidad de métricas antes de escalar a corpus mayores.
- Embeddings para clustering de hablantes en grabaciones de pocos interlocutores: utilizable en análisis de reuniones o entrevistas con número reducido de hablantes.
- Segmentación de audio por locutor en prototipos: permite generar vectores de 192 dims y agrupar por similitud con herramientas externas (por ejemplo, clustering k-means).
- Pruebas de integración de la librería `flaxspeaker`: sirve de *fixture* para validar frontends de audio, VAD y CMVN en entornos de desarrollo.
- Baseline de referencia en comparaciones controladas: su EER de 13,53% (1-utt) y 8,10% (3-utt) en LibriSpeech permite contrastar mejoras de arquitectura.

## Benchmarks y rendimiento

El único dato facilitado por el autor son métricas in-domain sobre LibriSpeech y una evaluación en un subconjunto de VoxCeleb1-O. Los resultados de trayectoria:

| Metrica | Paso 400 | Paso 2000 | Paso 2400 (final) |
|---|---|---|---|
| EER 1-utt (in-domain) | 22,03% | 14,00% | 13,53% |
| EER 3-utt (in-domain) | 18,20% | 8,50% | 8,10% |
| Universal Pooled final (1-utt / 3-utt) | — | — | 21,35% / 17,00% |

Reportes indicados por el autor: desviación estándar entre semillas 0-2 de EER 1-utt de 0,08-0,41% absoluto; intervalo de confianza bootstrap al 95% (8.000 ensayos) de ±0,8%. El `eval_results.json` contiene EER, minDCF, ROC-AUC, ICs bootstrap y una evaluación en subconjunto de 10 hablantes de VoxCeleb1-O, aunque no se detallan sus valores aquí.

Como referencia orientativa (no del modelo), el autor cita ~0,9% EER para ECAPA-TDNN en VoxCeleb1-O (Desplanques et al., 2020) y ~2% para sistemas sub-1M parámetros (Wang et al., EfficientTDNN, 2022).

## Requisitos de hardware

- VRAM estimada: mínima. Con 1,24 M parámetros, los pesos ocupan aproximadamente 5 MB en fp32 (2,5 MB en fp16). Es viable en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX 3060, RTX 4090) es más que suficiente. También funciona en CPU.
- Cabe en cualquier GPU consumer y en entornos sin GPU dedicada.
- Opciones de despliegue: la librería `flaxspeaker` sobre JAX/Flax. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni otros servidores de inferencia.
- Latencia y throughput: no disponibles. El entrenamiento se ejecutó en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | EER (VoxCeleb1-O) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_transformer_small_ge2e` (este) | 1,24 M | Recortes variables 90-180 tramas | 13,53% 1-utt / 8,10% 3-utt (in-domain); subconjunto VoxCeleb1-O 10 hablantes | Apache-2.0 | Hugging Face + GitHub + PyPI |
| ECAPA-TDNN (referencia citada) | No disponible | — | ~0,9% | Según implementación | No es este paquete |
| EfficientTDNN sub-1M (referencia citada) | <1 M | — | ~2% | Según implementación | No disponible |
| GE2E (Wan et al., 2018) | No disponible | — | — | No aplica (paper) | Metodología base |

Comparativa orientativa: los sistemas industriales sobre VoxCeleb2-dev (5.994 hablantes, ~1,1 M utterances) alcanzan EER muy inferior a este *checkpoint*; este modelo está pensado para comparaciones relativas controladas dentro de FlaxSpeaker, no como SOTA.

## Limitaciones y advertencias

- EER elevado (13,53% 1-utt in-domain) por entrenamiento sobre solo 232 hablantes; no es apto como sistema de seguridad sin más entrenamiento.
- El autor advierte explícitamente de que no es producto oficial de Google y de que los resultados de los papers originales usan infraestructura y datos internos no reproducidos aquí.
- No es un `AutoFeatureExtractor` de Hugging Face: requiere el frontend propio de `flaxspeaker`, lo que limita su uso directo con pipelines estándar.
- Sesgos no evaluados en la información disponible; entrenamiento exclusivamente en LibriSpeech (inglés), lo que puede degradar rendimiento en otros idiomas o acentos.
- Riesgo de alucinación no aplica directamente (modelo de embeddings), pero la calidad de similitud depende de la coincidencia de dominio.
- Licencia Apache-2.0 permite uso comercial con atribución y avisos correspondientes; no obstante, el propio autor desaconseja interpretarlo como sistema de producción.
- Requiere `flaxspeaker >= 0.9.0`; incompatibilidades de versión pueden afectar la reproducibilidad de métricas.
- No se documentan cuantizaciones ni optimizaciones; la latencia real no está medida.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ls_transformer_small_ge2e
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub: https://github.com/wq2012/FlaxSpeaker
- PyPI: https://pypi.org/project/flaxspeaker/
- GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
