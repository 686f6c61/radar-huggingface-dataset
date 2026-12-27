# Xylolabs/gemma-4-E4B-Mobilint-ARIES

## Resumen

`Xylolabs/gemma-4-E4B-Mobilint-ARIES` es un paquete cuantizado en formato `.mxqpack` del modelo `google/gemma-4-E4B`, empaquetado por Xylolabs para ejecutarse sobre la NPU Mobilint ARIES (MLA100). No es un modelo nuevo: es una conversión del decodificador de texto del base model de Google (commit `11b8250ef5`) a un formato propietario optimizado para el compilador `aries-open-compiler` (v0.1.1) y el runtime `aries-open-runtime` (v0.1.5 o superior).

El modelo resuelve un problema concreto de despliegue: permitir inferencia local de un LLM de 4B en hardware de bajo consumo (NPU PCIe 4.0 x8) sin GPU dedicada. La cuantización W8A16 (activaciones en 16 bits, pesos en 8 bits, esquema Global8) reduce el tamaño del bundle a 8,28 GB y ocupa 4,39 GiB de DRAM en la NPU, con 11,37 tok/s de throughput en decodificación greedy y 2.080 ms de TTFT con prefilling de 512 tokens.

Es relevante ahora porque el ecosistema de NPUs para inferencia de LLMs está creciendo y este tipo de conversiones (formato propietario + runtime específico) son la vía práctica de acceso a modelos de base de Google en esas aceleradoras. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decodificador de texto; arquitectura exacta no disponible en la documentacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (Global8); pesos 8 bits, activaciones 16 bits |
| Idiomas soportados | en, ko, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (formato propietario para NPU Mobilint ARIES MLA100) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna ni los datos de entrenamiento de `google/gemma-4-E4B`; esta ficha se limita a lo documentado en la model card del paquete. Lo que sí queda documentado es el proceso de conversión: el decodificador de texto del base model se tranquiliza con `aries-open-compiler` a esquema W8A16/Global8 y se empaqueta como `.mxqpack` para el runtime `aries-open-runtime`.

La cuantización fue validada frente a FP32 con un conjunto de evaluación de 256 tokens de WikiText-2 y prompts en inglés y coreano: KL de 0,0103 con 95,3% de top-1 (WikiText) y KL de 0,0200 con 96,1% de top-1 (chat). Sobre un subconjunto cero-shot de 1.000 preguntas de MMLU ejecutado en la NPU, el modelo cuantizado obtiene 66,5% frente al 66,6% del BF16, un diferencial de 0,1 puntos.

## Capacidades

- Generación de texto en inglés, coreano y otros idiomas contemplados en el base model.
- Es el decodificador de texto únicamente; las ramas de visión u otras modalidades del base model no forman parte de este paquete.
- Razonamiento y comprensión general (evaluados parcialmente vía MMLU cero-shot, 66,5%).
- Inferencia local sin GPU dedicada sobre NPU MLA100.
- Capacidad conversacional multi-turno (validada con prompts de chat en inglés y coreano).
- No se documenta soporte de tool calling, function calling ni agentes en la información disponible.

## Casos de uso

