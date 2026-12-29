# ryugyosoft/onw

## Resumen

onw (俺のNPUがこんなに動くわけない, "mi NPU no puede funcionar tan bien") es un motor de inferencia de LLM para las NPU integradas de Intel, desarrollado por ryugyosoft. El repositorio `ryugyosoft/onw` de Hugging Face agrupa el motor (aproximadamente 1 GB) y la documentacion, con licencia Apache 2.0, pensado para ejecutar modelos de hasta 35B de parametros en ordenadores con Core Ultra (Meteor Lake, Arrow Lake, Lunar Lake y Panther Lake) bajo Windows 11 o Ubuntu 22.04+.

La propuesta es ejecutar modelos MoE y modelos de 27B con pesos de 2 bits sobre la NPU de bajo consumo en lugar de la GPU, con lo que el ventilador permanece a bajas revoluciones. Para ello el proyecto incluye una version modificada de OpenVINO cuyo plugin de NPU y compilador soportan calculos de 2 bits y una representacion que evita cargar las tablas de pesos en el grafo; segun el autor, esto reduce el uso de memoria de un modelo de 27B en 2 bits de 13,8 GB a 8,7 GB.

Es relevante ahora porque la NPU del portatil queda habilitada como acelerador de inferencia de modelos de gran tamano (hasta 31 GB de descarga en Qwen4-35B-A3B NF4), con tasa de generacion de 14 a 17 tok/s en Panther Lake, algo que hasta ahora requeria GPU dedicada o modelos muy cuantizados en llama.cpp. Los idiomas declarados en los metadatos son japones e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia basado en OpenVINO modificado (plugin y compilador de NPU) con soporte de MoE, pesos de 2 bits y prelectura especulativa; no es un modelo unico sino un contenedor de varios modelos |
| Parametros totales | Depende del modelo ejecutado: de 4B (Ternary Bonsai 2 4B) a 35B (Qwen4-35B-A3B, Qwen3.6-35B-A3B) |
| Parametros activos | Depende del modelo: 3B en Qwen4-35B-A3B, Qwen3.6-35B-A3B, Cascade-3 30B-A3B y LLM-jp 4.1 32B-A3B; 2,5B en MiniCPM5 15B-A2.5B; 30B densos en Muse Glimmer 1.5 30B |
| Longitud de contexto | No disponible (la card solo menciona tamanos de prompt medidos: 0,8K, 1K, 2K, 2,5K, 4K) |
| Tipos de cuantizacion | INT4, INT8, NF4 y 2 bits (ternario); el autor indica que el OpenVINO estandar no ejecuta correctamente modelos de 2 bits |
| Idiomas soportados | ja, en |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO (libreria `openvino`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

onw no es un modelo entrenado, sino un motor de inferencia. Su componente tecnico diferencial es un fork de OpenVINO en el que se han modificado el plugin de NPU y el compilador para ejecutar aritmetica de 2 bits correctamente y para mantener las tablas de pesos fuera del grafo compilado. Los modelos soportados son de arquitecturas diversas: MoE densos y con expertos activos reducidos (Qwen4-35B-A3B, Qwen3.6-35B-A3B, Qwen3.6-REAP-18B-A3B, Cascade-3 30B-A3B, MiniCPM5 15B-A2.5B, LLM-jp 4.1 32B-A3B), un modelo hibrido Mamba-2 con atencion (Cascade-3 30B-A3B de NVIDIA), densos (Muse Glimmer 1.5 30B, gpt-oss-20b) y modelos con pesos ternarios de 2 bits (Ternary Bonsai 2.5 27B, Ternary Bonsai 2 9B, 4B).

Anade mecanismos de prelectura especulativa por modelo: MTP en Qwen4-35B-A3B, DFlash 2 en Inkling 2 Mini, Muse Glimmer 1.5 30B y Cascade-3, DSpark en MiniCPM5 15B-A2.5B y EAGLE-3 en LLM-jp 4.2 8B. La mayoria de los modelos procesan texto; Qwen3.6 y Qwen4 aceptan imagenes y video, Castro/Ternary Bonsai aceptan imagen y algunos video. No hay informacion sobre datasets, numero de tokens de entrenamiento, RLHF o DPO, ya que el proyecto no entrena modelos propios; los modelos subidos son cuantizaciones propias (NF4, INT4, INT8, 2 bits) preparadas para el motor.

## Capacidades

- Generacion de texto con modelos de 4B a 35B en la NPU integrada de Intel.
- Razonamiento y modo de pensamiento ("thinking") en las variantes LLM-jp 4.x Thinking (8B y 32B-A3B) y en MiniCPM5 15B-A2.5B.
- Llamada a herramientas (tool calling) y razonamiento en varios pasos en MiniCPM5 15B-A2.5B, segun la card.
- Entrada multimodal de imagen y video en Qwen4-35B-A3B, Qwen3.6-35B-A3B, Qwen3.6-REAP-18B-A3B; imagen en Ternary Bonsai 2.5 27B y Ternary Bonsai 2 9B/4B.
- Prelectura especulativa nativa por modelo (MTP, DFlash 2, DSpark, EAGLE-3) para acelerar la decodificacion en NPU.
- Ejecucion en local sin GPU dedicada, con bajo consumo y ventilacion reducida.
- Interfaz de servidor local con ventana propia y chat accesible desde el navegador.
- Instalacion mediante script de una linea en Windows (PowerShell, `install.ps1`) y Ubuntu (`install.sh`).
- Gestion de descarga y carga de modelos desde la propia aplicacion.

## Casos de uso

- Asistente local en portatil Core Ultra: usar Qwen4-35B-A3B NF4 como servidor de chat en local con 14 a 17 tok/s y un consumo de memoria de 23 a 26 GB, sin GPU dedicada, para entornos con datos que no pueden salir del equipo.
- Atencion de bajo consumo en oficina: modelos de 4B a 8B en 2 bits (Ternary Bonsai 2 4B a 26-30 tok/s) sobre NPU permiten mantener el portatil silencioso y con bateria prolongada durante conversaciones multiturno.
- Analisis de documentos e imagenes en el dispositivo: Qwen3.6-35B-A3B NF4 admite imagen y video con 18 a 20 GB de memoria y 25 tok/s en Panther Lake; util para extraer informacion de capturas o fotogramas sin subir archivos a la nube.
- Agentes y automatizacion con tool calling: MiniCPM5 15B-A2.5B NF4 procesa prompts a unos 1.360 tok/s (1K) y genera entre 23 y 57 tok/s con solo 9 a 11 GB, adecuado para pipelines de llamadas a funciones encadenadas en local.
- Desarrollo y prueba de modelos cuantizados: el motor permite comparar INT4, INT8, NF4 y 2 bits de los mismos modelos (LLM-jp 4.2 8B, Qwen3.6-35B-A3B) en el mismo hardware para medir velocidad y memoria antes de llevarlos a produccion.
- Procesamiento de texto hibrido Mamba-2/atencion: Cascade-3 30B-A3B NF4 (25 tok/s, 730-740 tok/s de prompt en 2K) sirve para tareas de contexto medio con buena latencia en maquinas Intel sin GPU.
- Investigacion sobre inferencia de baja precision: el fork de OpenVINO y los modelos ternarios de 27B en 11 GB sirven como base para estudiar el comportamiento de pesos de 2 bits en aceleradores NPU.

## Benchmarks y rendimiento

La card no publica resultados academicos (MMLU, HumanEval, GSM8K, etc.). Los unicos datos de rendimiento son de velocidad de inferencia medidos por el autor. No se han publicado resultados de benchmarks en la informacion disponible.

Rendimiento medido en Panther Lake (Core Ultra X7 358H, 64 GB):

| Modelo | Prelectura | Generacion (tok/s) | Prompt (tok/s) | Memoria |
|---|---|---|---|---|
| Qwen4-35B-A3B NF4 | MTP | 14-17 | ~880 (2K) | ~23-26 GB |
| Ternary Bonsai 2.5 27B (2 bits) | - | ~5 | ~75 (0,8K) | ~11 GB |
| Inkling 2 Mini NF4 | DFlash 2 | 16-26 | ~170 (4K) | ~15 GB |
| Cascade-3 30B-A3B NF4 | DFlash 2 | ~25 | 730-740 (2K) | ~18 GB |
| MiniCPM5 15B-A2.5B NF4 | DSpark | 23-57 | ~1.360 (1K) | ~9 GB |
| Muse Glimmer 1.5 30B NF4 | DFlash 2 | 7-28 | ~440 (1K) | ~18 GB |
| LLM-jp 4.2 8B NF4 | EAGLE-3 | 17-28 | ~320 (2,5K) | ~6,5 GB |

Comparativa INT4 (Arrow Lake) frente a NF4/2 bits (Panther Lake), en tok/s:

| Modelo | INT4 (Arrow Lake) | NF4 / 2 bits (Panther Lake) |
|---|---|---|
| Qwen4-35B-A3B | 5,4 | 14-17 |
| Qwen3.6-35B-A3B | 7,5 | 25 |
| Qwen3.6-REAP-18B-A3B | 6,8 | no disponible |
| Inkling 2 Mini | 8-13 | 16-26 |
| Cascade-3 30B-A3B | 8,5 | 25 |
| MiniCPM5 15B-A2.5B | 11-31 | 23-57 |
| gpt-oss-20b | 9 | no disponible |
| LLM-jp 4.1 32B-A3B | 5,8 | no disponible |
| LLM-jp 4.2 8B | 5,6-9,7 | 17-28 |
| LLM-jp 4.1 8B | 6,6-10,6 | 20-27 |
| Ternary Bonsai 2.5 27B | no disponible | 5 |
| Ternary Bonsai 2 9B | no disponible | 14,5 |
| Ternary Bonsai 2 4B | no disponible | 26-30 |
| Muse Glimmer 1.5 30B | no disponible | 7-28 |

## Requisitos de hardware

- Procesador Intel Core Ultra con NPU: series 1 y 2 (Meteor Lake, Arrow Lake, Lunar Lake) o serie 3 (Panther Lake).
- Sistema operativo: Windows 11 o Ubuntu 22.04 o superior. En Ubuntu se requiere el driver linux-npu-driver 1.38 o superior.
- Memoria del sistema: el mayor caso documentado (Qwen4-35B-A3B NF4) ocupa 23-26 GB; las pruebas de referencia usan 64 GB. Los modelos pequenos van de 3,5 GB (Ternary Bonsai 2 4B) a 9-11 GB (MiniCPM5, LLM-jp 8B).
- Espacio en disco: aproximadamente 1 GB para el motor mas entre 2 y 31 GB por modelo.
- No se requiere GPU; no hay datos sobre ejecucion en GPU, vLLM, llama.cpp, Ollama o TGI (el despliegue es propio del motor onw).
- Coste de preparacion: la primera carga de un modelo en la NPU tarda entre varios minutos y unos 30 minutos.
- Latencia y rendimiento: 5 a 57 tok/s de generacion y 75 a 1.360 tok/s de procesamiento de prompt segun modelo, medidos en Panther Lake.
- Reduccion de memoria por el fork de OpenVINO: de 13,8 GB a 8,7 GB en un modelo de 27B en 2 bits.

## Comparativa con modelos similares

No hay datos objetivos de calidad (benchmarks) que permitan comparar onw con alternativas, por lo que la comparacion se limita a aspectos operativos.

| Aspecto | onw | llama.cpp / Ollama | vLLM / TGI |
|---|---|---|---|
| Hardware objetivo | NPU de Intel Core Ultra | CPU, GPU consumer con GGUF | GPU NVIDIA/AMD de datacenter |
| Formatos | OpenVINO (INT4, INT8, NF4, 2 bits) | GGUF (Q4, Q8, etc.) | FP16, BF16, FP8, INT4 |
| Modelos de 35B MoE | Si (Qwen4, Qwen3.6, Cascade-3) en NPU | Depende de RAM/VRAM | Requiere GPU con VRAM |
| Licencia | Apache 2.0 | MIT (llama.cpp) | Apache 2.0 |
| Multimodal | Si en Qwen3.6/Qwen4 y Ternary Bonsai | Segun modelo | Segun modelo |
| Extension con varias GPUs | No | Si (varios) | Si | 
| Rendimiento absoluto | 5-57 tok/s en NPU | Superior en GPU dedicada | Muy superior en cluster |
| Idiomas declarados | ja, en | segun modelo | segun modelo |

## Limitaciones y advertencias

- Requiere hardware Intel Core Ultra con NPU y, en Linux, el driver linux-npu-driver 1.38 o superior; no funciona en equipos sin NPU.
- El proyecto modifica OpenVINO y distribuye su propio fork; actualizaciones externas de OpenVINO o del driver pueden romper la compatibilidad.
- La instalacion se hace mediante scripts remotos (`install.ps1` / `install.sh`); conviene revisar su contenido antes de ejecutarlos en entornos corporativos.
- La primera carga puede tardar hasta unos 30 minutos por la compilacion para NPU.
- Los modelos de 2 bits (Ternary Bonsai) tienen riesgos de calidad superiores a los de INT4/NF4, aunque la card no aporta metricas de evaluacion.
- No hay datos de sesgo, toxicidad ni tasas de alucinacion; los modelos base son de terceros y no se documentan en esta card.
- La licencia del motor es Apache 2.0, pero cada modelo subido puede tener condiciones propias; hay que verificar la licencia del modelo base antes de uso comercial en produccion.
- Contexto maximo no documentado: no debe asumirse la ventana nominal del modelo base sin comprobarla; las mediciones de prompt llegan a 4K.
- Idiomas oficiales: japones e ingles; no se garantiza calidad en castellano.
- Repositorio con 0 descargas registradas en Hugging Face en el momento de la consulta; menos comunidad y menos soporte que alternativas establecidas.

## Enlaces

- Repositorio principal: https://huggingface.co/ryugyosoft/onw
- Modelos referenciados en la card:
  - https://huggingface.co/ryugyosoft/Qwen4-35B-A3B-nf4-onw
  - https://huggingface.co/ryugyosoft/Qwen4-35B-A3B-onw
  - https://huggingface.co/ryugyosoft/Qwen3.6-35B-A3B-onw
  - https://huggingface.co/ryugyosoft/Qwen3.6-35B-A3B-nf4-onw
  - https://huggingface.co/ryugyosoft/Qwen3.6-REAP-18B-A3B-onw
  - https://huggingface.co/ryugyosoft/Inkling-2-Mini-onw
  - https://huggingface.co/ryugyosoft/Inkling-2-Mini-nf4-onw
  - https://huggingface.co/ryugyosoft/Nemotron-Labs-Cascade-3-30B-A3B-onw
  - https://huggingface.co/ryugyosoft/Nemotron-Labs-Cascade-3-30B-A3B-nf4-onw
  - https://huggingface.co/ryugyosoft/MiniCPM5-15B-A2.5B-onw
  - https://huggingface.co/ryugyosoft/MiniCPM5-15B-A2.5B-nf4-onw
  - https://huggingface.co/ryugyosoft/Muse-Glimmer-1.5-30B-nf4-onw
  - https://huggingface.co/ryugyosoft/gpt-oss-20b-onw
  - https://huggingface.co/ryugyosoft/gpt-oss-20b-int8-onw
  - https://huggingface.co/ryugyosoft/llm-jp-4.1-32b-a3b-thinking-onw
  - https://huggingface.co/ryugyosoft/llm-jp-4.1-32b-a3b-thinking-int8-onw
  - https://huggingface.co/ryugyosoft/llm-jp-4.2-8b-thinking-onw
  - https://huggingface.co/ryugyosoft/llm-jp-4.2-8b-thinking-nf4-onw
  - https://huggingface.co/ryugyosoft/llm-jp-4.2-8b-thinking-int8-onw
  - https://huggingface.co/ryugyosoft/llm-jp-4.1-8b-thinking-onw
  - https://huggingface.co/ryugyosoft/llm-jp-4.1-8b-thinking-nf4-onw
  - https://huggingface.co/ryugyosoft/llm-jp-4.1-8b-thinking-int8-onw
  - https://huggingface.co/ryugyosoft/Ternary-Bonsai-2.5-27B-onw
  - https://huggingface.co/ryugyosoft/Ternary-Bonsai-2-9B-onw
  - https://huggingface.co/ryugyosoft/Ternary-Bonsai-2-4B-onw
- Documentacion citada en la card: README_en.md, MANUAL.md, DETAILS.md, KNOWN_ISSUES.md, CHANGELOG.md, TECHNICAL.md (relativos a la raiz del repositorio)
- Scripts de instalacion: https://huggingface.co/ryugyosoft/onw/resolve/main/install.ps1 y https://huggingface.co/ryugyosoft/onw/resolve/main/install.sh
- Driver de NPU para Linux: https://github.com/intel/linux-npu-driver
