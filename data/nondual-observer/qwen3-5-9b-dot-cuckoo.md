# Nondual-Observer/Qwen3.5-9B-DOT-Cuckoo

## Resumen

Cuckoo v1 es una compilación cuantizada a 4 bits del modelo Qwen3.5-9B, desarrollada por Igor M. Zhuk (bajo el alias Nondual-Observer) como parte de su marco teórico Distinction Observable Theory (DOT). El modelo parte de los 8,95 mil millones de parámetros del Qwen3.5-9B original y los comprime hasta un repositorio de 4,9 GB (el autor indica 4,45 GB de pesos efectivos, un 27% del tamaño en 16 bits) mediante una técnica de cuantización sin datos de calibración (data-free quantization) combinada con edición esférica de pesos (spherical weight editing). La propuesta central es conseguir una compresión agresiva sin sacrificar —e incluso mejorando en algunos benchmarks— la capacidad de razonamiento del modelo base.

La innovación principal consiste en 114 rotaciones que preservan la norma (norm-preserving rotations) aplicadas exclusivamente dentro de las capas 28 a 31, dejando intactas las capas 0 a 27. Según el autor, estas rotaciones reparan el cierre del razonamiento (reasoning closure) sin reentrenamiento, lo que permite usar un único perfil de decodificación (temperatura 0,6, presence penalty 0,75, top-p 0,95, top-k 20) para código, matemáticas, ciencia e instrucciones, en lugar de los dos perfiles contradictorios que requiere el modelo base. El modelo conserva el contexto nativo de 262K tokens del Qwen3.5-9B y mantiene capas de normalización y compuertas de memoria recurrente en FP32.

