# PL-HFT/omniASR-CTC-1B-v2-ko-dysarthria

## Resumen

omniASR-CTC-1B-v2-ko-dysarthria es un checkpoint de reconocimiento automatico del habla (ASR) en coreano, publicado por el usuario PL-HFT, especializado en habla disartrica (trastornos del habla de origen neurologico) y combinado con habla tipica. Se construye fusionando un adaptador LoRA sobre el modelo base OmniASR CTC 1B v2 de Meta, dando como resultado un checkpoint autonomo en FP32 de 975.675.056 parametros que no requiere descargar los pesos base ni cargar un adaptador PEFT por separado.

El modelo emplea la arquitectura nativa `wav2vec2_asr` (`1b_v2`) de fairseq2 con decodificacion CTC. La fusion se realizo sumando `(128 / 64) * (B @ A)` a 288 pesos de proyeccion del encoder en FP32, manteniendo intactos la cabeza CTC y el resto de tensores. Esto lo convierte en una solucion practica para desplegar ASR inclusivo en coreano sin infraestructura adicional de adaptadores.

Es relevante porque aborda un nicho poco cubierto: el reconocimiento de voz para personas con disartria, un colectivo que los sistemas ASR genericos suelen transcribir mal. Con una licencia Apache 2.0 y un unico fichero safetensors, el modelo es facil de integrar en pipelines de accesibilidad. La fecha de publicacion indicada en el repositorio es 2026-12-07.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | fairseq2 `wav2vec2_asr` (`1b_v2`) con decodificacion CTC |
| Parametros totales | 975.675.056 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | segmentos de audio de hasta 29,5 s (entrenamiento); 16 kHz mono |
| Tipos de cuantizacion | no disponible (checkpoint publicado en FP32) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), con tokenizer SentencePiece nativo incluido |

## Arquitectura y entrenamiento

El modelo es un `wav2vec2_asr` de fairseq2 en su variante `1b_v2`, con cerca de 976 millones de parametros y cabeza CTC. El checkpoint publicado es el resultado de fusionar el adaptador LoRA `PL-HFT/omniasr-ctc-1b-v2-ko-dysarthria-combine-lora` sobre los pesos nativos de OmniASR CTC 1B v2 de Meta. La fusion aplica `(128 / 64) * (B @ A)` a 288 pesos de proyeccion del encoder en FP32; la cabeza CTC y los demas tensores conservan sus valores originales.

El entrenamiento del adaptador uso el perfil combinado coreano: habla disartrica de AI-Hub 013 y habla tipica de AI-Hub 109. El split de entrenamiento contuvo 321.135 enunciados (514,37 horas) y el de validacion 38.459 enunciados (64,77 horas); el test interno de 38.599 enunciados se mantuvo reservado. La ejecucion (`20261020T163744095984Z`) se realizo en una NVIDIA A100-SXM4-80GB durante 5.020 actualizaciones del optimizador (una epoca nominal, semilla 42), con micro-lotes de 8 y acumulacion de gradientes hasta un lote efectivo de 64 enunciados. Se uso Fused AdamW con learning rate 0,0001, 350 pasos de warmup, decaimiento lineal, weight decay 0,01 y norma maxima de gradiente 1,0. La seleccion se hizo por menor perdida CTC de validacion (paso 5.020, perdida 4,57254, CER 4,92 %, WER 17,33 % sobre 38.459 enunciados). Se anadieron rellenos minimos de ceros a la derecha en 40 segmentos de entrenamiento y 3 de validacion para cumplir el minimo del frontend CTC.

## Capacidades

- Transcripcion de voz a texto en coreano mediante decodificacion CTC.
- Reconocimiento robusto de habla disartrica, gracias al ajuste fino sobre AI-Hub 013.
- Reconocimiento de habla tipica coreana (AI-Hub 109) en el mismo checkpoint.
- Procesamiento de audio a 16 kHz mono, con segmentos de hasta 29,5 segundos.
- Tokenizer SentencePiece nativo y procesador de `omnilingual-asr` incluidos en el repositorio.
- Carga autonoma sin descarga de pesos base ni adaptador PEFT separado.
- No soporta tool calling, agentes, vision ni audio multimodal; es un modelo puramente ASR.

## Casos de uso

