# Xylolabs/Qwen3.8-27B-Tensix-BFP4

## Resumen

Qwen3.8-27B-Tensix-BFP4 es una cuantización en coma flotante por bloques (block floating point) del modelo Qwen3.8-27B de Qwen, publicada por Xylolabs y empaquetada específicamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo base es un transformer denso multimodal (visión-lenguaje) de 27.000 millones de parámetros, con soporte nativo de imágenes y vídeo, control flexible de razonamiento y entrenamiento orientado a tareas agénticas de largo horizonte.

La relevancia de esta ficha radica en que no se trata de pesos estándar de Hugging Face: los tensores están cuantizados a `bfloat4_b` (atención, DeltaNet y MLP) y `bfloat8_b` (cabeza LM), empaquetados en mosaicos TT-NN de Tensix y distribuidos en carpetas separadas (`bfp4-packed/` y `bfp8-packed/`). El repositorio ocupa 47,9 GB e incluye dos formatos; la variante BFP4 empaquetada ocupa 19,414 GB y la BFP8, 32,770 GB.

El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent, y se distribuye bajo licencia Apache 2.0 heredada del modelo base. Su uso está orientado a despliegue en hardware Tenstorrent mediante `tensix-runner`, no a inferencia convencional en GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (visión-lenguaje) con capas DeltaNet; base Qwen3.8-27B |
| Parámetros totales | 27B (según el nombre del modelo base; recuento no verificado en el repo) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (la versión alojada en Qwen Cloud anuncia 1M por defecto) |
| Tipos de cuantización | Block floating point: `bfloat4_b` (atención, DeltaNet, MLP) y `bfloat8_b` (cabeza LM); resto en BF16 |
| Idiomas soportados | No disponible (los benchmarks de KL usan inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Mosaicos Tensix empaquetados (`tensix_pack.json`, `quant4.json`); desempaquetables a BF16; repo con safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de la familia Qwen3.8, construido sobre la base arquitectónica de Qwen3.5. Incorpora capas DeltaNet (atención lineal recurrente) junto con atención estándar, y es un modelo nativo de visión-lenguaje capaz de procesar imágenes y vídeo. El entrenamiento del modelo base incluye post-entrenamiento con modo de razonamiento activado por defecto, controlable por petición mediante `reasoning_effort` y `preserve_thinking`; no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

La innovación de esta publicación concreta es la cuantización BFP para Tensix: los tensores de atención, DeltaNet y MLP se convierten a `bfloat4_b` o `bfloat8_b` y se empaquetan en mosaicos nativos de TT-NN. La model card reporta la divergencia KL media frente a BF16: 0,02894 para BFP4 (16.240 posiciones de cuatro textos en inglés y coreano) y 0,00074 para BFP8 (4.094 posiciones de WikiText-2 y Wikipedia en coreano), con un límite de 1,5 veces la referencia Q4_K_M. Se requiere `tensix-runner` en el commit `e4361257` o posterior.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activado por defecto, desactivable por petición y con profundidad ajustable mediante `reasoning_effort`.
- Comprensión nativa de imágenes y vídeo (pipeline `image-text-to-text`).
- Programación y trabajo profesional, con mejoras declaradas en tareas agénticas de largo horizonte.
- Planificación autónoma y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Retención de contexto de razonamiento de mensajes históricos mediante `preserve_thinking`.
- Compatibilidad con harnesses y herramientas de desarrollo populares según la model card del modelo base.
- Soporte multilingüe: no disponible como lista explícita; los benchmarks de cuantización cubren inglés y coreano.

## Casos de uso

- Inferencia en NPU Tenstorrent: despliegue de un modelo de 27B en Wormhole o Blackhole usando `tensix-runner` con los mosaicos empaquetados, evitando GPU convencionales; el formato BFP4 reduce el peso a 19,4 GB.
- Asistentes multimodales en edge: análisis de imágenes y vídeo en entornos con hardware Tenstorrent, aprovechando la comprensión visión-lenguaje nativa del modelo base.
- Agentes autónomos de largo horizonte: tareas multi-paso con planificación y consumo de retroalimentación del entorno, con el modo de razonamiento ajustable por petición.
- Evaluación de cuantización: uso de las métricas KL publicadas (0,02894 en BFP4, 0,00074 en BFP8) para decidir el equilibrio entre tamaño y fidelidad antes de desplegar.
- Investigación en formatos block floating point: el repositorio sirve como referencia reproducible para estudiar el impacto de `bfloat4_b`/`bfloat8_b` en un modelo denso de 27B.
- Desempaquetado a BF16 para pipelines estándar: mediante `tensix-bfp-gptq` se obtienen pesos BF16 utilizables en herramientas convencionales cuando no se dispone de NPU Tensix.
- Generación de código y trabajo profesional: el modelo base declara mejoras en programación y tareas profesionales, aplicables a asistentes de desarrollo integrados en el stack del usuario.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, batch 1, decodificación trazada sin MTP, TT-NN 0.83.0):

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) |
|---|---:|---:|---:|---:|---:|
| BFP8 `bfp8-packed/` | 1.303 | 393,0 | 10,9 | 10,8 | 107,4 |

