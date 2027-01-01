# wq2012/univ_full_eres2conformer_v2_pfas

## Resumen
`univ_full_eres2conformer_v2_pfas` es un modelo de extracción de embeddings de locutor (speaker embeddings) para verificación e identificación de hablantes, publicado por el usuario `wq2012` dentro del proyecto FlaxSpeaker. Está implementado en JAX/Flax y emplea un backbone **ERes2Conformer** en variante `large`, con pooling temporal **hybrid_pfas** (Cosine + PFAS-SN) y una función de pérdida **Extended-Set Softmax** en su variante FlaxSpeaker (0,50 row-softmax + 0,50 extended-set con desplazamiento `-log N` en los logits).

Se trata de un checkpoint "flagship" entrenado desde cero sobre datos abiertos: VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h, con 12.193 locutores y 1.708.852 utterances limpias, ampliadas con perturbación de velocidad a 3 vías y MUSAN/RIR. El modelo produce representaciones de dimensión 1280 y cuenta con unos 46,5 millones de parámetros de inferencia (encoder + cabezal de scoring).

Su relevancia actual radica en que es una reimplementación abierta (Apache-2.0) de algoritmos de reconocimiento de locutor (GE2E, Dr-Vectors, ATP, PFAS) escrita únicamente a partir de los papers publicados, lo que permite reproducir y evaluar pipelines de verificación biométrica sobre modelos de habla con soporte nativo en JAX, sin depender de frameworks propietarios. Fecha de creación del repositorio: 22 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERes2Conformer (variante `large`), backbone de tipo Conformer con pooling temporal hybrid_pfas |
| Parametros totales | 46.547.210 (según metadatos del Hub); 46.469.194 parámetros de inferencia (encoder + cabezal de scoring, excluyendo clasificadores de entrenamiento) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Ventana de entrada basada en audio; durante el entrenamiento se usaron recortes variables de 168 a 240 frames. Longitud máxima de contexto no disponible explícitamente |
| Tipos de cuantizacion | No disponible (pesos en safetensors y Flax msgpack en precisión de entrenamiento; no se documentan esquemas de cuantización) |
| Idiomas soportados | Multicorpus multilingüe (inglés en VoxCeleb y LibriSpeech, chino en CN-Celeb), aunque no se publica una lista oficial de idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` y `flax_model.msgpack` (a partir de `flaxspeaker >= 0.9.0`) |

Datos adicionales: dimensión de representación de salida 1280; frontend de audio propio (`flaxspeaker.AudioFrontend`) de 80-dim natural-log Mel a 16 kHz, VAD por energía a nivel de frame y CMVN. Repositorio de ~0,4 GB.

## Arquitectura y entrenamiento
El backbone es un **ERes2Conformer** (`large`), un conformer con mecanismos de atención relativa en el dominio espectral, documentado en [arXiv:2203.05642](https://arxiv.org/abs/2203.05642) y en la genealogía de ERes2Net/ERes2Conformer del proyecto. El pooling temporal es **hybrid_pfas**, que combina una puntuación coseno de 256 dimensiones con una rama PFAS-SN (8 claves × (32 + 96)), fusionadas con `alpha = 0,4368` según `(1 - alpha)*cos + alpha*PFAS`. La pérdida de entrenamiento es **Extended-Set Softmax** en variante FlaxSpeaker (no es exactamente la ecuación 2 del paper original).

El entrenamiento se realizó durante **24.000 pasos** con batch de 512 utterances y warmup de 400 pasos, semilla 42, sobre el corpus completo (VoxCeleb1/2 + CN-Celeb1/2 + LibriSpeech 960h), con recortes variables `U(168, 240)` y máscara de validez exacta. La convergencia se documenta con un fingerprint de pérdida en step-0 (0,2956 archivado; 0,2946–0,2974 reproducido según régimen de recorta). En el régimen convergente `S_safe`, la desviación estándar entre semillas (0–2) del EER pooled 1-utt es de 0,08–0,41 % absoluto, con un intervalo de confianza bootstrap del 95 % de ±0,8 % con 8.000 ensayos. El autor declara explícitamente que el checkpoint no es un producto oficial de Google y que no se usaron datos ni código propietarios en su entrenamiento.

## Capacidades
- Extracción de embeddings de locutor de dimensión 1280 para verificación e identificación de hablantes.
- Verificación de hablantes con scoring híbrido Cosine + PFAS-SN mediante `model.verify(..., calibrate=True)`.
- Diarización de hablantes (herramienta `flaxspeaker diarize` con salida RTTM).
- Reconocimiento de hablantes en múltiples dominios (inglés y chino) gracias al entrenamiento multicorpus.
- Funciona sobre audio de 16 kHz con el frontend propio de la librería (no es un `AutoFeatureExtractor` de Hugging Face).
- Soporte de inferencia en JAX/Flax con ejecución distribuida y en bfloat16.
- No soporta generación de texto, análisis semántico, tool calling ni razonamiento simbólico: es un modelo exclusivamente de extracción de características acústicas.

## Casos de uso
- Verificación biométrica de acceso: el modelo extrae un embedding de 1280 dimensiones de la grabación de enrolamiento y compara contra la del intento, con umbral calibrado mediante `verify(..., calibrate=True)`; adecuado por su EER y minDCF evaluados sobre VoxCeleb1-O.
- Diarización de reuniones grabadas: usando `flaxspeaker diarize`, segmenta y etiqueta quién habla en cada tramo de un `meeting.wav` y exporta a RTTM para integrarlo en transcripción automática.
- Antifraude en atención al cliente: comprobar que el locutor de una llamada coincide con el cliente registrado; el modelo funciona bien en condiciones ruidosas porque se entrenó con MUSAN y RIR.
- Control de calidad en centros de contacto: agrupar llamadas por operador mediante clustering de embeddings para detectar suplantaciones o auditar la atribución de llamadas.
- Sistemas de identificación de locutor en dispositivo (edge): con ~46 M parámetros y tamaño de repo de 0,4 GB, es viable ejecutar inferencia en hardware moderado con JAX, útil en asistentes domésticos.
- Investigación académica en biometría de voz: por la reimplementación abierta y reproducible del pipeline (pérdidas GE2E/Dr-Vectors/PFAS), es una base para comparar algoritmos de pooling y pérdidas sobre los mismos datos.
- Búsqueda de los "top-N" hablantes en archivos: indexar embeddings de un archivo de audio extenso y recuperar los fragmentos más próximos a un locutor consulta usando el coseno.

## Benchmarks y rendimiento
El repositorio incluye `eval_results.json` con métricas multi-dominio (EER 1-utt y 3-utt, minDCF, ROC-AUC e intervalos de confianza bootstrap del 95 %) así como el subconjunto de 10 hablantes de VoxCeleb1-O. Sin embargo, los valores numéricos concretos no se reproducen en la information proporcionada, por lo que:

No se han publicado resultados de benchmarks en la informacion disponible (los valores están en el archivo `eval_results.json` del repositorio).

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,2–0,4 GB en fp32 con 46,5 M parámetros; ~0,1–0,2 GB en bfloat16 (no incluye activaciones de atencción sobre audio largo, que dependen de la duración).
- GPU recomendadas: cualquier GPU con soporte JAX (A100, H100, RTX 4090, RTX 3090, L4). No se documentan números de throughput en la información disponible.
- Cabe en GPU de consumo: sí, cabe con holgura en tarjetas con 8 GB o más (RTX 3060/4070/4090) y en Apple Silicon vía JAX-Metal.
- Opciones de despliegue: la librería oficial `flaxspeaker` (JAX/Flax), con API Python (`load_pretrained`, `extract_embedding`, `verify`) y CLI (`flaxspeaker verify`, `flaxspeaker diarize`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI por no tratarse de un LLM.
- Latencia y throughput: no disponibles explícitamente en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pooling | Licencia | Disponibilidad |
|---|---|---|---|---|
| ERes2Conformer (referencia del paper, datos internos Google) | `large`, ~40–50 M | Conformer + pooling estándar | No abierta como checkpoint | Solo paper, [arXiv:2203.05642](https://arxiv.org/abs/2203.05642) |
| ECAPA-TDNN (Checkpoint público) | ~20 M típico | TDNN + attentive stats pooling | Varía | Disponible en distintos repositorios de speakers |
| WavLM + Fine-tuning (ECAPA, etc.) | Típicamente >90 M | WavLM base/large + cabezal | Apache-2.0 / MIT según versión | Hugging Face (`microsoft/wavlm-*`) |
| **univ_full_eres2conformer_v2_pfas** | 46,5 M | Conformer + hybrid_pfas | Apache-2.0 | Hugging Face + GitHub + PyPI |

No se dispone de números publicados de los modelos comparados dentro de la información proporcionada, por lo que las cifras de la tabla son orientativas y se limitan a parámetros de arquitectura y licencias.

## Limitaciones y advertencias
- Sesgos: el modelo se entrenó con VoxCeleb y CN-Celeb, dominados por audio de habla del inglés y del chino; el rendimiento fuera de esos idiomas y dominios no se evalúa.
- Riesgo de alucinación: no aplica en sentido generativo (el modelo produce embeddings, no texto), pero sí existe riesgo de **falsos positivos/negativos** en verificación por sus EER/minDCF de referencia, que deben usarse para fijar umbrales en producción.
- Restricción de licencia: Apache-2.0 permite uso comercial, pero el autor indica explícitamente que no es un producto oficial de Google.
- Caveat de producción: el modelo depende de un frontend propio (`flaxspeaker.AudioFrontend`) que **no** es un `AutoFeatureExtractor` de Hugging Face; es obligatorio usar `flaxspeaker >= 0.9.0`. Requiere audio a 16 kHz.
- Evaluación condicionada al régimen de recorte usado en el pipeline (variable o fijo con `U(168, 240)`); el config publicado asume `variable_length_training: true`.
- No apto para tareas de reconocimiento del habla ni comprensión semántica; es solo extracción de embeddings.
- Incertidumbre de mediciones: los CI bootstrap tienen ±0,8 % absoluto de ancho medio con 8.000 ensayos; la variabilidad entre semillas es 0,08–0,41 % absoluto.
- Los idiomas soportados aparecen como "no disponibles" en los metadatos de Hugging Face aunque implícitamente cubra inglés y chino.

## Enlaces
- [Hugging Face: wq2012/univ_full_eres2conformer_v2_pfas](https://huggingface.co/wq2012/univ_full_eres2conformer_v2_pfas)
- [Colección FlaxSpeaker Core Flagships](https://huggingface.co/collections/wq2012/flaxspeaker)
- [Repositorio GitHub: wq2012/FlaxSpeaker](https://github.com/wq2012/FlaxSpeaker)
- [Paquete PyPI: flaxspeaker](https://pypi.org/project/flaxspeaker/)
- [GE2E: Generalized End-to-End Loss for Speaker Verification](https://arxiv.org/abs/1710.10467)
- [Dr-Vectors: Decision Residual Networks and an Improved Loss for Speaker Recognition](https://arxiv.org/abs/2104.01989)
- [ATP: Attentive Temporal Pooling for Conformer-based Streaming Language Identification](https://arxiv.org/abs/2202.12163)
- [PFAS: Parameter-Free Attentive Scoring for Speaker Verification](https://arxiv.org/abs/2203.05642)
- [Paper de referencia ERes2Conformer](https://arxiv.org/abs/2612.45261)
