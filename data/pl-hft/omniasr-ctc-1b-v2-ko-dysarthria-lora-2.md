# PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria-LoRA

## Resumen

omniASR-CTC-1B-v2-ko-dysarthria-LoRA es un adaptador LoRA de PEFT para reconocimiento automatico del habla (ASR) en coreano, especializado en habla disartrica. Lo publica el usuario PL-HFT sobre el checkpoint base de Meta Omnilingual ASR `omniASR_CTC_1B_v2`, un modelo de aproximadamente 1.046 millones de parametros con encoder `wav2vec2_asr` de fairseq2 y cabeza CTC. El adaptador anade 70,8 millones de parametros entrenables (6,76 % del total) y mantiene congelados tanto el modelo base como la cabeza CTC.

El problema que resuelve es un compromiso de dominio habitual en el ajuste fino: cuando se entrena unicamente con habla disartrica, el rendimiento sobre habla tipica empeora respecto al checkpoint base (de 11,75 % a 13,31 % de CER en ajuste fino completo). Este adaptador se entrena de forma conjunta sobre un corpus combinado de habla disartrica y tipica durante una epoca, y consigue reducir el CER en ambos dominios a la vez (de 11,78 % a 2,11 % en disartrico y de 11,75 % a 5,70 % en tipico).

Es relevante para desarrolladores que necesiten ASR accesible en coreano para personas con trastornos del habla, con un coste de adaptacion bajo (un adaptador de 0,3 GB sobre un base de 1B) y licencia Apache 2.0. El modelo es exclusivamente de reconocimiento (no generativo) y trabaja con audio mono a 16 kHz en segmentos de hasta 29,5 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder `wav2vec2_asr` (fairseq2) con cabeza CTC |
| Parametros totales | 1.046.453.936 (base congelado + adaptador) |
| Parametros activos | 70.778.880 entrenables en el adaptador (6,7637 %) |
| Longitud de contexto | Segmentos de audio de hasta 29,5 s; sin contexto textual |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT `adapter_model.safetensors`); base en `.pt` de fairseq2 |

## Arquitectura y entrenamiento

El modelo base `omniASR_CTC_1B_v2` es un encoder de tipo `wav2vec2_asr` implementado en fairseq2, con una cabeza de clasificacion CTC para transcripcion caracter a caracter. El adaptador es un LoRA de PEFT con rango 64, `lora_alpha` 128, dropout 0,05 y `task_type="FEATURE_EXTRACTION"`, aplicado sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `output_proj` e `inner_proj` (288 proyecciones del encoder, 576 tensores en float32). La aritmetica del adaptador se mantiene en float32 antes de sumarse a la proyeccion base.

El entrenamiento se realizo durante una sola epoca sobre el perfil `combine`, que fusiona dos corpus publicos coreanos de AI-Hub (proyecto Open AI Dataset Project, financiado por el MSIT y apoyado por la NIA): el conjunto de habla disartrica (AI-Hub 013) y el de habla tipica (AI-Hub 109). El audio crudo y las transcripciones no se redistribuyen. La motivacion documentada es evitar la degradacion en habla tipica que provoca el ajuste fino solo con disartria, manteniendo mejoras simultaneas en ambos dominios y en un test externo de clases magistrales (AI-Hub 71627).

## Capacidades

- Reconocimiento automatico del habla en coreano mediante decodificacion CTC.
- Transcripcion de habla disartrica con CER declarado del 2,11 % en el test de AI-Hub 013.
- Transcripcion de habla tipica coreana con CER del 5,70 % en AI-Hub 109.
- Procesamiento por lotes de segmentos de audio (`batch_size` configurable en el pipeline).
- Entrada de audio mono a 16 kHz; segmentos de hasta 29,5 s.
- Tokenizador de caracteres nativo v2 (`omniASR_tokenizer_written_v2.model`) incluido.
- No soporta tool calling, agentes, vision, audio generativo ni modo de razonamiento; es un modelo puramente discriminativo de ASR.

## Casos de uso

