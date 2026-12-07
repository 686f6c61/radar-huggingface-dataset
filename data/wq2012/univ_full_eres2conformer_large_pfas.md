# wq2012/univ_full_eres2conformer_large_pfas

## Resumen

`univ_full_eres2conformer_large_pfas` es un modelo de verificación e identificación de hablante (speaker verification / speaker recognition) implementado en JAX/Flax por el autor `wq2012` dentro del proyecto FlaxSpeaker. No es un modelo de lenguaje: su función es extraer embeddings de audio de 1280 dimensiones que representan la identidad del hablante, y puntuar pares de audios para decidir si pertenecen a la misma persona. El checkpoint es una reimplementación desde cero, basada exclusivamente en papers publicados, de los algoritmos GE2E, Dr-Vectors, ATP y PFAS, sin código ni datos propietarios de Google.

La arquitectura combina un backbone `eres2conformer` en variante `large` con un pooling temporal híbrido (`hybrid_pfas`) y un objetivo de entrenamiento de Extended-Set Softmax con mezcla de row-softmax. El modelo final tiene 41.979.244 parámetros de inferencia (encoder más cabeza de scoring, excluyendo los pesos del clasificador usados solo en entrenamiento) y un tamaño de repositorio de 0,3 GB. Se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que ofrece una alternativa abierta y reproducible en el ecosistema JAX para tareas de biometría de voz, entrenada sobre un pool universal multi-corpus (VoxCeleb1/2, CN-Celeb1/2 y LibriSpeech 960h) con 12.193 hablantes y 1.708.852 utterances limpias, lo que permite usarlo como extractor de características en pipelines de verificación de hablante sin depender de infraestructura propietaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `eres2conformer` (variante `large`), backbone transformer convolucional con pooling temporal `hybrid_pfas` |
| Parametros totales | 42.051.884 (safetensors); 41.979.244 de inferencia (encoder + cabeza de scoring, excluye clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de crops de entrenamiento U(168, 240) frames) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y msgpack; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (entrenado con corpus multilingües: inglés en VoxCeleb/LibriSpeech, chino en CN-Celeb) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors`, `flax_model.msgpack`, `config.json`, `eval_results.json` |
| Dimension de embedding | 1280 |
| Frontend de audio | Mel log-natural de 80 dims @ 16 kHz + VAD por energia + CMVN (`flaxspeaker.AudioFrontend`, no es un `AutoFeatureExtractor` de HF) |
| Objetivo de entrenamiento | Extended-Set Softmax mezclado (0,50 row-softmax + 0,50 extended-set con desplazamiento -log N) |
| Scorer de verificacion | Híbrido coseno + PFAS-SN, alpha = 0,4018 (coseno 256-D + 8 claves x (32 + 96)) |
| Libreria | `flaxspeaker >= 0.8.0` |
| Pipeline HF | `feature-extraction` |

## Arquitectura y entrenamiento

El modelo usa un backbone `eres2conformer` en configuración `large`, una arquitectura que combina capas convolucionales con bloques transformer para procesar representaciones Mel de audio. Sobre el encoder se aplica un pooling temporal `hybrid_pfas`, que combina attentive temporal pooling con parameter-free attentive scoring, y una cabeza de scoring híbrida que mezcla similitud coseno (256-D) con PFAS-SN (8 claves de 32 + 96 dimensiones) mediante un peso alpha de 0,4018. La salida es un embedding de 1280 dimensiones por utterance.

El entrenamiento se realizó durante 24.000 pasos de gradiente con batch de 512 utterances (semilla 42, warmup de 400 pasos), lo que equivale a aproximadamente 7,19 épocas sobre el pool universal. Los datos son VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h, con 12.193 hablantes base y 1.708.852 utterances limpias, ampliadas con perturbación de velocidad de 3 vías y augmentación MUSAN/RIR. Se garantiza cero solapamiento de hablantes con los conjuntos de evaluación. El checkpoint se entrenó con crops de longitud variable U(168, 240) frames y máscara de validez exacta; la model card documenta una verificación de reproducibilidad del loss en el paso 0 con una diferencia de 0,0008 respecto al valor archivado en TPU bfloat16.

## Capacidades

- Extracción de embeddings de hablante de 1280 dimensiones a partir de audio.
- Verificación de hablante uno a uno (misma persona / distinta persona) con puntuación híbrida coseno + PFAS.
- Identificación de hablante por comparación contra un conjunto de embeddings de enrolamiento.
- Puntuación con normalización adaptativa (AS-Norm) y con QMF (quality measure functions) según la model card.
- Funcionamiento zero-shot sobre hablantes no vistos en entrenamiento.
- Procesamiento de audio a 16 kHz con frontend Mel de 80 dimensiones, VAD y CMVN integrados.
- No soporta tool calling, agentes, generación de texto, visión ni audio generativo: es un extractor de características de audio.
- Capacidad multilingüe limitada a los dominios de entrenamiento (inglés y chino principalmente).

## Casos de uso

- Verificación biométrica de acceso: el modelo permite comparar la voz de un usuario enrolado con una muestra entrante y obtener una puntuación de similitud, adecuado por su EER bajo en condiciones controladas y su licencia Apache 2.0 para integración comercial.
- Autenticación por voz en aplicaciones móviles: el embedding de 1280 dimensiones es compacto y permite almacenar plantillas de usuario en servidor sin conservar el audio original.
- Diarización de reuniones: combinado con un segmentador, los embeddings permiten agrupar intervenciones por hablante en grabaciones multi-participante; el entrenamiento sobre VoxCeleb y CN-Celeb cubre variabilidad de canal y acento.
- Control de calidad de locutores en doblaje y podcasting: detectar si dos tomas pertenecen al mismo locutor antes de publicar, usando la puntuación híbrida coseno + PFAS.
- Filtrado de audios duplicados o suplantación en plataformas de contenido: comparar muestras sospechosas contra un registro de voces conocidas mediante identificación uno a muchos.
- Investigación en biometría de voz: el checkpoint sirve como baseline reproducible en JAX/Flax para experimentos de pérdidas (GE2E, Dr-Vectors, PFAS) y de pooling, con métricas archivadas en `eval_results.json`.
- Detección de fraude en call centers: verificar que la voz del cliente coincide con la registrada en llamadas previas para prevenir suplantaciones.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks de verificación de hablante zero-shot con columnas de EER bruto, EER con AS-Norm, EER con AS-Norm + QMF, minDCF@0.01 y ROC-AUC, pero los valores numéricos no están presentes en la información proporcionada (la tabla aparece truncada). Los conjuntos de evaluación citados son VoxCeleb1-O, CN-Celeb y LibriSpeech, con 8.000 trials y un subconjunto de 10 hablantes de VoxCeleb1-O. La model card indica que la desviación estándar entre semillas del EER agrupado de 1 utterance es de 0,08-0,41 % absoluto y que el intervalo de confianza bootstrap del 95 % tiene una semianchura de aproximadamente 0,8 %.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 42 M de parámetros (~0,17 GB en float32, ~0,08 GB en bfloat16); con activaciones y buffers de audio la huella es inferior a 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, RTX 4090, RTX 3090, RTX 2080 Ti o superiores son más que suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4060, etc.) e incluso en CPU para inferencia por utterance.
- Opciones de despliegue: la librería oficial es `flaxspeaker` (JAX/Flax); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que están orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / embedding | Licencia | Disponibilidad |
|---|---|---|---|---|
| `univ_full_eres2conformer_large_pfas` | 42 M | embedding 1280-D, audio 16 kHz | Apache 2.0 | Hugging Face + PyPI (`flaxspeaker`) |
| ECAPA-TDNN (SpeechBrain) | ~20 M (variantes) | embedding 192-D | Apache 2.0 | Hugging Face + SpeechBrain |
| WavLM / X-Vector (Microsoft) | variable (hasta 300 M+) | embedding variable | MIT / otras | Hugging Face |
| ResNet-based speaker models (VoxCeleb) | ~20-30 M | embedding 256-512-D | variable | Repositorios académicos |

La comparación cuantitativa de EER y minDCF no está disponible en la información proporcionada; los valores de la tabla de benchmarks de la model card aparecen truncados. La ventaja principal de este checkpoint frente a alternativas es su implementación nativa en JAX/Flax y su licencia Apache 2.0 sin restricciones de uso comercial.

## Limitaciones y advertencias

- No es un producto oficial de Google; es una reimplementación independiente y el autor lo declara explícitamente.
- El modelo está entrenado sobre corpus de audio (VoxCeleb, CN-Celeb, LibriSpeech); su rendimiento fuera de esos dominios (audio telefónico, ruido industrial, idiomas no cubiertos) puede degradarse.
- No se documentan sesgos demográficos específicos, pero los corpus de entrenamiento (VoxCeleb, CN-Celeb, LibriSpeech) tienen sesgos conocidos de género, edad y acento que pueden propagarse.
- Riesgo de falsos positivos y negativos en verificación biométrica; no debe usarse como único factor de autenticación en sistemas críticos.
- El frontend de audio no es un `AutoFeatureExtractor` de Hugging Face; requiere usar `flaxspeaker.AudioFrontend` para obtener resultados reproducibles.
- La model card advierte de que los pesos se entrenaron con crops de longitud variable U(168, 240); usar crops fijos de 240 frames produce un loss en el paso 0 más alejado del archivado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No se dispone de información sobre cuantizaciones optimizadas ni sobre latencia en producción.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_large_pfas
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
