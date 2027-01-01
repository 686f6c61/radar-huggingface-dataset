# wq2012/univ_full_conformer_large_arcface

## Resumen
`univ_full_conformer_large_arcface` es un modelo de extracción de embeddings de locutor (speaker embeddings) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker. Su función es transformar una grabación de voz en un vector de 256 dimensiones que permite verificar o identificar a un locutor mediante similitud coseno. Resuelve el problema de la verificación e identificación de hablantes en entornos multilingües y multicorpus, con una ventana de contexto de audio variable y entrenamiento sobre 12.193 locutores procedentes de VoxCeleb1/2, CN-Celeb 1 y 2 y LibriSpeech 960h.

La arquitectura es un encoder Conformer de tamaño `large` con pooling temporal atencional (ATP) y cabeza de clasificación ArcFace (también compatible con GE2E y PFAS en los mismos pesos), entrenado con 81.000 pasos de gradiente y batch de 512. El modelo está implementado desde cero en JAX/Flax, no es un producto oficial de Google, y se publica como checkpoint de referencia dentro del FlaxSpeaker Ablation Zoo: el propio autor recomienda las variantes ERes2Conformer para despliegues nuevos de producción.

Es relevante ahora porque cubre cuatro corpus (VoxCeleb1/2, CN-Celeb 1/2 y LibriSpeech 960h) con cero solapamiento de locutores frente a los conjuntos de evaluación, ofrece exportaciones TFLite (fp32 e int8) para ejecución en dispositivos y publica métricas EER, minDCF y ROC-AUC con intervalos de confianza bootstrap en `eval_results.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (`large`), pooling temporal atencional (ATP), cabeza ArcFace / GE2E / PFAS |
| Parametros totales | 22.005.636 de inferencia (encoder + cabeza de scoring; excluye los pesos del clasificador usados solo en entrenamiento); 22.007.684 según metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Audio variable; hasta 3000 frames (~30 s) en inferencia JAX con máscara. Exportación TFLite con ventana fija sin máscara de 180 frames (1,8 s) |
| Tipos de cuantizacion | Float32 y bfloat16 (entrenamiento en TPU bfloat16); exportaciones TFLite fp32 e int8 para el encoder |
| Idiomas soportados | no disponible (el modelo opera sobre características acústicas; el entrenamiento combina corpus en inglés, chino y multilingües) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (SafeTensors), `flax_model.msgpack` (Flax nativo), `model_fp32.tflite` y `model_int8.tflite` (encoder, ventana fija de 180 frames) |

## Arquitectura y entrenamiento
El encoder es un Conformer `large` que consume un frontend acústico propio de FlaxSpeaker: 80 dimensiones Mel en escala de logaritmo natural a 16 kHz, detección de actividad de voz a nivel de frame y normalización CMVN. No es un `AutoFeatureExtractor` de Hugging Face. Sobre las representaciones del encoder se aplica pooling temporal atencional (ATP), técnica tomada del trabajo de identificación de idioma en audio largo (arXiv:2202.12163), y la cabeza de entrenamiento es ArcFace, con cabezas GE2E (`w,b`), Dr-Vector y PFAS incluidas en los mismos pesos.

El entrenamiento se realizó durante 81.000 pasos de gradiente (warmup de 3000 pasos, batch de 512, semilla 42), lo que equivale a unas 85,97 épocas sobre 464.557 enunciados limpios de 12.193 locutores base (VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1 y 2, LibriSpeech 960h), expandidos con perturbación de velocidad en 3 vías y aumentación MUSAN/RIR. Los recortes de entrenamiento son de longitud variable `U(140, 200)` frames con máscara de validez exacta (`variable_length_training: true` en `config.json`). El autor publica huellas de loss en paso 0 para reproducibilidad: 12,5414 archivado, 12,5421 con los recortes variables actuales y 12,6062 con recortes fijos de 200 frames (coincidencia `variable_approx`). La desviación estándar entre semillas 0 a 2 del EER agrupado con 1 utterance es de 0,08-0,41 % absoluto, mientras que el intervalo bootstrap de 8000 ensayos al 95 % tiene una semianchura de ~0,8 %.

## Capacidades
- Extracción de embeddings de locutor de 256 dimensiones a partir de audio a 16 kHz.
- Verificación de locutor (misma persona o distinta) mediante similitud coseno entre embeddings.
- Identificación de locutor por comparación frente a una galería de enrolamiento.
- Evaluación multiutterance (métricas con 1 y 3 utterances por lado).
- Score coseno con puntuación PFAS y opción de vector de decisión Dr-Vector.
- Detección de actividad de voz y normalización CMVN integradas en el frontend.
- Funciona sobre audio de duración variable en inferencia JAX (hasta 30 s con máscara) y sobre ventana fija de 1,8 s en los modelos TFLite.
- No ofrece generación de texto, tool calling, capacidades de agente, multilingüe conversacional ni visión: es un modelo exclusivamente de representación acústica de hablante.

## Casos de uso
- Control de acceso por voz: se enrola al usuario con varias grabaciones y se compara el embedding de 256 dimensiones del turno de entrada con la plantilla mediante similitud coseno, umbralizado con las curvas EER/minDCF disponibles en `eval_results.json`.
- Verificación biométrica en call centers bancarios: se ejecuta en el backend junto a la transcripción ASR; el modelo aporta un score de locutor independiente del contenido semántico.
- Diarización de reuniones como componente acústico: extraer embeddings por segmento y agruparlos con clustering; el modelo admite ventanas de hasta 30 s con máscara.
- Detección de fraude y suplantación en streaming de audio: la exportación `model_int8.tflite` con ventana fija de 180 frames permite ejecutar la verificación en dispositivo con latencia acotada, sin depender de la nube.
- Deduplicación y anonimización de corpus de investigación: agrupar clips por similitud de embedding para detectar locutores repetidos entre conjuntos de entrenamiento y evitar fugas.
- Indexado de archivos de audio históricos: generar un embedding por grabación y almacenarlo en una base vectorial para recuperar por voz sin transcripción previa.
- Comprobación de cobertura de hablantes en pipelines de datos: usar los embeddings para auditar cuántos locutores distintos aparecen en un conjunto antes de entrenar un ASR.

## Benchmarks y rendimiento
La model card no incluye las tablas de métricas en el contenido disponible, pero hace referencia a `eval_results.json`, que contiene EER con 1 y 3 utterances, minDCF, ROC-AUC, intervalos bootstrap al 95 % y un subconjunto de 10 locutores de VoxCeleb1-O. Las métricas publicadas son las de inferencia JAX con máscara sobre secuencia completa; las de TFLite corresponden a un recorte central de 1,8 s.

| Metrica | Valor |
|---|---|
| EER 1-utt (pooled multi-dominio) | no disponible en el texto de la ficha; ver `eval_results.json` |
| EER 3-utt | no disponible en el texto de la ficha; ver `eval_results.json` |
| minDCF | no disponible en el texto de la ficha; ver `eval_results.json` |
| ROC-AUC | no disponible en el texto de la ficha; ver `eval_results.json` |
| Desviacion entre semillas (0-2), EER absoluto | 0,08-0,41 % |
| Semianchura del IC bootstrap al 95 % (8000 ensayos) | ~0,8 % |

## Requisitos de hardware
- Inferencia en float32: 22.005.636 parámetros, aproximadamente 88 MB de pesos; caben con holgura en cualquier GPU de consumo (RTX 3060, RTX 4090) y en CPU.
- Inferencia en bfloat16: ~44 MB de pesos; sin requisito de GPU específico.
- La carga de trabajo real viene del audio: ventanas de hasta 3000 frames (30 s) a 16 kHz con atención en el Conformer; una RTX 4090 procesa sin problema varios flujos simultáneos, aunque el autor no publica throughput medido.
- TFLite int8: el modelo `model_int8.tflite` está pensado para dispositivos sin GPU, con ventana fija de 180 frames (1,8 s).
- Despliegue: JAX/Flax (`flaxspeaker`, instalable desde PyPI), `jax2tf`/TFLite, y conversión a SafeTensors. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de embeddings de audio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| `wq2012/univ_full_conformer_large_arcface` | 22,0 M (encoder + scoring) | Hasta 30 s con máscara; 1,8 s en TFLite int8/fp32 | Apache 2.0 | Hugging Face y PyPI (`flaxspeaker`) |
| `wq2012/univ_full_eres2conformer_xl_diar_adapt` (recomendado por el autor para producción) | no disponible | no disponible | Apache 2.0 (según colección FlaxSpeaker) | Hugging Face |
| `wq2012/univ_full_eres2conformer_base_diar` (recomendado por el autor para producción) | no disponible | no disponible | Apache 2.0 (según colección FlaxSpeaker) | Hugging Face |
| Otros modelos de speaker verification open source (ECAPA-TDNN, WavLM-based) | no disponible en la información proporcionada | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Es un checkpoint de referencia del FlaxSpeaker Ablation Zoo, no un modelo de producción: el autor recomienda explícitamente usar las variantes ERes2Conformer de la colección principal.
- No es un producto oficial de Google; es una reimplementación desde cero a partir de papers (GE2E, Dr-Vectors, ATP, PFAS).
- Los modelos TFLite solo exportan el encoder, con ventana fija sin máscara de 180 frames (1,8 s) centrada, y sus EER son peores que las métricas JAX con máscara sobre hasta 30 s.
- El frontend acústico (80 Mel, VAD, CMVN) es propio de FlaxSpeaker y no es `AutoFeatureExtractor`; integrarlo correctamente en un pipeline requiere usar la librería `flaxspeaker`.
- Sesgos por composición del corpus: VoxCeleb (datos web, dominio YouTube), CN-Celeb (chino) y LibriSpeech (lectura en inglés) introducen sesgo de dominio y de acento; el rendimiento sobre audio telefónico, con ruido de fondo intenso o micrófonos profesionales puede degradarse.
- No se han caracterizado sesgos de género, edad o etnia específicos en la información disponible.
- Riesgo de falsos positivos con locutores de voz muy similar; usar minDCF y umbrales calibrados por dominio en lugar de un umbral genérico.
- El EER con 1 utterance tiene ruido considerable (intervalo bootstrap al 95 % de ~0,8 %), por lo que las diferencias pequeñas entre checkpoints pueden no ser significativas.
- Licencia Apache 2.0: uso comercial permitido con atribución y cumplimiento de los términos; aun así, el autor no ofrece garantías ni soporte.
- No es adecuado para clonación de voz ni síntesis: solo extrae embeddings de identidad.

## Enlaces
- Hugging Face: https://huggingface.co/wq2012/univ_full_conformer_large_arcface
- Colección FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección FlaxSpeaker (flagships recomendados): https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
- Paper FlaxSpeaker (referenciado en tags): https://arxiv.org/abs/2612.45261
