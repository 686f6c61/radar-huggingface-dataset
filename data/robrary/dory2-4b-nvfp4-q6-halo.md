# robrary/dory2-4b-nvfp4-q6-halo

## Resumen

Dory2-4b-nvfp4-q6-halo es una cuantización comunitaria del modelo NVIDIA Nemotron-Labs Dory 2.0 4B en BF16, publicada por el usuario robrary y optimizada específicamente para hardware AMD Strix Halo (Ryzen AI MAX+ 395, arquitectura gfx1151). Se distribuye en formato safetensors con pesos pre-cuantizados que combinan NVFP4_G16, Q6A16_G32 y embeddings BF16 mapeados en memoria desde el host, lo que reduce la huella en disco a 3,2 GB (2,20 GiB de pesos más 768 MiB de embeddings).

El modelo está pensado para ejecutarse con el runtime braid-halo sobre ROCm 10.2.0, aprovechando un mapa de sensibilidad de cuantización del modelo oficial NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4 y tablas de condicionamiento de bucle en FP32. Su relevancia radica en ofrecer una alternativa de despliegue local en GPUs integradas AMD con calidad cercana al BF16 (KL media de 0,017 y coincidencia top-1 superior al 95 % en el gate de calidad publicado) y velocidades de decodificación de 36 a 82 tok/s según el número de bucles. La model card no detalla arquitectura, contexto máximo ni idiomas, por lo que esos datos figuran como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16; cuantización NVFP4_G16 + Q6A16_G32 + BF16 host-mmap) |
| Parametros totales | 4B (según nombre del modelo base; sin desglose publicado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card reporta mediciones de rendimiento con 32K de contexto) |
| Tipos de cuantizacion | NVFP4_G16, Q6A16_G32 y embeddings BF16 |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (dory2_ms.safetensors) + dory2.embed.bf16 |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base (tipo de transformer, número de capas o mecanismo de atención). Lo que sí se describe es el proceso de cuantización: se parte de NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 y se aplica una asignación de precisión guiada por el archivo quantization_allocation.json del modelo oficial NVFP4, con capas en NVFP4_G16, otras en Q6A16_G32 y los embeddings en BF16 mapeados desde memoria del host. Las 10 tablas de condicionamiento de bucle (L, k) se precomputan en FP32, lo que sugiere un mecanismo de inferencia recurrente en bucle con múltiples pasadas (L de 1 a 4 según las métricas publicadas).

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si el modelo base utilizó RLHF o DPO. Tampoco se documentan innovaciones de arquitectura propias del modelo base; la innovación de esta publicación reside en el pipeline de cuantización y en la integración con braid-halo, que incluye decodificación especulativa híbrida con PLD, GEMV fusionado heterogéneo y kernels v_dot2_f32_bf16 para ROCm.

## Capacidades

- Generación de texto autoregresiva (pipeline text-generation).
- Ejecución con contexto de hasta 32K tokens según las mediciones de memoria publicadas (no se especifica el máximo soportado).
- Decodificación especulativa híbrida (PLD) integrada en el runtime braid-halo.
- Salida estructurada en JSON verificada en las pruebas de rendimiento (108-126 tok/s en L=1).
- Modo de inferencia con múltiples bucles (L=1 a L=4) con tablas de condicionamiento precomputadas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponible.

## Casos de uso

- Despliegue local en equipos con AMD Ryzen AI MAX+ 395 (Strix Halo): el modelo cabe en 3,88 GiB de VRAM en carga fría y 3,99 GiB en pico activo con contexto de 32K, lo que permite ejecutar un modelo de 4B íntegramente en la GPU integrada sin depender de la nube.
- Generación de JSON estructurado en servicios HTTP: con 108-126 tok/s en L=1 y 75-86 tok/s en L=2, es adecuado para APIs que devuelven respuestas estructuradas (extracción de campos, clasificación con esquema).
- Prellenado de prompts largos en pipelines de inferencia: el prellenado por lotes alcanza 3.062,9 tok/s para 2048 tokens en L=1, lo que reduce la latencia inicial en aplicaciones con prompts extensos.
- Prototipado y evaluación de modelos open source en hardware ROCm: sirve como banco de pruebas para comparar calidad cuantizada frente a BF16 usando el script eval_dory2.py incluido en el repositorio.
- Asistentes conversacionales de bajo consumo en entornos de escritorio: con 81,9 tok/s en decodificación simple (L=1), la experiencia es interactiva en tiempo real en un equipo personal.
- Investigación sobre cuantización NVFP4/Q6A16 en GPUs AMD: el paquete documenta métricas de fidelidad (KL media 0,017, top-1 >95 %) que permiten estudiar el impacto de la cuantización por capas en modelos de 4B.
- Inferencia con presupuesto de memoria restringido: la combinación de pesos cuantizados en GPU (2,20 GiB) y embeddings BF16 en host-mmap reduce la presión sobre la VRAM frente a una carga completa en BF16.

