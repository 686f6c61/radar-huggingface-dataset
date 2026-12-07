# sambit9238/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización NVFP4 del modelo multimodal Qwen4-35B-A3B, publicada por el usuario sambit9238 sobre el checkpoint oficial de Qwen. El objetivo es reducir el coste de memoria y aumentar el rendimiento de inferencia en GPUs Blackwell (compute capability 12.1, como la GB10 de DGX Spark), aplicando FP4 de 4 bits tanto a pesos como a activaciones (W4A4) en los expertos enrutados del bloque MoE, mientras el resto de componentes se mantiene en FP8 o BF16. Es, por tanto, un artefacto de despliegue más que un modelo nuevo: hereda arquitectura, capacidades y sesgos del base.

La relevancia práctica está en la eficiencia: frente al checkpoint FP8 oficial, el repo ocupa 45,6 GB (frente a 60,2 GB), los pesos residentes en GPU bajan a 21,9 GiB (frente a 36,5 GiB) y la caché KV a 0,8 de utilización pasa de 1,36M a 2,81M tokens, con 44,7 tok/s en generación monousuario y 203 tok/s con 8 usuarios concurrentes en una DGX Spark. Es un modelo pensado para servir contexto largo y muchos usuarios concurrentes en hardware Blackwell, y para backends de agentes y tool calling.

