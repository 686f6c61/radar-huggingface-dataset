# Santhoshsathish94/DeepSeek-V4.1-Flash-1214-HG4-HG2

## Resumen

DeepSeek-V4.1-Flash-1214-HG4-HG2 es una cuantizacion hibrida de 4 bits del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 (763B parametros, arquitectura MoE), publicada por el usuario Santhoshsathish94 bajo el marco Clover (clover-framework). La conversion aplica dos esquemas complementarios basados en transformadas de Hadamard: HG4 sobre los modulos de atencion, capas compartidas, embeddings, cabeza de salida, vision y MTP (multi-token prediction), y HG2 sobre los 47.232 expertos MoE enrutados.

El objetivo declarado es reducir el peso en VRAM hasta 142,23 GiB (17,78 GiB por GPU en una configuracion de 1×8× RTX 3090, 192 GiB totales), manteniendo una similitud coseno media de 0,996025 en el bloque HG4. Las tablas de Engram (2 shards sin modificar) se cargan por mmap desde el modelo base, sin ocupar VRAM. El repositorio ocupa 152,7 GB.

Es relevante porque demuestra una via para servir un MoE de 763B en hardware consumer de gama alta (8× RTX 3090) mediante cuantizacion 4-bit con transformadas Hadamard, aunque el proyecto es muy reciente (creado en diciembre de 2026), sin descargas ni validacion externa publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con MTP y modulo de vision; cuantizacion Hadamard-Grouped (HG4 + HG2) |
| Parametros totales | 763B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (HG4 en atencion/shared/embed/head/vision/MTP; HG2 en 47.232 expertos MoE enrutados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (48 shards; 2 shards Engram sin modificar cargados por mmap desde el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts (deepseek_v41) de 763B parametros, con 47.232 expertos MoE enrutados, capas compartidas, embeddings, cabeza de salida, modulo de vision y MTP (multi-token prediction). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La innovacion de esta publicacion no esta en el entrenamiento sino en la cuantizacion: el marco Clover aplica transformadas de Hadamard agrupadas (Hadamard-Grouped) para cuantizar a 4 bits con dos niveles de precision. HG4 cubre los modulos criticos (atencion, shared, embed, head, vision, MTP) con 4,39 GiB y una similitud coseno media de 0,996025 frente a los pesos originales; HG2 cubre los 47.232 expertos MoE con 137,84 GiB. El total de pesos en GPU es de 142,23 GiB. Las tablas Engram (shards 47 y 48 de 48) no se modifican y se acceden por mmap desde el repositorio del modelo base, sin consumo de VRAM.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base DeepSeek-V4.1-Flash-1214 (no se detallan capacidades especificas en la informacion disponible).
- Soporte de vision: el bloque HG4 incluye explicitamente el modulo de vision del modelo base.
- Multi-token prediction (MTP): el bloque HG4 incluye los modulos MTP, lo que sugiere soporte de decodificacion especulativa o prediccion multi-token.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia de un MoE de 763B en hardware consumer: el paquete de pesos (142,23 GiB) cabe en 8× RTX 3090 (192 GiB de VRAM total), permitiendo servir un modelo de escala frontera sin GPUs de datacenter.
- Despliegue con el motor hg4-engine: el autor proporciona un motor especifico (github.com/santhoshsathish94/hg4-engine) disenado para cargar los formatos HG4/HG2 y las tablas Engram por mmap, lo que simplifica la puesta en marcha en configuraciones multi-GPU.
- Evaluacion de tecnicas de cuantizacion Hadamard: investigadores pueden comparar la fidelidad de HG4 (coseno 0,996025) frente a otras cuantizaciones 4-bit sobre un modelo MoE grande.
- Experimentacion con vision y MTP en 4 bits: al conservar los modulos de vision y MTP en el bloque HG4, el modelo permite probar tareas multimodales y decodificacion especulativa en entornos con VRAM limitada.
- Prototipado de agentes y razonamiento a gran escala: si el modelo base mantiene sus capacidades de razonamiento, este paquete permite experimentar con ellas en un cluster de 8 GPUs consumer.
- Reproduccion y validacion de cuantizaciones: el repositorio incluye la referencia exacta a los shards Engram del modelo base, facilitando la verificacion de que solo se han modificado los pesos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de fidelidad reportado es la similitud coseno media del bloque HG4 (0,996025) frente a los pesos originales; no hay metricas de MMLU, HumanEval, GSM8K ni de latencia/throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: 142,23 GiB de pesos en GPU (17,78 GiB por GPU en 8× RTX 3090); las tablas Engram (2 shards) se cargan por mmap en host, 0 GiB de VRAM.
- GPU recomendadas: 8× RTX 3090 (192 GiB totales) segun el autor; no se indican configuraciones con A100, H100 u otras GPUs.
- Cabe en consumer GPU: si, en una configuracion de 8× RTX 3090; no cabe en una unica GPU consumer.
- Opciones de despliegue: hg4-engine (motor del autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-HG4-HG2 | 763B (base) | no disponible | 4-bit HG4/HG2 | no disponible | Hugging Face, 0 descargas |
| DeepSeek-V4.1-Flash-1214 (base) | 763B | no disponible | BF16/FP16 (original) | no disponible | Hugging Face (deepseek-ai) |
| Otras cuantizaciones 4-bit del mismo base | 763B | no disponible | 4-bit (esquema no especificado) | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otras cuantizaciones comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio sin descargas ni likes (0/0) y creado en diciembre de 2026: no hay validacion externa ni comunidad que respalde los resultados.
- La licencia no esta declarada en la ficha; no se puede confirmar si el uso comercial esta permitido. Habria que consultar la licencia del modelo base.
- Solo se reporta fidelidad coseno para el bloque HG4; no hay metrica equivalente publicada para el bloque HG2 (47.232 expertos), que concentra la mayor parte de los pesos (137,84 GiB).
- No hay benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) que confirmen que la cuantizacion 4-bit preserva el rendimiento del modelo base.
- El despliegue depende de un motor propio (hg4-engine) del mismo autor; no hay soporte confirmado en vLLM, llama.cpp, Ollama o TGI.
- Las tablas Engram requieren acceso a los shards 47 y 48 del modelo base; sin ellos el modelo no es autocontenido.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada; deben evaluarse sobre el modelo base.
- Longitud de contexto e idiomas soportados no declarados.

## Enlaces

- Hugging Face: https://huggingface.co/Santhoshsathish94/DeepSeek-V4.1-Flash-1214-HG4-HG2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor de inferencia: https://github.com/santhoshsathish94/hg4-engine
