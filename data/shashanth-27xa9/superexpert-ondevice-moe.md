# shashanth-27xA9/SuperExpert-OnDevice-MoE

## Resumen

SuperExpert-OnDevice-MoE es un repositorio de modelos comprimidos en formato GGUF y MXFP4 publicado por el usuario shashanth-27xA9 (Shashanth Athukuri), orientado a la ejecución en dispositivo (on-device) y en GPUs de consumo. No es un modelo entrenado desde cero, sino una cartera ("portfolio") de pesos derivados de modelos upstream de código abierto —Qwen3-8B, GLM-4-9B-0414, Qwen3-4B, Qwen2.5-Coder-7B-Instruct, DeepSeek-R1-0528-Qwen3-8B, gpt-oss-120b y Qwen3-30B-A3B— sometidos a cuantización Q4_K_M y a una técnica propia de consolidación de expertos en modelos MoE ("Super-Expert MoE Consolidation").

La propuesta técnica consiste en reducir el número de expertos enrutados por capa (por ejemplo, de 128 a 16 o 32) mediante un streaming shard-by-shard de los safetensors, puntuando la saliencia de cada experto y recortando las puertas del router en consecuencia, para después convertir a GGUF con `convert_hf_to_gguf.py` y `llama-quantize`. El objetivo declarado es que modelos de gran tamaño (hasta 120B parámetros) quepan en GPUs de consumo o en entornos tipo Colab/T4.

El repositorio tiene 40,6 GB y declara 8.190.735.360 parámetros en los metadatos del Hub. Su relevancia actual reside en la popularidad de las técnicas de compresión agresiva de MoE para despliegue local, aunque los propios benchmarks publicados por el autor muestran un deterioro severo de rendimiento en los modelos MoE consolidados (ARC-Challenge del 3,33 % al 10 % y GSM8K del 0 %), lo que conviene tener muy presente antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) en los modelos derivados de gpt-oss-120b y Qwen3-30B-A3B; transformer denso en el resto; consolidación "Super-Expert" (recorte de expertos enrutados Top-K) |
| Parametros totales | 8.190.735.360 (metadatos del Hub para el conjunto del repo); por asset: Qwen3-8B ~8B, GLM-4-9B ~9B, Qwen3-4B ~4B, Qwen2.5-Coder-7B ~7B, DeepSeek-R1-0528-Qwen3-8B ~8B, gpt-oss-120b SuperExpert (128→16E), Qwen3-30B-A3B SuperExpert (128→32E) |
| Parametros activos | No disponible de forma explícita; en los MoE derivados depende del número de expertos retenidos tras la consolidación (16E o 32E por capa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) y MXFP4 nativo (gpt-oss-120b SuperExpert) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, llama-cpp-python) y MXFP4 |

## Arquitectura y entrenamiento

El repositorio no entrena modelos nuevos: parte de pesos open-weight publicados por terceros (`openai/gpt-oss-120b`, `Qwen/Qwen3-30B-A3B`, `zai-org/GLM-4-9B-0414`, `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B`, `Qwen/Qwen3-8B`, `Qwen/Qwen2.5-Coder-7B-Instruct` y `zai-org/GLM-5.3-Flash`) y aplica un pipeline de compresión en tres fases. Primero, la consolidación "Streaming Super-Expert MoE": se procesa un shard de safetensors cada vez (unos 4–5 GB), se puntúa de forma determinista la saliencia de los expertos enrutados, se retienen los Top-K por capa (32E o 16E) y se recortan las puertas del router y el recuento de expertos del config de forma sincronizada, liberando los shards origen sobre la marcha.

