# ryugyosoft/npue

## Resumen

NPUE (ID `ryugyosoft/npue`, proyecto «onw») es un motor de inferencia y un conjunto de pesos convertidos para ejecutar LLM sobre la NPU integrada de los procesadores Intel Core Ultra. Lo desarrolla el usuario ryugyosoft y se publica en Hugging Face bajo licencia Apache 2.0, con librería OpenVINO. Su objetivo es aprovechar la NPU de bajo consumo de portátiles y equipos compactos para ejecutar modelos de 4B a 35B —incluidos MoE y pesos ternarios de 2 bits— sin depender de la GPU y con un perfil térmico y acústico bajo.

El repositorio declara soporte para MoE de 35B activando unos 3B de parámetros (Qwen4-35B-A3B en NF4) y para modelos de 27B con pesos de 2 bits (Ternary Bonsai 2.5 27B), con consumos de memoria en NPU de aproximadamente 9 a 26 GB según modelo y cuantización. La propuesta técnica clave es un OpenVINO modificado que corrige la ejecución de pesos de 2 bits en la NPU y evita almacenar tablas de pesos en el grafo, lo que reduce el uso de memoria de 13,8 a 8,7 GB en el caso de 27B ternario.

Su relevancia actual está en la inferencia local en NPU: con la serie Core Ultra 1/2/3 (Meteor Lake, Arrow Lake, Lunar Lake, Panther Lake), el proyecto mide entre 5 y 57 tok/s de generación según modelo, y entre 75 y ~1.360 tok/s de procesamiento de prompt. Los datos disponibles provienen de la model card y de las etiquetas del repositorio; no hay pipeline declarado ni información adicional sobre entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Motor de inferencia OpenVINO modificado (plugin y compilador para NPU de Intel) con pesos convertidos; los modelos soportados incluyen MoE, transformers densos y modelos híbridos Mamba-2 + atención |
| Parámetros totales | No disponible (el repositorio contiene pesos de 4B a 35B según modelo) |
| Parámetros activos | Hasta 3B en los MoE soportados (Qwen4-35B-A3B, Qwen3.6-35B-A3B, Qwen3.6-REAP-18B-A3B, Cascade-3 30B-A3B, MiniCPM5 15B-A2.5B, LLM-jp 4.1 32B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT4, INT8, NF4 y 2 bits (ternario) |
| Idiomas soportados | Japonés e inglés (según `language` de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO (librería `openvino`); repositorio de 1,0 GB para el motor |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de un motor de inferencia y una colección de pesos convertidos para la NPU de Intel. El componente principal es OpenVINO con el plugin y el compilador de NPU modificados por el autor: según la model card, la versión estándar de OpenVINO no ejecuta correctamente modelos de 2 bits, y la variante de NPUE corrige ese camino de ejecución y elimina las tablas de pesos del grafo. En el modelo ternario de 27B, ese cambio reduce la memoria en NPU de 13,8 a 8,7 GB.

Los modelos distribuidos han sido convertidos desde sus versiones originales a INT4, INT8, NF4 o 2 bits. La model card enumera Qwen4-35B-A3B, Qwen3.6-35B-A3B, Qwen3.6-REAP-18B-A3B, Inkling 2 Mini, Cascade-3 30B-A3B (MoE de NVIDIA con combinación de Mamba-2 y atención), MiniCPM5 15B-A2.5B, Muse Glimmer 1.5 30B, gpt-oss-20b, LLM-jp 4.2 8B, LLM-jp 4.1 32B-A3B, LLM-jp 4.1 8B, Ternary Bonsai 2.5 27B y Ternary Bonsai 2 en 9B y 4B. En modelos concretos se aprovechan mecanismos de decodificación especulativa: MTP en Qwen4-35B-A3B, DFlash 2 en Inkling 2 Mini y Muse Glimmer 1.5 30B, DSpark en MiniCPM5 y EAGLE-3 en LLM-jp 4.2 8B.

No hay información sobre datos de entrenamiento, número de tokens, composición del corpus ni fases de RLHF o DPO, ya que el proyecto no entrena modelos propios.

## Capacidades

- Generación de texto sobre NPU de Intel, con ventana de contexto no especificada.
- Procesamiento multimodal de entrada en los modelos que lo soportan: texto, imagen y vídeo (Qwen4-35B-A3B, Qwen3.6-35B-A3B, Qwen3.6-REAP-18B-A3B, Ternary Bonsai 2.5 27B con imagen, Ternary Bonsai 2 9B/4B con texto, imagen y vídeo).
- Modelos de razonamiento con modo de pensamiento explícito (familia LLM-jp 4.1/4.2 thinking, con etiquetas think).
- Llamada a herramientas y function calling en MiniCPM5 15B-A2.5B, según la model card.
- Inferencia MoE con activación dispersa de parámetros (hasta 3B activos en modelos de 35B).
- Decodificación especulativa con distintos mecanismos según modelo (MTP, DFlash 2, DSpark, EAGLE-3).
- Ejecución en NPU de bajo consumo, con impacto térmico y acústico reducido.
- Interfaz gráfica de servidor y chat en navegador, más instalación mediante un solo comando en Windows y Ubuntu.
- Idiomas: japonés e inglés según los metadatos del repositorio.

## Casos de uso

- Asistentes locales en portátiles Core Ultra: ejecutar Qwen4-35B-A3B en NF4 sobre la NPU permite tener un asistente generalista multilingüe con entrada de imagen y vídeo sin ocupar la GPU ni elevar las revoluciones del ventilador (23-26 GB de memoria en NPU).
- Procesamiento de documentos con imágenes en equipos de campo: MiniCPM5 15B-A2.5B o Ternary Bonsai 2.5 27B, con entrada de imagen, permiten extraer información de capturas o escaneos en un portátil con NPU y 9-11 GB de memoria dedicada.
- Desarrollo asistido en local sin conexión: Inkling 2 Mini NF4 (15 GB de memoria, 16-26 tok/s en Panther Lake) o LLM-jp 4.2 8B NF4 (6,5 GB, 17-28 tok/s) sirven para autocompletado y explicación de código en un entorno aislado.
- Agentes y flujos con llamada a herramientas: MiniCPM5 15B-A2.5B combina modo de pensamiento y tool calling con 23-57 tok/s de generación y ~1.360 tok/s de prompt en 1K, adecuado para asistentes que consultan APIs locales.
- Atención al cliente en japonés: LLM-jp 4.1 32B-A3B en INT4 (unos 17-32 GB de memoria) y Cascade-3 30B-A3B en NF4 (18 GB, 25 tok/s) ofrecen respuestas en japonés con calidad de modelo de 30B sobre hardware sin GPU dedicada.
- Prototipado de razonamiento multimodal: Ternary Bonsai 2 en 4B y 9B, con pesos de 2 bits y entrada de texto, imagen y vídeo, consumen solo 3,5 GB de memoria, lo que permite experimentar en equipos de 16 GB de RAM.
- Servidor local de inferencia: la instalación de una línea levanta una ventana de servidor y un chat web, útil para compartir un modelo en la red local de una oficina o laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de velocidad de inferencia en NPU, medidas en Panther Lake (Core Ultra X7 358H, 64 GB) y Arrow Lake:

| Modelo | Versión | Generación (tok/s) | Prompt (tok/s) | Memoria aproximada |
|---|---|---|---|---|
| Qwen4-35B-A3B | NF4 | 14-17 | ~1.070 (2K) | 23-26 GB |
| Qwen4-35B-A3B | INT4 | 5,4 (Arrow Lake) | No disponible | 23 GB |
| Qwen3.6-35B-A3B | INT4 / NF4 | 7,5 / 25 | No disponible | 18-20 GB |
| Inkling 2 Mini | NF4 | 16-26 | ~170 (4K) | 15 GB |
| Cascade-3 30B-A3B | NF4 | 25 | 730-740 (2K) | 18 GB |
| MiniCPM5 15B-A2.5B | NF4 | 23-57 | ~1.360 (1K) | 9 GB |
| Muse Glimmer 1.5 30B | NF4 | 7-28 | ~410 (1K) | 18 GB |
| LLM-jp 4.2 8B | NF4 | 17-28 | ~320 (2,5K) | 6,5 GB |
| Ternary Bonsai 2.5 27B | 2 bits | ~5 | ~75 (0,8K) | 11 GB |
| Ternary Bonsai 2 9B | 2 bits | 14,5 | No disponible | 3,5 GB |

## Requisitos de hardware

- CPU con NPU de Intel Core Ultra: series 1 y 2 (Meteor Lake, Arrow Lake, Lunar Lake) y serie 3 (Panther Lake).
- Sistema operativo: Windows 11 o Ubuntu 22.04 o posterior; en Linux se requiere el driver `linux-npu-driver` 1.38 o superior.
- Memoria: entre 9 GB (MiniCPM5 15B-A2.5B) y 26 GB (Qwen4-35B-A3B NF4) en NPU; la model card indica 64 GB de memoria del sistema en los equipos de referencia.
- Almacenamiento: el motor ocupa unos 1 GB y los modelos entre 2 y 31 GB según la variante.
- No requiere GPU dedicada; el proyecto está orientado exclusivamente a la NPU integrada.
- Despliegue: instalador de una línea (`install.ps1` en Windows, `install.sh` en Ubuntu), con ventana de servidor y chat web; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Tiempo de carga: la primera carga puede tardar de varios minutos a unos 30 minutos por la preparación para NPU.
- Latencia y rendimiento: 5 a 57 tok/s de generación y 75 a ~1.360 tok/s de prompt según modelo, medidos en Panther Lake y Arrow Lake.

## Comparativa con modelos similares

| Sistema | Plataforma | Soporte de modelos | Cuantizaciones | Licencia |
|---|---|---|---|---|
| NPUE (onw) | NPU de Intel Core Ultra | LLM de 4B a 35B, MoE, multimodal y ternario | INT4, INT8, NF4, 2 bits | Apache 2.0 |
| OpenVINO estándar | CPU, GPU y NPU de Intel | LLM habitualmente en INT4/INT8 | INT4, INT8 | Apache 2.0 |
| llama.cpp / Ollama | CPU, GPU NVIDIA/AMD, Apple Silicon | Amplia gama de GGUF | 2 a 8 bits, GGUF | MIT (llama.cpp) |
| vLLM | GPU NVIDIA/AMD | LLM en FP16/BF16/INT4/FP8 | Principalmente INT4/FP8 | Apache 2.0 |

No se dispone de datos comparativos de rendimiento frente a estas alternativas en la información proporcionada; la comparación se limita a plataforma y capacidades declaradas.

## Limitaciones y advertencias

- El proyecto está restringido a hardware Intel Core Ultra con NPU; no se han documentado pruebas en otras NPU ni en GPU.
- No hay datos de benchmarks de calidad (MMLU, HumanEval, GSM8K), por lo que el rendimiento real de los modelos cuantizados no está verificado.
- El motor modifica OpenVINO (plugin y compilador de NPU); no se detalla el alcance de los cambios ni si el código fuente está publicado.
- La cuantización a 2 bits y NF4 puede degradar la calidad respecto a los modelos originales; no se aportan mediciones.
- Contexto máximo no especificado.
- Los idiomas declarados son japonés e inglés; el soporte de español no está documentado.
- El repositorio tiene 96 descargas y 4 likes, con fecha de creación en 2026: es un proyecto reciente y con poca validación comunitaria.
- La primera carga del modelo puede requerir entre varios minutos y 30 minutos, lo que afecta a despliegues con arranques frecuentes.
- No se declara pipeline de Hugging Face ni integración con servidores estándar (vLLM, TGI), lo que limita la interoperabilidad.
- Riesgo de alucinación no evaluado en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryugyosoft/npue
- Proyecto onw: https://huggingface.co/ryugyosoft/onw
- Instalador de Windows: https://huggingface.co/ryugyosoft/onw/resolve/main/install.ps1
- Instalador de Ubuntu: https://huggingface.co/ryugyosoft/onw/resolve/main/install.sh
- Driver de NPU para Linux: https://github.com/intel/linux-npu-driver
- Documentación citada en la model card: MANUAL.md, DETAILS.md, KNOWN_ISSUES.md, CHANGELOG.md y TECHNICAL.md (rutas relativas del repositorio)
- Pesos mencionados: Qwen4-35B-A3B-nf4-onw, Qwen4-35B-A3B-onw, Qwen3.6-35B-A3B-nf4-onw, Qwen3.6-35B-A3B-onw, Qwen3.6-REAP-18B-A3B-onw, Inkling-2-Mini-onw, Inkling-2-Mini-nf4-onw, Nemotron-Labs-Cascade-3-30B-A3B-onw, Nemotron-Labs-Cascade-3-30B-A3B-nf4-onw, MiniCPM5-15B-A2.5B-onw, MiniCPM5-15B-A2.5B-nf4-onw, Muse-Glimmer-1.5-30B-nf4-onw, gpt-oss-20b-onw, gpt-oss-20b-int8-onw, llm-jp-4.1-32b-a3b-thinking-onw, llm-jp-4.1-32b-a3b-thinking-int8-onw, llm-jp-4.2-8b-thinking-onw, llm-jp-4.2-8b-thinking-nf4-onw, llm-jp-4.2-8b-thinking-int8-onw, llm-jp-4.1-8b-thinking-onw, llm-jp-4.1-8b-thinking-nf4-onw, llm-jp-4.1-8b-thinking-int8-onw, Ternary-Bonsai-2.5-27B-onw, Ternary-Bonsai-2-9B-onw (todos bajo https://huggingface.co/ryugyosoft/)
