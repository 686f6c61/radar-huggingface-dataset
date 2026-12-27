# Xylolabs/gemma-4-E2B-it-Mobilint-ARIES

## Resumen
`Xylolabs/gemma-4-E2B-it-Mobilint-ARIES` es un paquete de pesos cuantizados y compilados para la NPU Mobilint ARIES (MLA100) del modelo multimodal `google/gemma-4-E2B-it`. Lo distribuye Xylolabs Inc. en formato propietario `.mxqpack`, generado con el compilador `aries-open-compiler` v0.1.1 y destinado al entorno `aries-open-runtime` v0.1.5 o superior. No es un modelo nuevo: es una adaptación de despliegue del modelo base de Google, orientada a ejecución local sobre aceleradores NPU de bajo consumo.

El modelo base es multimodal con entrada de imagen, texto y audio (pipeline `image-text-to-text`), con variantes de cuantización `W6A16` (Hadamard + GPTQ) y `W8A16`, tanto en configuraciones de 8 núcleos ("Global8") como de 4 núcleos, además de sidecars independientes para los encoders de visión y audio. Según la model card, la variante `W6A16` ocupa 4,60 GB y alcanza 24,01 tok/s en una MLA100 con un consumo de 22,8 W (0,95 J/token), lo que lo hace relevante para inferencia local de bajo consumo con calidad cercana al modelo BF16.

La licencia declarada es Apache 2.0, aunque conviene verificar la del modelo base `google/gemma-4-E2B-it`, ya que la ficha del paquete hereda la relación `quantized` y el uso comercial puede estar sujeto a las condiciones de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal (texto, imagen y audio) del modelo base Gemma 4; arquitectura interna exacta no disponible en la ficha |
| Parametros totales | No disponible para el paquete cuantizado; el nombre comercial indica "E2B" (modelo base Gemma 4 E2B-it) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la ficha; los benchmarks usan ventanas de 128 y 512 tokens para TTFT |
| Tipos de cuantizacion | W6A16 (Hadamard + GPTQ, Global8), W8A16, W8A8 y W4A8 mixed (4-core); encoders de visión y audio en W8A16 |
| Idiomas soportados | Ingles, coreano y multilingue (segun etiquetas de la model card) |
| Licencia | Apache 2.0 (verificar condiciones del modelo base Google Gemma 4) |
| Formato de pesos | `.mxqpack` (formato propietario para NPU ARIES / MLA100) |
| Tamano del repo | 25,1 GB |
| Hardware objetivo | NPU Mobilint ARIES (MLA100) |
| Libreria | `mobilint` (compilador `aries-open-compiler` v0.1.1, runtime `aries-open-runtime` v0.1.5+, driver `aries-open-driver` 1.15.0) |

Bundle y huella en memoria NPU (segun model card):

| Bundle | Precision | Tamano | DRAM NPU |
|---|---|---:|---:|
| `gemma4_e2b_it_w6a16o16_had_gptq_global8.mxqpack` | W6A16 Had+GPTQ (G8) | 4,60 GB | 1,66 GiB |
| `gemma4_e2b_w8a16o16_global8.mxqpack` | W8A16 (G8) | 5,15 GB | 2,17 GiB |
| `w8a16-4core/gemma4_e2b_w8a16o16_4core.mxqpack` | W8A16 (4-core) | 5,14 GB | 2,17 GiB |
| `w8a8/gemma4_e2b_w8a8_4core.mxqpack` | W8A8 (4-core) | 5,14 GB | 2,17 GiB |
| `w4a8/gemma4_e2b_w4a8_4core.mxqpack` | W4A8 mixed (4-core) | 4,55 GB | 1,62 GiB |
| `gemma4_e2b_it_vision_global8_m64.mxqpack` | Vision W8A16 (G8) | 183 MB | sidecar |
| `gemma4_e2b_it_audio_global8_m64.mxqpack` | Audio W8A16 (G8) | 312 MB | sidecar |