## Benchmarks y rendimiento

Datos publicados en la model card (gate de calidad con 12 secuencias y 247 tokens objetivo frente a BF16):

| Configuración | Mean KL | Top-1 match | PPL (cuantizado) | PPL (BF16) |
|---|---|---|---|---|
| L=1 | 0,01847 | 97,17 % | 7,05 | 7,15 |
| L=2 | 0,01685 | 96,36 % | 7,04 | 7,14 |
| L=4 | 0,01733 | 95,95 % | 7,07 | 7,23 |

Rendimiento en AMD Ryzen AI MAX+ 395 (gfx1151, ROCm 10.2.0):

| Escenario | L=1 | L=2 | L=3 | L=4 |
|---|---|---|---|---|
| Decodificación simple (tok/s) | 81,9 | 57,5-59,1 | 44,3-45,4 | 36,1-36,9 |
| JSON estructurado vía HTTP (tok/s) | 108-126 | 75-86 | No disponible | 53-62 |
| Prellenado por lotes 2048 tok (L=1) | 3.062,9 tok/s (668,7 ms) | — | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 3,88 GiB en carga fría y 3,99 GiB en pico activo con contexto de 32K y L=1 (último bucle); los embeddings BF16 (768 MiB) residen en memoria del host vía mmap.
- Almacenamiento: 2,20 GiB para dory2_ms.safetensors más 768 MiB para dory2.embed.bf16 (3,2 GB totales en el repositorio).
- GPU objetivo: AMD Ryzen AI MAX+ 395 (Strix Halo, gfx1151) con ROCm 10.2.0.
- Cabe en GPU integrada/consumer: sí, en Strix Halo; no hay datos sobre otras GPU consumer (NVIDIA RTX o AMD Radeon discretas).
- Opciones de despliegue: runtime braid-halo (repositorio GitHub del autor); no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI al tratarse de pesos NVFP4/Q6A16 específicos para ROCm.
- Latencia y throughput: 81,9 tok/s en decodificación simple L=1; 108-126 tok/s en JSON estructurado; prellenado de 2048 tokens en 668,7 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| robrary/dory2-4b-nvfp4-q6-halo | 4B | No disponible (medido a 32K) | safetensors cuantizado | OpenMDW-1.1 | Strix Halo / ROCm |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4B | No disponible | safetensors BF16 | No disponible | GPU genérica |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4 | 4B | No disponible | safetensors NVFP4 | No disponible | GPU con soporte NVFP4 |

No se dispone de benchmarks comparativos con modelos de otras familias (Llama, Qwen, Gemma) en la información proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación: no se reporta ninguna evaluación de fidelidad factual; la única métrica de calidad es la divergencia KL frente a BF16.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado fuera del inglés u otros idiomas evaluados por NVIDIA.
- La cuantización introduce pérdida medible: coincidencia top-1 del 95,95-97,17 % frente a BF16, con divergencia creciente en casos de baja probabilidad.
- La licencia OpenMDW-1.1 (etiquetada como "other" en Hugging Face) debe revisarse para uso comercial; no se detallan restricciones en la model card.
- El formato NVFP4/Q6A16 y el runtime braid-halo son específicos de ROCm/gfx1151: no hay constancia de portabilidad a CUDA, Apple Silicon u otras plataformas.
- Las métricas de rendimiento provienen del autor de la cuantización y no de una evaluación independiente.
- El repositorio no tiene descargas ni likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/robrary/dory2-4b-nvfp4-q6-halo
- Repositorio GitHub de braid-halo: https://github.com/robertefreeman/braid-halo
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
