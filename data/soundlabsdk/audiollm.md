# SoundLabSDK/AudioLLM

## Resumen

AudioLLM es una familia de cuatro modelos de lenguaje de audio desarrollada por SoundLabSDK que cubre las tareas de texto a musica (T2M), texto a voz (TTS), voz a texto (STT) y voz a voz (STS). Los cuatro modelos comparten un backbone transformer de 24 capas con `d_model=768` y suman aproximadamente 957M de parametros en total, con checkpoints independientes por tarea en formato safetensors y licencia MIT.

El proyecto se presenta como un sistema de audio generado al 100 % por IA: los datos de entrenamiento proceden exclusivamente de audios de dominio publico de LibriVox en archive.org y los bancos de voz son sinteticos, generados con VoiceBankSDK sin grabaciones humanas con licencia. El entrenamiento se realizo a escala completa en dos GPU T4 de Kaggle (unos 29 GiB de VRAM combinada) mediante sharding del modelo entre `cuda:0` y `cuda:1`.

Su relevancia actual es limitada pero ilustrativa: demuestra que es posible entrenar una familia multimodal de audio con recursos de computo muy reducidos y datos de dominio publico, aunque las perdidas de entrenamiento publicadas (especialmente la de STT, 8.6299) indican que los checkpoints son preliminares y no estan listos para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer compartido (24 capas, `d_model=768`, 12 cabezas, `d_ff=3072`) con cabezas por tarea; el repositorio incluye ademas pesos base de ACE-Step (diffusion transformer, 3.5B parametros) |
| Parametros totales | ~957M en los cuatro modelos de tarea (T2M 245.4M, TTS 245.4M, STT 243.7M, STS 222.2M); el archivo `audiollm.safetensors` de 6.61 GB corresponde a ACE-Step base de 3.5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | `max_seq_len=8192` tokens |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors; el repo menciona fp32 para los cuatro modelos de tarea, ~3.8 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Otros parametros de configuracion: `vocab_size=32000` (tokens de texto), `codebook_size=2048` (tokens de audio), `sample_rate=48000` Hz, `n_fft=4000`, `hop_length=800`, `num_bins=2000`, `cyclic_states=1500`.

## Arquitectura y entrenamiento

El modelo utiliza un backbone transformer compartido entre las cuatro tareas, con 24 capas, dimension de modelo 768, 12 cabezas de atencion y dimension feed-forward 3072. Cada tarea dispone de su propio checkpoint de pesos (ficheros `tasks/t2m.safetensors`, `tasks/tts.safetensors`, `tasks/stt.safetensors` y `tasks/sts.safetensors`, de entre 889 MB y 982 MB cada uno). El repositorio incluye tambien `audiollm.safetensors` (6.61 GB), que corresponde a los pesos base de ACE-Step, un diffusion transformer de 3.5B parametros.

El entrenamiento se realizo en dos GPU T4 de Kaggle (15 GB cada una, unos 29 GiB combinados) con sharding en dos mitades: capas 0-11 en `cuda:0` y capas 12-23 en `cuda:1`, gestionado por el metodo `AudioBackbone.forward_hidden_from_h()`. Los datos de entrenamiento son 12 ficheros MP3 de dominio publico de LibriVox obtenidos de archive.org. Las perdidas finales declaradas son 0.8301 para T2M, 0.6186 para TTS, 8.6299 para STT y 0.7856 para STS. El kernel de entrenamiento es `thealidev/audiollm-full-scale-training-on-kaggle-gpu` (version v8, marcada como COMPLETE). No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Generacion de musica a partir de texto (T2M) mediante el checkpoint `t2m`.
- Sintesis de voz a partir de texto (TTS) mediante el checkpoint `tts`.
- Reconocimiento de voz a texto (STT) mediante el checkpoint `stt`, con perdida de entrenamiento elevada (8.6299).
- Conversion de voz a voz (STS) mediante el checkpoint `sts`.
- Procesamiento de audio a 48 kHz con representacion espectral de 2.000 bins lineales hasta Nyquist y memoria armonica ciclica de 1.500 estados.
- Compatibilidad con el SDK SoundLabSDK, que implementa sintesis de codebook armonico discreto a 48 kHz y clamping determinista INT16 en decibelios.
- Integracion con VoiceBankSDK para bancos de voz sinteticos (Kaiya, Lumen, Sola, Vexa) sin audio donante humano.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking ni capacidades multimodales mas alla del audio y el texto en ingles.

## Casos de uso

- Prototipado de sintesis de voz en ingles: el checkpoint `tts` puede generar locuciones a partir de texto en un entorno de investigacion con una sola GPU consumer, usando los bancos sinteticos de VoiceBankSDK para evitar dependencias de voces con licencia.
- Generacion de musica de fondo para demos y prototipos: el checkpoint `t2m` permite crear clips musicales breves a partir de descripciones textuales, adecuado para pruebas de concepto y no para produccion comercial dadas las perdidas de entrenamiento.
- Experimentacion academica en modelos de audio multimodales: la familia sirve como referencia reproducible de entrenamiento con sharding en dos T4 y datos de dominio publico, documentada con kernel y configuracion completos.
- Transcripcion de audio en ingles en entornos de bajo recurso: el checkpoint `stt` puede emplearse en pruebas de reconocimiento de voz, aunque su perdida de 8.6299 y el limitado conjunto de entrenamiento (12 MP3) hacen previsible una precision baja.
- Conversion de voz para investigacion en privacidad: el checkpoint `sts` combinado con VoiceBankSDK permite transformar voz de entrada en voces sinteticas sin audio donante humano, util en estudios sobre anonimizacion de voz.
- Evaluacion de pipelines de audio en CPU: los benchmarks publicados (latencia de 740-1400 ms para 50 tokens en CPU, ~1.09 muestras/s) permiten usar el modelo como banco de pruebas para medir rendimiento de inferencia en hardware sin GPU.
- Base para fine-tuning de tareas de audio en ingles: el backbone compartido de 24 capas y la configuracion unica (`config.json`) facilitan adaptar los checkpoints a nuevos corpus de dominio publico.

