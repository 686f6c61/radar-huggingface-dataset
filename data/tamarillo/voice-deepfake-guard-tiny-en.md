# Tamarillo/voice-deepfake-guard-tiny-en

## Resumen

Tamarillo/voice-deepfake-guard-tiny-en es un clasificador de audio de 23,7 millones de parámetros desarrollado por Tamarillo para la detección de voz sintética (deepfake de audio) y anti-spoofing. Se construye sobre el backbone DistilHuBERT de `ntu-spml/distilhubert` y se distribuye bajo licencia Apache-2.0, con pesos en safetensors y exportaciones ONNX cuantizadas (INT8, FP16 y FP32) preparadas para inferencia en navegador mediante Transformers.js.

El modelo resuelve el problema de discriminar audio real frente a audio generado por TTS, clonación de voz o conversión de voz, con un enfoque explícito en la generalización zero-shot a generadores y canales no vistos durante el entrenamiento. Su relevancia actual radica en el tamaño reducido (50,6 MB en INT8), la latencia declarada de 22,7 ms por segundo de audio en CPU y la compatibilidad directa con el pipeline `audio-classification` de Hugging Face, lo que permite despliegues en el cliente sin salida de datos a servidor.

La etiqueta de salida sigue el esquema `id2label = {0: "fake", 1: "real"}`, compatible con otros detectores de la misma familia, y el autor recomienda calibrar el umbral de decisión sobre el canal de audio objetivo antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilHuBERT (transformer de audio) con fusión de 3 estados (CNN + 2 capas del transformer) y `use_weighted_layer_sum=True` |
| Parametros totales | 23.689.349 (23,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación de audio por ventanas; no se especifica duración máxima de audio) |
| Tipos de cuantizacion | INT8 (50,6 MB), FP16 (47,5 MB), FP32 (94,8 MB); exportaciones ONNX con paridad de argmax 100 % |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX; compatible con Transformers.js |

## Arquitectura y entrenamiento

El modelo parte de `ntu-spml/distilhubert`, una versión destilada de HuBERT para representaciones de habla, y añade una cabeza de clasificación binaria. La model card describe una arquitectura de "3 fused states" que combina características de una rama CNN con dos capas del transformer DistilHuBERT, agregadas mediante suma ponderada de capas (`use_weighted_layer_sum=True`). El entrenamiento incorpora las funciones de pérdida OC-Softmax y SupCon (supervised contrastive), orientadas a separar mejor las fronteras entre audio real y sintético y a mejorar la robustez frente a ataques no vistos. No se emplea `trust_remote_code`, lo que simplifica la carga con librerías estándar.

Los datos de entrenamiento provienen de varios conjuntos: `Tamarillo/voice-deepfake-codecs-2026` (corpus propio con 3.770 muestras de clones y conversión de voz zero-shot de 2025-2026, más 9 códecs limpios/PSTN/VoIP de ffmpeg y un split OOD de Kokoro-82M), `jungjee/asvspoof5`, `SpeechAntiSpoofingBenchmarks/CD-ADD`, `SpeechAntiSpoofingBenchmarks/CVoiceFake_small`, `edinburghcstr/ami`, `PolyAI/minds14` y `openslr/librispeech_asr`. No se especifica en la información disponible el número total de tokens ni de horas de audio, ni si hubo fases de RLHF o DPO (no aplica habitualmente en clasificación).

## Capacidades

- Clasificación binaria de audio en dos clases: `fake` (0) y `real` (1).
- Detección de audio deepfake generado por TTS, clonación de voz y conversión de voz.
- Anti-spoofing para sistemas de verificación de locutor (evaluado en ASVspoof 2021 LA y ASVspoof 5).
- Generalización zero-shot a generadores y canales no vistos (evaluaciones OOD declaradas en Commercial TTS, DFADD Diffusion, In-The-Wild, ASVspoof2021 LA, ASVspoof5 y DECRO Chinese).
- Inferencia en navegador 100 % en cliente mediante Transformers.js y ONNX (WASM).
- Inferencia en CPU de borde con latencia declarada de 22,7 ms por segundo de audio en INT8.
- Compatibilidad con el pipeline `audio-classification` de Hugging Face y con el esquema de etiquetas de otros detectores de la familia.
- No soporta generación de texto, tool calling, agentes, visión ni audio generativo; es exclusivamente un clasificador.

