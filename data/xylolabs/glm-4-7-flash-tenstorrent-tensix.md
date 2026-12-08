# Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix

## Resumen

GLM-4.7-Flash-Tenstorrent-Tensix es una cuantización del modelo zai-org/GLM-4.7-Flash (familia GLM-4.5/4.7 de Zhipu AI) realizada por Xylolabs para su ejecución sobre aceleradores NPU Tenstorrent Tensix. El modelo base es un transformer de tipo MoE (Mixture of Experts) con arquitectura GLM-4-MoE-lite, e incluye 47 capas de decodificador con atención MLA (Multi-head Latent Attention). Esta variante no modifica la topología del modelo original: solo reempaqueta los pesos en formatos de bloque de coma flotante (block-floating-point, BFP) compatibles con el stack tt-metal/ttnn/tt-forge de Tenstorrent.

El problema que resuelve es la falta de pesos optimizados para hardware Tenstorrent: los formatos bfloat4_b y bfloat8_b de Tensix no son directamente compatibles con los safetensors estándar de Hugging Face, por lo que Xylolabs aplica una cuantización GPTQ con formato BFP y publica scripts de empaquetado (`pack_tensix.py`) y verificación (`verify_grid.py`). El resultado es un checkpoint de 17,76 GB empaquetado (frente a los 62,5 GB del repositorio completo) con una divergencia media de KL de 0,093059 respecto a BF16 sobre 16 288 posiciones de texto en inglés y coreano.

