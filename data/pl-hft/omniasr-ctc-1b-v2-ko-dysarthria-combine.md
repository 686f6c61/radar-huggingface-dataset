# PL-HFT/omniasr-ctc-1b-v2-ko-dysarthria-combine

## Resumen

OmniASR-CTC-1B-v2-ko-dysarthria-combine es un checkpoint de reconocimiento automático del habla (ASR) en coreano, especializado en habla disártrica (구음장애), desarrollado por PL-HFT. Se obtiene al fusionar el adaptador LoRA `PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria-LoRA` sobre el modelo base de Meta `omniASR_CTC_1B_v2`, un sistema `wav2vec2_asr` nativo de fairseq2 con cabeza CTC y 975.675.056 parámetros. El resultado es un modelo standalone en `float32` que no requiere descargar los pesos base ni envolver un adaptador PEFT en tiempo de inferencia.

El problema que resuelve es un compromiso de dominio habitual en el ajuste fino: al especializar el modelo solo en habla disártrica, el rendimiento sobre habla típica empeora (CER del 11,75 % al 13,31 % en ajuste fino completo; al 12,35 % con LoRA solo de disartria). El autor aplica un ajuste fino LoRA conjunto de una época sobre un corpus combinado de disartria y habla típica, logrando reducir el CER simultáneamente en ambos dominios: del 11,78 % al 2,11 % en disartria y del 11,75 % al 5,70 % en habla típica.