- Despliegue en bordes y equipos de escritorio: ejecución de generación de texto en una máquina con CPU Ryzen y NPU MLA100, sin GPU NVIDIA, aprovechando los 4,39 GiB de DRAM NPU del bundle para servicios de asistente local.
- Procesamiento multi-idioma inglés/coreano: el modelo está validado con prompts en ambos idiomas, adecuado para interfaces bilingües en entornos con hardware ARIES.
- Prototipado de aplicaciones de chat: la latencia de 2.080 ms de TTFT a 512 tokens y 11,37 tok/s de decode define un techo de rendimiento útil para asistentes de voz o respuesta en tiempo real moderada.
- Inferencia de bajo consumo en laboratorio: como referencia cuantizada para medir la divergencia respecto al BF16 (KL 0,0103–0,0200) en flujos de validación de compiladores y runtimes NPU.
- Base para fine-tuning o destilación downstream: partiendo del base model Gemma-4-E4B en formato compatible con el runtime, sin perjuicio de que la re-cuantización requiera del compilador ARIES.
- Generación de texto por lotes en pipelines de datos sensibles que deban quedarse en local, con la advertencia de que la licencia Apache 2.0 sí permite uso comercial.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
| --- | ---: | --- |
| MMLU (cero-shot, 1.000 preguntas, NPU) | 66,5% | BF16: 66,6% |
| WikiText-2 KL vs FP32 | 0,0103 | 95,3% top-1 |
| Chat KL vs FP32 | 0,0200 | 96,1% top-1 |
| Throughput decode greedy | 11,37 tok/s | MLA100 PCIe 4.0 x8 |
| TTFT @ 512 tokens | 2.080 ms | MLA100 PCIe 4.0 x8 |

Entorno de medida en hardware vivo: PCIe 4.0 x8, firmware `1.2.8`, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, Global8 de 8 núcleos con prefill por batches `M=64`.

## Requisitos de hardware

- NPU Mobilint ARIES MLA100 (PCIe 4.0 x8), obligatoria para este formato `.mxqpack`.
- Memoria: 4,39 GiB de DRAM en la NPU; el bundle en disco ocupa 8,28 GB (repo de 8,3 GB).
- Runtime: `aries-open-runtime` v0.1.5 o superior; driver `aries-open-driver` v0.1.0 (fuente de 2026-12-15); compilador `aries-open-compiler` v0.1.1.
- No cabe en GPU de consumo: el formato no es compatible con CUDA/ROCm, vLLM, llama.cpp ni Ollama. Solo se ejecuta mediante `aries-rt` y el runtime ARIES.
- CPU/RAM de host de referencia: Ryzen 5 9600X con 64 GB DDR5 bajo Ubuntu 26.04.1 LTS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-Mobilint-ARIES | no disponible (E4B) | no disponible | MMLU 66,5%; 11,37 tok/s (MLA100) | Apache 2.0 | Hugging Face (repo de 8,3 GB) |
| google/gemma-4-E4B (BF16) | no disponible (E4B) | no disponible | MMLU 66,6% (referencia) | no disponible en la informacion | Hugging Face |
| Otras conversiones .mxqpack para MLA100 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos detallados de alternativas en la información proporcionada, salvo la referencia del propio base model BF16 con MMLU 66,6%.

## Limitaciones y advertencias

- Es únicamente el decodificador de texto del base model, sin las capacidades multimodales de Gemma-4-E4B.
- El formato `.mxqpack` es propietario y dependiente de la NPU MLA100 y del stack ARIES; no es portable a GPU ni a otros aceleradores.
- La licencia Apache 2.0 permite uso comercial, siempre que se respeten las condiciones del modelo base y la atribución del empaquetado (`NOTICE`).
- El throughput de 11,37 tok/s es bajo para aplicaciones interactivas exigentes; adecuado para prototipos y asistencia local.
- Riesgo de alucinación: al ser un base model (no instruct), no está alineado para conversación segura ni tiene guardarraíles; el chat evaluado se hizo sobre prompts, no sobre un modelo instruido.
- Proyecto comunitario independiente: no cuenta con respaldo de Mobilint, Inc.; las marcas ARIES y Mobilint pertenecen a ese fabricante.
- No se documentan sesgos conocidos ni cobertura idiomática más allá de en, ko y multilingual.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta; el soporte esperado de la comunidad es bajo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-E4B/tree/11b8250ef59eb3ebc5dae7b21144d7b84f2c06dd
- Benchmarks: BENCHMARKS.md en el repositorio del modelo
- Manifiesto: MANIFEST en el repositorio del modelo
- Repositorio de benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del compilador: https://github.com/XylolabsInc/tensix-bfp-gptq