El modelo base es un transformer híbrido con atención completa y atención lineal gated-delta, mezcla de expertos (MoE) y un cabezal de predicción multi-token (MTP) para decodificación especulativa. Según los safetensors del repo, el total de parámetros es de 56.823.261.843 (unos 56,8B), aunque el nombre comercial hable de 35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención completa + atención lineal gated-delta, MoE en 40 capas decodificadoras, torre de visión y cabezal MTP |
| Parametros totales | 56.823.261.843 (unos 56,8B) |
| Parametros activos | No disponible (el nombre indica ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | No disponible como valor nominal; la caché KV medida alcanza 2,81M tokens a 0,8 de utilización en DGX Spark con NVFP4 KV |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos enrutados (grupo 16, escalas de bloque FP8 E4M3); FP8 W8A8 en proyecciones de atención; tablas n-gram en FP8; resto en BF16; caché KV NVFP4 (cast) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atención completa con atención lineal gated-delta y un bloque MoE distribuido en 40 capas decodificadoras. Incluye además una torre de visión con merger, un indexador de atención dispersa QSA, mezcladores hyper-connection, un experto compartido, router MoE y un cabezal MTP de predicción multi-token que habilita decodificación especulativa. De los 56,8B de parámetros, unos 20,5B corresponden a tablas de embedding n-gram PLE, que son tablas de búsqueda y no matmuls.

Esta versión no reentrena el modelo: es una cuantización post-entrenamiento construida con NVIDIA Model Optimizer siguiendo el playbook NVFP4 de DGX Spark. Los expertos enrutados de las 40 capas se cuantizan a NVFP4 W4A4 con escalas de bloque FP8 E4M3 y calibración max por tensor; las proyecciones q/k/v/o de atención completa y las de atención lineal (in_proj_qkv, in_proj_z, out_proj) pasan a FP8 W8A8. Las tablas n-gram se convierten a FP8 con una escala BF16 por tabla, idéntica byte a byte a la del checkpoint FP8 oficial. Se mantienen en BF16 la torre de visión, el cabezal MTP, el indexador QSA, los mezcladores hyper-connection, el experto compartido, el router y el resto de la capa PLE. La model card cita los datasets nvidia/Nemotron-Post-Training-Dataset-v2 y nvidia/Nemotron-SFT-Agentic-v2, aunque no se detalla su uso en el proceso de cuantización.

## Capacidades

- Generación de texto y razonamiento, con resultados declarados de 81,67 en MMLU-Pro sobre un subconjunto de 420 preguntas.
- Seguimiento de instrucciones: 81,15 de precisión estricta a nivel de prompt en IFEval (541 prompts).
- Matemáticas: 96,67 de exact match en GSM8K (300 preguntas, 8-shot CoT).
- Visión y OCR: pipeline image-text-to-text, con 876 sobre 1000 en OCRBench.
- Tool calling y function calling: la model card reporta 97,1 de llamadas realizadas y 72,4 de coincidencia exacta de argumentos en 105 casos con temperatura 0.
- Soporte de agentes y razonamiento multi-paso, orientado a backends de agentes.
- Decodificación especulativa mediante el cabezal MTP conservado en BF16.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Servicio de contexto largo en una sola DGX Spark: con caché KV NVFP4 de hasta 2,81M tokens a 0,8 de utilización (5,22M si la tabla n-gram se lee de disco), permite procesar documentos extensos o historiales de conversación muy largos sin fragmentar en exceso.
- Atención al cliente automatizada multi-turno: el modelo sostiene conversaciones con contexto amplio y buen seguimiento de instrucciones (81,15 en IFEval), lo que reduce desviaciones del formato y de las políticas definidas.
- Backend de agentes y tool calling: con 97,1 de llamadas correctas en la prueba del autor, encaja en orquestadores que requieren invocar funciones con argumentos estructurados de forma fiable.
- Procesamiento documental con OCR: la puntuación de 876/1000 en OCRBench lo hace apto para extracción de texto de facturas, formularios y capturas en pipelines automatizados.
- Razonamiento y resolución de problemas matemáticos: el 96,67 en GSM8K con CoT de 8 ejemplos lo sitúa como opción para asistentes de cálculo, tutoría o verificación de operaciones.
- Servicio concurrente en GPUs Blackwell: con 203 tok/s a 8 usuarios en DGX Spark, es adecuado para despliegues multiusuario donde el coste por token importa.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de calidad de NVFP4 frente a FP8 en tareas de instrucciones, razonamiento y visión.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Este repo (NVFP4) | FP8 oficial (referencia del autor) |
|---|---|---|
| IFEval, prompt-level strict (541) | 81,15 | 80,78 |
| MMLU-Pro (420, 30 por materia) | 81,67 | 84,05 |
| OCRBench (1000) | 876 | 872 |
| GSM8K (8-shot CoT, 300) | 96,67 | 97,33 |
| Tool calls realizadas / coincidencia exacta de argumentos (T=0, 105 casos) | 97,1 / 72,4 | 94,3 / 67,6 |

Métricas de despliegue en DGX Spark con vLLM:

| Métrica | FP8 oficial (KV FP8) | Este repo (KV NVFP4) |
|---|---|---|
| Tamaño de descarga | 60,2 GB | 45,6 GB |
| Pesos en memoria GPU | 36,5 GiB | 21,9 GiB |
| Capacidad de caché KV a 0,8 | 1,36M tokens | 2,81M tokens |
| Generación, 1 usuario | 30,2 tok/s | 44,7 tok/s |
| Throughput, 8 usuarios | 109 tok/s | 203 tok/s |
| Time to first token, 1 usuario | 262 ms | 174 ms |

## Requisitos de hardware

- Pesos residentes en GPU: 21,9 GiB con la tabla n-gram en RAM del host; el repo completo en disco ocupa 45,6 GB.
- GPU objetivo: Blackwell con compute capability 12.1, como la GB10 de DGX Spark. En GPUs Blackwell de datacenter (B200, GB200) se benefician los kernels FP4 nativos del MoE.
- Cabe en GPU de consumo: no disponible; el tamaño de pesos y la necesidad de kernels FP4 apuntan a hardware Blackwell, no se confirma compatibilidad con RTX 4090 u otras arquitecturas.
- Despliegue: vLLM. En la imagen estándar de vLLM para GB10 es necesario añadir `--kv-cache-dtype fp8`, porque no existe kernel de atención NVFP4-KV para esa arquitectura; con FP8 KV la capacidad baja a 2,00M tokens. Para la caché NVFP4 completa hace falta una imagen parcheada.
- Latencia y throughput medidos en DGX Spark: 174 ms de TTFT y 44,7 tok/s monousuario; 203 tok/s con 8 usuarios.
- Otras opciones (llama.cpp, Ollama, TGI): no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este repo) | 56,8B | Caché KV de hasta 2,81M tokens medida | NVFP4 W4A4 + FP8 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (FP8 oficial) | 56,8B (mismo base) | Caché KV de 1,36M tokens medida | FP8 W8A8 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (BF16 original) | 56,8B | No disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 puede degradar ligeramente tareas de razonamiento: MMLU-Pro baja de 84,05 a 81,67, aunque el autor lo califica de no significativo.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente.
- Dependencia fuerte de hardware Blackwell: en GPUs sin soporte de kernels FP4 se pierde la ventaja principal y puede requerir configuración adicional.
- En la imagen estándar de vLLM para GB10 hay que forzar `--kv-cache-dtype fp8` o el arranque falla; sin parche se pierde parte de la capacidad de caché KV.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones específicas de fidelidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; conviene validar el comportamiento multilingüe antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución y revisarse las condiciones del modelo base.
- La tabla n-gram en RAM del host condiciona la memoria del sistema; leerla de disco amplía la caché KV hasta 5,22M tokens a costa de velocidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sambit9238/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Dataset Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset Nemotron-SFT-Agentic-v2: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Agentic-v2
