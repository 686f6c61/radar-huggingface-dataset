# RomyR911/capung-1m-id

## Resumen

CAPUNG-1M-ID es un modelo de lenguaje causal de 1,08 millones de parametros entrenado desde cero por el autor RomyR911 (proyecto CAPUNG) sobre un Transformer estilo GPT-2 de 4 capas. Su proposito es el modelado de historias infantiles en indonesio (dataset Dongeng) combinado con un 25% de tareas sinteticas de cadenas de texto (tareas D2). Es un checkpoint de investigacion, no un asistente conversacional ni un modelo de chat.

El modelo emplea un tokenizador BPE a nivel de bytes de 2.048 tokens y una longitud de contexto de 256 tokens. Se entreno durante 12,288 millones de tokens por semilla en CPU (8 hilos de PyTorch, pico de RSS de aproximadamente 1,07 GB), y se publican tres semillas (s0, s1, s2). Su relevancia es metodologica: documenta de forma reproducible el proceso de seleccion de tokenizador, mezcla de datos y evaluacion de un modelo minimo en un idioma de recursos medios como el indonesio.

No es compatible con `transformers`: requiere cargar las clases PyTorch incluidas en el repositorio (`src/model.py`, `src/tokenizer.py`) y los checkpoints fragmentados en float16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2: 4 capas, 4 cabezas, `d_model=128`, MLP GELU 4x, embeddings posicionales aprendidos, embeddings de entrada/salida atados, dropout 0 |
| Parametros totales | 1.083.648 (788.736 no-embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float16; modelo cargado en float32) |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT (codigo y pesos); datos Dongeng MIT |
| Formato de pesos | Checkpoints PyTorch fragmentados (`model-*.pt`, `state_dict` en float16) y `config.json`; tokenizador JSON `capung-bpe-v1` |

## Arquitectura y entrenamiento

El modelo es un Transformer causal decoder-only de 4 capas y 4 cabezas de atencion con dimension de modelo 128, MLP GELU de factor 4x, embeddings posicionales aprendidos y embeddings de entrada y salida atados. El tokenizador es un BPE a nivel de bytes de 2.048 tokens (256 tokens de byte, 2 especiales `<|bos|>` y `<|eos|>`, y 1.790 merges), entrenado sobre las primeras 5.000 historias de Dongeng (5.821.590 caracteres), con una ratio de 4,4536 bytes por token sobre el flujo de entrenamiento de 60.000 historias.

El entrenamiento se realizo integramente en CPU (8 hilos de PyTorch, pico de RSS de aproximadamente 1,07 GB) durante 3.000 pasos con batch 16 y bloque de 256, lo que suma 12.288.000 tokens por semilla. La mezcla de datos es 75% ventanas de Dongeng (12 por batch) y 25% ventanas de tareas sinteticas D2 (4 por batch). Los datos de entrenamiento son 60.000 historias del split de entrenamiento de `farrelmahaztra/Dongeng` (MIT) y tareas D2 generadas localmente; para evaluacion se usan 500 historias de validacion, el split de test oficial de 10.000 historias y 6.593 extractos de Wiki CC-BY-SA de `apricitea/bahasa-indonesia-corpus` (solo para medir BPB fuera de dominio). No se hizo fine-tuning de ningun modelo externo ni se usaron pesos preentrenados de terceros.

La seleccion del tokenizador se documento en el experimento E0b, comparando cinco candidatos por BPB de validacion, reduccion de longitud y throughput de entrenamiento; `dongeng_bpe_2048` obtuvo el mejor BPB de validacion (1,02613) y de test de Dongeng (1,03659).

## Capacidades

- Generacion de texto autoregresiva en indonesio, orientada a continuaciones de historias infantiles.
- Modelado de tareas sinteticas de cadenas de texto (conjunto D2) mezcladas en el entrenamiento.
- Tokenizacion BPE a nivel de bytes con fallback sin perdida.
- No dispone de modo chat ni de plantilla de conversacion.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades de vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al indonesio; el modelo no fue entrenado ni evaluado en otros idiomas.

## Casos de uso