Fidelidad de cuantización frente a BF16:

| Carpeta | Formatos | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| BFP4 `bfp4-packed/` | Atención, DeltaNet y MLP en `bfloat4_b`; LM head en `bfloat8_b`; resto BF16 | 19,414 | 0,02894 |
| BFP8 `bfp8-packed/` | Atención, DeltaNet y MLP en `bfloat8_b`; resto BF16 | 32,770 | 0,00074 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card indica que la decodificación greedy-32 coincide con transformers.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole). No está pensado para GPU NVIDIA/AMD en su formato empaquetado.
- VRAM: no aplica en el sentido convencional; el despliegue requiere memoria de la NPU Tensix. El formato BFP4 empaquetado ocupa 19,414 GB y el BFP8, 32,770 GB.
- GPU recomendadas: no disponibles; el formato nativo no se ejecuta en GPU. Para uso en GPU habría que desempaquetar a BF16 con `tensix-bfp-gptq`, lo que implicaría un tamaño de pesos de 27B en BF16 (no confirmado en la información).
- ¿Cabe en GPU de consumo? No disponible para el formato empaquetado; no es el objetivo del repositorio.
- Opciones de despliegue: `tensix-runner` (commit `e4361257` o posterior) sobre TT-NN 0.83.0; desempaquetado a BF16 con `tensix-bfp-gptq`. El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero no se confirma que los pesos empaquetados lo sean.
- Latencia y throughput: en Blackhole p300c, prefill pp512 de 1.303 tok/s, primer token en 393,0 ms con prompt de 512 tokens, decode tg128 de 10,9 tok/s y 10,8 tok/s a profundidad 4096, con 107,4 W de consumo en decode.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Tensix-BFP4 (este) | 27B denso | No disponible | Mosaicos Tensix BFP4/BFP8 | Apache 2.0 | Hugging Face, 136 descargas |
| Qwen3.8-27B (base) | 27B denso | No disponible (1M en Qwen Cloud) | Safetensors Transformers | Apache 2.0 | Hugging Face |
| Referencia Q4_K_M | No disponible | No disponible | GGUF | No disponible | Usada como límite de KL en la model card |

No se dispone de datos de rendimiento de calidad de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparativa de benchmarks.

## Limitaciones y advertencias

- Los pesos están empaquetados para Tensix; no se cargan directamente en Transformers, vLLM ni llama.cpp sin desempaquetar a BF16.
- Requiere `tensix-runner` en el commit `e4361257` o posterior y TT-NN 0.83.0; versiones anteriores pueden no ser compatibles.
- La cuantización BFP4 introduce una divergencia KL media de 0,02894 frente a BF16, muy superior a la de BFP8 (0,00074); puede degradar tareas sensibles a la precisión.
- Los benchmarks de KL se evaluaron sobre inglés y coreano; no hay datos de fidelidad en otros idiomas, incluido el español.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) para esta cuantización; el rendimiento del modelo base no está verificado en este repositorio.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base; los cambios respecto al original se listan en `NOTICE`.
- Riesgo de alucinación y sesgos: no hay información específica en la documentación proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Model card del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/37561816e66b5b9153b1b64c10968c18c1e6f4a0/README.md
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Cloud (servicio alojado del modelo base): https://www.qwencloud.com/models/qwen3.8-27b
