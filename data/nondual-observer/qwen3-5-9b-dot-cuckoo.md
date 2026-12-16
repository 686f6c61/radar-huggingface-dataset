# Nondual-Observer/Qwen3.5-9B-DOT-Cuckoo

## Resumen

Cuckoo v1 (Qwen3.5-9B-DOT-Cuckoo) es una cuantización de 4 bits sin datos de calibración del modelo Qwen/Qwen3.5-9B, desarrollada por Igor M. Zhuk bajo el perfil Nondual-Observer. El modelo comprime los 8,95B parámetros del original hasta un peso de 4,45 GB (aproximadamente el 27% del tamaño en 16 bits) mediante una técnica propia denominada spherical-weight-editing, sin emplear textos de calibración ni reentrenamiento. Las capas de normalización y las puertas de memoria recurrente se mantienen en FP32, y se preserva un acelerador opcional de Multi-Token Prediction (MTP) de 123 MB.

La propuesta técnica más destacable es la aplicación de 114 rotaciones exactas que preservan la norma en las capas 28 a 31, orientadas a reparar el cierre del razonamiento (reasoning closure) sin necesidad de listas de palabras prohibidas ni ajuste fino. El resultado es un perfil de decodificación único (temperatura 0,6, presence penalty 0,75, top-p 0,95, top-k 20) que funciona de forma consistente en código, matemáticas, ciencia e instrucciones, frente a los dos perfiles conflictivos que requiere el modelo base en 16 bits. El modelo está orientado a inferencia en Apple Silicon (Metal) y CUDA, con soporte de contexto largo de hasta 262K tokens nativos.

