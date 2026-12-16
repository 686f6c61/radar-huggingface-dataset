# Tamarillo/voice-deepfake-guard-base

## Resumen

Tamarillo/voice-deepfake-guard-base es un modelo de clasificacion de audio para deteccion de deepfakes de voz (anti-spoofing), desarrollado por Tamarillo sobre el backbone facebook/wav2vec2-xls-r-300m. Con 315,7 millones de parametros, resuelve el problema de distinguir audio real de audio sintetico generado por TTS neural, clonacion de voz y codecs, en un contexto de creciente fraude telefonico y ataques de suplantacion de identidad.

La version v3 introduce un esquema de entrenamiento con Asymmetric One-Class Softmax (OC-Softmax) y Supervised Contrastive (SupCon), junto con un curriculum de streaming de ventana corta (35%), lo que mejora la generalizacion fuera de distribucion (OOD) frente a generadores no vistos. El modelo es multilingue (en, de, fr, it, es, ja, zh), se distribuye bajo licencia Apache-2.0 y ofrece pesos en safetensors y ONNX (incluida una version INT8 de 355,5 MB), lo que facilita su despliegue en CPU y GPU.

Es relevante ahora porque los detectores entrenados sobre ataques conocidos degradan rapidamente ante TTS comerciales y generadores de 2025-2026; este modelo reporta mejoras sustanciales en pruebas zero-touch OOD y publica un corpus complementario (Tamarillo/voice-deepfake-codecs-2026) para reproducir la evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (XLS-R) para clasificacion de audio; 25 estados fusionados (CNN + 24 capas transformer) con use_weighted_layer_sum=True |
| Parametros totales | 315.701.659 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio; evaluado con ventanas de 1,0 s en streaming) |
| Tipos de cuantizacion | FP32, INT8 dinamico (ONNX); FP16 no publicado |
| Idiomas soportados | en, de, fr, it, es, ja, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (incluye onnx/model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo parte de facebook/wav2vec2-xls-r-300m, un backbone preentrenado de representaciones de voz multilingue, y lo adapta a clasificacion binaria de audio (id2label = {0: "fake", 1: "real"}). Sobre las representaciones del backbone aplica una fusion ponderada de 25 estados (salida de la CNN mas 24 capas transformer) mediante use_weighted_layer_sum=True, sin requerir trust_remote_code. La cabeza de clasificacion se entrena con Asymmetric One-Class Softmax (m_real=0.90, m_fake=0.20) combinada con Supervised Contrastive loss, lo que empuja las representaciones de audio real hacia una region compacta y separa las falsificaciones.

El entrenamiento usa un curriculum que incluye un 35% de ventanas cortas de streaming para mejorar el rendimiento en fragmentos de 1,0 s. Los datasets citados en la model card incluyen Tamarillo/voice-deepfake-codecs-2026, jungjee/asvspoof5, SpeechAntiSpoofingBenchmarks/CD-ADD, SpeechAntiSpoofingBenchmarks/CVoiceFake_small, edinburghcstr/ami, PolyAI/minds14 y openslr/librispeech_asr. No se detalla en la informacion disponible el numero total de tokens de audio, la composicion exacta del dataset ni si se empleo RLHF o DPO (no aplica en un clasificador). La exportacion FP16 ONNX fue descartada por el autor debido a desbordamiento de activaciones en XLS-R; la version INT8 dinamica mantiene paridad con FP32 (32/32 coincidencias de argmax, delta maximo de probabilidad 0,00233).

## Capacidades

- Deteccion binaria de audio deepfake (real vs. falso) en audio de voz.
- Clasificacion multilingue en ingles, aleman, frances, italiano, espanol, japones y chino.
- Evaluacion en ventanas cortas de streaming (1,0 s), apta para analisis en tiempo casi real.
- Robustez zero-touch frente a generadores TTS comerciales, difusion (DFADD), ataques de ASVspoof 2021 LA y ASVspoof5 (A17-A32), y TTS neural de 2026 (Kokoro).
- Compatibilidad directa con pipelines audio-classification de Hugging Face y con endpoints; sin trust_remote_code.
- Inferencia en CPU mediante ONNX INT8 (355,5 MB) y en GPU con FP32.
- No soporta tool calling, agentes, vision, audio generation ni modo de razonamiento; es un clasificador, no un modelo generativo.

## Casos de uso

- Atencion al cliente automatizada: filtrar llamadas entrantes antes de enrutarlas a agentes humanos, usando la deteccion en ventanas de 1,0 s para marcar audio sintetico en tiempo casi real y reducir fraude por suplantacion.
- Verificacion de identidad en banca telefonica: analizar el audio de la llamada con el modelo como capa adicional de anti-spoofing junto a la verificacion de locutor (ASV), aprovechando su evaluacion en ASVspoof 2021 LA y ASVspoof5.
- Forense de contenidos en redes sociales: procesar clips de audio subidos por usuarios para detectar voces clonadas antes de su difusion, con umbral de decision calibrado por canal.
- Moderacion de plataformas de audio y podcast: pasar lotes de audio por el modelo en CPU con ONNX INT8 (76,1 ms por segundo de audio) para etiquetar posibles deepfakes en pipelines de moderacion.
- Deteccion de fraude en centros de contacto: integrar el modelo en un gateway de seguridad de voz que puntua cada segmento de 1,0 s y dispara alertas cuando la probabilidad de falso supera el umbral calibrado.
- Analisis pericial en investigaciones: generar informes de evidencia con la puntuacion del modelo sobre grabaciones incautadas, documentando el EER esperado segun el tipo de ataque (por ejemplo, 10,72% en TTS comercial OOD).
- Filtrado previo en datasets de ASR: descartar audio sintetico de corpus de entrenamiento o evaluacion para evitar contaminacion, usando el modelo como clasificador de calidad.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Dataset / suite | Metrica | Valor |
|---|---|---|
| OOD Commercial TTS (Zero-Touch) | EER | 10,72% |
| OOD Commercial TTS (Zero-Touch) | ROC-AUC | 0,951 |
| OOD DFADD Diffusion (Zero-Touch) | EER | 0,52% |
| OOD In-The-Wild (Zero-Touch) | EER | 3,25% |
| OOD ASVspoof2021 LA (Zero-Touch) | EER | 12,65% |
| ASVspoof5 Eval (ataques no vistos A17-A32) | EER | 16,45% |
| OOD DECRO Chinese (Zero-Touch) | EER | 1,31% |
| Held-Out Kokoro-2026 (cross-generator) | EER | 9,29% |

Segun la model card, el modelo alcanza un EER medio de 6,78% y ROC-AUC de 0,9692 en la suite zero-touch de cuatro conjuntos [Z4], frente a 7,05% / 0,9659 de la version v2 y 12,01% de Gustking. En TTS comercial reporta 71,8% de TPR a 5% de FPR (+20,7 pp sobre v2). En streaming de 1,0 s, el EER baja a 31,95% en ASVspoof2021 LA y 13,61% en TTS comercial. No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K no aplican a un clasificador de audio).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en FP32 (315,7 M de parametros) mas overhead de activaciones; el repo completo ocupa 9,3 GB por incluir multiples formatos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP32; A100, H100, RTX 4090 o RTX 3090 son sobradas para lotes grandes.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3060 y superiores.
- Despliegue en CPU: ONNX INT8 (355,5 MB) con 76,1 ms por segundo de audio; FP32 ONNX con 148,5 ms por segundo de audio.
- Opciones de despliegue: transformers (pipeline audio-classification), ONNX Runtime, endpoints de Hugging Face; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a un clasificador de audio).
- Latencia y throughput: 76,1 ms por 1,0 s de audio en CPU INT8; el resto de cifras de throughput no esta disponible.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Alcance | [Z4] EER / AUC | CPU INT8 @ 1,0 s | ONNX |
|---|---|---|---|---|---|---|
| Tamarillo/voice-deepfake-guard-base (v3) | wav2vec2-xls-r-300m | 315,7 M | Multilingue (7 idiomas) | 6,78% / 0,9692 | 76,1 ms | Si (INT8 355,5 MB) |
| Tamarillo/voice-deepfake-guard-tiny-en (v2) | ntu-spml/distilhubert | 23,7 M | Ingles | 14,61% / 0,9216 | 23,0 ms | Si (INT8 50,6 MB) |
| Gustking (referencia citada en la model card) | no disponible | no disponible | no disponible | 12,01% / no disponible | 143,4 ms (FP32) | Si (FP32) |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros detectores de deepfake de voz en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados (verified: false en el model-index).
- El EER en ASVspoof5 con ataques no vistos (16,45%) y en ASVspoof2021 LA (12,65%) indica margen de mejora frente a ataques desconocidos; no debe asumirse deteccion perfecta.
- En streaming de 1,0 s el EER sube notablemente (31,95% en ASVspoof2021 LA), por lo que ventanas cortas degradan la precision.
- El umbral de decision debe calibrarse sobre audio del canal objetivo; el umbral fijo de 0,50 ofrece recall bajo (21,2% a 0,4% de FPR en TTS comercial segun la model card).
- Riesgo de sesgo por dominio: el rendimiento depende del codec, canal telefonico/VoIP y generador; puede degradarse en condiciones acusticas no representadas en entrenamiento.
- La exportacion FP16 ONNX no se publica por desbordamiento de activaciones en XLS-R; usar FP32 o INT8.
- Licencia Apache-2.0 permite uso comercial, pero el modelo es una herramienta de apoyo y no sustituye verificacion humana en decisiones de alto impacto.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; su unica salida es la clasificacion real/falso.
- La informacion disponible no detalla sesgos demograficos, de acento o de genero; deben evaluarse antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/voice-deepfake-guard-base
- Demo interactiva en navegador (WASM): https://huggingface.co/spaces/Tamarillo/voice-deepfake-guard-demo
- Corpus complementario: https://huggingface.co/datasets/Tamarillo/voice-deepfake-codecs-2026
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Modelo tiny-en v2: https://huggingface.co/Tamarillo/voice-deepfake-guard-tiny-en
- Dataset ASVspoof5: https://huggingface.co/datasets/jungjee/asvspoof5
- Datasets de referencia: https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/CD-ADD , https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/CVoiceFake_small
- Otros datasets citados: https://huggingface.co/datasets/edinburghcstr/ami , https://huggingface.co/datasets/PolyAI/minds14 , https://huggingface.co/datasets/openslr/librispeech_asr
- Los resultados de busqueda web sobre "Tamarillo" corresponden a la fruta Solanum betaceum y no son relevantes para este modelo.
