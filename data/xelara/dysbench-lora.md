# Xelara/DysBench-LoRA

## Resumen

DysBench-LoRA es un repositorio de 25 adaptadores LoRA publicados por Xelara para el reconocimiento de habla con disartria en varios idiomas. Los adaptadores se montan sobre cinco modelos base distintos —Whisper large-v3-turbo, Qwen2.5-Omni-7B, Qwen3-Omni-30B-A3B-Instruct, Phi-4-multimodal-instruct y Step-Audio-R1.1— y se combinan con cuatro corpus clínicos (CDSD, EasyCall, TORGO y UASpeech) más una variante agregada (pooled), formando una matriz de 5 bases x 5 fuentes de entrenamiento. El objetivo es estudiar el comportamiento de los modelos ante habla patológica en inglés, italiano y mandarín, con datos con permiso de procesamiento.

Cada adaptador emplea rango 16, alpha 32 y dropout 0.05, y se seleccionó la última actualización de cada ejecución. El repositorio ocupa 20,9 GB y contiene únicamente configuraciones PEFT, pesos SafeTensors, manifiestos (`adapters.json`, `models.json`) y avisos de licencia; no incluye grabaciones, transcripciones de referencia ni checkpoints completos. Es una publicación de investigación sin validación clínica, por lo que su uso queda restringido a evaluación experimental y nunca a diagnóstico ni a ejecución no confirmada de dispositivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre modelos multimodales y de reconocimiento de habla; el modelo base varía según el subdirectorio |
| Parametros totales | No disponible (los adaptadores son actualizaciones de bajo rango; el tamaño completo depende del modelo base) |
| Parametros activos | No disponible (Qwen3-Omni-30B-A3B-Instruct es MoE; el resto de bases no) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés, italiano y mandarín |
| Licencia | No disponible para el repositorio; las bases arrastran MIT (Whisper, Phi-4) y Apache 2.0 (Qwen, Step-Audio) |
| Formato de pesos | SafeTensors (PEFT) |

Configuración común del adaptador: rango 16, alpha 32, dropout 0.05. La tabla siguiente resume las bases y las subdivisiones:

| Directorio | Modelo base | Revision | Tokens por generación |
|---|---|---|---|
| `whisper` | openai/whisper-large-v3-turbo | `41f01f3fe87f` | 444 |
| `qwen25` | Qwen/Qwen2.5-Omni-7B | `ae9e1690543f` | 448 |
| `qwen3` | Qwen/Qwen3-Omni-30B-A3B-Instruct | `26291f793822` | 448 |
| `phi4` | microsoft/Phi-4-multimodal-instruct | `93f923e1a772` | 256 |
| `step_audio` | stepfun-ai/Step-Audio-R1.1 | `8abb296c0912` | 512 |

Subdirectorios de entrenamiento disponibles por cada base (`cdsd`, `easycall`, `torgo`, `uaspeech` y `pooled`):

| Subdirectorio | Idioma de entrenamiento | Draws | Updates |
|---|---:|---:|---:|
| cdsd | Mandarín | 354.849 | 11.090 |
| easycall | Italiano | 25.743 | 805 |
| torgo | Inglés | 7.779 | 244 |
| uaspeech | Inglés | 18.297 | 572 |
| pooled | Mandarín, italiano e inglés | 406.668 | 12.709 |

## Arquitectura y entrenamiento

Los adaptadores son actualizaciones LoRA estándar de PEFT (rango 16, alpha 32, dropout 0.05) acopladas a modelos preentrenados de distinta naturaleza arquitectónica: un encoder-decoder ASR (Whisper large-v3-turbo), modelos multimedia multimodales (Qwen2.5-Omni-7B, Qwen3-Omni-30B-A3B-Instruct, Phi-4-multimodal-instruct) y un sistema de audio-reasoning (Step-Audio-R1.1). Los detalles internos de cada base —dimensiones, número de capas, mecanismos de atención— pertenecen a las model cards originales.

El entrenamiento se realizó siempre sobre el grupo clínico de cada corpus. La variante `pooled` muestrea primero entre corpus y después entre hablantes con pesos proporcionales a la raíz cuadrada del número de grabaciones por grupo, combinando CDSD (mandarín), EasyCall (italiano) y TORGO/UASpeech (inglés). Dos corpus (GermanPD y PC-GITA) quedan únicamente para evaluación. No se documentan técnicas de RLHF/DPO ni de decodificación especulativa; el repositorio sí incluye recetas de entrenamiento, decodificadores y código de evaluación en el repositorio de GitHub asociado. Los adaptadores `phi4` y `step_audio` requieren loaders específicos para mantener activa la adaptación de voz nativa junto al nuevo LoRA, y `qwen3` necesita una versión de Transformers compatible con los nombres de proyección por experto originales.

## Capacidades

- Reconocimiento automático de habla disártrica en inglés, italiano y mandarín.
- Adaptación a 25 combinaciones distintas de base y corpus, permitiendo comparar familias de modelos bajo un mismo protocolo.
- Compatibilidad con los decodificadores específicos descritos en el repositorio de DysBench.
- Evaluación con métricas de tasa de edición (edit rate) y similitud de embeddings de texto.
- No se documentan otras capacidades (tool calling, agentes, visión, generación de texto general) en esta publicación, ya que el pipeline es únicamente ASR.
- Ninguna capacidad clínica validada: los adaptadores son estrictamente de investigación.

## Casos de uso