Es relevante ahora porque demuestra que una cuantización agresiva a 4 bits puede no solo preservar sino mejorar métricas concretas del modelo original en tareas de razonamiento y código, con un consumo de memoria que permite ejecutar un modelo de casi 9B parámetros en hardware de consumo. Su licencia, no obstante, es estrictamente no comercial para investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Gated DeltaNet y Multi-Token Prediction (MTP) opcional; cuantización esférica de pesos (spherical-weight-editing) |
| Parametros totales | 8,95B (modelo base Qwen3.5-9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262K tokens nativos; evaluado hasta 80K en benchmarks y 32K en la mayoría de pruebas |
| Tipos de cuantizacion | 4 bits (data-free, sin calibración); capas de normalización y puertas de memoria recurrente en FP32 |
| Idiomas soportados | en, ru, zh |
| Licencia | cuckoo-non-commercial-research-1.0 (uso no comercial, solo investigación) |
| Formato de pesos | `.sph` (formato propio de la librería cuckoo-sph); repo de 4,9 GB, pesos de 4,45 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (Apache-2.0) y aplica una cuantización de 4 bits sin datos de calibración, es decir, sin corpus de textos de calibración para determinar escalas. La técnica de spherical-weight-editing opera sobre la geometría de los pesos, y en concreto se aplican 114 rotaciones exactas que preservan la norma en las capas 28 a 31; las capas 0 a 27 permanecen intactas. Estas rotaciones están diseñadas para estabilizar el cierre del razonamiento dentro de los propios pesos, lo que elimina la necesidad de penalizaciones de presencia agresivas o listas de palabras prohibidas durante la decodificación.

El modelo base emplea Gated DeltaNet (un mecanismo de atención lineal recurrente) y dispone de un acelerador de Multi-Token Prediction (MTP) de 123 MB que se conserva en la build. No se ha realizado reentrenamiento ni ajuste fino adicional; el trabajo es exclusivamente de edición y cuantización de pesos. La librería de inferencia es cuckoo-sph, con motores específicos para Apple Silicon (Metal, con soporte de `QUAD_SWZ8`) y CUDA (motor v2 con huella inferior a 5 GB). El modelo expone soporte para la API de OpenAI (tools, SSE, json_schema). No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO en su construcción.

## Capacidades

- Generación de texto en inglés, ruso y chino.
- Razonamiento matemático y de ciencia, con modo de razonamiento explícito mediante etiquetas think.
- Generación de código en múltiples lenguajes (evaluado con MultiPL-E en 48 tareas).
- Seguimiento de instrucciones complejas (evaluado con AllenAI IFBench).
- Contexto largo de hasta 262K tokens nativos, con evaluaciones en LongBench v2 sobre documentos de 24K a 194K tokens.
- Soporte de tool calling / function calling mediante la API compatible con OpenAI (tools, json_schema).
- Soporte de streaming (SSE) y modo agente multi-paso.
- Decodificación especulativa mediante Multi-Token Prediction (MTP) opcional, con aceleración de hasta 61 tok/s en Apple M1 Max.
- Perfil de decodificación unificado que cubre código, matemáticas, ciencia e instrucciones sin cambiar parámetros de muestreo.

## Casos de uso

- Generación de código en producción: el modelo alcanza un 79% en MultiPL-E (48 tareas, 8K) con una tasa de corte del 0%, lo que lo hace adecuado para pipelines de generación de código donde la estabilidad del razonamiento es crítica. Su perfil único evita los conflictos de presence penalty que afectan al modelo base en 16 bits.
- Atención al cliente automatizada con contexto largo: los 262K tokens de ventana permiten gestionar conversaciones multi-turno con historiales extensos o documentación de referencia adjunta, sin truncar el contexto.
- Análisis de documentos extensos: LongBench v2 (100 documentos reales de 24K a 194K tokens) con un 65% de acierto lo sitúa por encima del 55% del modelo base en 16 bits, lo que lo hace viable para resumen y QA sobre contratos, informes o expedientes largos.
- Razonamiento matemático y científico asistido: con un 97% en GSM8K-200 y un 86,7% en AIME 2026 a 80K, es adecuado para tutores automáticos o resolución de problemas paso a paso con etiquetas think.
- Despliegue en portátiles Apple Silicon: los 4,45 GB de pesos y los 41 tok/s en decodificación simple (61 tok/s con MTP) en un M1 Max permiten ejecutar el modelo en local para prototipado, investigación y demos sin GPU dedicada.
- Agentes con tool calling: el soporte de la API de OpenAI (tools, json_schema, SSE) facilita la integración en frameworks de agentes que requieren llamadas a funciones estructuradas y razonamiento multi-paso.
- Evaluación de técnicas de cuantización: como caso de investigación, el modelo sirve para reproducir y verificar los resultados de spherical-weight-editing y las rotaciones en capas 28-31, con trazas y verificación SHA-256 publicadas en el repositorio.

## Benchmarks y rendimiento

| Benchmark | 16-bit (17 GB) | 4-bit | Cuckoo v1 (4,45 GB) |
|---|---:|---:|---:|
| MultiPL-E Code (48 tareas, 8K) | 77% | 60% | 79% |
| GSM8K-200 (32K) | 92,5% | 97,0% | 97,0% |
| ARC-Challenge-200 (32K) | 98,0% | 96,5% | 96,5% |
| AIME 2026 (30 tareas, 32K) | 66,0% | 63,3% | 66,7% |
| AllenAI IFBench (100 pares, 32K) | 64,0% | 65,0% | 67,0% |
| Combinado 32K (530 tareas) | 87,7% | 88,9% | 89,4% |
| AIME 2026 (30 tareas, 80K) | 88,3% | 70,0% | 86,7% |

| Benchmark (cortes) | 16-bit | 4-bit | Cuckoo v1 |
|---|---:|---:|---:|
| MultiPL-E Code (8K) | 6,3% (0% / 2,1% / 4,2%) | 29% (12,5% / 6,2% / 10,4%) | 0% (0% / 0% / 0%) |
| GSM8K-200 (32K) | 1,0% (0,5% / 0% / 0,5%) | 0% (0% / 0% / 0%) | 0% (0% / 0% / 0%) |

Datos adicionales publicados en la model card: AllenAI IFBench completo (300 prompts) con 63% estricto y 65% laxo (frente al 65% de la card oficial en 16-bit); LongBench v2 completo (100 documentos, 24K-194K, tope 32K) con 65,0% (65/100) frente al 55% del 16-bit, con 3,0% de cortes (1% bucle, 2% límite de tope) y 4,3k tokens de salida media. En Apple M1 Max: 41 tok/s en decodificación simple, 61 tok/s con MTP (3,8x sobre 16-bit), hasta 570 tok/s con batch 6. Los cortes se desglosan en tres tipos: healthy cut, stall sin respuesta y stall con respuesta.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB para los pesos en 4 bits, más overhead de contexto; el motor CUDA v2 declara una huella inferior a 5 GB.
- GPU recomendadas: Apple Silicon (M1 Max y superiores, vía Metal con `QUAD_SWZ8`), y GPUs CUDA con al menos 8 GB de VRAM para contexto corto; el repositorio incluye un notebook para Google Colab T4.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo RTX 3060 8GB, RTX 4060, RTX 4090) y en Mac con memoria unificada de 16 GB o superior.
- Opciones de despliegue: librería propia cuckoo-sph con motores Metal (Apple Silicon) y CUDA v2; expone API compatible con OpenAI (tools, SSE, json_schema). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: en Apple M1 Max, 41 tok/s en decodificación simple y 61 tok/s con MTP; hasta 570 tok/s con batch 6. No se publican cifras para CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cuckoo v1 (Qwen3.5-9B-DOT-Cuckoo) | 8,95B (4-bit, 4,45 GB) | 262K | 79% MultiPL-E, 97% GSM8K, 86,7% AIME 80K | No comercial (research) | Hugging Face, repo GitHub, Colab |
| Qwen/Qwen3.5-9B (16-bit) | 8,95B (17 GB) | 262K | 77% MultiPL-E, 92,5% GSM8K, 88,3% AIME 80K | Apache-2.0 | Hugging Face |
| Cuantización 4-bit genérica de Qwen3.5-9B | 8,95B (aprox. 4-5 GB) | 262K | 60% MultiPL-E, 97% GSM8K, 70% AIME 80K | Depende de la licencia base | Hugging Face |

