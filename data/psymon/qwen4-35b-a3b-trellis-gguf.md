# psymon/Qwen4-35B-A3B-Trellis-GGUF

## Resumen

Qwen4-35B-A3B-Trellis-GGUF es una cuantización extrema del modelo Qwen4-35B-A3B, publicada por el usuario psymon. Se trata de una build de 15,55 GB que reduce el checkpoint original de 35.037.607.040 parámetros a un formato GGUF compatible con un runtime personalizado de llama.cpp. El interés técnico principal reside en el uso de un codec trellis de 1,5 bits con codebook aprendido para codificar la tabla de lookup n-gram del modelo, en lugar de la cuantización estándar Q1_0.

El modelo base Qwen4-35B-A3B es una arquitectura MoE (35B totales, 3B activos según la nomenclatura A3B) de Qwen, con 40 capas en la red objetivo de texto. Esta build elimina el bloque draft especulativo del checkpoint Unsloth UD-IQ2_XXS y conserva únicamente la red objetivo de 40 capas, codificando la tabla de lookup desde las filas BF16 originales mediante el codec trellis.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización novedosa (trellis con codebook aprendido) que mejora la KLD frente a Q1_0 estándar en las tres muestras evaluadas; por otro, advierte de que requiere un runtime parcheado específico, lo que limita su portabilidad frente a GGUF convencionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer, 40 capas en la red objetivo de texto |
| Parámetros totales | 35.037.607.040 |
| Parámetros activos | 3B (según nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Trellis 1,5 bits con codebook aprendido (variante incluida); referencia a Q1_0 estándar y trellis 1 bit en la evaluación |
| Idiomas soportados | no disponible (la evaluación cubre inglés, coreano y Python) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tres ficheros: metadata.gguf, body.gguf, ple.gguf) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con 35B parámetros totales y 3B activos, del que esta build conserva la red objetivo de texto de 40 capas. La innovación de esta publicación no está en el entrenamiento (no se aportan datos sobre tokens, composición del dataset ni RLHF/DPO) sino en la codificación de la tabla de lookup n-gram del modelo. Cada fila de 128 valores se codifica con 24 bytes de códigos trellis más una escala de dos bytes, partiendo de las filas BF16 originales.

La build elimina el bloque draft especulativo presente en el checkpoint Unsloth UD-IQ2_XXS, por lo que no incorpora decodificación especulativa en el paquete. El runtime necesario es un llama.cpp parcheado que se distribuye como `runtime-windows-vulkan.zip`; el servidor expone una API compatible con OpenAI en `http://127.0.0.1:8081/v1` con endpoints `/v1/models` y `/v1/chat/completions`. Los tres ficheros de pesos suman 15.549.825.568 bytes y deben usarse conjuntamente.

## Capacidades

- Generación de texto: el pipeline declarado es text-generation.
- Razonamiento y código: la evaluación incluye muestras de Python con KLD, lo que indica capacidad de modelado de código, aunque no se aportan benchmarks funcionales.
- Multilingüe: la evaluación cubre inglés y coreano; el resto de idiomas no está documentado.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Visión y audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware con VRAM limitada: con 15,55 GB de pesos, el modelo puede cargarse en GPUs consumer de gama alta (24 GB) o en configuraciones con memoria unificada, permitiendo servir un MoE de 35B donde un BF16 no cabría.
- Experimentación con cuantización trellis: útil para investigadores que quieran comparar la KLD de trellis 1,5 bits frente a Q1_0 o IQ1_S en sus propios datasets, usando los ficheros `lookup-kld.json` y `codebook-kld.json` como referencia.
- Generación de código en local: la KLD de Python (0,01993 frente a la referencia interna) sugiere un comportamiento razonable en código, adecuado para asistentes de autocompletado en entornos sin conexión.
- Procesamiento de texto en inglés y coreano: los dos idiomas evaluados con KLD más baja que Q1_0 estándar, útil para pipelines de generación en esos idiomas.
- Servicio con API compatible OpenAI: el runtime expone `/v1/chat/completions`, lo que permite integrarlo en clientes existentes sin reescribir la capa de integración.
- Evaluación comparativa de runtimes: al requerir un llama.cpp parcheado, sirve como banco de pruebas para medir el impacto del codec trellis en latencia y calidad frente a GGUF convencionales.

## Benchmarks y rendimiento

La model card reporta KLD (divergencia KL) sobre 1.020 posiciones teacher-forced por dominio, con la referencia interna de la propia build:

| Codec de lookup | Total GB | KLD inglés | KLD coreano | KLD Python |
|---|---:|---:|---:|---:|
| Q1_0 estándar | 14,27 | 0,09506 | 0,38101 | 0,02202 |
| Trellis 1 bit | 14,27 | 0,07970 | 0,32529 | 0,02094 |
| Trellis 1,5 bits, codebook aprendido | 15,55 | 0,05195 | 0,17721 | 0,01993 |
| Trellis 1,5 bits, codebook gaussiano fijo | 15,55 | 0,04618 | 0,19520 | 0,01630 |