- Investigación comparativa de ASR disártrico: usar los 25 adaptadores sobre los mismos audios para aislar el efecto de la base frente al del corpus de entrenamiento, eligiendo el par `pooled` o específico del idioma y la base de interés.
- Validación de pipelines de transcripción clínica: probar si un modelo base (por ejemplo, Whisper large-v3-turbo) con `whisper/pooled` reduce la tasa de edición en grabaciones de pacientes frente a la versión sin adaptador, antes de decidir su uso en un entorno controlado.
- Desarrollo de herramientas de accesibilidad para hablantes con disartria, empleando `easycall` o `uaspeech` como punto de partida para transcripción asistida con revisión humana obligatoria.
- Reproducción de experimentos publicados: descargar un adaptador concreto, verificar su SHA-256 con `adapters.json` y ejecutarlo según las recetas del repositorio de DysBench para contrastar cifras.
- Evaluación de generalización multi-idioma: comparar el adaptador `pooled` frente a los específicos (`cdsd`, `easycall`, `torgo`, `uaspeech`) para medir degradación al transferir entre lenguas y condiciones de grabación.
- Estudio de errores por hablante y por corpus: usar las salidas del decodificador del repositorio para analizar qué patrones de error persisten incluso con tasas de edición bajas o alta similitud de embeddings.
- Integración en pipelines de investigación ASR: los LoRA son incrementales, por lo que se pueden cargar junto a la base en un entorno de inferencia para pruebas A/B sin duplicar checkpoints completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el uso de tasa de edición y similitud de embeddings de texto como métricas de evaluación, y avisa de que tasas bajas o similitudes altas pueden ocultar comandos erróneos, pero no se incluyen cifras.

## Requisitos de hardware

- El repositorio completo ocupa 20,9 GB; el uso en producción se hace descargando un único adaptador con `allow_patterns` (por ejemplo `whisper/pooled/*`).
- VRAM estimada: no disponible. Depende íntegramente del modelo base cargado; Whisper large-v3-turbo y Phi-4 son los candidatos más ligeros de la matriz, mientras que Qwen3-Omni-30B-A3B-Instruct y Step-Audio-R1.1 son los más exigentes.
- GPU recomendadas: no disponible explícitamente en la información proporcionada. Por tamaño de base, los modelos de 7B (Qwen2.5-Omni) pueden ejecutarse en GPU de 24 GB con cuantización, y los de 30B requieren GPUs de 80 GB o cuantización agresiva; no hay confirmación en la model card.
- Compatibilidad con GPU de consumo: no disponible.
- No se publican latencias ni cifras de throughput.
- Los LoRA se cargan con PEFT; el repositorio proporciona scripts propios (`transcribe.py`, `models.json`) para fijar revisiones de la base y decodificar. No se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Base | Contexto / tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|
| DysBench-LoRA (`whisper`) | Whisper large-v3-turbo | Adaptador LoRA, contexto no disponible | Base MIT | Repo público |
| DysBench-LoRA (`qwen25`) | Qwen2.5-Omni-7B | Adaptador LoRA, base 7B | Base Apache 2.0 | Repo público |
| DysBench-LoRA (`qwen3`) | Qwen3-Omni-30B-A3B-Instruct | Adaptador LoRA, base MoE 30B totales | Base Apache 2.0 | Repo público |
| DysBench-LoRA (`phi4`) | Phi-4-multimodal-instruct | Adaptador LoRA | Base MIT | Repo público |
| DysBench-LoRA (`step_audio`) | Step-Audio-R1.1 | Adaptador LoRA | Base Apache 2.0 | Repo público |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible |

La comparativa útil se realiza dentro de la propia matriz: los cinco directorios de base permiten contrastar familias distintas ante los mismos corpus y protocolo de evaluación.

## Limitaciones y advertencias

- Sin validación clínica: la model card indica explícitamente que no se debe usar la salida para diagnóstico ni para accionar dispositivos sin confirmación.
- Riesgo de alucinación y comandos erróneos: una tasa de edición baja o una alta similitud de embeddings no excluye transcripciones incorrectas; los patrones de error varían ampliamente entre hablantes y corpus.
- Cobertura limitada a inglés, italiano y mandarín; GermanPD y PC-GITA son solo de evaluación y no participan en el entrenamiento.
- El repositorio no publica checkpoints completos ni grabaciones; solo los adaptadores y las recetas, y su uso requiere descargar las bases por separado con las revisiones exactas fijadas.
- Licencia del propio repositorio no disponible; los avisos de las bases (MIT y Apache 2.0) están incluidos, pero las condiciones de uso de los corpus los fijan sus proveedores.
- Requisitos de compatibilidad: `qwen3` exige una versión concreta de Transformers; `phi4` y `step_audio` necesitan loaders específicos para mantener sus adaptadores de audio nativos.
- Sin datos publicados de benchmarks, hardware, latencia ni cuantización: cualquier decisión de despliegue requiere evaluación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xelara/DysBench-LoRA
- Repositorio de DysBench: https://github.com/hyzhao06/DysBench
- Base Whisper large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo/tree/41f01f3fe87f28c78e2fbf8b568835947dd65ed9
- Base Qwen2.5-Omni-7B: https://huggingface.co/Qwen/Qwen2.5-Omni-7B/tree/ae9e1690543ffd5c0221dc27f79834d0294cba00
- Base Qwen3-Omni-30B-A3B-Instruct: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct/tree/26291f793822fb6be9555850f06dfe95f2d7e695
- Base Phi-4-multimodal-instruct: https://huggingface.co/microsoft/Phi-4-multimodal-instruct/tree/93f923e1a7727d1c4f446756212d9d3e8fcc5d81
- Base Step-Audio-R1.1: https://huggingface.co/stepfun-ai/Step-Audio-R1.1/tree/8abb296c09123345b09de57dbc2830b6a12134b1
- Avisos de licencia internos: `licenses/Whisper-MIT.txt`, `licenses/Phi4-MIT.txt`, `licenses/Apache-2.0.txt`