## Arquitectura y entrenamiento
El paquete deriva del modelo base `google/gemma-4-E2B-it` (revision `4adf15748d`), que es multimodal: acepta texto, imagen y audio, y expone un pipeline `image-text-to-text`. La model card no describe la arquitectura interna del modelo base (tipo de transformer, mecanismos de atención, número exacto de parámetros activos o totales); esos datos no están disponibles en la información proporcionada.

El proceso de conversión realizado por Xylolabs compila los decodificadores de texto "Global8" a formatos `W6A16` (con Hadamard y GPTQ) y `W8A16`, y genera paquetes adicionales de 4 núcleos y sidecars para los encoders de visión y audio en `W8A16`. La compilación emplea `aries-open-compiler` v0.1.1 y se ejecuta sobre `aries-open-runtime` v0.1.5 o superior y `aries-open-driver` 1.15.0. El detalle de datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) corresponde al modelo base Google Gemma 4 E2B-it y no se recoge en esta ficha.

## Capacidades
- Procesamiento multimodal de texto, imagen y audio mediante paquetes combinados (decodificador de texto + sidecar de visión y/o audio).
- Generación de texto, respuestas conversacionales y tareas de descripción de imágenes (ejemplo de la ficha: "Describe this image.").
- Codificación de imágenes en 366 ms y de audio en 309,5 ms (MLA100, W8A16 Global8, 64 tokens).
- Soporte de cuantización agresiva (hasta W4A8) para maximizar velocidad y reducir memoria.
- Despliegue sobre NPU ARIES/MLA100 con runtime y driver oficiales del ecosistema Mobilint.
- Capacidades multilingües declaradas (inglés, coreano y otros).
- Soporte de reasoning/thinking: no disponible en la información proporcionada.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.

## Casos de uso
- **Inferencia multimodal local en borde (edge)**: desplegar un asistente conversacional que acepte imágenes y audio sobre una NPU MLA100 de 22,8 W, con huella de 1,66 GiB de DRAM en la variante W6A16.
- **Procesamiento de documentos con OCR y descripción**: usar el sidecar de visión (W8A16, 183 MB) para describir imágenes en aplicaciones de accesibilidad o clasificación documental; el image-to-first-token es de 0,55 s en W8A16 Global8.
- **Transcripción y comprensión de audio**: emplear el sidecar de audio (W8A16, 312 MB) para tareas que combinen audio y texto en entornos con recursos limitados.
- **Chat de baja latencia en dispositivos compactos**: el TTFT de 421 ms a 128 tokens y 24 tok/s lo hacen viable para asistentes interactivos locales en máquinas con Ryzen 5 9600X y 64 GB de DDR5.
- **Prototipado de despliegue con agentes**: la model card ofrece un prompt de "quickstart con agentes" que permite a un agente de código ejecutar el bundle directamente en `aries-rt` (flujo documentado pero no validado de forma independiente).
- **Investigación sobre cuantización de modelos multimodales**: el repositorio incluye `BENCHMARKS.md`, un CSV de precisión por tamaño y gráficas de KL, útiles para estudiar el impacto de W6A16 frente a W8A16 en modelos Gemma 4.

## Benchmarks y rendimiento
La model card reporta valores medidos en una MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy). La calidad se mide con KL sobre Wiki/chat de 256 tokens frente a FP32 y, en el caso W8 Global8, con MMLU de 1.000 preguntas (referencia BF16: 57,1 %).

| Bundle | Precision | Calidad | Rendimiento MLA100 |
|---|---|---|---|
| `w6a16o16_had_gptq_global8` | W6A16 Had+GPTQ (G8) | Wiki KL 0,0313 (94,9 %), Chat KL 0,0444 (93,8 %), 8/8 QA | 24,01 tok/s, TTFT@128 = 421 ms, 22,8 W, 0,95 J/tok |
| `w8a16o16_global8` | W8A16 (G8) | Wiki KL 0,0066 (97,3 %), Chat KL 0,0051 (97,7 %), MMLU 57,7 % | 21,25 tok/s, TTFT@512 = 869 ms |
| `w8a16o16_4core` | W8A16 (4-core) | Wiki KL 0,0154, top-1 95,36 % | 16,88 tok/s |
| `w8a8_4core` | W8A8 (4-core) | Wiki KL 0,0291, top-1 92,48 % | 17,21 tok/s |
| `w4a8_4core` | W4A8 mixed (4-core) | Wiki KL 0,2201, top-1 81,59 % | 19,88 tok/s |
| `vision_global8_m64` | Vision W8A16 (G8) | IDs/top-5 exactos (0-ULP, 64 tok) | 366,2 ms encode; 24,03 tok/s emparejado; image-to-first-token 0,55 s (W8A16 G8) |
| `audio_global8_m64` | Audio W8A16 (G8) | IDs/top-5 exactos (0-ULP, 96 tok) | 309,5 ms encode; 24,03 tok/s emparejado |

