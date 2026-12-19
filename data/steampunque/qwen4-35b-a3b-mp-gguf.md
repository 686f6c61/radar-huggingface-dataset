# steampunque/Qwen4-35B-A3B-MP-GGUF

## Resumen

Qwen4-35B-A3B-MP-GGUF es una cuantización de precisión mixta (mixed precision) del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario steampunque en Hugging Face. Se trata de un modelo MoE (mixture of experts) con capacidades de visión y razonamiento, entrenado presumiblemente con RL, del que esta ficha cubre únicamente la versión cuantizada en formato GGUF para inferencia local. La cuantización emplea niveles distintos por capa (Q4_K a Q6_K) para reducir el tamaño del archivo sin degradar el rendimiento en tareas de razonamiento.

La relevancia de esta versión radica en que está dimensionada para ejecutarse completamente descargada en una GPU de 24 GB de VRAM, dejando margen para el tower de visión y el contexto. Incluye una capa MTP (multi-token prediction) de ~0,5B parámetros y un tensor de embeddings por capa de ~20B parámetros (~10 GB) cuantizado a Q4_0, lo que exige al menos 48 GB de RAM del sistema para mapear el modelo sin estrés.

El repo ocupa 112 GB y acumula 8.184 descargas. La licencia es Apache 2.0. No se dispone de información sobre idiomas soportados ni del pipeline en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con capa MTP y tower de visión; atención con esquema que requiere rollback de contexto |
| Parametros totales | 56.376.690.560 (metadatos del Hub); modelo base Qwen4-35B-A3B |
| Parametros activos | ~3B (según la model card: "3B active moe") |
| Longitud de contexto | No disponible como cifra oficial; la model card reporta pruebas con 32k, 64k, 360k y 600k tokens de contexto según configuración |
| Tipos de cuantizacion | GGUF de precisión mixta: Q4_K, Q5_K, Q6_K por capa; embeddings por capa a Q4_0 (Q4_E_H) o Q8_0 (Q8_E_H); token embedding Q5_K; output tensor Q6_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj para visión) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parámetros totales con ~3B activos por token, según la model card. Incluye una capa MTP (multi-token prediction) de ~0,5B parámetros y un tensor de embeddings por capa de ~20B parámetros (~10 GB) que debe cargarse en RAM para obtener buen rendimiento de generación. La arquitectura de atención emplea un esquema que requiere capacidad de rollback del contexto para decodificación especulativa eficiente.

La cuantización de precisión mixta define niveles por capa: las capas 0-1 usan Q5_K, las capas centrales Q4_K con distintos sub-niveles (6665, 6554, 5554, etc.), y las capas finales (36-40) escalan a Q5_K y Q6_K. El mínimo de cuantización por capa es Q4_K. La model card indica que la definición de capas se optimizó para una tasa de éxito cercana al 100% en un conjunto curado de prompts de razonamiento con muestreo greedy determinista. Se reporta un bug de SEGV en carga si se intenta fusionar qkv en la conversión, con parche en llama.cpp (PR 33853). No se detallan datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto y razonamiento (la model card menciona pruebas con prompts de razonamiento).
- Capacidad de visión: el modelo puede procesarse junto con sus capas de proyector multimedia (mmproj incluido en el repo) para procesar imágenes y texto y generar salida de texto.
- Modelo MoE con ~3B parámetros activos, lo que permite velocidades de generación razonables incluso con offload de expertos a CPU.
- Decodificación especulativa mediante capa MTP integrada (~0,5B) o draft convencional (Qwen3 0.6B), aunque la model card no recomienda el draft convencional por ineficiencia de memoria.
- Compatible con endpoints (tag endpoints_compatible).
- No se menciona soporte de tool calling, function calling, agentes ni capacidades multilingües en la información disponible.

## Casos de uso

- Inferencia local en GPU de 24 GB: el modelo está dimensionado para ejecutarse completamente descargado en 24 GB de VRAM con margen para el tower de visión y el contexto, lo que lo hace adecuado para despliegues en una RTX 4090 o similar.
- Razonamiento con contexto largo en hardware de consumo: con offload de expertos a CPU (`-ot exps=CPU -ngl 99`), la model card reporta contextos de 360k a 600k tokens en configuraciones con 12 GB de VRAM y 128 GB de RAM, útil para análisis de documentos extensos.
- Procesamiento de imágenes y texto: al incluir el mmproj, puede usarse en tareas de visión-lenguaje como descripción de imágenes, VQA o extracción de información de documentos escaneados.
- Decodificación especulativa acelerada con MTP: la capa MTP integrada permite alcanzar hasta 60 tps en configuración 2x4070 con draft block de 4 tokens, frente a 45 tps sin especulación, útil en aplicaciones interactivas.
- Servidor de chat conversacional: con `--lazy-mode off` para cargar el tensor de embeddings por capa en RAM, puede servir conversaciones multi-turno con latencia aceptable (30-45 tps según configuración).
- Evaluación comparativa de cuantizaciones: los dos niveles publicados (Q4_E_H de 33,6 GB y Q8_E_H de 43,9 GB, ambos con PPL 7,5) permiten medir el impacto de la precisión de embeddings por capa en tareas de razonamiento.
- Despliegue en sistemas con 48 GB de RAM: la model card recomienda 48 GB de RAM del sistema para mapear el modelo sin estrés, lo que encaja en estaciones de trabajo o servidores de gama media.