Comparación contra el checkpoint BF16 completo (3.060 posiciones):

| Fichero | Pesos (GB) | KLD inglés | KLD coreano | KLD Python |
|---|---:|---:|---:|---:|
| Q1_0 estándar | 14,27 | 0,31960 | 0,69633 | 0,06647 |
| Trellis 1 bit | 14,27 | 0,30141 | 0,63476 | 0,06339 |
| Trellis 1,5 bits, codebook aprendido | 15,55 | 0,27164 | 0,50007 | 0,06630 |
| Trellis 1,5 bits, codebook gaussiano fijo | 15,55 | 0,27256 | 0,51097 | 0,06114 |
| Unsloth UD-IQ1_S | 21,27 | 0,37741 | 0,57585 | 0,08246 |
| Unsloth UD-IQ2_XXS | 23,40 | 0,23769 | 0,37208 | 0,05424 |

La variante de 15,55 GB con codebook aprendido es un 26,9% más pequeña que UD-IQ1_S y presenta menor KLD en las tres muestras. UD-IQ2_XXS obtiene la KLD más baja de la tabla. No se reportan resultados de MMLU, HumanEval, GSM8K ni otros benchmarks funcionales.

## Requisitos de hardware

- VRAM estimada: 15,55 GB de pesos, más overhead del runtime y del contexto; se recomienda al menos 18-20 GB de VRAM para inferencia cómoda.
- GPU recomendadas: no especificadas en la información disponible; el runtime distribuido es Vulkan para Windows, por lo que funciona con GPUs compatibles con Vulkan (AMD, Intel, NVIDIA).
- GPU consumer: cabe en tarjetas de 24 GB (RTX 3090, RTX 4090) y probablemente en 16 GB con contexto reducido, aunque no se confirma.
- Opciones de despliegue: exclusivamente el runtime parcheado `runtime-windows-vulkan.zip` incluido; no es compatible con llama.cpp estándar, Ollama, vLLM ni TGI según la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Tamaño |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Trellis-GGUF (esta build) | 35B (3B activos) | no disponible | apache-2.0 | GGUF + runtime parcheado | 15,55 GB |
| Unsloth UD-IQ1_S (Qwen4-35B-A3B) | 35B (3B activos) | no disponible | apache-2.0 | GGUF estándar | 21,27 GB |
| Unsloth UD-IQ2_XXS (Qwen4-35B-A3B) | 35B (3B activos) | no disponible | apache-2.0 | GGUF estándar | 23,40 GB |
| Qwen4-35B-A3B BF16 (referencia) | 35B (3B activos) | no disponible | apache-2.0 | safetensors/GGUF | ~70 GB (estimado) |

La ventaja de esta build es el tamaño reducido con KLD competitiva frente a UD-IQ1_S; la desventaja es la dependencia de un runtime no estándar.

## Limitaciones y advertencias

- Requiere un runtime parcheado específico (`runtime-windows-vulkan.zip`); no funciona con llama.cpp estándar ni con herramientas convencionales de GGUF.
- Solo se distribuye runtime para Windows con Vulkan; no hay build para Linux, macOS ni CUDA documentada.
- La cuantización a 1,5 bits introduce degradación medible: la KLD frente a BF16 es de 0,27164 en inglés y 0,50007 en coreano, muy superior a la de UD-IQ2_XXS (0,23769 y 0,37208).
- El coreano es el idioma con mayor degradación relativa; no hay datos de otros idiomas.
- No se reportan benchmarks funcionales (MMLU, HumanEval, GSM8K), solo KLD, por lo que el rendimiento real en tareas downstream es incierto.
- Riesgo de alucinación: no cuantificado en la información disponible; la cuantización agresiva tiende a aumentarlo.
- Sesgos: no documentados.
- Licencia apache-2.0 permite uso comercial, pero el runtime parcheado y los ficheros de pesos deben verificarse por separado (el runtime no declara licencia en la información disponible).
- Creado el 2026-12-07 con 0 descargas y 0 likes: sin validación comunitaria.
- Los datos de KLD provienen del propio autor, sin replicación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/psymon/Qwen4-35B-A3B-Trellis-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Conversión BF16 GGUF fijada: https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF/tree/beca70cfdea28322e3ed11e224848936fb0ccfc6
- Cuantizaciones Unsloth fijadas: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c
- Datos de comparación de lookup: `lookup-kld.json` (en el repo)
- Datos de comparación de codebook: `codebook-kld.json` (en el repo)
- Datos de evaluación: `reference-kld.json` (en el repo)
- Aviso de revisiones upstream: `NOTICE` (en el repo)
- Manifiesto de ficheros y hashes: `manifest.json` (en el repo)