La comparativa se limita a las tres variantes presentes en la información proporcionada; no se dispone de datos de otros modelos de la misma categoría (por ejemplo, otros 9B de la familia Qwen o alternativas de 7-9B) en el material consultado.

## Limitaciones y advertencias

- Licencia cuckoo-non-commercial-research-1.0: prohíbe el uso comercial; solo es válida para investigación. Cualquier despliegue en producción comercial requeriría una licencia adicional del autor.
- Idiomas limitados a inglés, ruso y chino; no se garantiza un rendimiento adecuado en castellano ni en otras lenguas.
- Riesgo de alucinación inherente a modelos de 9B, no cuantificado en la información disponible.
- El modelo depende de la librería propietaria cuckoo-sph y del formato `.sph`, lo que limita la portabilidad a stacks estándar (vLLM, llama.cpp, Ollama, TGI no aparecen soportados).
- La cuantización data-free sin calibración puede introducir degradaciones no documentadas en dominios distintos a los evaluados; los benchmarks publicados se centran en código, matemáticas, ciencia e instrucciones.
- Los resultados de benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; las trazas y hashes SHA-256 están en el repositorio para reproducción.
- El perfil de decodificación único (temperatura 0,6, presence penalty 0,75, top-p 0,95, top-k 20) está calibrado para las tareas evaluadas; otros dominios podrían requerir ajustes.
- El modelo base Qwen3.5-9B es Apache-2.0, pero la licencia derivada es más restrictiva; conviene revisar los términos exactos del archivo LICENSE antes de cualquier uso.
- No hay información sobre sesgos conocidos ni sobre evaluación de seguridad del modelo base en la documentación proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Nondual-Observer/Qwen3.5-9B-DOT-Cuckoo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio GitHub: https://github.com/Nondual-Observer/cuckoo-v1
- Release v1.1.0: https://github.com/Nondual-Observer/cuckoo-v1/releases/tag/v1.1.0
- Notebook Colab T4: https://colab.research.google.com/github/Nondual-Observer/cuckoo-v1/blob/main/notebooks/Cuckoo_v1_Colab_T4.ipynb
- Model card en ruso: README_RU.md (en el repositorio)
- Paper 1 (EN): https://github.com/Nondual-Observer/cuckoo-v1/blob/main/article/ARTICLE_EN.md
- Paper 1 (RU): https://github.com/Nondual-Observer/cuckoo-v1/blob/main/article/ARTICLE_RU.md
- Teoría DOT, Hexagon Part I: https://hexagonmath.org/2612.00140v1
- Teoría DOT, Hexagon Part II: https://hexagonmath.org/2612.00141v1
- Repositorio DOTheory: https://github.com/Nondual-Observer/DOTheory
- DOI Zenodo (DOTheory): https://doi.org/10.5281/zenodo.23481643
- DOI Zenodo (Cuckoo v1): https://doi.org/10.5281/zenodo.24706353
- ORCID del autor: https://orcid.org/0009-0003-1670-8388
