# steampunque/Qwen4-35B-A3B-MP-GGUF

## Resumen

Qwen4-35B-A3B-MP-GGUF es una cuantización GGUF de precisión mixta (MP) del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario steampunque. El modelo base es un transformer MoE con capacidad de visión, entrenado con refuerzo (RL), y esta versión cuantizada está diseñada específicamente para caber completamente en una GPU de 24 GB de VRAM, dejando margen para la torre de visión y el contexto.

La cuantización emplea una definición de capas extendida (Q4_E_H) con niveles de cuantización variables por capa: mínimo Q4_K, con capas concretas en Q5_K y Q6_K, embeddings por capa en Q4_0, embeddings de tokens en Q5_K y tensor de salida en Q6_K. Incluye una capa MTP (multi-token prediction) de ~0,5B parámetros y un enorme tensor de embeddings por capa de ~20B parámetros (~10 GB) cuantizado a Q4_0.

Es relevante porque demuestra que un MoE de 35B parámetros totales con solo 3B activos puede ejecutarse en hardware consumer (RTX 4070, 12 GB) mediante offload de expertos a CPU, manteniendo velocidades de generación de 28-45 tokens por segundo, y con cuantizaciones optimizadas para mantener una tasa de acierto prácticamente del 100% en pruebas de razonamiento con muestreo greedy determinista.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capa MTP y torre de visión (híbrido atención + SSM según definición de capas) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); ~35B en el modelo base |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | No disponible en la información proporcionada; los benchmarks mencionan contextos de 32k, 64k, 330k, 360k y 600k tokens según configuración |
| Tipos de cuantizacion | Q4_E_H (Q4_K mínimo, Q5_K/Q6_K en capas selectivas, Q4_0 en embeddings por capa, Q5_K en embeddings de tokens, Q6_K en salida) y Q8_E_H (igual pero con embeddings por capa en Q8_0) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo mmproj para la torre de visión) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con capacidad de visión, entrenado con refuerzo (RL), según indica la model card. La definición de capas de la cuantización incluye tipos de capa `attn` (atención) y `ssm` (state space model), lo que sugiere una arquitectura híbrida entre atención y SSM. El modelo incorpora una capa MTP (multi-token prediction) de ~0,5B parámetros, pensada para decodificación especulativa.

La cuantización MP (mixed precision) aplica niveles distintos por capa: las capas 0-3 usan Q5_K, las capas 4-35 usan Q4_K con variantes (6665, 5555, 6555, 5554, 6554), las capas 36-38 usan Q5_K y la capa 39 usa Q6_K_8666. El tensor de embeddings por capa (~20B parámetros, ~10 GB) se cuantiza a Q4_0 en Q4_E_H y a Q8_0 en Q8_E_H. La cuantización se optimizó para obtener ~100% de éxito en un conjunto curado de prompts de razonamiento con muestreo greedy determinista. Se documenta un fallo (SEGV) al cargar si se intenta fusionar QKV en la conversión, parcheado en el PR 33853 de llama.cpp.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Capacidad de visión: procesa imágenes y texto mediante el archivo mmproj incluido en el repositorio.
- Modelo MoE con 3B parámetros activos: buen equilibrio entre calidad y velocidad de inferencia.
- Capa MTP integrada para decodificación especulativa con bloques de borrador de tamaño fijo (`ND`).
- Soporte de contexto muy largo: los benchmarks reportan configuraciones de 32k, 64k, 330k, 360k y 600k tokens de KV cache.
- Compatible con endpoints (tag `endpoints_compatible`).
- Tool calling / function calling: no disponible en la información proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Inferencia local en GPU consumer de 24 GB: el modelo está dimensionado para ejecutarse completamente offloaded en 24 GB de VRAM con margen para la torre de visión y el contexto, lo que lo hace adecuado para estaciones de trabajo con RTX 4090 o similar.
- Servidor de razonamiento con contexto muy largo: con offload de expertos a CPU (`-ot exps=CPU -ngl 99`) se obtienen velocidades de ~30 tps con contextos de 360k tokens, útil para análisis de documentos extensos o bases de código completas.
- Procesamiento de imágenes y texto: con el archivo mmproj se pueden construir pipelines de visión-lenguaje (descripción de imágenes, VQA, extracción de información de capturas) en hardware local.
- Decodificación especulativa con MTP: la capa MTP preentrenada permite acelerar la generación mediante un servidor MTP downstream con bloques de borrador fijos, útil en despliegues con latencia crítica.
- Evaluación de razonamiento en entornos de investigación: la cuantización se optimizó para ~100% de éxito en prompts de razonamiento con muestreo greedy, lo que la hace adecuada para benchmarks reproducibles.
- Despliegue en máquinas con 48 GB de RAM y GPU pequeña (8-12 GB): el modelo puede mapearse en memoria sin estresar el sistema, útil para entornos con VRAM limitada.
- Generación de código: la model card incluye prompts de prueba de HumanEval, lo que indica uso previsto para evaluación y generación de código.

## Benchmarks y rendimiento

La model card reporta perplejidad (PPL) de las cuantizaciones:

| Cuantizacion | Tamano | PPL | Comentario |
|---|---|---|---|
| Q4_K_M | 32.9e9 | no disponible | Cuantización estándar de ggml.org |
| Q4_E_H | 33.6e9 | 7.5 | MP extendida con embeddings por capa Q4_0, embedding Q5_K, salida Q6_K (con MTP ~0.5B) |
| Q8_E_H | 43.9e9 | 7.5 | MP extendida con embeddings por capa Q8_0, embedding Q5_K, salida Q6_K (con MTP ~0.5B) |

