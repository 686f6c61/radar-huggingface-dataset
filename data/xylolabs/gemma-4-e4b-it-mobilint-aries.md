# Xylolabs/gemma-4-E4B-it-Mobilint-ARIES

## Resumen

Gemma 4 E4B IT Mobilint ARIES es un paquete de pesos cuantizados en formato `.mxqpack` del modelo multimodal `google/gemma-4-E4B-it`, preparado por Xylolabs Inc. para ejecutarse sobre la NPU Mobilint ARIES (MLA100). No se trata de un entrenamiento nuevo: es una adaptación de despliegue que convierte los decodificadores de texto, el codificador de visión y el codificador de audio del modelo base a precisiones enteras (W6A16, W8A16, W8A8 y W4A8) compiladas con `aries-open-compiler` v0.1.1.

El problema que resuelve es la inferencia multimodal local sobre hardware NPU especializado: ofrece variantes de 4 y 8 núcleos con distintos compromisos entre tamaño en DRAM, fidelidad de salida frente a FP32 y velocidad (de 9,5 a 14,9 tokens/s según la cuantización). Es relevante porque documenta con métricas medibles (KL de salida, MMLU, TTFT, consumo y energía por token) el impacto real de cuantizar un modelo de 4B multimodales en un acelerador de bajo consumo, un caso poco cubierto en el ecosistema abierto.