- Subtitulado de contenido coreano con locutores con disartria: el adaptador reduce el CER al 2,11 % en ese dominio, lo que permite generar subtitulos utilizables en videos divulgativos o entrevistas sin revisión manual intensiva.
- Accesibilidad en interfaces de voz: transcripcion en tiempo casi real de comandos o dictado de personas con trastornos neuromotores, usando el pipeline de fairseq2 con lotes pequenos y audio de 16 kHz.
- Actas y notas de reuniones en coreano: con segmentos de hasta 29,5 s se puede trocear una reunion y transcribir por bloques, aprovechando el CER del 5,70 % en habla tipica.
- Investigacion clinica en logopedia: comparacion de transcripciones antes y despues de terapia mediante el CER como metrica objetiva, dado que el modelo esta ajustado especificamente sobre AI-Hub 013.
- Preprocesado de corpus para entrenamiento de modelos de lenguaje: transcripcion masiva de audios coreanos combinados (disartricos y tipicos) con un unico modelo, evitando el sesgo de dominio que introduciria un ajuste solo en disartria.
- Transcripcion de clases y conferencias: el test externo de AI-Hub 71627 muestra CER del 16,49 %, adecuado para indexacion y busqueda aproximada aunque requiera revision para publicacion.
- Despliegue en entornos con recursos limitados: al ser un adaptador de 0,3 GB sobre un base de 1B, se puede servir en una sola GPU de gama media o incluso en CPU con float32 para volumenes bajos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el `model-index` de la model card:

| Dataset de test | Muestras | CER (%) | WER (%) |
|---|---|---|---|
| Combinado disartria + tipico (AI-Hub 013 + 109) | 38.599 | 4,30 | 15,69 |
| Disartria (AI-Hub 013) | 15.495 | 2,11 | 7,24 |
| Tipico (AI-Hub 109) | 23.104 | 5,70 | 20,96 |
| Externo, clases magistrales (AI-Hub 71627) | 10.000 | 16,49 | 42,53 |

Comparativa de evolucion citada en la model card (CER): base 11,75 % en tipico; ajuste completo solo disartria 13,31 % en tipico; LoRA solo disartria 12,35 % en tipico; este adaptador combinado 2,11 % en disartria y 5,70 % en tipico; test externo de 16,86 % a 16,49 %.

## Requisitos de hardware

- VRAM estimada: el base de 1B en float32 ocupa aproximadamente 4 GB de pesos; con el adaptador en float32 y overhead de activaciones, se recomienda al menos 6-8 GB de VRAM para inferencia comoda. No se han publicado cifras oficiales de VRAM.
- GPU recomendadas: cualquier GPU con 8 GB o mas; RTX 3060/4060 Ti, RTX 4090, A100 o H100 funcionan sin problema. En CPU es viable con `torch.float32` para volumenes moderados.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores.
- Opciones de despliegue: fairseq2 con el loader incluido (`load_omniasr.py`) y PEFT; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM y este es un modelo CTC de ASR).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | CER coreano disartrico | Licencia | Formato |
|---|---|---|---|---|---|
| Este adaptador (sobre omniASR-CTC-1B-v2) | 1,046B (70,8M entrenables) | 29,5 s | 2,11 % (AI-Hub 013) | Apache 2.0 | safetensors PEFT + base `.pt` |
| omniASR-CTC-1B-v2 base | 1,046B | 29,5 s | 11,78 % (citado) | no disponible en esta ficha | `.pt` fairseq2 |
| omniASR-CTC-1B-v2-ko-dysarthria (fusionado) | 1,046B | 29,5 s | no disponible | Apache 2.0 (segun repo) | fairseq2 |

No se dispone de datos de benchmarks de otros sistemas ASR coreanos (Whisper, etc.) en la informacion proporcionada para una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Solo reconoce coreano; no es multilingue.
- No es un modelo generativo: no soporta chat, razonamiento, tool calling ni agentes.
- El CER del 16,49 % en el test externo de clases magistrales indica degradacion fuera del dominio de entrenamiento; conviene validar antes de produccion en dominios acusticos distintos.
- El WER del 20,96 % en habla tipica es notablemente alto; el modelo esta optimizado para CER y para disartria, no para habla tipica general.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- El audio debe ser mono a 16 kHz y segmentos de hasta 29,5 s; audios mas largos requieren troceado previo.
- La primera carga requiere acceso a red para descargar el checkpoint base oficial de Meta.
- Riesgo de sesgo hacia las caracteristicas acusticas de los corpus AI-Hub coreanos; el rendimiento puede caer con microfonos, ruido o acentos no representados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los corpus AI-Hub tienen sus propias condiciones que deben revisarse por separado.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria-LoRA
- Modelo fusionado: https://huggingface.co/PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria
- Coleccion Korean Dysarthria Speech Recognition (ASR): https://huggingface.co/collections/PL-HFT/korean-dysarthria-speech-recognition-asr-6b1a088111a2ac5d849700d7
- Checkpoint base oficial v2: https://dl.fbaipublicfiles.com/mms/omniASR-CTC-1B-v2.pt
- AI-Hub (Open AI Dataset Project): https://www.aihub.or.kr
