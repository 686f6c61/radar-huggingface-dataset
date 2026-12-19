# Xylolabs/Muse-Glimmer-1.5-30B-Tenstorrent-Tensix

## Resumen

Muse-Glimmer-1.5-30B-Tenstorrent-Tensix es una exportación cuantizada del modelo multimodal image-text-to-text meta-models/Muse-Glimmer-1.5-30B, publicada por Xylolabs para ejecutarse en NPUs Tenstorrent Tensix (Blackhole y Wormhole). El modelo conserva el pipeline image-text-to-text del original (visión y texto) y empaqueta los pesos en formatos de bloque flotante propietarios del stack tt-metal/ttnn: bfloat4_b y bfloat8_b.

La relevancia de esta ficha es de nicho: no es un modelo nuevo, sino un artefacto de despliegue optimizado para hardware alternativo a GPU. El repositorio ocupa 66,5 GB e incluye tres variantes empaquetadas (bfp4, bfp4-mlp y bfp8) con distintos compromisos entre tamaño y fidelidad respecto al BF16 original, medidas mediante KL y top-1 sobre WikiText-2 y Wikipedia en coreano. El encoder de visión, embeddings, normalizaciones y LM head se mantienen en BF16.

La licencia es Apache 2.0, heredada del modelo base, con política de uso adicional. No se han publicado datos de arquitectura, parámetros, contexto ni idiomas del modelo base en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; el export conserva encoder de visión, embeddings, norms y LM head en BF16) |
| Parametros totales | no disponible (el nombre del base indica 30B, sin confirmación en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block floating point: bfloat4_b y bfloat8_b (empaquetado por tiles); resto de pesos en BF16 |
| Idiomas soportados | no disponible (las métricas del export cubren inglés y coreano) |
| Licencia | apache-2.0 (con USAGE_POLICY.md del modelo base) |
| Formato de pesos | safetensors empaquetado por tiles (carpetas bfp4-packed, bfp4-mlp-packed, bfp8-packed); convertible a rejilla BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base (tipo de transformer, número de capas, cabezas, datos de entrenamiento, tokens, RLHF/DPO ni innovaciones como decodificación especulativa). Lo único documentado es el proceso de cuantización del export: se aplica block floating point (bfloat4_b y bfloat8_b) a las matrices de atención y MLP, manteniendo en BF16 el encoder de visión, los embeddings, las normalizaciones y el LM head. Los pesos se empaquetan en formato de tiles para su carga directa en el stack tt-metal/ttnn de Tenstorrent.

Las métricas de fidelidad del export se midieron sobre 15.112 posiciones de WikiText-2 test y Wikipedia en coreano, en modo plano y con plantilla de chat. La variante bfp4-packed obtiene KL medio de 0,09073 y top-1 del 89,82 %; bfp4-mlp-packed, KL de 0,07303 y top-1 del 91,07 %; y bfp8-packed, KL de 0,00464 y top-1 del 98,60 %.

## Capacidades

- Generación de texto e inferencia multimodal image-text-to-text (el pipeline declarado es image-text-to-text y el export incluye pesos del encoder de visión en BF16).
- Razonamiento, código y matemáticas: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; las métricas del export cubren inglés y coreano.
- Capacidades especiales (modo de razonamiento con etiquetas think, audio, etc.): no disponible.
- Ejecución en NPUs Tenstorrent Blackhole (TP2 o TP4) y Wormhole mediante tensix-runner.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el export está pensado para ejecutar el modelo base en NPUs Blackhole o Wormhole con tensix-runner, evitando GPU NVIDIA/AMD; es el caso de uso principal y el único documentado explícitamente por el autor.
- Evaluación de hardware alternativo: permite medir throughput y latencia de un modelo multimodal de gran tamaño en NPUs Tensix con las tres variantes de cuantización y comparar fidelidad (KL, top-1) frente a BF16.
- Inferencia multimodal en entornos con restricciones de memoria: la variante bfp4-packed reduce el peso empaquetado a 23,409 GB frente a los 35,991 GB de bfp8-packed, facilitando el ajuste en configuraciones de 2 o 4 chips.
- Prototipado de pipelines imagen-texto: al mantener el encoder de visión en BF16, el export conserva la capacidad de procesar entradas de imagen junto con texto según el pipeline declarado.
- Investigación en cuantización block floating point: los datos de KL y top-1 por variante permiten estudiar el impacto de bfloat4_b frente a bfloat8_b en atención y MLP.
- Conversión y reempaquetado: la herramienta tensix-bfp-gptq permite desempaquetar a una rejilla BF16 en safetensors, útil para inspección, validación o reutilización fuera de Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente al BF16 original:

| Variante | Formatos | Tamano empaquetado (GB) | KL medio a BF16 | Top-1 (%) |
|---|---|---:|---:|---:|
| bfp4-packed | Atención y MLP bfloat4_b; resto BF16 | 23,409 | 0,09073 | 89,82 |
| bfp4-mlp-packed | MLP bfloat4_b, atención bfloat8_b; resto BF16 | 25,624 | 0,07303 | 91,07 |
| bfp8-packed | Atención y MLP bfloat8_b; resto BF16 | 35,991 | 0,00464 | 98,60 |

Las métricas cubren 15.112 posiciones de WikiText-2 test y Wikipedia en coreano, en modo plano y con plantilla de chat. El repositorio remite a BENCHMARKS.md para métricas por split, comprobaciones de respuestas y paridad en dispositivo Blackhole.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo se ejecuta en NPUs Tenstorrent Tensix (Blackhole, Wormhole), no en GPU. El tamaño empaquetado por variante es de 23,409 GB (bfp4), 25,624 GB (bfp4-mlp) y 35,991 GB (bfp8); el repositorio completo ocupa 66,5 GB.
- GPU recomendadas: no disponible; el export está dirigido a NPUs Tenstorrent. No se documenta soporte en GPU.
- Cabe en GPU de consumo: no disponible; no se documenta ejecución en GPU.
- Opciones de despliegue: tensix-runner (commit 06c98a6 o posterior) sobre Blackhole con 2 chips (TP2) o 4 chips (TP4); descarga con hf download; desempaquetado a BF16 con tensix-bfp-gptq. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Tenstorrent-Tensix (este export) | no disponible (nombre del base: 30B) | no disponible | KL 0,00464–0,09073 y top-1 89,82–98,60 % frente a BF16 (métricas internas) | apache-2.0 | Hugging Face, solo para NPUs Tenstorrent |
| meta-models/Muse-Glimmer-1.5-30B (base) | no disponible | no disponible | referencia BF16 | apache-2.0 | Hugging Face |
| Otras variantes cuantizadas del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware propietario: el export solo está documentado para NPUs Tenstorrent Blackhole y Wormhole con tensix-runner y kernels específicos (tensix-kernels); no hay instrucciones para GPU.
- Pérdida de fidelidad en cuantización de 4 bits: bfp4-packed registra KL medio de 0,09073 y top-1 del 89,82 %, lo que implica degradación apreciable frente a BF16; bfp8-packed es la opción más fiel (KL 0,00464, top-1 98,60 %) a costa de mayor tamaño.
- Repositorio de 66,5 GB: la descarga completa incluye las tres variantes; la documentación recomienda descargar solo la carpeta deseada con --include.
- Idiomas: no se documentan los idiomas soportados por el modelo base; las métricas del export solo cubren inglés y coreano.
- Sesgos y alucinación: no disponible en la información proporcionada; al ser un export cuantizado, los sesgos y riesgos del modelo base se heredan sin cambios documentados.
- Licencia: Apache 2.0 con política de uso adicional (USAGE_POLICY.md) heredada del modelo base; conviene revisar sus restricciones antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Sin datos de benchmarks estándar ni de contexto: no es posible evaluar el rendimiento en tareas de razonamiento, código o matemáticas con la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Métricas detalladas: BENCHMARKS.md (en el repositorio de Hugging Face)
- Política de uso y avisos: USAGE_POLICY.md y NOTICE (en el repositorio de Hugging Face)