El repositorio ocupa 39,5 GB e incluye bundles de texto, visión y audio, además de scripts de uso mediante `aries-rt`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, visión y audio) del modelo base Gemma 4 E4B IT; empaquetado para NPU MLA100 con compilador `aries-open-compiler` |
| Parametros totales | No disponible de forma exacta (denominación E4B del modelo base; cifra no publicada en la información disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W6A16 con Hadamard + GPTQ, W8A16, W8A8 y W4A8 mixta (decodificadores de texto); W8A16 para codificadores de visión y audio |
| Idiomas soportados | Inglés, coreano y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (bundles para `aries-open-runtime` v0.1.5+ y `aries-open-driver` 1.15.0) |

Detalle de bundles publicados:

| Fichero | Precisión | Tamaño | DRAM NPU | Calidad | Rendimiento MLA100 |
|---|---|---|---|---|---|
| `gemma4_e4b_it_w6a16o16_had_gptq_global8.mxqpack` | W6A16 Had+GPTQ (8 núcleos) | 7,16 GB | 3,35 GiB | Wiki KL 0,0203 (92,6 %), Chat KL 0,0193 (94,1 %), 8/8 QA | 13,45 tok/s, TTFT@128 788 ms, 23,6 W, 1,75 J/tok |
| `gemma4_e4b_w8a16o16_global8.mxqpack` | W8A16 (8 núcleos) | 8,28 GB | 4,39 GiB | Wiki KL 0,0052 (95,3 %), Chat KL 0,0042 (98,4 %), MMLU 70,2 % | 11,34 tok/s, TTFT@512 2.116 ms |
| `gemma4_e4b_w8a16o16_4core.mxqpack` | W8A16 (4 núcleos) | 8,26 GB | 4,39 GiB | Wiki KL 0,0104, Chat KL 0,0189, top-1 96,88 % | 9,53 tok/s, 22,87 W, 2,40 J/tok |
| `w8a8/gemma4_e4b_w8a8_4core.mxqpack` | W8A8 (4 núcleos) | 8,26 GB | 4,38 GiB | Wiki KL 0,0224, top-1 93,51 % | 9,71 tok/s |
| `w4a8/gemma4_e4b_w4a8_4core.mxqpack` | W4A8 mixta (4 núcleos) | 7,00 GB | 3,21 GiB | Wiki KL 0,0829, top-1 88,13 % | 14,88 tok/s, 23,8 W, 1,60 J/tok |
| `gemma4_e4b_it_vision_global8_m64.mxqpack` | Visión W8A16 (8 núcleos) | 184 MB | Sidecar | IDs y top-5 exactos (0 ULP, 64 tokens) | 400,3 ms de codificación, 13,68 tok/s emparejado, 0,85-0,90 s imagen-a-primer-token |
| `gemma4_e4b_it_audio_global8_m64.mxqpack` | Audio W8A16 (8 núcleos) | 313 MB | Sidecar | IDs y top-5 exactos (0 ULP, 96 tokens) | 310,0 ms de codificación, 13,53 tok/s emparejado |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E4B-it` (revisión `4ecc2ba63b`), un modelo multimodal instruccional con decodificadores de texto y codificadores de visión y audio. Este repositorio no contiene un entrenamiento propio: contiene los pesos cuantizados y compilados de ese modelo base para la NPU Mobilint ARIES MLA100, en paquetes para configuración de 8 núcleos («Global8», con prefill por lotes de M=64) y de 4 núcleos.

La innovación técnica principal es el pipeline de cuantización y compilación: los decodificadores de texto se transforman con W6A16 usando rotación de Hadamard más GPTQ, además de variantes W8A16, W8A8 y W4A8 mixta; los codificadores de visión y audio se empaquetan como sidecars en W8A16 y se verifican contra el modelo en BF16/FP32 con coincidencia exacta de IDs y top-5 (0 ULP sobre ventanas de 64 y 96 tokens). Los bundles se generaron con `aries-open-compiler` v0.1.1 (la variante W4A8 requiere v0.2.0) y se ejecutan sobre `aries-open-runtime` v0.1.5+ y `aries-open-driver` 1.15.0.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto instruccional en inglés, coreano y otros idiomas multilingües.
- Comprensión de imágenes (pipeline `image-text-to-text`), con preprocesado de hasta 64 tokens visuales (`--max-soft-tokens 64`).
- Comprensión de audio mediante el codificador sidecar W8A16 validado con coincidencia exacta de salidas.
- Conversación multiturno en modo chat (`--chat`) con decodificación greedy.
- Ejecución en NPU dedicada (MLA100) con prefill por lotes (M=64) y reparto entre 4 y 8 núcleos.
- Integración con el ecosistema Mobilint mediante línea de comandos `aries-rt` y descarga con `hf download`.
- No se documenta soporte de tool calling, function calling ni flujos de agentes en la información disponible.

## Casos de uso

- Inferencia multimodal en el borde con bajo consumo: el paquete W6A16 Global8 funciona a 23,6 W y 1,75 J/token, adecuado para dispositivos o estaciones locales donde el presupuesto energético es crítico y se requiere describir imágenes o responder preguntas sobre ellas.
- Descripción automática de imágenes en intranet: el caso de uso documentado (`--image photo.ppm --chat --prompt "Describe this image."`) demuestra un flujo de imagen a texto de 0,85-0,90 s hasta el primer token, útil para etiquetado asistido de catálogos o archivos fotográficos sin salida a la nube.
- Transcripción y comprensión de audio local: el sidecar de audio W8A16 (310 ms de codificación, 13,53 tok/s emparejado) permite resumir o responder preguntas sobre grabaciones en entornos aislados.
- Asistentes conversacionales en coreano e inglés: el modelo base es instruccional y multilingüe, y la variante W8A16 Global8 mantiene Chat KL 0,0042 frente a FP32, lo que la hace adecuada para atención en idioma coreano donde la fidelidad de salida pesa más que la velocidad.
- Evaluación comparativa de cuantización en hardware NPU: los datos de KL, top-1, TTFT y J/token permiten a investigadores medir el compromiso precisión-eficiencia de W4A8, W8A8, W8A16 y W6A16 sobre el mismo modelo, con MMLU 70,2 % como referencia.
- Prototipado de pipelines multimodales en CI: el formato `.mxqpack` y los comandos `hf download` + `aries-rt pack-llm` se pueden versionar y automatizar en pipelines de integración para validar regresiones de calidad (KL, top-1) en cada compilación.
- Despliegue en estaciones de trabajo x86 con NPU PCIe: la configuración de referencia (PCIe 4.0 x8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04 LTS, firmware 1.2.8) sirve como plantilla reproducible para equipos de desarrollo.

## Benchmarks y rendimiento

Resultados publicados en la model card (inferencia en vivo sobre MLA100, decodificación greedy; MMLU sobre 1.000 preguntas en W8 Global8):

| Metrica | W6A16 Had+GPTQ G8 | W8A16 G8 | W8A16 4-core | W8A8 4-core | W4A8 4-core | Referencia BF16 |
|---|---|---|---|---|---|---|
| Wiki KL (256 tokens) | 0,0203 | 0,0052 | 0,0104 | 0,0224 | 0,0829 | 0 |
| Chat KL | 0,0193 | 0,0042 | 0,0189 | — | — | 0 |
| Calidad relativa Wiki | 92,6 % | 95,3 % | — | — | — | 100 % |
| Top-1 | — | — | 96,88 % | 93,51 % | 88,13 % | 100 % |
| MMLU | — | 70,2 % | — | — | — | 70,4 % |
| Throughput | 13,45 tok/s | 11,34 tok/s | 9,53 tok/s | 9,71 tok/s | 14,88 tok/s | — |
| TTFT | 788 ms @128 | 2.116 ms @512 | — | — | — | — |
| Consumo | 23,6 W | — | 22,87 W | — | 23,8 W | — |
| Energía por token | 1,75 J/tok | — | 2,40 J/tok | — | 1,60 J/tok | — |

Codificadores multimodal:

| Modulo | Precision | Tamano | Verificacion | Latencia |
|---|---|---|---|---|
| Visión | W8A16, 8 núcleos | 184 MB | IDs y top-5 exactos (0 ULP, 64 tokens) | 400,3 ms de codificación; 13,68 tok/s emparejado; 0,85-0,90 s imagen-a-primer-token |
| Audio | W8A16, 8 núcleos | 313 MB | IDs y top-5 exactos (0 ULP, 96 tokens) | 310,0 ms de codificación; 13,53 tok/s emparejado |

No se han publicado en la información disponible resultados de HumanEval, GSM8K ni comparativas con modelos de terceros.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint ARIES MLA100 por PCIe 4.0 x8, firmware 1.2.8, con `aries-open-driver` 1.15.0 y `aries-open-runtime` v0.1.5+.
- DRAM de la NPU: 3,21 GiB (W4A8 4-core), 3,35 GiB (W6A16 G8), 4,38-4,39 GiB (W8A8 y W8A16). Los sidecars de visión (184 MB) y audio (313 MB) se añaden aparte.
- Equipo de referencia de las mediciones: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS.
- No es un modelo para GPU convencional: no se publican pesos en safetensors, GGUF ni formatos compatibles con CUDA, por lo que no aplican estimaciones de VRAM para A100, H100 o RTX 4090.
- Despliegue: exclusivamente mediante `hf download` y el runtime `aries-rt pack-llm` con flags `--vision-pack`, `--image`, `--max-soft-tokens`, `--chat`, `--prompt` y `--max-tokens`. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento estimado: 9,53 a 14,88 tok/s según bundle, TTFT entre 788 ms (@128) y 2.116 ms (@512), consumo entre 22,87 y 23,8 W y entre 1,60 y 2,40 J/token.

## Comparativa con modelos similares

No se dispone de comparativa con otros modelos de la misma categoría en la información proporcionada: no hay datos de terceros con los que contrastar. La comparación interna entre los propios bundles es la siguiente:

| Alternativa interna | Precision | Tamano | DRAM NPU | Velocidad | Calidad | Licencia |
|---|---|---|---|---|---|---|
| W8A16 G8 | W8A16 | 8,28 GB | 4,39 GiB | 11,34 tok/s | Muy alta (KL 0,0042 en chat, MMLU 70,2 %) | Apache 2.0 |
| W6A16 Had+GPTQ G8 | W6A16 + Hadamard + GPTQ | 7,16 GB | 3,35 GiB | 13,45 tok/s | Alta (KL 0,0193, 94,1 % en chat) | Apache 2.0 |
| W4A8 4-core | W4A8 mixta | 7,00 GB | 3,21 GiB | 14,88 tok/s | Media (top-1 88,13 %, KL 0,0829) | Apache 2.0 |

## Limitaciones y advertencias

- El repositorio no es portable fuera de la NPU Mobilint ARIES MLA100: los `.mxqpack` solo se cargan con `aries-open-runtime`; no hay pesos en safetensors, GGUF u otros formatos.
- La variante W4A8 sufre una degradación notable (KL de 0,0829 y top-1 del 88,13 %), sensiblemente mayor que W8A16 o W6A16; en tareas de precisión conviene evitarla.
- El W4A8 requiere `aries-open-compiler` v0.2.0, mientras que el resto se compiló con v0.1.1; la discrepancia de versiones debe tenerse en cuenta al reproducir.
- Todos los benchmarks se han obtenido con decodificación greedy y ventanas de 256 tokens (y 2.048 tokens en las filas de 4 núcleos), por lo que no se reportan métricas con muestreo ni con contexto largo.
- El tamaño del repositorio (39,5 GB) frente a los ~7-8 GB por bundle indica que la descarga incluye varios empaquetados; hay que seleccionar el fichero concreto.
- La longitud máxima de contexto y los sesgos del modelo base no se detallan en la información disponible; como modelo cuantizado, hereda los sesgos y el riesgo de alucinación de `google/gemma-4-E4B-it`.
- La licencia Apache 2.0 se aplica a este empaquetado, según indica el autor; conviene revisar el fichero `NOTICE` y las condiciones del modelo base original.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Mobilint, Inc.; «Mobilint» y «ARIES» son marcas de Mobilint, Inc.
- El registro de cambios indica que el 2026-12-23 se sustituyó el fichero de 4 bits, por lo que versiones previas descargadas pueden no coincidir con las tablas publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Benchmark detallado: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Mobilint-ARIES/blob/main/BENCHMARKS.md
- Gráfica de precisión: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Mobilint-ARIES/resolve/main/accuracy-mean-kl-dark.png
- Aviso de licencia: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Mobilint-ARIES/blob/main/NOTICE
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
