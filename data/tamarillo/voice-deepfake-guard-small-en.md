# Tamarillo/voice-deepfake-guard-small-en

## Resumen

Tamarillo/voice-deepfake-guard-small-en es un clasificador de audio de 94,6 millones de parametros disenado para detectar voces sinteticas, clones de TTS neuronal y deepfakes de audio telefonico. Lo desarrolla Tamarillo y se distribuye como modelo de la libreria `transformers` (etiqueta de tarea `audio-classification`), con versiones ONNX cuantizadas y sin necesidad de `trust_remote_code`. Su relevancia actual radica en que ofrece una tarea de anti-spoofing lista para produccion con licencia Apache-2.0 y un coste computacional bajo: segun el autor, procesa 1 segundo de audio en 35,6 ms en CPU, unas 28 veces mas rapido que tiempo real.

El modelo se apoya en `facebook/hubert-base-ls960` (HuBERT base) como base de extraccion de caracteristicas acusticas y se ajusta para una tarea binaria de clasificacion con etiquetas `0: "fake"` y `1: "real"`. Esta pensado para entornos de verificacion de voz, analisis forense de llamadas y control de fraude, y se ha evaluado en varios conjuntos fuera de dominio (OOD): DFADD, In-The-Wild, ASVspoof 2021 LA, ASVspoof5, DECRO chino y TTS comercial.

La ficha recoge las metricas declaradas por el autor en el `model-index` (EER y ROC-AUC), que no figuran como verificadas independientes, asi como las opciones de despliegue y las limitaciones asociadas a un clasificador binario de anti-spoofing. No se han encontrado resultados de benchmarks adicionales en la busqueda web, que solo ha devuelto paginas sobre la fruta tamarillo y no informacion tecnica del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT base (`facebook/hubert-base-ls960`), transformer con cabeza de clasificacion de audio |
| Parametros totales | 94.569.103 (94,6 M) |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | No disponible (ventana de audio; el autor reporta 35,6 ms por 1,0 s de audio) |
| Tipos de cuantizacion | ONNX INT8 (`onnx/model_quantized.onnx`, 122,2 MB); Pytorch/transformers sin cuantizar |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors, ONNX (INT8) |
| Tamano del repositorio | 2,9 GB |
| Pipeline | `audio-classification` |
| Modelo base | `facebook/hubert-base-ls960` (incluye version cuantizada) |
| Etiquetas | `0: "fake"`, `1: "real"` |
| Region | `us` |
| Descargas / likes | 633 descargas, 0 likes |
| Fechas | Creado 2026-11-26; actualizado 2026-12-24 |

## Arquitectura y entrenamiento

El modelo parte de `facebook/hubert-base-ls960`, un transformer auto-supervisado para representaciones de voz, y lo adapta para clasificacion binaria de audio con una salida de dos clases (`fake`/`real`). El autor lo describe como un clasificador de audio "drop-in" compatible con `transformers` y con ONNX, sin `trust_remote_code`, pensado para ejecutarse en CPU. La cuantizacion INT8 del repositorio reduce el peso a 122,2 MB y, segun el autor, mantiene 35,6 ms de latencia por segundo de audio en CPU.

Los datos de entrenamiento declarados incluyen `Tamarillo/voice-deepfake-codecs-2026`, `jungjee/asvspoof5`, `SpeechAntiSpoofingBenchmarks/CD-ADD`, `SpeechAntiSpoofingBenchmarks/CVoiceFake_small`, `edinburghcstr/ami`, `PolyAI/minds14` y `openslr/librispeech_asr`. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset, ni si se aplico RLHF/DPO (en un clasificador de audio no es esperable). El autor menciona calibracion opcional con temperatura `T = 1,5206`, guardada en `calibration.json`, y umbrales operativos recomendados (0,20 para mayor recall de TTS; 0,50 para un FPR de real inferior al 1 %).

## Capacidades