Segundo, la conversión y cuantización con las herramientas upstream de `llama.cpp` (`convert_hf_to_gguf.py` y `llama-quantize`) en Q4_K_M o MXFP4, forzando esquemas de tensores de hasta 4 dimensiones para garantizar compatibilidad con Ollama, LM Studio, Jan y `llama-cpp-python`. Tercero, verificación empírica con inferencia real y evaluación en ARC-Challenge y GSM8K con 30 muestras por benchmark. No se documentan datos de entrenamiento, número de tokens, ni procesos de RLHF/DPO propios, ya que el trabajo es exclusivamente de compresión y empaquetado.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas básicas en los modelos densos cuantizados (Qwen3-8B y Qwen3-4B alcanzan 93,33 % en GSM8K con 30 muestras según el autor).
- Generación de código en el asset basado en Qwen2.5-Coder-7B-Instruct.
- Modo de razonamiento con etiquetas think en el asset derivado de DeepSeek-R1-0528-Qwen3-8B.
- Ejecución on-device mediante llama.cpp y formatos GGUF/MXFP4.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se declara soporte de tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Inferencia local en portátil o estación de trabajo con GPU de consumo: los assets Qwen3-4B (2,33 GiB) y Qwen3-8B (4,68 GiB) en Q4_K_M caben en GPUs de 8–12 GB y se cargan directamente en Ollama o LM Studio para asistentes de texto en inglés.
- Evaluación educativa de técnicas de compresión MoE: el repositorio incluye pipelines reproducibles de consolidación de expertos y un notebook de Colab, útil para investigadores que quieran estudiar el impacto del recorte de expertos en la calidad del modelo.
- Despliegue en entornos con VRAM muy limitada (T4 de Colab, 16 GB): los assets Q4_K_M de 4–6 GiB permiten ejecutar modelos de 7–9B en GPUs de gama baja con throughput medido de 2,3–5,2 tok/s.
- Generación de código asistida en local: el asset Qwen2.5-Coder-7B-Instruct Q4_K_M (4,36 GiB) sirve para autocompletado y explicación de código en inglés dentro de editores con backend llama.cpp.
- Prototipado de asistentes conversacionales en inglés sin dependencia de API: cualquiera de los assets densos puede integrarse vía `llama-cpp-python` en una aplicación de chat.
- Reproducción de benchmarks en Colab/Kaggle: el notebook `SuperExpert_Colab_Lab.ipynb` permite lanzar evaluaciones de ARC-Challenge y GSM8K y ejecutar el pruner de streaming sobre GLM-5.3-Flash (328 GB) en entornos gratuitos.
- Estudio de casos negativos de compresión: los resultados medidos en los MoE consolidados (gpt-oss-120b SuperExpert y Qwen3-30B-A3B SuperExpert con 0 % en GSM8K) sirven como referencia documentada de los límites del recorte agresivo de expertos.

## Benchmarks y rendimiento

Resultados publicados por el autor (30 muestras por benchmark, throughput medido en T4):