## Casos de uso

- Pasarela de agentes de voz en tiempo real: el modelo actúa como filtro previo en un gateway de voz para marcar llamadas entrantes sospechosas antes de enrutarlas a un agente. Su latencia de 22,7 ms/s en CPU y su tamaño de 50,6 MB permiten ejecutarlo en el mismo nodo de borde sin GPU.
- Verificación de audio en navegador: integrado con Transformers.js, permite que el usuario suba o grabe audio y obtenga una puntuación de autenticidad sin enviar el fichero a un servidor, lo que reduce exposición de datos personales y cumple requisitos de privacidad.
- Anti-spoofing en sistemas de verificación de locutor: como módulo previo a un motor de reconocimiento de locutor, el clasificador descarta muestras sintéticas antes de la comparación biométrica; los resultados en ASVspoof2021 LA (EER 21,4 %) y ASVspoof5 (EER 15,1 %) sirven de referencia para calibrar el umbral en el canal de despliegue.
- Moderación de contenido en plataformas de audio: análisis por lotes de audios subidos (podcasts, notas de voz, mensajes) para señalar posibles voces sintéticas y priorizar revisión humana.
- Forense de audio en investigación periodística o legal: primera pasada automática sobre grabaciones para identificar candidatos a deepfake antes de un análisis pericial más profundo, aprovechando la evaluación en In-The-Wild (EER 9,45 %).
- Telefonía y VoIP: detección de llamadas fraudulentas con voz clonada sobre audio codificado con códecs PSTN/VoIP, escenario cubierto en el corpus de entrenamiento `voice-deepfake-codecs-2026` y evaluado en ASVspoof2021 LA.
- Filtrado en pipelines de datos de habla: descarte de muestras sintéticas al construir datasets de ASR o de locutor, evitando contaminación por generadores TTS.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Evaluación | Dataset | Métrica | Valor |
|---|---|---|---|
| OOD Commercial TTS (Zero-Touch) | `garystafford/deepfake-audio-detection` | EER | 19,83 % |
| OOD Commercial TTS (Zero-Touch) | `garystafford/deepfake-audio-detection` | ROC-AUC | 0,8878 |
| OOD DFADD Diffusion (Zero-Touch) | `dfadd-diffusion` | EER | 3,70 % |
| OOD In-The-Wild (Zero-Touch) | `in-the-wild` | EER | 9,45 % |
| OOD ASVspoof2021 LA (Zero-Touch) | `asvspoof2021-la` | EER | 21,40 % |
| ASVspoof5 Eval (ataques no vistos A17-A32) | `jungjee/asvspoof5` | EER | 15,10 % |
| OOD DECRO Chinese (Zero-Touch) | `decro-zh` | EER | 4,62 % |
| Held-Out Kokoro-2026 (Cross-Generator) | `Tamarillo/voice-deepfake-codecs-2026` | EER | 32,35 % |

Agregados declarados en la model card:

| Agregado | EER | ROC-AUC |
|---|---|---|
| 4-Suite Strict Zero-Touch [Z4] | 13,60 % | 0,9277 |
| 5-Suite Public Mean [5S] | 13,90 % | 0,9279 |