- Clasificacion binaria de audio: distingue voz real (`real`) frente a voz sintetica o clonada (`fake`).
- Deteccion de deepfakes de voz generados por TTS neuronal y de audio telefonico sintetico.
- Funciona como "drop-in" de `mo-thecreator/Deepfake-audio-detection` y `MelodyMachine/Deepfake-audio-detection-V2` (mismas etiquetas `id2label`).
- Inferencia en CPU y ONNX (tambien con `onnxruntime`), ademas del pipeline de `transformers`.
- Calibracion de confianza mediante `calibration.json` y umbrales ajustables.
- Soporte de audio de 16 kHz mono (el ejemplo de entrada indica `sampling_rate=16000`).
- Deteccion de voces en varios idiomas fuera de dominio en evaluacion (incluye un conjunto en chino, DECRO), aunque el idioma entrenado y declarado es ingles.
- No dispone de capacidades de generacion de texto, codigo, vision, tool calling, agentes ni modo de razonamiento: es un clasificador de audio.

## Casos de uso

- Verificacion de voz en atencion al cliente bancaria: el modelo puede analizar llamadas grabadas a 16 kHz y marcar segmentos con probabilidad de TTS neuronal, lo que permite a un equipo de fraude priorizar revisiones manuales con un umbral de decision ajustado.
- Forense de audio en entornos de prensa o verificacion de hechos: al clasificar clips cortos y ser rapido en CPU (28 veces tiempo real), se puede usar como primera pasada sobre lotes de audio antes de un analisis forense detallado.
- Control de calidad en pipelines de generacion de audio sintetico: validar que audios etiquetados como reales no contienen trazas de TTS, o detectar si un sistema de produccion genera voces demasiado facilmente identificables.
- Analisis de seguridad en agente de voz (agent forensics): etiquetar turnos de conversacion en un agente de telefono para distinguir interacciones humanas de intentos automatizados.
- Despliegue en el navegador o en el borde: la version ONNX INT8 de 122,2 MB y el SDK `tamarillo-guardrails` permiten ejecutar deteccion en un entorno sin GPU y con latencia de decenas de milisegundos.
- Investigacion en anti-spoofing y ASV: servir como linea base con licencia Apache-2.0 y evaluable en ASVspoof 2021 LA, ASVspoof5 o DFADD con los umbrales recomendados.
- Moderacion de contenido en plataformas de audio: filtrar subidas de audio o transcripciones de voz para detectar uso indebido de clones.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados de forma independiente; ubicados en regimen OOD "Zero-Touch" salvo el indicado):

| Dataset / escenario | Metrica | Valor |
|---|---|---|
| OOD Commercial TTS (Zero-Touch) | EER | 16,67 % |
| OOD Commercial TTS (Zero-Touch) | ROC-AUC | 0,9125 |
| OOD DFADD Diffusion (Zero-Touch) | EER | 1,54 % |
| OOD In-The-Wild (Zero-Touch) | EER | 7,15 % |
| OOD ASVspoof2021 LA (Zero-Touch) | EER | 16,6 % |
| OOD ASVspoof5 Eval | EER | 11,45 % |
| OOD DECRO chino (Zero-Touch) | EER | 9,06 % |
| Held-Out Kokoro-2026 (Cross-Generator) | EER | 35,64 % |

Notas operativas reportadas por el autor: con el umbral por defecto 0,50 se obtiene un FPR de 0,6 % en hablantes reales y un recall de 35,0 % en Commercial TTS; 0,1 % de FPR y 91,9 % de recall en DFADD; y 1,0 % de FPR y 72,6 % de recall en In-The-Wild. No hay comparativa con modelos de terceros en la informacion proporcionada.

## Requisitos de hardware