## Benchmarks y rendimiento

La model card proporciona datos de perplejidad (PPL) y velocidad de generación (tps), no de benchmarks estándar como MMLU o HumanEval. Se mencionan conjuntos de datos de evaluación (goldcoin, humaneval) en el repositorio del autor, pero sin resultados numéricos en la información disponible.

| Cuantizacion | Tamano | PPL | Comentario |
|---|---|---|---|
| Q4_K_M | 32,9e9 | no disponible | cuantización de ggml.org |
| Q4_E_H | 33,6e9 | 7,5 | MP con embedding por capa Q4_0, embedding Q5_K, output Q6_K (con MTP ~0,5B) |
| Q8_E_H | 43,9e9 | 7,5 | MP con embedding por capa Q8_0, embedding Q5_K, output Q6_K (con MTP ~0,5B) |

Rendimiento de generación reportado (Q4_E_H salvo indicación):

| Configuracion | Q | QKV | Contexto | ND | gen tps | Comentario |
|---|---|---|---|---|---|---|
| 4070 + 9900k, CPU exp offload | Q4_E_H | F16 | 360k+ | 0 | 30 | |
| 4070 + 9900k, CPU exp offload | Q4_E_H | Q8_0 | 600k+ | 0 | 29 | |
| 4070 + 9900k, CPU exp offload | Q8_E_H | F16 | 360k+ | 0 | 28 | |
| 2x4070 (RPC) | Q4_E_H | F16 | 32k+ | 0 | 45 | ~1/2 velocidad de Qwen3.6 35B A3B por lecturas de embedding por capa en RAM |
| 2x4070 (RPC) + vision tower | Q4_E_H | F16 | 32k+ | 0 | 45 | |
| 2x4070 (RPC) | Q4_E_H | Q8_0 | 64k+ | 0 | 44 | |
| 2x4070 (RPC) + draft | Q4_E_H | F16 | 8k | 4 | 60 | especulación más rápida |
| 2x4070 (RPC) + draft | Q4_E_H | F16 | 8k | 2 | 55 | ahorra memoria de rollback |
| 2x4070 (RPC) + draft | Q4_E_H | Q8_0 | 10k | 2 | 55 | |

## Requisitos de hardware

- VRAM: el modelo está dimensionado para ejecutarse completamente descargado en 24 GB de VRAM con margen para el tower de visión y el contexto. La cuantización Q4_E_H ocupa 33,6 GB en disco; Q8_E_H, 43,9 GB.
- RAM del sistema: 48 GB recomendados para mapear el modelo sin estrés; el tensor de embeddings por capa (~20B parámetros, ~10 GB) debe cargarse en RAM con `--lazy-mode off` para buen rendimiento de generación. La model card menciona que podría funcionar con 32 GB de RAM y GPU pequeña (8-12 GB), pero no se ha probado.
- GPU recomendadas: RTX 4070 (12 GB) con offload de expertos a CPU; configuración 2x4070 vía RPC para descarga completa; RTX 4090 (24 GB) encaja en el objetivo de 24 GB de VRAM.
- Opciones de despliegue: llama.cpp (formato GGUF), servidor con `--lazy-mode off` y `-ot exps=CPU -ngl 99` para offload de expertos. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: 30 tps en 4070 + 9900k con offload de expertos; 45 tps en 2x4070 con descarga completa; hasta 60 tps con especulación por draft (ND=4). La especulación requiere contexto con capacidad de rollback, lo que aumenta los requisitos de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MP-GGUF (Q4_E_H) | 56,4B totales, ~3B activos | 32k-600k según configuración | PPL 7,5; 30-60 tps según hardware | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | 35B (según nombre) | No disponible | No disponible | Apache 2.0 (según repo derivado) | Hugging Face |
| Qwen3.6 35B A3B | 35B, A3B | No disponible | ~2x velocidad que esta cuantización según model card | No disponible | No disponible |
| Q4_K_M (ggml.org) | 32,9e9 (tamaño de archivo) | No disponible | PPL no disponible | No disponible | GGUF |

La model card indica que la cuantización Q4_E_H corre a aproximadamente la mitad de velocidad que Qwen3.6 35B A3B debido a las lecturas de embedding por capa desde RAM.

## Limitaciones y advertencias

- La cuantización requiere cargar un tensor de embeddings por capa de ~20B parámetros (~10 GB) en RAM; sin `--lazy-mode off` el rendimiento de generación se degrada.
- Se reporta un SEGV en carga si se intenta fusionar qkv en la conversión; requiere el parche de llama.cpp (PR 33853).
- La decodificación especulativa eficiente requiere contexto con capacidad de rollback, lo que incrementa los requisitos de VRAM.
- El draft convencional (Qwen3 0.6B) no se recomienda por ineficiencia de memoria frente a la capa MTP integrada.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- Los datos de rendimiento proceden de pruebas del autor en hardware concreto (9900k, 4070, 2x4070) y pueden no generalizarse.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/steampunque/Qwen4-35B-A3B-MP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Parche llama.cpp (PR 33853): https://github.com/ggml-org/llama.cpp/pull/33853
- Dataset goldcoin: https://huggingface.co/datasets/steampunque/benchlm/blob/main/goldcoin.txt
- Dataset humaneval: https://huggingface.co/datasets/steampunque/benchlm/blob/main/humaneval.txt