- Investigacion reproducible sobre tokenizadores de baja escala: el repositorio incluye los informes E0b, E1b, E1c y E1d con las tablas de comparacion, lo que permite replicar el proceso de seleccion de vocabulario en un idioma de recursos medios.
- Estudio de mezclas de datos en modelos minimos: la mezcla 75/25 entre historias reales y tareas sinteticas D2 sirve como caso de estudio controlado para medir el efecto de datos sinteticos en un modelo de 1M de parametros.
- Generacion de continuaciones de cuentos infantiles en indonesio: con prompts como "Suatu hari, seekor kucing kecil" el modelo produce continuaciones muestreadas (temperatura 0,8, top_k 40) utiles para prototipos de texto infantil, siempre con revision humana.
- Banco de pruebas de infraestructura de inferencia en CPU: al ocupar aproximadamente 1 GB de RSS y cargar en float32, es adecuado para validar pipelines de carga de checkpoints fragmentados y tokenizadores personalizados sin GPU.
- Educacion y docencia: el codigo de `src/model.py` (clases `TinyCausalLM` y `ModelConfig`) y `src/tokenizer.py` (`ByteBPETokenizer`) permite explicar de extremo a extremo el funcionamiento de un Transformer causal y un BPE a nivel de bytes.
- Evaluacion de BPB fuera de dominio: el modelo y los scripts permiten medir perplejidad en bytes sobre corpus indonesios como Wiki CC-BY-SA para estudiar la degradacion fuera de dominio de modelos diminutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de evaluacion proporcionados son de BPB del tokenizador en el experimento E0b:

| Tokenizador | Vocab | Bytes/token | BPB validacion | BPB test Dongeng | BPB Wiki |
|---|---:|---:|---:|---:|---:|
| `e0_bpe_512_ref` | 512 | 1,9795 | 1,25186 | 1,25943 | 4,10972 |
| `dongeng_bpe_1024` | 1.024 | 3,5379 | 1,10949 | 1,11853 | 4,13547 |
| `byte` | 258 | 1,0000 | 1,53524 | 1,54227 | 4,22326 |
| `dongeng_bpe_2048` (seleccionado) | 2.048 | 4,4536 | 1,02613 | 1,03659 | 4,10924 |

Todos los modelos de sondeo de E0b se entrenaron 2.000 pasos con bloque 128. Los resultados completos por semilla (s0, s1, s2) estan en `eval/` y en `docs/E1d.md`, pero no se incluyen cifras concretas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se entrena y ejecuta en CPU. Con 1,08M de parametros en float32 ocupa del orden de unos pocos MB de pesos, y el pico de RSS documentado durante el entrenamiento es de aproximadamente 1,07 GB.
- GPU recomendadas: no se especifican; cualquier GPU consumer es sobrada para inferencia.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual, aunque el autor no lo ha probado en GPU.
- Opciones de despliegue: no compatible con vLLM, llama.cpp, Ollama ni TGI. Requiere `torch` y `numpy` y las clases de `src/`; el ejemplo `src/example.py` se probo con Python 3.15.3 y `torch 2.16.0+cpu`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Como referencia interna del propio proyecto, el modelo se compara con sus variantes de tokenizador (E0b) y con las tres semillas s0, s1 y s2 del mismo experimento E1d.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CAPUNG-1M-ID (E1d mix25) | 1.083.648 | 256 tokens | MIT | Hugging Face, checkpoints PyTorch |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint de investigacion, no un asistente: no tiene modo chat, plantilla de conversacion ni alineacion (no se menciona RLHF ni DPO).
- Riesgo alto de alucinacion y de texto incoherente por su escala (1,08M de parametros) y por el dominio acotado de entrenamiento.
- Contexto de solo 256 tokens; el modelo no ha sido evaluado mas alla de esa longitud.
- Solo indonesio; no hay evaluacion multilingue.
- Entrenado sobre historias infantiles sinteticas y tareas sinteticas D2, por lo que puede reproducir sesgos o patrones del dataset Dongeng.
- No es compatible con `transformers`: `AutoModelForCausalLM.from_pretrained` no lo carga; hay que usar `src/model.py` y `src/tokenizer.py`.
- Los pesos se publican en float16 y se cargan en un modelo float32; hay que usar `torch.load(..., weights_only=True)`.
- Licencia MIT para codigo y pesos, y MIT para los datos Dongeng; el corpus Wiki CC-BY-SA usado en evaluacion no se redistribuye en el repositorio.
- No apto para produccion sin revision humana: las continuaciones generadas deben filtrarse y validarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RomyR911/capung-1m-id
- Dataset Dongeng: https://huggingface.co/datasets/farrelmahaztra/Dongeng
- Corpus de referencia para evaluacion: https://huggingface.co/datasets/apricitea/bahasa-indonesia-corpus
- Paper referenciado (arXiv:2305.07759): https://arxiv.org/abs/2305.07759
- Paper referenciado (arXiv:2504.09184): https://arxiv.org/abs/2504.09184