El modelo es relevante ahora porque demuestra una vía de cuantización extrema (4 bits, sin datos de calibración) que mantiene o supera al original de 16 bits en varios benchmarks, con velocidades de 46 tok/s en Apple M1 Max y 59 tok/s con el acelerador MTP opcional. No obstante, su licencia es estrictamente no comercial para investigación, lo que limita su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Gated DeltaNet y Multi-Token Prediction (MTP); cuantización con spherical weight editing sobre Qwen3.5-9B |
| Parametros totales | 8,95 mil millones (modelo base Qwen3.5-9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262K tokens nativos (256K según tags; evaluado hasta 260K) |
| Tipos de cuantizacion | 4 bits (data-free); capas de normalización y compuertas de memoria recurrente en FP32; acelerador MTP opcional de 123 MB |
| Idiomas soportados | en, ru, zh (inglés, ruso, chino); tag adicional ar en metadatos |
| Licencia | cuckoo-non-commercial-research-1.0 (no comercial, solo investigación) |
| Formato de pesos | no disponible (librería cuckoo-sph; repositorio de 4,9 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-9B, un transformer de 8,95B parámetros con contexto nativo de 262K tokens. La arquitectura del base incluye Gated DeltaNet (mecanismo de atención lineal con compuertas) y un módulo de Multi-Token Prediction (MTP) que actúa como acelerador de decodificación especulativa. Cuckoo v1 no reentrena el modelo: aplica cuantización a 4 bits sin textos de calibración (data-free) y, sobre el resultado, ejecuta 114 rotaciones que preservan la norma dentro de las capas 28 a 31. Las capas 0 a 27 permanecen sin tocar, y las capas de normalización y las compuertas de memoria recurrente se mantienen en FP32 para preservar estabilidad numérica.

El autor sostiene que estas rotaciones reparan el cierre del razonamiento (la capacidad del modelo de terminar correctamente sus trazas de pensamiento y emitir una respuesta final), lo que se traduce en menos cortes por bucles o trazas sin cerrar. El entrenamiento original del Qwen3.5-9B (datos, número de tokens, composición del dataset, RLHF/DPO) no se detalla en la información proporcionada. La innovación técnica destacable es la combinación de cuantización data-free con edición esférica de pesos y rotaciones internas selectivas, que el autor enmarca en su teoría DOT (Distinction Observable Theory) con dos artículos de referencia (arXiv 2612.00140 y 2612.00141).

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) y cierre de trazas mejorado según el autor.
- Generación de código: evaluado en MultiPL-E con 48 tareas, con un perfil de decodificación unificado que evita la repetición de identificadores.
- Matemáticas: resolución de problemas GSM8K y AIME 2026 con razonamiento extendido.
- Razonamiento científico y de sentido común: evaluado en ARC-Challenge.
- Seguimiento de instrucciones: evaluado en AllenAI IFBench (estricto y laxo).
- Contexto largo: procesamiento de documentos reales de 24K a 194K tokens (LongBench v2).
- Capacidades multilingües en inglés, ruso y chino (y árabe según metadatos).
- Aceleración por Multi-Token Prediction (MTP) opcional para decodificación especulativa.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Visión o audio: no disponible (modelo de solo texto).

## Casos de uso

- Investigación en cuantización extrema: el modelo sirve como banco de pruebas para estudiar cuantización data-free a 4 bits con edición de pesos, comparando trazas y métricas de cierre de razonamiento frente al base de 16 bits.
- Reproducción de experimentos académicos: investigadores pueden replicar los benchmarks del autor (MultiPL-E, GSM8K, ARC, AIME, IFBench) usando el perfil de decodificación fijo y verificar los SHA-256 publicados en el repositorio de GitHub.
- Evaluación de contexto largo en local: con 262K tokens de contexto y 4,45 GB de pesos, permite procesar documentos extensos (hasta 194K tokens auditados en LongBench v2) en hardware de consumo como Apple Silicon.
- Generación de código en entornos de investigación: el perfil unificado (temperatura 0,6, presence penalty 0,75) mantiene la sintaxis y los identificadores repetidos, adecuado para prototipos y experimentos de generación de código en 48 tareas MultiPL-E.
- Razonamiento matemático con trazas controladas: útil para estudiar el fenómeno de cortes y bucles en modelos con modo de pensamiento, ya que el autor desglosa los cortes en tres categorías (sano, estancamiento sin respuesta, estancamiento con respuesta).
- Despliegue en Apple Silicon para pruebas: con 46 tok/s en M1 Max y 59 tok/s con MTP, sirve para prototipado local de asistentes de texto en inglés, ruso o chino sin infraestructura GPU dedicada.
- Docencia y demostraciones: el notebook de Colab para T4 permite probar y verificar el modelo de forma gratuita, útil en cursos sobre compresión de modelos y teoría de la información.

## Benchmarks y rendimiento

Datos publicados por el autor (modelo base en perfiles oficiales de Qwen3.5-9B con herramientas externas desactivadas; Cuckoo v1 con perfil único fijo):

| Benchmark | 16-bit (17 GB) | 4-bit | Cuckoo v1 (4,45 GB) |
|---|---|---|---|
| MultiPL-E Code (48 tareas, 8K) | 77% | 60% | 79% |
| GSM8K-200 (8K) | 89% | 89% | 94% |
| ARC-Challenge-200 (8K) | 98% | 94% | 97% |
| Todos los 8K combinados (448 tareas) | 92% | 88% | 93% |
| AIME 2026 (30 tareas, 32K) | 66% | n/a | 67% |
| AllenAI IFBench (100 emparejadas, 32K) | 64% | n/a | 67% |
| AllenAI IFBench completo (300 prompts) | 65% (tarjeta oficial) | n/a | 63% estricto / 65% laxo |
| LongBench v2 (69 docs auditados de 100, 24K-194K) | n/a | n/a | 64% |

Cortes (traza sin cerrar etiquetas think puntuada como 0; formato total / sano / estancamiento sin respuesta / estancamiento con respuesta):

| Benchmark | 16-bit | 4-bit | Cuckoo v1 |
|---|---|---|---|
| MultiPL-E Code (8K) | 6,3% (0% / 2,1% / 4,2%) | 29% (12,5% / 6,2% / 10,4%) | 0% (0% / 0% / 0%) |
| GSM8K-200 (8K) | 7,5% (1,5% / 0% / 6,0%) | 9,5% (4,5% / 0% / 5,0%) | 5,0% (2,0% / 0% / 3,0%) |
| ARC-Challenge-200 (8K) | 0,5% (0,5% / 0% / 0%) | 4,5% (3,5% / 0% / 1,0%) | 0,5% (0% / 0% / 0,5%) |
| Todos los 8K combinados (448 tareas) | 4,2% (0,9% / 0,2% / 3,1%) | 9,4% (4,9% / 0,7% / 3,8%) | 2,5% (0,9% / 0% / 1,6%) |
| AIME 2026 (32K) | 33% (29,0% / 0% / 4,0%) | n/a | 33% (30,0% / 0% / 3,3%) |
| AllenAI IFBench (100 emparejadas, 32K) | 15% (4,0% / 10,0% / 1,0%) | n/a | 12% (1,0% / 11,0% / 0%) |

Longitud media de respuesta completada (tokens, solo respuestas finalizadas):

| Benchmark | 16-bit | 4-bit | Cuckoo v1 |
|---|---|---|---|
| MultiPL-E Code (8K) | 1,1k | 2,5k | 0,7k |
| GSM8K-200 (8K) | 2,4k | 2,9k | 1,9k |
| ARC-Challenge-200 (8K) | 1,3k | 1,8k | 0,9k |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,45 GB de pesos en 4 bits, más overhead de contexto KV; con contexto de 262K tokens el consumo de memoria de atención crece de forma notable y puede requerir decenas de GB según la implementación.
- GPU recomendadas: no especificadas por el autor; la verificación oficial se realizó en Apple M1 Max y en una GPU T4 de Colab. Para contexto completo de 256K se recomiendan GPU con amplia memoria (A100 80 GB, H100) o configuraciones multi-GPU.
- Cabe en GPU de consumo: sí, en GPU con al menos 6-8 GB de VRAM para contexto corto (RTX 3060, RTX 4060, RTX 4090); el modelo se probó en T4 de Colab.
- Opciones de despliegue: la librería propia cuckoo-sph; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: 46 tok/s en Apple M1 Max en un solo flujo, 59 tok/s con MTP activado (el autor indica 3,6x sobre 16 bits). Throughput en GPU no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cuckoo v1 (Qwen3.5-9B-DOT-Cuckoo) | 8,95B | 262K | 4 bits data-free | No comercial (investigación) | Hugging Face, 1415 descargas |
| Qwen3.5-9B (base) | 8,95B | 262K | 16 bits | Apache-2.0 | Hugging Face |
| Cuantización 4-bit estándar de Qwen3.5-9B | 8,95B | 262K | 4 bits con calibración | Según el base (Apache-2.0) | Depende del publicador |

La comparativa se limita al modelo base y a una cuantización 4-bit genérica, ya que no se dispone de datos de otros modelos de 9B con contexto de 262K en la información proporcionada. Frente al base de 16 bits, Cuckoo v1 ocupa un 27% del tamaño y obtiene 79% vs 77% en MultiPL-E, 94% vs 89% en GSM8K y 93% vs 92% en el combinado 8K, con 0% de cortes en código frente al 6,3% del base. Frente a la cuantización 4-bit genérica, mejora en MultiPL-E (79% vs 60%) y reduce cortes (0% vs 29%). La contrapartida principal es la licencia no comercial.

## Limitaciones y advertencias

- Licencia estrictamente no comercial para investigación (cuckoo-non-commercial-research-1.0); no permite uso comercial sin autorización del autor.
- El modelo se apoya en una teoría propia (DOT) y en artículos alojados en hexagonmath.org, no en arXiv estándar; la validez de las afirmaciones sobre rotaciones y cierre de razonamiento debe verificarse de forma independiente.
- Los benchmarks publicados son de tamaño reducido en varios casos (200 tareas en GSM8K y ARC, 30 en AIME, 100 emparejadas en IFBench) y fueron ejecutados por el propio autor, lo que introduce riesgo de sesgo de evaluación.
- LongBench v2 solo reporta 69 de 100 documentos auditados; el autor indica que la actualización final llegará en v1.1, por lo que el dato de 64% es parcial.
- Riesgo de alucinación y de bucles en trazas de razonamiento: aunque el autor reporta 0% de cortes en código, persiste un 5% en GSM8K y un 12% en IFBench (100 emparejadas), con estancamientos sin respuesta.
- Idiomas limitados a inglés, ruso y chino (y árabe según metadatos); no se garantiza calidad en castellano.
- El soporte de tool calling, agentes y despliegue en frameworks estándar (vLLM, llama.cpp, Ollama, TGI) no está confirmado; la librería cuckoo-sph es propia y su ecosistema es reducido.
- El consumo de memoria con contexto de 262K puede exceder la VRAM de GPU de consumo, a pesar del tamaño reducido de los pesos.
- El modelo tiene 0 likes y 1415 descargas, lo que sugiere una adopción limitada y poca validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Nondual-Observer/Qwen3.5-9B-DOT-Cuckoo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- GitHub del proyecto: https://github.com/Nondual-Observer/cuckoo-v1
- Notebook de Colab (T4): https://colab.research.google.com/github/Nondual-Observer/cuckoo-v1/blob/main/notebooks/Cuckoo_v1_Colab_T4.ipynb
- Artículo 1 (EN): https://github.com/Nondual-Observer/cuckoo-v1/blob/main/article/ARTICLE_EN.md
- Artículo 1 (RU): https://github.com/Nondual-Observer/cuckoo-v1/blob/main/article/ARTICLE_RU.md
- Teoría DOT, Parte I: https://hexagonmath.org/abs/2612.00140v1
- Teoría DOT, Parte II: https://hexagonmath.org/abs/2612.00141v1
- Repositorio DOTheory: https://github.com/Nondual-Observer/DOTheory
- DOI Zenodo del modelo: https://doi.org/10.5281/zenodo.24706353
- DOI Zenodo DOTheory: https://doi.org/10.5281/zenodo.23481643
- Lanzamiento previo SGNE-CC v1: https://doi.org/10.5281/zenodo.24235218
- Lanzamiento previo SGNE-CC v2: https://doi.org/10.5281/zenodo.24398165
- ORCID del autor: https://orcid.org/0009-0003-1670-8388