Es relevante para investigadores y desarrolladores que construyen sistemas de accesibilidad o transcripción en coreano, donde el habla con alteraciones motoras requiere un tratamiento específico sin sacrificar el rendimiento sobre habla estándar. La licencia es Apache 2.0 y el contrato de audio exige 16 kHz mono con segmentos de hasta 29,5 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `wav2vec2_asr` nativo de fairseq2 con cabeza CTC (decodificador CTC) |
| Parametros totales | 975.675.056 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | segmentos de audio de hasta 29,5 s (no se especifica ventana en tokens) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en `float32`) |
| Idiomas soportados | coreano (`ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (float32, 807 tensores, 3.902.793.128 bytes) + tokenizador `omniASR_tokenizer_written_v2.model` |

## Arquitectura y entrenamiento

El modelo es un encoder `wav2vec2_asr` de 1B parámetros con decodificador CTC, implementado en fairseq2. La fusión LoRA se aplicó con `r=64` y `lora_alpha=128` sobre 288 proyecciones del encoder (`q_proj`, `k_proj`, `v_proj`, `output_proj`, `inner_proj`); la cabeza CTC y los 519 tensores restantes quedaron sin cambios. El checkpoint final se genera fusionando el adaptador en `float32` sobre los pesos base `omniASR_CTC_1B_v2` de Meta.

El entrenamiento del adaptador se realizó con ajuste fino LoRA conjunto de una época sobre el corpus `combine`, que une dos conjuntos públicos coreanos de AI-Hub (Open AI Dataset Project, financiado por MSIT y apoyado por NIA): el conjunto de habla disártrica (AI-Hub n.º 013, "구음장애 음성인식 데이터", 161.911 segmentos / 283,86 horas, 40,66 % por segmentos y 44,20 % por duración) y el conjunto de habla típica (AI-Hub n.º 109). El preprocesado se hizo con `Speech-dataset-pipeline`; el audio crudo y las transcripciones no se redistribuyen. No se documenta en la información disponible el uso de RLHF, DPO ni innovaciones de decodificación más allá del CTC estándar.

## Capacidades

- Reconocimiento automático del habla en coreano con decodificación CTC.
- Transcripción robusta de habla disártrica, con CER del 2,11 % en el test de disartria de AI-Hub 013.
- Transcripción de habla típica coreana, con CER del 5,70 % en el test de AI-Hub 109.
- Procesamiento por lotes de segmentos de audio (`batch_size` configurable en la API `pipeline.transcribe`).
- Ejecución en CPU o CUDA mediante fairseq2 (el `requirements.txt` incluido apunta a runtime CPU; para CUDA hay que instalar wheels compatibles de PyTorch y fairseq2).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio más allá de ASR; no se documentan capacidades multilingües distintas del coreano.

## Casos de uso

- Subtitulado y transcripción de habla disártrica en entornos clínicos o de rehabilitación: el modelo está ajustado específicamente sobre el corpus AI-Hub 013 y mantiene un CER del 2,11 % en ese dominio, lo que lo hace adecuado para diarios de voz de pacientes con alteraciones motoras del habla.
- Accesibilidad en asistentes de voz para personas con disartria: al combinar buen rendimiento en habla disártrica y típica, un mismo despliegue puede atender a usuarios con y sin alteraciones sin cambiar de modelo.
- Transcripción de clases y conferencias en coreano: el modelo mantiene un CER del 5,70 % en habla típica (AI-Hub 109), suficiente para generar actas o subtítulos de material docente grabado en segmentos de hasta 29,5 s.
- Pipelines de generación de datos etiquetados: transcripción por lotes de archivos de audio de 16 kHz mono para construir corpus de entrenamiento o evaluación en coreano.
- Investigación en ASR clínico: punto de partida o línea base reproducible (checkpoint fusionado, licencia Apache 2.0) para comparar estrategias de ajuste fino conjunto frente a ajuste solo de dominio.
- Integración en aplicaciones de dictado médico en coreano: la ventana de 29,5 s por segmento encaja con dictados cortos y la licencia permisiva permite su incorporación en productos comerciales.
- Evaluación comparativa de robustez de dominio: el modelo sirve para medir la degradación entre habla típica y disártrica (CER 5,70 % frente a 2,11 %) en un mismo sistema.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Conjunto de test | Métrica | Valor | N |
|---|---|---|---|
| Combined Test (AI-Hub 013 + 109) | CER (%) | 4,3 | 38.599 |
| Combined Test (AI-Hub 013 + 109) | WER (%) | 15,69 | 38.599 |
| Dysarthria Test (AI-Hub 013) | CER (%) | 2,11 | 15.495 |
| Dysarthria Test (AI-Hub 013) | WER (%) | 7,24 | 15.495 |
| Typical Test (AI-Hub 109) | CER (%) | 5,70 | 23.104 |
| Typical Test (AI-Hub 109) | WER (%) | 20,96 | 23.104 |
| External Korean Lecture Test (AI-Hub 71627) | CER (%) | 16,49 | 10.000 |
| External Korean Lecture Test (AI-Hub 71627) | WER (%) | 42,53 | 10.000 |

La model card documenta además la evolución del CER frente al modelo base: en disartria, del 11,78 % al 2,11 %; en habla típica, del 11,75 % al 5,70 %. El ajuste fino solo de disartria empeoraba el habla típica (13,31 % en ajuste completo, 12,35 % con LoRA solo de disartria).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en `float32` ocupa 3,9 GB, por lo que se necesitan al menos unos 4-6 GB de VRAM para cargarlo, más memoria para activaciones y lotes; no se publican cifras oficiales de pico de memoria.
- GPU recomendadas: no disponibles en la información proporcionada; cualquier GPU con suficiente VRAM para el checkpoint en float32 debería servir, pero el autor no especifica modelos concretos.
- ¿Cabe en GPU de consumo? Con 3,9 GB de pesos en float32, es probable que quepa en GPUs de consumo con 8 GB o más, aunque no se confirma en la model card.
- Opciones de despliegue: runtime nativo de fairseq2 mediante el script `load_omniasr.py` incluido; soporta CPU y CUDA. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada. Como referencia interna, el propio autor compara el modelo fusionado con su versión solo LoRA de disartria y con el modelo base:

| Modelo | CER disartria | CER habla típica | Licencia | Disponibilidad |
|---|---|---|---|---|
| omniASR-CTC-1B-v2-ko-dysarthria-combine (este) | 2,11 % | 5,70 % | Apache 2.0 | Hugging Face |
| omniASR-CTC-1B-v2-ko-dysarthria-LoRA (solo disartria) | no disponible | 12,35 % | no disponible | Hugging Face |
| omniASR_CTC_1B_v2 (base de Meta) | 11,78 % | 11,75 % | no disponible | Meta (dl.fbaipublicfiles.com) |

## Limitaciones y advertencias

- Solo soporta coreano; no se documentan otros idiomas.
- El contrato de audio es estricto: 16 kHz mono y segmentos de hasta 29,5 s; audios más largos deben segmentarse.
- El rendimiento cae notablemente fuera del dominio de entrenamiento: CER del 16,49 % y WER del 42,53 % en el test externo de clases (AI-Hub 71627), frente al 2,11 % en disartria.
- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados (`verified: false`); no hay validación independiente.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos de sesgos demográficos, de género o de acento en la información disponible.
- El audio crudo y las transcripciones de los corpus de entrenamiento no se redistribuyen; el modelo se distribuye solo como pesos.
- Aunque la licencia es Apache 2.0, el uso comercial debe revisar las condiciones de los datos de AI-Hub subyacentes si se pretende reproducir el entrenamiento.
- La documentación de despliegue está limitada a fairseq2; no hay soporte documentado para runtimes de inferencia habituales como vLLM u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PL-HFT/omniasr-ctc-1b-v2-ko-dysarthria-combine
- Adaptador LoRA: https://huggingface.co/PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria-LoRA
- Checkpoint fusionado (referencia del autor): https://huggingface.co/PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria
- Colección de ASR de disartria coreana: https://huggingface.co/collections/PL-HFT/korean-dysarthria-speech-recognition-asr-6b1a088111a2ac5d849700d7
- Pesos base de Meta OmniASR CTC 1B v2: https://dl.fbaipublicfiles.com/mms/omniASR-CTC-1B-v2.pt
- AI-Hub, conjunto de disartria (n.º 013): https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=608
- AI-Hub, portal del proyecto: https://www.aihub.or.kr