| Asset | Huella en disco | Método | ARC-Challenge | GSM8K | Throughput (T4) |
|---|---|---|---|---|---|
| Qwen3-8B | 4,68 GiB (5,03 GB) | Q4_K_M GGUF | 93,33 % | 93,33 % | 3,0 tok/s |
| GLM-4-9B-0414 | 5,74 GiB (6,17 GB) | Q4_K_M GGUF | 90,0 % | 66,67 % | 2,3 tok/s |
| Qwen3-4B | 2,33 GiB (2,50 GB) | Q4_K_M GGUF | 83,33 % | 93,33 % | 5,2 tok/s |
| Qwen2.5-Coder-7B-Instruct | 4,36 GiB (4,68 GB) | Q4_K_M GGUF | 83,33 % | 70,0 % | 3,3 tok/s |
| DeepSeek-R1-0528-Qwen3-8B | 4,68 GiB (5,03 GB) | Q4_K_M GGUF (razonamiento) | 3,33 % | 23,33 % | 3,0 tok/s |
| OpenAI GPT-OSS-120B SuperExpert | 11,07 GiB (11,88 GB) | 128→16E Super-Expert + MXFP4 | 10,0 % | 0,0 % | 2,8 tok/s |
| Qwen3-30B-A3B SuperExpert | 4,99 GiB (5,35 GB) | 128→32E Super-Expert + Q4_K_M | 3,33 % | 0,0 % | 6,1 tok/s |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible. Las muestras son de 30 ítems, por lo que la varianza estadística es alta y los resultados deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo GGUF más overhead de contexto. Qwen3-4B Q4_K_M (~2,5 GB) cabe en GPUs de 4–6 GB; Qwen3-8B y DeepSeek-R1-0528-Qwen3-8B (~5 GB) requieren 6–8 GB; GLM-4-9B (~6,2 GB) requiere 8 GB; GPT-OSS-120B SuperExpert MXFP4 (~11,9 GB) requiere 12–16 GB.
- GPUs recomendadas: T4 (16 GB) es la referencia medida por el autor; también son adecuadas RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y, para los assets más grandes, A100 o H100 si se busca mayor throughput.
- Cabe en GPU de consumo: sí para todos los assets Q4_K_M de 4–9B (RTX 3060 12 GB en adelante) y para el GPT-OSS-120B SuperExpert en GPUs de 16 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, llama-cpp-python y el notebook de Google Colab incluido en el repositorio.
- Latencia y throughput estimados: 2,3–6,1 tok/s en T4 según el asset (medido por el autor); no hay datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuperExpert-OnDevice-MoE (Qwen3-8B Q4_K_M) | ~8B | No disponible | ARC 93,33 %, GSM8K 93,33 % (30 muestras) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (upstream) | 8B | No disponible en esta ficha | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-30B-A3B (upstream) | 30B totales, 3B activos | No disponible en esta ficha | No disponible | Apache 2.0 | Hugging Face |
| openai/gpt-oss-120b (upstream) | ~120B | No disponible en esta ficha | No disponible | No disponible en esta ficha | Hugging Face |

La comparativa directa con los modelos upstream no es posible con los datos proporcionados, ya que no se incluyen sus resultados de benchmarks en la información disponible. Los assets MoE consolidados de este repositorio muestran un rendimiento drásticamente inferior a los assets densos cuantizados del mismo repositorio, lo que sugiere que la consolidación de expertos degrada la calidad de forma severa en las condiciones evaluadas.

## Limitaciones y advertencias

- Los assets MoE consolidados (GPT-OSS-120B SuperExpert y Qwen3-30B-A3B SuperExpert) presentan resultados muy bajos en los benchmarks del propio autor (ARC-Challenge 10 % y 3,33 %; GSM8K 0 %), lo que indica una degradación severa de la calidad tras el recorte de expertos. No se recomienda su uso en producción.
- El asset DeepSeek-R1-0528-Qwen3-8B Q4_K_M también muestra resultados anómalamente bajos (ARC 3,33 %, GSM8K 23,33 %), posiblemente por la interacción del modo de razonamiento con la evaluación de 30 muestras; no hay análisis del autor.
- Los benchmarks se han medido con solo 30 muestras, por lo que la incertidumbre estadística es alta.
- El modelo solo declara soporte de inglés; no hay evidencia de capacidades multilingües.
- No se documenta la longitud de contexto soportada, lo que impide planificar aplicaciones con ventanas largas.
- Riesgo de alucinación no evaluado explícitamente; al tratarse de cuantizaciones Q4_K_M de modelos upstream, el riesgo es comparable al de los originales, pero sin métricas propias.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de pesos de terceros conviene verificar que las licencias upstream (especialmente la de gpt-oss-120b) sean compatibles con el uso previsto.
- La consolidación de expertos altera la arquitectura del modelo original (recuento de expertos y router), por lo que no es un simple cambio de cuantización y puede romper comportamientos esperados.
- El repositorio tiene 40,6 GB; descargar el conjunto completo puede ser costoso en disco y ancho de banda.

## Enlaces

- Hugging Face: https://huggingface.co/shashanth-27xA9/SuperExpert-OnDevice-MoE
- Notebook de Colab: https://colab.research.google.com/drive/1m0cLy-X0Q4vLSfGnNF4lKpg2S3W_lJdI
- Perfil del autor: https://huggingface.co/shashanth-27xA9