## Requisitos de hardware
- **Acelerador**: NPU Mobilint ARIES (MLA100); no se ejecuta en GPU convencional con el runtime estándar.
- **DRAM de la NPU**: entre 1,62 GiB (W4A8 4-core) y 2,17 GiB (W8A16 y W8A8); las variantes de visión y audio añaden sidecars de 183 MB y 312 MB respectivamente.
- **Tamaño en disco**: repo completo de 25,1 GB; bundle individual W6A16 de 4,60 GB.
- **Entorno de referencia**: PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5 y Ubuntu 26.04.1 LTS.
- **Software necesario**: `aries-open-compiler` v0.1.1 (para compilar), `aries-open-runtime` v0.1.5 o superior, `aries-open-driver` 1.15.0 y librería `mobilint`.
- **Latencia y throughput**: TTFT de 421 ms a 128 tokens (W6A16 G8), 869 ms a 512 tokens (W8A16 G8); throughput de 16,88 a 24,03 tok/s según bundle; consumo de 22,8 W y 0,95 J/token (W6A16 G8).

## Comparativa con modelos similares
No se han proporcionado datos comparativos con modelos alternativos de la misma categoría (por ejemplo, otras cuantizaciones de Gemma 4 u otros modelos multimodales compilados para NPU). La única comparación interna es entre los propios bundles del repositorio, resumida en la tabla de benchmarks anterior. Comparativa con modelos externos: no disponible.

## Limitaciones y advertencias
- **Dependencia de hardware**: el formato `.mxqpack` solo es ejecutable en NPU Mobilint ARIES/MLA100; no es portable a GPU ni CPU estándar.
- **Ecosistema propietario**: requiere `aries-open-runtime` v0.1.5+, `aries-open-driver` 1.15.0 y la librería `mobilint`; el compilador usado es v0.1.1.
- **Licencia**: la ficha declara Apache 2.0 para el paquete, pero el modelo base `google/gemma-4-E2B-it` tiene sus propios términos de uso que conviene revisar antes de un uso comercial.
- **Proyecto comunitario**: la model card indica explícitamente que no está afiliado ni patrocinado por Mobilint, Inc.; ARIES y Mobilint son marcas registradas de esa empresa.
- **Precisión dependiente del bundle**: W4A8 degrada notablemente la calidad (KL 0,2201, top-1 81,59 %); para producción se recomienda W6A16 o W8A16.
- **Sesgos y alucinaciones**: no se documentan sesgos conocidos ni tasas de alucinación en la información proporcionada; heredan el comportamiento del modelo base Google Gemma 4 E2B-it.
- **Idiomas**: los idiomas declarados son inglés, coreano y multilingüe; no hay evaluación específica en español.
- **Sin soporte verificado de tool calling ni agentes**: la model card menciona un flujo de "quickstart con agentes" basado en un prompt para ejecutar el bundle, no un servicio de agentes dentro del modelo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas (referencia a `tensix-bfp-gptq`): https://github.com/XylolabsInc/tensix-bfp-gptq
- `BENCHMARKS.md`, CSV y `MANIFEST` (referenciados en la model card, dentro del propio repositorio de Hugging Face)
- Gráfica de KL: https://huggingface.co/Xylolabs/gemma-4-E2B-it-Mobilint-ARIES/resolve/main/accuracy-mean-kl-dark.png
- Documentación de Mobilint (ARIES / MLA100): no disponible en la información proporcionada.