Rendimiento medido en 9900k (128 GB RAM) con 4070 (12 GB VRAM) o 2x 4070 (RPC), Q4_E_H sin MTP:

| Configuracion | Q | QKV | NKV | ND | gen tps | Comentario |
|---|---|---|---|---|---|---|
| 4070 + 9900k CPU exp offload | Q4_E_H | F16 | 360k+ | 0 | 30 | |
| 4070 + 9900k CPU exp offload | Q4_E_H | Q8_0 | 600k+ | 0 | 29 | |
| 4070 + 9900k CPU exp offload | Q8_E_H | F16 | 360k+ | 0 | 28 | |
| 2x4070 (RPC) | Q4_E_H | F16 | 32k+ | 0 | 45 | ~1/2 velocidad de Qwen3.6 35B A3B por lecturas de embeddings por capa en RAM |
| 2x4070 (RPC) + torre de visión | Q4_E_H | F16 | 32k+ | 0 | 45 | |
| 2x4070 (RPC) | Q4_E_H | Q8_0 | 64k+ | 0 | 44 | |

Con MTP integrado y servidor MTP downstream con bloque de borrador fijo:

| Configuracion | Prompt | Q | QKV | NKV | ND | gen tps | Comentario |
|---|---|---|---|---|---|---|---|
| 4070 + 9900k CPU exp offload | goldcoin | Q4_E_H | F16 | 360k+ | 0 | 30 | |
| 4070 + 9900k CPU exp offload | goldcoin | Q4_E_H | F16 | 330k+ | 1 | 32 | 30k KV perdidos por MTP |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el modelo está dimensionado para ejecutarse completamente offloaded en 24 GB de VRAM con margen para la torre de visión y el contexto. El tensor de embeddings por capa (~10 GB) debe cargarse en RAM para buen rendimiento de generación.
- RAM: 48 GB de RAM de sistema recomendados para mapear el modelo sin estresar la memoria. Puede funcionar en 32 GB de RAM con GPU pequeña (8-12 GB), aunque no ha sido probado.
- GPU probadas: RTX 4070 (12 GB) con offload de expertos a CPU; 2x RTX 4070 con RPC; se menciona compatibilidad con 24 GB de VRAM (RTX 4090 o similar).
- GPU recomendadas: cualquier GPU con 24 GB de VRAM para ejecución completa; configuraciones multi-GPU con RPC para mayor velocidad.
- Opciones de despliegue: llama.cpp (servidor con `--lazy-mode off` para cargar el tensor de embeddings en RAM), offload de expertos con `-ot exps=CPU -ngl 99`, servidor MTP downstream para decodificación especulativa.
- Latencia y throughput: 28-45 tps según configuración; con MTP 30-32 tps en offload CPU. La especulación convencional no se recomienda; se recomienda usar la capa MTP preentrenada. Se menciona un borrador Qwen3 0.6B para especulación (no recomendado) con bloques de borrador fijos.
- Nota técnica: la carga con fusión QKV provoca SEGV; usar el parche del PR 33853 de llama.cpp.
- Nota técnica: el esquema de atención requiere cargar el contexto con capacidad de rollback para especulación eficiente, lo que aumenta los requisitos de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MP-GGUF (Q4_E_H) | 56.4B totales, ~3B activos | 32k-600k según configuración | PPL 7.5; 28-45 tps | Apache 2.0 | Hugging Face, 8.927 descargas |
| Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen3.6 35B A3B | ~35B totales, ~3B activos | No disponible | ~2x velocidad que Qwen4-35B-A3B-MP-GGUF en 2x4070 | No disponible | No disponible |
| Q4_K_M (ggml.org) | 32.9e9 | No disponible | PPL no disponible | Apache 2.0 | ggml.org |

La comparativa directa con Qwen3.6 35B A3B indica que este modelo es aproximadamente la mitad de rápido en configuración 2x4070, atribuido a las lecturas de embeddings por capa en RAM.

## Limitaciones y advertencias

- El tensor de embeddings por capa de ~20B parámetros (~10 GB) debe cargarse en RAM para buen rendimiento; sin ello, la generación se degrada.
- El esquema de atención requiere contexto con capacidad de rollback para especulación eficiente, lo que aumenta los requisitos de VRAM.
- La especulación convencional no se recomienda; usar la capa MTP preentrenada.
- La fusión QKV en la conversión provoca SEGV; requiere el parche del PR 33853 de llama.cpp.
- La cuantización se optimizó para ~100% de éxito en un conjunto curado de prompts de razonamiento con muestreo greedy determinista; el rendimiento en otros dominios no está garantizado.
- Idiomas soportados: no disponible.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de licencia.
- La model card indica que el modelo es "vision capable moe RL"; la torre de visión requiere el archivo mmproj incluido.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/steampunque/Qwen4-35B-A3B-MP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Prompt de prueba goldcoin: https://huggingface.co/datasets/steampunque/benchlm/blob/main/goldcoin.txt
- Prompt de prueba HumanEval: https://huggingface.co/datasets/steampunque/benchlm/blob/main/humaneval.txt
- Parche llama.cpp PR 33853: https://github.com/ggml-org/llama.cpp/pull/33853