Es relevante ahora porque permite desplegar un modelo de razonamiento y código de la familia GLM en NPUs Tenstorrent, una alternativa de hardware a GPU que gana tracción en inferencia de bajo consumo. La licencia MIT del modelo base facilita su uso comercial, aunque la ficha debe leerse junto con las limitaciones del ecosistema Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GLM-4-MoE-lite) con atención MLA, 47 capas de decodificador |
| Parametros totales | no disponible (el modelo base GLM-4.7-Flash no publica el recuento en la información proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en MLA, MLP densa, MLP enrutada y compartida; resto en bf16/float32; también disponible bfloat8_b (bfp8) según el script de empaquetado |
| Idiomas soportados | en, zh (coreano usado solo en el conjunto de evaluación KL) |
| Licencia | MIT (modelo base y pesos); scripts `pack_tensix.py` y `verify_grid.py` bajo Apache-2.0 |
| Formato de pesos | safetensors con tensores cuantizados BFP4/BFP8 para Tensix; índice `model.safetensors.index.json` y `quant4.json` |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash emplea una arquitectura MoE con atención MLA (Multi-head Latent Attention), una variante de atención con compresión latente de claves y valores que reduce el coste de memoria del KV cache. La información disponible confirma 47 capas de decodificador y la presencia de proyecciones `q_b_proj` y `kv_a_proj_with_mqa` en cada capa, típicas de MLA. No se detallan en la información proporcionada el número total de parámetros, el número de expertos, la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO.

La innovación técnica de esta variante es la cuantización a formato block-floating-point (BFP) propia de Tensix: cada bloque de valores comparte un exponente y los mantiene en bfloat4_b, lo que reduce el peso a 17,76 GB empaquetados con una KL media de 0,093059 frente a BF16. El empaquetado exige un reordenamiento previo de las proyecciones MLA: en `q_b_proj` se conservan las primeras 192 filas de cada cabeza y se reordenan las últimas 64 en filas pares seguidas de impares; en `kv_a_proj_with_mqa` se conservan las primeras 512 filas y se aplica la misma permutación par/impar a las últimas 64. Este reordenamiento debe respetarse para que la inferencia sea numéricamente equivalente.

## Capacidades

- Generación de texto en inglés y chino, con soporte de plantilla de chat (`apply_chat_template`).
- Razonamiento de varios pasos y resolución de problemas, heredado del modelo base GLM-4.7-Flash.
- Generación de código y tareas de ingeniería de software, según la familia GLM-4.5/4.7 (citada como "Agentic, Reasoning, and Coding").
- Ejecución sobre NPU Tenstorrent Tensix mediante ttnn, con tensores en `TILE_LAYOUT` y `DRAM_MEMORY_CONFIG`.
- Compatibilidad con Transformers 5.22.2 o superior para el decoder en modo referencia (bfloat16).
- Soporte de cuantización mixta: capas MLA y MLP en BFP4, resto en bf16/float32.
- No se documenta en la información disponible soporte de tool calling, visión, audio ni modo thinking explícito para esta variante.

## Casos de uso

- Despliegue en clústeres Tenstorrent: el checkpoint BFP4 permite ejecutar GLM-4.7-Flash en NPUs Tensix sin reconvertir pesos manualmente, usando `ttnn.as_tensor` con `bfloat4_b` y el layout de tiles.
- Inferencia de bajo consumo en borde: al reducir el peso a 17,76 GB empaquetados, el modelo cabe en configuraciones de memoria más ajustadas que la versión BF16, lo que facilita despliegues en servidores con NPU dedicada.
- Generación de código asistida: el modelo base está orientado a tareas de codificación y razonamiento agéntico, por lo que puede integrarse en pipelines de revisión o generación de parches sobre el stack Tensix.
- Servicio de chat multilingüe inglés-chino: la plantilla de chat y el soporte de ambos idiomas permiten atender conversaciones en esos mercados sin modelo adicional.
- Evaluación de cuantización: el script `verify_grid.py` y el round-trip con `--device` permiten validar la equivalencia numérica de los pesos empaquetados antes de producción.
- Investigación en formatos BFP: sirve como referencia para estudiar el impacto de bfloat4_b en la calidad (KL 0,093059) frente a BF16 en modelos MoE con MLA.
- Prototipado en tt-forge: el checkpoint puede cargarse en el stack tt-forge para experimentar con grafos compilados sobre Tensix.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado (BFP4) | 17,764 GB |
| KL media vs BF16 | 0,093059 |
| Posiciones evaluadas | 16 288 (WikiText-2 test y Wikipedia en coreano, texto plano y plantilla de chat) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. El único dato de calidad es la divergencia KL frente a BF16.

## Requisitos de hardware

- NPU Tenstorrent Tensix con soporte de `ttnn.bfloat4_b` y `ttnn.bfloat8_b`; el script de ejemplo abre el dispositivo con `ttnn.open_device(device_id=0)`.
- Memoria DRAM del dispositivo suficiente para 17,76 GB de pesos empaquetados más activaciones; no se especifica el mínimo exacto en la información disponible.
- Para el modo referencia en Transformers se requiere una GPU con memoria suficiente para bf16 (el repositorio completo ocupa 62,5 GB), lo que excluye GPUs de consumo de 24 GB en esa configuración.
- Despliegue en Tensix mediante `pack_tensix.py` y `verify_grid.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Tenstorrent-Tensix (esta ficha) | no disponible | no disponible | MIT | BFP4 safetensors para Tensix | Hugging Face, 200 descargas |
| zai-org/GLM-4.7-Flash (base) | no disponible | no disponible | MIT | safetensors BF16 | Hugging Face |
| Otras cuantizaciones GLM-4.7-Flash | no disponible | no disponible | MIT | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks comparativos con modelos de la misma categoría; la comparación se limita al modelo base y a la variante cuantizada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia media de KL de 0,093059 frente a BF16; en tareas sensibles a precisión (matemáticas, código) puede degradar la calidad respecto al modelo original.
- El checkpoint está pensado para Tensix: cargarlo en GPU requiere el modo referencia en bf16 y Transformers 5.22.2 o superior, y no aprovecha el formato BFP4.
- El reordenamiento obligatorio de `q_b_proj` y `kv_a_proj_with_mqa` (primeras 192/512 filas más permutación par/impar en las últimas 64) debe respetarse; una implementación incorrecta produce resultados numéricamente erróneos sin error explícito.
- Idiomas documentados limitados a inglés y chino; el coreano solo aparece en el conjunto de evaluación KL, no como idioma soportado oficialmente.
- No se documentan mitigaciones de sesgo ni tasas de alucinación para esta variante.
- La licencia MIT del modelo base permite uso comercial, pero los scripts de empaquetado son Apache-2.0 y el archivo `NOTICE` identifica la revisión de origen y los cambios; conviene revisarlo antes de redistribuir.
- El repositorio incluye 62,5 GB en total, aunque los pesos empaquetados útiles son 17,76 GB; la descarga selectiva con `--include "bfp4/*"` evita transferir el resto.
- No se documenta soporte de tool calling, agentes o modo thinking en esta variante, aunque el modelo base esté orientado a ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Paper citado (arXiv:2508.06471): https://arxiv.org/abs/2508.06471
- Licencia: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix/blob/main/LICENSE