## Benchmarks y rendimiento

La model card declara un `model-index` con `results: []`, es decir, sin resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros). Los unicos datos de rendimiento publicados son perdidas de entrenamiento y latencias medidas en CPU:

| Tarea | Parametros | Perdida de entrenamiento | Latencia CPU (50 tokens, forward) |
|---|---|---|---|
| T2M | 245.4M | 0.8301 | 879 ms |
| TTS | 245.4M | 0.6186 | 1400 ms |
| STT | 243.7M | 8.6299 | 782 ms |
| STS | 222.2M | 0.7856 | 740 ms |

Datos adicionales: tiempo de carga de checkpoint de ~0.01 s por modelo, ~3.8 GB en fp32 para los cuatro modelos de tarea (~956M parametros), throughput del backbone compartido de ~1.09 muestras/s en CPU, y expectativa declarada por el autor de 10-50x mas rapido en GPU T4 (no medida). Los informes completos estan en `benchmarks/audiollm_benchmark_20261222_035948.md` y `.json` dentro del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: los cuatro checkpoints de tarea suman ~3.8 GB en fp32; un solo checkpoint de tarea ocupa entre 889 MB y 982 MB en safetensors, por lo que la inferencia de una tarea cabe holgadamente en 2-4 GB de VRAM en fp32.
- El archivo `audiollm.safetensors` (ACE-Step base, 3.5B parametros, 6.61 GB) requiere mas VRAM si se carga completo; no se detalla el requisito exacto.
- GPU recomendadas: el entrenamiento se realizo en 2x NVIDIA T4 (15 GB cada una) con sharding en dos dispositivos; para inferencia de una tarea basta una GPU consumer.
- Cabe en GPU consumer: si, cualquier GPU con al menos 4 GB de VRAM puede cargar un checkpoint de tarea individual en fp32.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el modelo se distribuye como safetensors y se integra con SoundLabSDK (`pip install soundlab-sdk`) y VoiceBankSDK.
- Latencia y throughput: 740-1400 ms por forward de 50 tokens en CPU segun tarea; ~1.09 muestras/s en CPU; en GPU T4 se espera 10-50x mas rapido segun el autor, sin medicion publicada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia estructural, la familia AudioLLM (cuatro tareas, ~957M parametros en total, contexto de 8192 tokens, licencia MIT, solo ingles) se posiciona en la categoria de modelos de audio pequenos entrenables en hardware de consumo, pero no hay datos de benchmarks que permitan compararla con alternativas como Whisper, Bark, MusicGen o modelos de audio-LLM de mayor escala.

| Modelo | Parametros | Contexto | Licencia | Idiomas | Benchmarks publicados |
|---|---|---|---|---|---|
| AudioLLM (SoundLabSDK) | ~957M (4 tareas) | 8192 tokens | MIT | Ingles | No (solo perdidas y latencias CPU) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La perdida de entrenamiento de STT (8.6299) es muy superior a la de las demas tareas, lo que indica un rendimiento pobre en reconocimiento de voz; el propio autor lo reconoce como limitacion por la dificultad de la regresion speech-to-text con datos escasos.
- El entrenamiento se realizo con solo 12 ficheros MP3 de LibriVox; el riesgo de sobreajuste y de baja generalizacion es alto.
- Solo se soporta ingles; no hay capacidades multilingues documentadas.
- No hay benchmarks estandar publicados (MMLU, WER, MOS u otros), por lo que no es posible evaluar calidad objetiva frente a alternativas.
- La licencia MIT permite uso comercial, pero el estado preliminar de los checkpoints y las perdidas publicadas desaconsejan su uso en produccion sin evaluacion adicional.
- El repositorio incluye pesos de ACE-Step (3.5B) cuyo regimen de licencia y procedencia no se detalla en la model card; conviene verificar antes de reutilizarlos.
- Riesgo de alucinacion y artefactos en audio generado: no se documentan evaluaciones perceptuales ni pruebas de robustez.
- El modelo no documenta soporte de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para pipelines agenticos.
- Las cifras de rendimiento en GPU son expectativas del autor (10-50x sobre CPU) y no mediciones publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/SoundLabSDK/AudioLLM
- DOI: https://doi.org/10.57967/hf/12662
- SoundLabSDK (GitHub): https://github.com/SoundLabOrg/SoundLabSDK
- SoundLabSDK (PyPI): `pip install soundlab-sdk`
- VoiceBankSDK (GitHub): https://github.com/Nexis4-Kpop/VoiceBankSDK
- Kernel de entrenamiento: `thealidev/audiollm-full-scale-training-on-kaggle-gpu` (v8)
- Informe de benchmarks: `benchmarks/audiollm_benchmark_20261222_035948.md` y `.json` (en el repositorio)
- Datos de entrenamiento: LibriVox en archive.org (dominio publico)
