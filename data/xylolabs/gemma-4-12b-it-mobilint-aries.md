# Xylolabs/gemma-4-12B-it-Mobilint-ARIES

## Resumen

Gemma-4-12B-it-Mobilint-ARIES es un paquete de pesos cuantizados y compilados del modelo multimodal google/gemma-4-12B-it, empaquetado por Xylolabs Inc. en formato `.mxqpack` para su ejecución sobre la NPU Mobilint ARIES (MLA100). No es un modelo nuevo ni un reentrenamiento: es una conversión específica de hardware que incluye decodificadores de texto cuantizados en varias precisiones (W6A16 con Hadamard+GPTQ, W8A16 y W4A16 mixta) más un sidecar multimodal unificado para visión y audio.

El paquete resuelve la brecha existente entre un modelo abierto de 12 000 millones de parámetros y su despliegue real en aceleradores NPU con restricciones estrictas de memoria DRAM y formatos propietarios de runtime. Según los datos publicados, la variante W8A16 alcanza un 71,10 % en MMLU-1000 frente al 70,90 % del modelo base en BF16, con una pérdida medida de tan solo 0,0662 de KL en WikiText-2 (256 tokens) y 0,0319 en chat.

Su relevancia es doble: por un lado, demuestra que la cuantización W6/W8 en NPU puede preservar con una fidelidad notable las capacidades del modelo original; por otro, introduce un régimen de licencia propietaria (Xylolabs Proprietary License 1.0) sobre los artefactos compilados, distinto de la Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de google/gemma-4-12B-it, transformer multimodal con decodificadores de texto y torre de visión/audio) |
| Parametros totales | no disponible (nombre comercial: 12B; repo: 105,4 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W6A16 Hadamard+GPTQ (Global8), W8A16 (Global8), W4A16 mixta (Global8), W8A8 (4-core), sidecar multimodal W8A16 |
| Idiomas soportados | en, ko, multilingual |
| Licencia | Xylolabs Proprietary License 1.0 (modelo base: Apache 2.0) |
| Formato de pesos | `.mxqpack` (bundle propietario para runtime `mblt-open-runtime` >= v0.7.1 y `aries-open-driver` >= v0.2.0) |
| Pipeline | image-text-to-text |
| Runtime | mobilint (`aries-rt`) |
| Hardware objetivo | NPU Mobilint ARIES (MLA100), PCIe 4.0 x8, firmware 1.2.8+ |
| Tamano del repo | 105,4 GB |
| Fecha de creacion | 2026-12-17 |
| Ultima actualizacion | 2026-12-30 |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-4-12B-it (commit `43c9d014b2`), de arquitectura multimodal con pipeline image-text-to-text: un stack de decodificadores de texto más un módulo sidecar unificado que integra visión y audio. No se detallan en la información disponible el número de capas, dimensiones ocultas, mecanismo de atención ni los datos exactos de entrenamiento (tokens, composición del dataset, uso de RLHF/DPO) del modelo base.

Lo relevante desde el punto de vista técnico es la metodología de compilación aplicada por Xylolabs: los decodificadores se empaquetan en bloques `Global8` que aprovechan 8 núcleos de la NPU MLA100 con prefill batcheado (`M=64` en la variante W6, `M=128` en W8/W4). Las precisiones combinadas incluyen W6A16 con transformada de Hadamard más GPTQ, W8A16 y W4A16 mixta (con algunas capas a 8 bits), seleccionadas optimizando el compromiso entre memoria DRAM de la NPU y divergencia KL frente al modelo en FP32. El sidecar multimodal se distribuye en un único archivo de 53,2 MB que documenta una coincidencia de IDs y top-5 exacta (0 ULP) frente a la referencia para 64 tokens visuales y 96 tokens de audio. El changelog del 2026-12-29 indica una sustitución del archivo de 6 bits con mejora de KL (0,111 frente a 0,177) en 1 024 tokens de WikiText-2.

## Capacidades

- Generación de texto en inglés, coreano y otros idiomas (tag `multilingual`).
- Comprensión de imágenes en formato PPM (pipeline `image-text-to-text` con `--image` y `--max-soft-tokens 64`).
- Procesamiento de audio mediante el sidecar unificado (96 tokens de audio según los tests de paridad).
- Modo conversacional (`--chat`) con plantilla de chat para instrucciones.
- Respuesta a preguntas (QA) y generación de texto con decodificación greedy.
- Cuantización adaptada a inferencia en NPU con precisión y memoria acotadas.
- No se documenta soporte explícito de tool calling, agentes, razonamiento en cadena ni modo thinking en la información disponible.

## Casos de uso

- Asistente conversacional en edge con NPU: el modelo puede ejecutar chat multi-turno localmente sobre una MLA100 consumiendo entre 23 y 25 W de potencia, lo que lo hace adecuado para aplicaciones donde no se quiere un servidor GPU dedicado.
- Análisis de imágenes de bajo coste energético: el sidecar de visión (53,2 MB) permite procesar fotografías en formato PPM con 64 tokens visuales, útil para pipelines de inspección o accesibilidad en dispositivos embebidos.
- Transcripción y comprensión de audio en el dispositivo: el sidecar incluye 96 tokens de audio con paridad exacta frente a la referencia, apto para interfaces de voz en hardware con presupuesto térmico limitado.
- Prototipado de investigación en cuantización de NPU: los distintos archivos W6, W8, W4 y W8A8 permiten medir el impacto de la precisión en KL y MMLU sin recompilar el modelo base.
- Aplicaciones multilingües inglés-coreano en entornos cerrados: la etiqueta `multilingual` y el soporte coreano hacen viable la generación de contenido localizado en dispositivos con NPU.
- Despliegue con requisitos regulatorios de localidad de datos: al ejecutarse en NPU local con runtime propio, puede correr en entornos sin conexión donde no se permite enviar prompts a la nube.
- Benchmarking de eficiencia energética: los datos de 3,85 a 5,13 J/token permiten usar el modelo como referencia para comparar otras NPU en términos de joules por token.

## Benchmarks y rendimiento

| Archivo | Precision | Tamano | DRAM NPU | Wiki KL | Chat KL | MMLU | Velocidad | TTFT | Potencia | Eficiencia |
|---|---|---|---|---|---|---|---|---|---|---|
| `gemma4_12b_it_w6a16o16_had_gptq_global8.mxqpack` | W6A16 Had+GPTQ (G8) | 10,10 GB | 8,42 GiB | 0,0962 (90,2 %) | 0,1206 (91,0 %) | 8/8 QA | 5,98 tok/s | 2,22 s @128 | 23,1 W | 3,85 J/tok |
| `gemma4_12b_w8a16o16_global8.mxqpack` | W8A16 (G8) | 13,07 GB | 11,18 GiB | 0,0662 | 0,0319 | 71,10 % | 4,89 tok/s | 4,74 s @512 | 25,1 W | 5,13 J/tok |
| `w4a16/gemma4_12b_w4a16o16_mixedw8_global8.mxqpack` | W4A16 mixta (G8) | 11,42 GB | 9,65 GiB | 0,2272 | 0,1889 | 68,40 % | 5,63 tok/s | 4,69 s @512 | 25,2 W | 4,48 J/tok |
| `w8a8/gemma4_12b_w8a8_4core.mxqpack` | W8A8 (4-core) | 13,01 GB | 11,15 GiB | 0,5007 | no disponible | top-1 79,64 % | 4,44 tok/s | no disponible | no disponible | no disponible |
| `gemma4_12b_it_vision_global8_m64.mxqpack` | W8A16 MM (G8) | 53,2 MB | sidecar | 0-ULP exact | 0-ULP exact | no disponible | 6,19 tok/s emparejado | no disponible | 24,9 W (audio) | no disponible |

Referencia del modelo base en BF16: MMLU-1000 = 70,90 %. La variante W8A16 iguala y supera ligeramente a la referencia en MMLU (71,10 %), mientras W4A16 cae a 68,40 %. La medición de velocidad corresponde a decodificación greedy sobre MLA100 PCIe 4.0 x8 (W6 medido sobre USB4).

## Requisitos de hardware

- NPU objetivo: Mobilint ARIES (MLA100), interfaz PCIe 4.0 x8, firmware mínimo 1.2.8 (1.2.9 para la variante W6 en dock USB4).
- Runtime obligatorio: `mblt-open-runtime` v0.7.1 o superior y `aries-open-driver` v0.2.0 o superior.
- Memoria DRAM en la NPU: entre 8,42 GiB (W6) y 11,18 GiB (W8A16); la variante W8A8 requiere 11,15 GiB.
- Tamaño de repositorio completo: 105,4 GB (incluye todos los bundles); descargar solo los archivos necesarios reduce drásticamente el almacenamiento local.
- No se documenta ejecución en GPU consumer (RTX 4090, etc.) ni despliegue con vLLM, llama.cpp u Ollama: los `.mxqpack` son específicos del runtime de Mobilint.
- Despliegue CLI: `aries-rt pack-llm` y ejecución con `--chat`, `--image`, `--max-soft-tokens` y `--max-tokens`.
- Rendimiento estimado: 4,4–6,2 tokens/s en decodificación greedy; TTFT de 2,22 s para contextos de 128 tokens (W6 sobre USB4) y de 4,74 s para contextos de 512 tokens (W8A16).
- Consumo energético de decodificación: 23,1–25,2 W según variante; eficiencia entre 3,85 y 5,13 J por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Formato | Licencia | Hardware |
|---|---|---|---|---|---|---|
| Gemma-4-12B-it-Mobilint-ARIES (W8A16) | 12B (nominal) | no disponible | 71,10 % | `.mxqpack` | Xylolabs Proprietary 1.0 | NPU MLA100 |
| google/gemma-4-12B-it (BF16) | 12B (nominal) | no disponible | 70,90 % | safetensors | Apache 2.0 | GPU general |
| Gemma-4-12B-it-Mobilint-ARIES (W4A16 mixta) | 12B (nominal) | no disponible | 68,40 % | `.mxqpack` | Xylolabs Proprietary 1.0 | NPU MLA100 |
| Gemma-4-12B-it-Mobilint-ARIES (W8A8 4-core) | 12B (nominal) | no disponible | top-1 79,64 % | `.mxqpack` | Xylolabs Proprietary 1.0 | NPU MLA100 (4 núcleos) |

No hay en la información disponible datos de comparativas con otras familias (Llama, Qwen, Mistral) cuantizadas en NPU, ni referencias externas para evaluar la competitividad del bundle frente a alternativas ONNX Runtime o TensorRT-LLM.

## Limitaciones y advertencias

- Licencia propietaria: los archivos compilados `.mxqpack` se rigen por la Xylolabs Proprietary License 1.0, no por la Apache 2.0 del modelo base. Es obligatorio revisar `LICENSE` para usos comerciales y redistribución.
- Dependencia de hardware y runtime: solo funciona sobre NPU Mobilint ARIES (MLA100) con las versiones mínimas de `mblt-open-runtime` y `aries-open-driver`. No es un checkpoint portable a GPU ni a otros runtimes.
- El paquete no es oficial de Mobilint: el propio autor lo declara como proyecto comunitario independiente y no afiliado a Mobilint, Inc. Los nombres y marcas “Mobilint” y “ARIES” pertenecen a Mobilint.
- Repositorio sin descargas ni likes (0/0 en el momento de redactar la ficha): puede faltar soporte comunitario o testeo independiente amplio.
- La variante W8A8 (4-core) muestra una divergencia KL de 0,5007, muy superior a las variantes Global8; usar solo cuando la restricción de núcleos lo exija.
- El TTFT y el throughput solo se han publicado en condiciones concretas (PCIe 4.0 x8, triples de fijación de firmware y greedy decoding). No se han publicado mediciones de muestreo ni de lotes mayores.
- El modelo se apoya en un sidecar multimodal con 64 tokens visuales y 96 tokens de audio por entrada: la comprensión de imágenes complejas o secuencias largas de audio puede estar acotada por esa ventana de soft tokens.
- No se documentan mecanismos de mitigación de sesgos ni tasas de alucinación: el modelo hereda el comportamiento del Gemma-4 base, del que no se han publicado evaluaciones de seguridad específicas en esta ficha.
- Solo se mencionan inglés y coreano como idiomas explícitos; aunque la etiqueta `multilingual` sugiere cobertura adicional, no hay datos de calidad por idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b231474fa7212dbb48a762566c2b255d
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-12b-it-mobilint-aries/
- Benchmarks (BENCHMARKS.md): https://huggingface.co/Xylolabs/gemma-4-12B-it-Mobilint-ARIES/blob/main/BENCHMARKS.md
- Benchmarks CSV: https://huggingface.co/Xylolabs/gemma-4-12B-it-Mobilint-ARIES/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/Xylolabs/gemma-4-12B-it-Mobilint-ARIES/blob/main/MANIFEST
- Licencia: https://huggingface.co/Xylolabs/gemma-4-12B-it-Mobilint-ARIES/blob/main/LICENSE
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (assets y metodología): https://github.com/XylolabsInc/tensix-bfp-gptq