- Subtitulado accesible para personas con disartria: el modelo transcribe habla con alteraciones neuromotoras con un CER del 2,11 % en el test de disartria de AI-Hub 013, lo que lo hace adecuado para generar subtitulos en tiempo casi real en entornos de accesibilidad.
- Dictado asistido en coreano: integrado en herramientas de escritura por voz para usuarios con movilidad reducida, aprovechando el bajo CER en habla disartrica y la licencia Apache 2.0 para uso comercial.
- Transcripcion de consultas clinicas: en entornos de logopedia o neurologia, permite documentar sesiones con pacientes con trastornos del habla, aunque requiere revision humana por el riesgo de error en dominios especializados.
- Atencion al cliente con habla atipica: en centros de llamadas coreanos, el modelo puede pretranscribir llamadas de usuarios con disartria para enrutarlas o asistir a agentes humanos, con un WER del 7,24 % en el conjunto de disartria.
- Investigacion en ASR inclusivo: sirve como checkpoint de referencia para comparar tecnicas de adaptacion (LoRA, fusion de pesos) en coreano, dado que el repositorio incluye manifiestos de entrenamiento y verificacion de la fusion.
- Procesamiento por lotes de corpus de habla: con 514 horas de entrenamiento y un unico fichero safetensors, es viable desplegarlo en pipelines de transcripcion masiva de grabaciones coreanas de hasta 29,5 segundos por segmento.
- Prototipado rapido en CPU: el repositorio incluye requisitos para runtime en CPU, lo que permite validar el modelo en entornos sin GPU antes de escalar a produccion.

## Benchmarks y rendimiento

Los resultados proceden del benchmark del LoRA de origen declarado por el autor; el benchmark completo no se volvio a ejecutar sobre los pesos fusionados. El scorer usa texto coreano normalizado y cada tasa divide la suma de distancias de edicion entre la suma de longitudes de referencia.

| Conjunto de evaluacion | CER (%) | WER (%) | Verificado |
|---|---:|---:|---|
| Test combinado disartria + habla tipica (AI-Hub 013 + 109) | 4,30 | 15,69 | No |
| Test de disartria coreana (AI-Hub 013) | 2,11 | 7,24 | No |
| Test de habla tipica coreana (AI-Hub 109) | 5,70 | 20,96 | No |
| Test externo de habla de conferencias (AI-Hub 71627) | 16,49 | 42,53 | No |

Validacion durante el entrenamiento (38.459 enunciados): perdida CTC 4,57254, CER 4,92 %, WER 17,33 %.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 3,9 GB solo para pesos (975,7 M de parametros), mas activaciones y buffers de audio; en la practica se recomienda al menos 6-8 GB para lotes pequenos.
- GPU recomendadas: NVIDIA A100-SXM4-80GB (usada en entrenamiento); para inferencia son suficientes GPUs con 8-16 GB, como RTX 4090, RTX 4080, L4 o T4.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP32; con cuantizacion no documentada, el margen seria mayor, aunque el autor no publica variantes cuantizadas.
- Opciones de despliegue: runtime nativo de fairseq2 con el loader incluido (`load_omniasr.py`) y el procesador de `omnilingual-asr`; tambien es posible exportar a otros runtimes, pero no se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | CER disartria coreana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omniASR-CTC-1B-v2-ko-dysarthria (este) | 975,7 M | segmentos hasta 29,5 s | 2,11 % (AI-Hub 013) | Apache 2.0 | Hugging Face, fairseq2 |
| OmniASR CTC 1B v2 (base, Meta) | ~1 B | no disponible | no disponible (sin ajuste a disartria) | no disponible en la informacion | checkpoint nativo de Meta |
| LoRA de origen (omniasr-ctc-1b-v2-ko-dysarthria-combine-lora) | adaptador sobre ~1 B | no disponible | mismos resultados declarados | Apache 2.0 | Hugging Face, requiere pesos base |

No se dispone de datos publicados de otros modelos ASR coreanos especializados en disartria en la informacion proporcionada para una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`); ademas, corresponden al LoRA de origen y no se recalcularon sobre los pesos fusionados.
- El rendimiento cae de forma notable en habla de conferencias externa (AI-Hub 71627): CER 16,49 % y WER 42,53 %, muy por encima de los conjuntos internos.
- Solo soporta coreano; no hay capacidades multilingues.
- Segmentos de audio limitados a unos 29,5 segundos; audios mas largos requieren troceado previo.
- Riesgo de alucinacion y errores en vocabulario especializado (terminos medicos, nombres propios), por lo que en entornos clinicos o de produccion se recomienda revision humana.
- Sesgos conocidos: el entrenamiento se apoya en corpus AI-Hub (013 y 109), por lo que puede generalizar peor fuera de los dominios y acentos representados en esos conjuntos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el repositorio tiene muy poca traccion (15 descargas, 0 likes) y no ha pasado por validacion de la comunidad.
- El despliegue depende de fairseq2 y de un loader propio incluido en el repositorio, lo que anade complejidad frente a runtimes estandar como vLLM u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PL-HFT/omniasr-ctc-1b-v2-ko-dysarthria
- LoRA de origen: https://huggingface.co/PL-HFT/omniasr-ctc-1b-v2-ko-dysarthria-combine-lora
- Modelo base nativo OmniASR CTC 1B v2 (Meta): https://dl.fbaipublicfiles.com/mms/omniASR-CTC-1B-v2.pt
- Model card en coreano: ./README.ko.md (dentro del repositorio)
- Configuracion de entrenamiento: ./metadata/training_config.yaml
- Manifiesto de exportacion: ./metadata/export_manifest.json
- Metricas de evaluacion: ./metadata/evaluation_metrics.json
- Verificacion de la fusion: ./metadata/merge_verification.json