- Inferencia con pesos Pytorch (94,6 M de parametros): entorno GPU no critico; ejecutable en una RTX 3060 o superior, y tambien en CPU. No se especifica VRAM estimada en la documentacion disponible.
- ONNX INT8 (122,2 MB): segun el autor, 35,6 ms por 1,0 s de audio en CPU. Admite despliegue sin GPU, incluida ejecucion en el navegador con WASM (demo del autor).
- GPU recomendadas: no disponibles; el fabricante no publica requisitos GPU porque el caso principal es CPU/ONNX.
- Cabe en GPU consumer: si, al ser un modelo de 94,6 M de parametros; no se detalla una lista de GPUs validadas.
- Opciones de despliegue: `transformers` (`pipeline`), `onnxruntime`, SDK `tamarillo-guardrails[onnx]`, y la version del repositorio en safetensors/ONNX; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de audio de este tipo).
- Latencia y throughput: 35,6 ms por segundo de audio en CPU (28 veces tiempo real) para ONNX INT8; el throughput en GPU no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| Tamarillo/voice-deepfake-guard-small-en | 94,6 M | Audio 16 kHz mono | Apache-2.0 | Hugging Face, ONNX INT8, PyPI | 633 descargas, sin likes; benchmarks declarados por el autor |
| mo-thecreator/Deepfake-audio-detection | No disponible | No disponible | No disponible | Hugging Face | Compatible segun el autor como sustituto directo; no se dispone de datos de rendimiento |
| MelodyMachine/Deepfake-audio-detection-V2 | No disponible | No disponible | No disponible | Hugging Face | Mismo esquema de etiquetas que el modelo de Tamarillo; sin datos comparativos |
| Modelos ASVspoof5/ASVspoof 2021 LA | No disponible | No disponible | No disponible | No disponible | Referencia de la tarea; no se han encontrado comparativas en la busqueda web |

No se dispone de una comparativa numerica entre estos modelos: la busqueda web no devolvio resultados tecnicos sobre el modelo ni sobre alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; el entrenamiento se apoya en datasets mayoritariamente en ingles, lo que puede degradar la deteccion en otros idiomas.
- Riesgo de alucinacion: no aplica como tal porque es un clasificador; el riesgo equivalente es el de falsos positivos y falsos negativos. Los falsos positivos (voces reales marcadas como `fake`) y la variabilidad entre generadores son relevantes: el EER sube a 35,64 % en el conjunto held-out Kokoro-2026.
- Sensibilidad al dominio: los resultados en OOD son dispares (1,54 % en DFADD frente a 16,67 % en Commercial TTS y 16,6 % en ASVspoof 2021 LA). El umbral por defecto 0,50 tiene un recall bajo en Commercial TTS (35,0 %).
- Limitaciones de idioma y contexto: el autor declara solo `en`; hay un resultado en chino (DECRO, EER 9,06 %) pero no se declara soporte multilingue entrenado. No se documenta la duracion maxima de audio admitida ni el comportamiento con audio de 8 kHz telefonico sin remuestreo a 16 kHz.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion con atribucion; no se han identificado restricciones adicionales en la informacion disponible.
- Caveats de produccion: las metricas del `model-index` estan marcadas como no verificadas; el autor recomienda calibracion con `calibration.json` (T = 1,5206) y seleccion de umbral por caso de uso. No es un sistema de verificacion de identidad por si solo: solo indica si el audio parece sintetico, no si coincide con un hablante concreto.
- La demo en navegador del Space usa una variante compacta `tiny-en` distinta de este repositorio `small-en`; no conviene confundir resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/voice-deepfake-guard-small-en
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Tamarillo/voice-deepfake-guard-demo
- SDK en PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/facebook/hubert-base-ls960
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/voice-deepfake-codecs-2026
- Datasets adicionales mencionados: https://huggingface.co/datasets/jungjee/asvspoof5, https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/CD-ADD, https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/CVoiceFake_small, https://huggingface.co/datasets/edinburghcstr/ami, https://huggingface.co/datasets/PolyAI/minds14, https://huggingface.co/datasets/openslr/librispeech_asr
- La busqueda web no devolvio enlaces tecnicos relevantes: los resultados encontrados corresponden a paginas sobre la fruta tamarillo (https://es.wikipedia.org/wiki/Solanum_betaceum, https://fr.wikipedia.org/wiki/Tamarillo) y no se han podido asociar al modelo.
