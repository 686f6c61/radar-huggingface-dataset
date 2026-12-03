# Nondual-Observer/Qwen3.5-9B-DOT-Cuckoo

## Resumen

Cuckoo v1 es una compilación cuantizada a 4 bits del modelo Qwen3.5-9B, desarrollada por Igor M. Zhuk (bajo el alias Nondual-Observer) y publicada bajo licencia Apache-2.0. Se trata de una cuantización "data-free" que no requiere textos de calibración, lo que la distingue de los esquemas tradicionales de cuantización post-entrenamiento que dependen de un conjunto de calibración representativo. El resultado es un artefacto de 4,45 GB, aproximadamente el 27 % del peso del modelo original en 16 bits, que preserva las capas de normalización y las compuertas de memoria recurrente en FP32.

El modelo se apoya en la arquitectura híbrida de Qwen3.5-9B, que combina capas de atención completa con capas recurrentes GatedDeltaNet, y mantiene el contexto nativo de 262 000 tokens. La innovación principal declarada por el autor es la aplicación de 114 rotaciones exactas que preservan la norma en las capas 28 a 31, con el objetivo de reparar el cierre de razonamiento sin reentrenamiento. Las capas 0 a 27 permanecen intactas.

La relevancia de esta ficha radica en que propone un perfil de decodificación unificado (temperatura 0,6, presencia 0,75, top-p 0,95, top-k 20) que, según el autor, funciona de forma consistente en código, matemáticas, ciencia e instrucciones, evitando los dos perfiles contradictorios que requiere el modelo base. Incluye además un acelerador opcional de predicción multi-token (MTP) de 123 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas GatedDeltaNet recurrentes y capas de atención completa (base Qwen3.5-9B) |
| Parametros totales | 8,95 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262 000 tokens nativos; cache verificada hasta 260K |
| Tipos de cuantizacion | 4 bits data-free; capas de normalización y compuertas recurrentes en FP32; MTP opcional en 123 MB |
| Idiomas soportados | en, ru, zh (según model card); ar aparece en tags pero no en el campo language |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (librería cuckoo-sph; repo de 4,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura híbrida en la que 24 de sus 32 capas son recurrentes GatedDeltaNet con un estado fijo de 50 MB en FP32, mientras que solo 8 capas son de atención completa y asignan KV-cache (32 KB por token en FP16 sin comprimir). Esta distribución reduce drásticamente el coste de memoria en contextos largos. Cuckoo v1 conserva esta estructura y añade un proceso de edición de pesos esféricos: 114 rotaciones que preservan la norma aplicadas exclusivamente en las capas 28 a 31, sin reentrenamiento ni listas de palabras prohibidas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que se trata de una cuantización del modelo base y no de un modelo entrenado desde cero. La innovación técnica destacable es la cuantización data-free a 4 bits con preservación de capas críticas en FP32, junto con la conservación del acelerador MTP para decodificación especulativa. El autor reporta 46 tok/s en Apple M1 Max en flujo único y 59 tok/s con MTP, lo que supone 3,6 veces la velocidad del modelo en 16 bits.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento estabilizado mediante edición de pesos en las capas 28 a 31.
- Generación de código en múltiples lenguajes, evaluada con MultiPL-E en 48 tareas.
- Razonamiento matemático, evaluado con GSM8K y AIME 2026.
- Seguimiento de instrucciones complejas, evaluado con AllenAI IFBench.
- Procesamiento de contexto largo, con recuperación y aritmética verificadas hasta 260K tokens.
- Decodificación especulativa mediante el acelerador MTP opcional.
- Capacidades multilingües limitadas a inglés, ruso y chino según la model card.
- No se documenta soporte explícito de tool calling, function calling ni visión en la información disponible.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar contratos, informes o expedientes de hasta 260K tokens en una sola pasada, con recuperación verificada en contextos de 32K, 131K y 260K, lo que lo hace adecuado para revisión documental legal o financiera.
- Generación de código en producción: los resultados de MultiPL-E (79 % en 48 tareas) y la ausencia de bucles en la salida lo hacen apto para pipelines de generación y revisión de código, aunque requiere validación humana.
- Razonamiento matemático asistido: con un 94 % en GSM8K-200 y 67 % en AIME 2026, puede emplearse en tutores automáticos o verificación de cálculos, siempre con supervisión.
- Despliegue en hardware de consumo: al ocupar 4,45 GB y ejecutarse en Apple Silicon y GPUs NVIDIA, permite inferencia local en estaciones de trabajo sin infraestructura de centro de datos.
- Servicio de atención al cliente con contexto largo: la ventana de 262K tokens permite mantener historiales de conversación extensos y documentación de producto en el mismo contexto.
- Investigación en cuantización: sirve como referencia reproducible para estudiar cuantización data-free y edición de pesos esféricos, con trazas y verificación SHA-256 publicadas en el repositorio del autor.
- Evaluación comparativa de razonamiento: su perfil de decodificación unificado facilita experimentos controlados entre dominios sin reajustar hiperparámetros por tarea.

## Benchmarks y rendimiento

| Benchmark | 16-bit (17 GB) | 4-bit | Cuckoo v1 (4,45 GB) |
|---|---|---|---|
| MultiPL-E Code (48 tareas, 8K) | 77 % | 60 % | 79 % |
| GSM8K-200 (8K) | 89 % | 89 % | 94 % |
| ARC-Challenge-200 (8K) | 98 % | 94 % | 97 % |
| Conjunto combinado 8K (448 tareas) | 92 % | 88 % | 93 % |
| AIME 2026 (30 tareas, 32K) | 66 % | n/a | 67 % |
| AllenAI IFBench (100 pares, 32K) | 64 % | n/a | 67 % |

| Benchmark | 16-bit | 4-bit | Cuckoo v1 |
|---|---|---|---|
| MultiPL-E Code, cortes | 6,3 % (6,3 % bucle) | 29 % (8,3 % bucle) | 0 % (0 % bucle) |
| GSM8K-200, cortes | 7,5 % (0 % bucle) | 9,5 % (0,5 % bucle) | 5 % (0 % bucle) |
| ARC-Challenge-200, cortes | 0,5 % (0 % bucle) | 4,5 % (0 % bucle) | 0,5 % (0 % bucle) |
| Conjunto combinado 8K, cortes | 4,2 % (0,7 % bucle) | 9,4 % (1,1 % bucle) | 2,5 % (0 % bucle) |
| AIME 2026, cortes | 33 % (0 % bucle) | n/a | 33 % (3,3 % bucle) |
| AllenAI IFBench, cortes | 15 % (10 % bucle) | n/a | 12 % (11 % bucle) |

| Benchmark | 16-bit | 4-bit | Cuckoo v1 |
|---|---|---|---|
| MultiPL-E Code, longitud media | 1,6k | 4,2k | 0,7k |
| GSM8K-200, longitud media | 2,8k | 3,4k | 2,2k |
| ARC-Challenge-200, longitud media | 1,3k | 2,1k | 0,9k |
| AIME 2026, longitud media | 25k | n/a | 25k |
| AllenAI IFBench, longitud media | 11k | n/a | 8,6k |

En LongBench v2 (100 documentos reales, 24K a 194K), 69 de 100 documentos auditados alcanzan un 64 % con 0 bucles y 0 cortes; el autor indica que la actualización completa de 100 documentos llegará en la v1.1. En la suite completa de 300 prompts de AllenAI IFBench, Cuckoo v1 obtiene 63 % estricto y 65 % laxo, frente al 65 % de la tarjeta oficial de 16 bits.

## Requisitos de hardware

- VRAM estimada: 4,45 GB de pesos; el estado recurrente de 24 capas ocupa 50 MB en FP32; las 8 capas de atención completa asignan 32 KB por token de KV-cache en FP16 sin comprimir.
- GPU recomendadas: NVIDIA Tesla T4 (16 GB) validada para contextos de 32K, 131K y 260K; Apple M1 Max reportada con 46 tok/s en flujo único y 59 tok/s con MTP.
- Cabe en GPU de consumo: sí, por tamaño de pesos, aunque el contexto largo requiere gestionar el KV-cache de las 8 capas de atención.
- Opciones de despliegue: librería cuckoo-sph; el autor publica un notebook de Colab para T4. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: 46 tok/s en Apple M1 Max en flujo único; 59 tok/s con MTP, lo que representa 3,6 veces la velocidad del modelo en 16 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento destacado |
|---|---|---|---|---|---|
| Cuckoo v1 (Qwen3.5-9B) | 8,95B | 262K | Apache-2.0 | cuckoo-sph (4,45 GB) | 79 % MultiPL-E, 94 % GSM8K-200, 97 % ARC-200 |
| Qwen3.5-9B 16-bit (base) | 8,95B | 262K | Apache-2.0 | safetensors (17 GB) | 77 % MultiPL-E, 89 % GSM8K-200, 98 % ARC-200 |
| Qwen3.5-9B 4-bit genérico | 8,95B | 262K | Apache-2.0 | no disponible | 60 % MultiPL-E, 89 % GSM8K-200, 94 % ARC-200 |

La comparativa se limita a las variantes del propio modelo base, ya que la información proporcionada no incluye datos de modelos de otros desarrolladores con tamaño o tarea equivalentes. No se dispone de resultados de benchmarks de alternativas como Llama, Mistral o Gemma en la documentación consultada.

## Limitaciones y advertencias

- Los benchmarks presentados por el autor no han sido replicados de forma independiente; deben interpretarse con cautela hasta que existan evaluaciones externas.
- La model card está redactada por el propio autor y emplea terminología teórica propia (Distinction Observable Theory) cuyas publicaciones se alojan en dominios no convencionales, lo que dificulta la verificación por pares.
- El soporte multilingüe declarado se limita a inglés, ruso y chino; el árabe aparece en los tags pero no en el campo de idiomas, lo que genera ambigüedad.
- No se documenta soporte de tool calling, function calling ni visión, por lo que no debe asumirse su disponibilidad en producción.
- El formato de pesos propietario (cuckoo-sph) limita la portabilidad a ecosistemas estándar como vLLM, llama.cpp u Ollama.
- El contexto de 260K se ha verificado en pruebas del autor, pero el KV-cache de las 8 capas de atención completa puede agotar la memoria en GPUs de 16 GB con entradas muy largas.
- Riesgo de alucinación inherente a los modelos de 9B, no cuantificado en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B impone sus propias condiciones que deben revisarse por separado.
- La versión v1.1 con la actualización completa de LongBench v2 aún no está publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Nondual-Observer/Qwen3.5-9B-DOT-Cuckoo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- GitHub: https://github.com/Nondual-Observer/cuckoo-v1
- Notebook Colab: https://colab.research.google.com/github/Nondual-Observer/cuckoo-v1/blob/main/notebooks/Cuckoo_v1_Colab_T4.ipynb
- Paper 1 (EN): https://github.com/Nondual-Observer/cuckoo-v1/blob/main/article/ARTICLE_EN.md
- Paper 1 (RU): https://github.com/Nondual-Observer/cuckoo-v1/blob/main/article/ARTICLE_RU.md
- Teoría DOT, Parte I: https://hexagonmath.org/abs/2612.00140v1
- Teoría DOT, Parte II: https://hexagonmath.org/abs/2612.00141v1
- Repositorio DOTheory: https://github.com/Nondual-Observer/DOTheory
- DOI Zenodo Cuckoo v1: https://doi.org/10.5281/zenodo.24706353
- DOI Zenodo DOTheory: https://doi.org/10.5281/zenodo.23481643
- DOI Zenodo SGNE-CC v1: https://doi.org/10.5281/zenodo.24235218
- DOI Zenodo SGNE-CC v2: https://doi.org/10.5281/zenodo.24398165
- ORCID del autor: https://orcid.org/0009-0003-1670-8388
