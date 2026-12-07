# wq2012/univ_full_eres2conformer_v2_pfas

## Resumen

`univ_full_eres2conformer_v2_pfas` es un modelo de verificación e identificación de hablante (speaker verification/recognition) desarrollado por el autor independiente `wq2012` como parte de la biblioteca FlaxSpeaker. No es un modelo de lenguaje generativo, sino un extractor de embeddings de hablante: recibe audio y produce una representación vectorial de 1280 dimensiones que permite decidir si dos fragmentos de audio pertenecen a la misma persona. Está implementado en JAX/Flax y se distribuye con pesos en SafeTensors y Msgpack.

El checkpoint es una reimplementación desde cero, basada únicamente en artículos publicados, de algoritmos de reconocimiento de hablante: GE2E, Dr-Vectors, ATP (pooling atencional) y PFAS (Parameter-Free Attentive Scoring). El autor declara explícitamente que no es un producto oficial de Google y que no se usó código ni datos propietarios. La arquitectura backbone es ERes2Conformer en variante `large`, con pooling temporal híbrido `hybrid_pfas` y función de pérdida Extended-Set Softmax.

El modelo tiene 46,5 millones de parámetros de inferencia (encoder más cabeza de scoring, excluyendo los pesos del clasificador usados solo en entrenamiento), un tamaño de repositorio de 0,4 GB y está entrenado sobre un pool multilingüe y multidominio de 12.193 hablantes y 1.708.852 enunciados limpios procedentes de VoxCeleb1/2, CN-Celeb 1+2 y LibriSpeech 960h. Es relevante para quien necesite un sistema de biometría de voz reproducible en JAX, con licencia Apache 2.0 y sin dependencia de infraestructura propietaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERes2Conformer (`large`) con pooling temporal `hybrid_pfas` |
| Parametros totales | 46.547.210 (según safetensors); 46.469.194 de inferencia (encoder + cabeza de scoring, sin clasificador de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana fija; entrenado con recortes variables U(168, 240) frames y máscara de validez exacta |
| Tipos de cuantizacion | No disponible (pesos en safetensors y msgpack; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | No disponible explícitamente; el entrenamiento cubre corpus en inglés (VoxCeleb, LibriSpeech) y chino (CN-Celeb) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |

## Arquitectura y entrenamiento

El backbone es un ERes2Conformer en configuración `large`, una arquitectura híbrida que combina bloques convolucionales con atención de tipo Conformer para extraer representaciones acústicas robustas. Sobre el encoder se aplica un pooling temporal `hybrid_pfas`, que combina atención PFAS con agregación estadística, y una cabeza de scoring híbrida que mezcla similitud coseno de 256 dimensiones con PFAS de 8 claves × (32 + 96), ponderadas con alpha = 0,4368. La dimensión de salida del embedding es 1280. El frontend de audio es un Mel logarítmico natural de 80 dimensiones a 16 kHz con VAD a nivel de frame y CMVN, implementado en `flaxspeaker.AudioFrontend` y no como `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se realizó durante 24.000 pasos de gradiente con batch de 512 enunciados (aproximadamente 7,19 épocas), warmup de 400 pasos y semilla 42, sobre 12.193 hablantes base y 1.708.852 enunciados limpios, expandidos mediante perturbación de velocidad en tres vías y aumentación con MUSAN y RIR. La función de pérdida es una variante propia de Extended-Set Softmax (0,50 row-softmax + 0,50 extended-set con desplazamiento de logit −log N), que el autor aclara que no coincide con la ecuación 2 del artículo original. El checkpoint se entrenó con recortes variables U(168, 240) frames; el autor documenta la reproducibilidad mediante huellas de pérdida en el paso 0 (0,2956 archivado frente a 0,2946 con recortes variables y 0,2974 con recortes fijos de 240 frames) y reporta una desviación estándar entre semillas de 0,08–0,41 % absoluto en EER agrupada, con un intervalo de confianza bootstrap del 95 % de ±0,8 % sobre 8.000 ensayos.

## Capacidades

- Extracción de embeddings de hablante de 1280 dimensiones a partir de audio.
- Verificación de hablante (1:1): compara dos audios y devuelve una puntuación de similitud.
- Reconocimiento de hablante (1:N) mediante comparación de embeddings contra una galería.
- Puntuación híbrida coseno + PFAS-SN con normalización adaptativa de puntuaciones (AS-Norm).
- Agregación multi-utterance (se documentan métricas de 1-utt y 3-utt).
- Frontend de audio integrado con VAD y CMVN, sin dependencia de extractores de Hugging Face.
- No soporta tool calling, agentes, generación de texto, visión ni audio-a-texto; es exclusivamente un modelo de representación de audio.
- Capacidades multilingües limitadas a los dominios vistos en entrenamiento (inglés y chino), sin declaración formal de cobertura idiomática.

## Casos de uso

- Verificación biométrica de acceso: el modelo compara un audio de enrolamiento con uno de prueba y devuelve una puntuación calibrada, adecuada para autenticación por voz en aplicaciones con umbral ajustable.
- Deduplicación de locutores en archivos de audio: extraer embeddings de cada segmento y agrupar por similitud permite consolidar voces repetidas en grandes catálogos de podcast o entrevistas.
- Diarización asistida: combinado con un segmentador, los embeddings de 1280 dimensiones permiten asignar etiquetas de hablante consistentes a lo largo de una reunión o llamada.
- Análisis forense de audio: la normalización AS-Norm y las métricas minDCF documentadas facilitan umbrales operativos en escenarios de comparación de voces.
- Control de calidad en centros de contacto: verificar que el agente que atiende coincide con el locutor enrolado, o detectar suplantaciones en grabaciones.
- Investigación reproducible en JAX: al ser una reimplementación abierta con pesos y configuración completos, sirve como base para experimentos de pérdidas, pooling y scoring sin depender de frameworks propietarios.
- Filtrado de datos para entrenamiento de ASR: identificar y separar hablantes en corpus masivos antes de transcribir o entrenar modelos de voz.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks de verificación zero-shot con columnas de EER crudo, EER con AS-Norm, minDCF y subconjunto VoxCeleb1-O de 10 hablantes, pero el contenido de la tabla aparece truncado en la información proporcionada y no se dispone de las cifras completas. El autor referencia `eval_results.json` con métricas multi-dominio (EER 1-utt y 3-utt, minDCF, ROC-AUC e intervalos bootstrap del 95 %), aunque los valores numéricos no están disponibles en el material recibido.

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 46,5 M de parámetros; en FP32 ocupa aproximadamente 186 MB de pesos, y en BF16/FP16 unos 93 MB. Sumando activaciones y buffers de audio, cabría en menos de 1 GB para inferencia por utterance.
- GPU recomendadas: cualquier GPU moderna es suficiente; el entrenamiento se realizó en TPU con bfloat16, pero la inferencia no requiere aceleradores de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: la vía oficial es la biblioteca `flaxspeaker` (>= 0.8.0) con JAX/Flax, mediante `load_pretrained` o el script `scripts/inference.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `univ_full_eres2conformer_v2_pfas` (este) | 46,5 M | Audio 16 kHz, recortes 168–240 frames | Speaker verification/recognition | Apache 2.0 | Hugging Face + PyPI |
| ECAPA-TDNN (referencia habitual en speaker verification) | ~20 M típicamente | Audio 16 kHz, ventanas de ~2–3 s | Speaker verification | Varía según checkpoint | Múltiples checkpoints en la comunidad |
| WavLM-based speaker models | ~90 M+ (base) | Audio 16 kHz | Speaker verification, diarización | Varía según checkpoint | Hugging Face |
| X-vector / TDNN clásicos | ~5 M | Audio 16 kHz | Speaker recognition | Varía | Kaldi recipes |

La comparación cuantitativa de rendimiento con estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un producto oficial de Google; el autor lo declara explícitamente y no ofrece garantías de soporte.
- El modelo está entrenado sobre corpus de inglés y chino; su comportamiento en otros idiomas no está documentado y puede degradarse.
- Riesgo de sesgo demográfico y de canal: al depender de VoxCeleb, CN-Celeb y LibriSpeech, puede rendir peor en condiciones acústicas, edades, géneros o dispositivos poco representados.
- No se documentan evaluaciones de equidad ni de robustez ante ataques de suplantación (replay, voz sintética); no debe usarse como única barrera de seguridad.
- La ventana de entrada está ligada a recortes de 168–240 frames; audios muy cortos o muy largos requieren segmentación externa.
- El frontend no es un `AutoFeatureExtractor` de Hugging Face, lo que impide usarlo con pipelines estándar de `transformers` sin adaptación.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni asume responsabilidad por el uso biométrico.
- La tabla de benchmarks de la model card está truncada en la información disponible, lo que impide verificar el rendimiento absoluto frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_v2_pfas
- Colección FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