La model card también declara mejoras respecto a la versión v2 (14,61 % / 0,9216 en [Z4] y 14,74 % en [5S]) y una comparación con modelos de 95 M de parámetros (`mo-thecreator/Deepfake-audio-detection` con 20,54 % y `MelodyMachine/Deepfake-audio-detection-V2` con 42,66 %), así como la reducción del EER en DFADD de 6,49 % a 3,70 % y en ASVspoof2021 LA de 23,45 % a 21,40 %. Todos estos valores son afirmaciones del autor y no cuentan con verificación externa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los pesos (50,6 MB INT8, 47,5 MB FP16, 94,8 MB FP32) el modelo cabe holgadamente en cualquier GPU de consumo, e incluso en memoria de CPU.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU y navegador, por lo que cualquier GPU (RTX 4090, A100, H100) ejecutaría la inferencia sin cuello de botella de memoria.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual y en CPU de borde.
- Opciones de despliegue: pipeline `audio-classification` de Transformers, ejecución ONNX (Runtime), Transformers.js en navegador vía WASM, y exportaciones ONNX listas para integrar en servidores de inferencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de audio).
- Latencia y throughput: 22,7 ms por segundo de audio en CPU con el modelo INT8, lo que el autor describe como 44× tiempo real; se declara 2,26× más rápido que `mo-thecreator` (51,3 ms). No se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros | Ámbito | [Z4] EER / AUC | [5S] EER / AUC | CPU INT8 @1 s | ONNX incluido |
|---|---|---|---|---|---|---|---|
| `Tamarillo/voice-deepfake-guard-tiny-en` (v3) | `ntu-spml/distilhubert` | 23,7 M | Inglés | 13,60 % / 0,9277 | 13,90 % / 0,9279 | 22,7 ms | 50,6 MB INT8 / 47,5 MB FP16 |
| `Tamarillo/voice-deepfake-guard-small-en` (v3) | `facebook/hubert-base-ls960` | 94,6 M | Inglés | 10,49 % / 0,9504 | 10,68 % / 0,9495 | No disponible en la información | No disponible en la información |
| `mo-thecreator/Deepfake-audio-detection` | No disponible | 95 M | No disponible | 20,54 % (declarado por el autor de tiny-en) | No disponible | 51,3 ms (declarado) | No disponible |
| `MelodyMachine/Deepfake-audio-detection-V2` | No disponible | 95 M | No disponible | 42,66 % (declarado por el autor de tiny-en) | No disponible | No disponible | No disponible |

Los datos de los modelos comparados provienen de la propia model card de `tiny-en`, no de verificación independiente. La licencia de los modelos comparados no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible. El entrenamiento se apoya en corpus mayoritariamente en inglés, lo que puede degradar el rendimiento en otros idiomas aunque se declaren resultados en DECRO Chinese.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos; el autor reporta tasas de FPR en hablantes reales (por ejemplo, 13,6 % en DFADD y 11,1 % en ASVspoof2021 LA) que deben tenerse en cuenta en producción.
- Rendimiento desigual entre generadores: el EER en Kokoro-2026 (cross-generator, 32,35 %) y en Commercial TTS (19,83 %) es notablemente peor que en DFADD Diffusion (3,70 %), lo que indica dependencia del generador y del canal.
- Sensibilidad al umbral: la model card recomienda calibrar el umbral de decisión `τ` sobre audio del canal objetivo; usar el umbral por defecto puede producir tasas de error no representativas.
- Limitación de idioma: el modelo está etiquetado como inglés; el uso en otros idiomas no está respaldado por métricas verificadas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: los resultados de benchmarks son declarados por el autor y marcados como no verificados; no se especifica la duración máxima de audio admitida ni el preprocesado exacto (frecuencia de muestreo, normalización), por lo que debe validarse la tubería de entrada antes de desplegar.
- El modelo es exclusivamente un clasificador binario; no proporciona explicaciones, marcas temporales ni identificación del generador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/voice-deepfake-guard-tiny-en
- Modelo base: https://huggingface.co/ntu-spml/distilhubert
- Corpus companion: https://huggingface.co/datasets/Tamarillo/voice-deepfake-codecs-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/voice-deepfake-guard-demo
- Modelo de la misma familia (small-en): https://huggingface.co/Tamarillo/voice-deepfake-guard-small-en
- ASVspoof5: https://huggingface.co/datasets/jungjee/asvspoof5
- SpeechAntiSpoofingBenchmarks CD-ADD: https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/CD-ADD
- SpeechAntiSpoofingBenchmarks CVoiceFake_small: https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/CVoiceFake_small
- AMI: https://huggingface.co/datasets/edinburghcstr/ami
- MINDS-14: https://huggingface.co/datasets/PolyAI/minds14
- LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- Paper o blog del modelo: no disponible
- Repositorio de código: no disponible
