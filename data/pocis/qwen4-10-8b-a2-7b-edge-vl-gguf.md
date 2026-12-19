# pocis/Qwen4-10.8B-A2.7B-Edge-VL-GGUF

## Resumen

Qwen4-10.8B-A2.7B-Edge-VL-GGUF es una variante experimental y ultraligera del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario pocis en Hugging Face. El paquete combina una poda estructurada del 75 % de los expertos enrutados del MoE original (de 256 a 64), una destilación de recuperación por divergencia KL, cuantización mixta alineada con Q4_0 y la conservación del proyector visual nativo (mmproj), todo en formato GGUF para llama.cpp.

El objetivo es habilitar inferencia multimodal en dispositivos Linux de 16 GB de memoria, incluidos SoC ARM64, mediante una huella de aproximadamente 7,5 GiB con visión y una tabla externa PLE/Engram de 20,27 GiB cargada de forma perezosa por mmap desde SSD. El modelo activa 2,7B parámetros por token (top_k=6) sobre un total de 10,86B parámetros de pesos.

Es relevante ahora porque explora el límite de compresión de un MoE multimodal para edge AI, aunque el propio autor advierte de que la poda del 75 % cruza el umbral de retención de conocimiento en razonamiento general y código, y recomienda variantes menos agresivas (18,9B-A3B o 14,8B-A3B) para calidad de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (base Qwen4-35B-A3B) con poda estructurada de expertos y PLE/Engram externo |
| Parametros totales | 10.862.687.360 (10,86B) |
| Parametros activos | 2,7B (top_k=6 sobre 64 expertos enrutados retenidos de 256) |
| Longitud de contexto | No disponible en la model card; el script de ejemplo usa -c 16384 |
| Tipos de cuantizacion | Mixta Q4_0 (capas medias) / Q4_K (capas frontera) / Q6_K y Q8_0 (backbone); mmproj en F16; PLE/Engram en Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) con mmproj separado y tabla PLE/Engram externa |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE multimodal con 256 expertos enrutados. Sobre esa base se aplica una poda estructurada que retiene 64 expertos (25 %) y reduce top_k a 6, seguida de una destilación de recuperación por divergencia KL para mitigar la pérdida de capacidad tras el recorte. La cuantización es mixta: Q4_0 alineada con QAT en las capas medias, Q4_K en las capas frontera y Q6_K/Q8_0 en el backbone, con ajuste orientado a ARMv8.2-A dotprod y a inferencia general en CPU/GPU.

La innovación técnica principal es la preservación de la visión nativa mediante el proyector mmproj (0,84 GiB, F16) y el uso de una tabla Per-Layer Embedding (PLE/Engram) de 20,27 GiB almacenada fuera del GGUF principal, cargada por mmap perezoso desde NVMe con las opciones --ple --load-mode mmap --lazy-mode on. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO sobre la base.

## Capacidades

- Generación de texto conversacional en formato chat (requiere chat_template.jinja al servir).
- Comprensión de imágenes y OCR mediante el proyector visual mmproj, con --image-min-tokens 1024 en las pruebas del autor.
- Razonamiento y código limitados por la poda agresiva: el autor advierte de deterioro notable en tareas generales de razonamiento y programación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el contexto de ejemplo es de 16 384 tokens.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- OCR de paneles y consolas en dispositivos edge: el modelo conserva el proyector visual y en las pruebas del autor alcanza un 62,5 % en OCR de consolas/dashboards con --image-min-tokens 1024, suficiente para lectura asistida en campo con revisión humana.
- Asistente local en SoC ARM64 de 16 GB: con ~7,5 GiB en RAM (backbone + mmproj) y la tabla PLE por mmap desde SSD, permite chat multimodal sin GPU dedicada usando llama-server con -ngl 0.
- Clasificación y descripción de imágenes en pipelines de borde: integrable como servidor HTTP local (--host 0.0.0.0 --port 8080) para etiquetar capturas de sensores o cámaras industriales.
- Prototipado de aplicaciones multimodales en hardware restringido: útil para validar flujos image-text-to-text antes de migrar a variantes mayores (18,9B-A3B o 14,8B-A3B) en producción.
- Extracción de texto de capturas de pantalla en entornos sin conectividad: el paquete GGUF es autocontenido y funciona offline en Linux.
- Evaluación comparativa de técnicas de poda MoE: sirve como punto de referencia experimental para investigar el impacto de retener el 25 % de expertos con top_k=6 frente a configuraciones 128/8 o 96/8.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WikiText-2 PPL (menor es mejor) | 17,86 |
| OCR de consola/dashboard con --image-min-tokens 1024 | 62,5 % |

Comparativa dentro de la familia Edge-VL del mismo autor:

| Variante | Expertos / top_k | Tamano GGUF | WikiText-2 PPL |
|---|---|---|---|
| Qwen4-18.9B-A3B-Edge-VL-GGUF | 128 / 8 | 10,60 GiB | 9,88 |
| Qwen4-14.8B-A3B-Edge-VL-GGUF | 96 / 8 | 8,48 GiB | 11,37 |
| Qwen4-10.8B-A2.7B-Edge-VL-GGUF | 64 / 6 | 6,67 GiB | 17,86 |
| Qwen4-8.8B-A2.7B-Edge-VL-GGUF | 48 / 6 | 5,61 GiB | 23,93 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~7,5 GiB con visión (6,67 GiB del backbone Q40Mix + 0,84 GiB del mmproj F16), más 20,27 GiB de tabla PLE/Engram mapeada por mmap desde SSD.
- GPU recomendadas: no se especifican modelos concretos; el autor indica usar -ngl 99 en CUDA, Metal o Vulkan, y -ngl 0 para CPU.
- Cabe en GPU de consumo: el backbone de 6,67 GiB cabe en tarjetas de 8 GB o más (por ejemplo, RTX 3060 Ti/4060 con cuantización mixta), siempre que la tabla PLE se cargue por mmap desde SSD.
- Despliegue: llama.cpp (llama-server) con soporte de PLE y multimodal; requiere compilar una versión reciente con esas capacidades. Opciones de ejemplo: -c 16384 -fa on -ctk q8_0 -ctv q8_0 --no-mlock -t 4.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (PPL WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-10.8B-A2.7B-Edge-VL-GGUF | 10,86B totales / 2,7B activos | No disponible (ejemplo con 16 384) | 17,86 | Apache-2.0 | GGUF en HF (pocis) |
| Qwen4-14.8B-A3B-Edge-VL-GGUF | No disponible / 3B activos | No disponible | 11,37 | Apache-2.0 | GGUF en HF (pocis) |
| Qwen4-18.9B-A3B-Edge-VL-GGUF | No disponible / 3B activos | No disponible | 9,88 | Apache-2.0 | GGUF en HF (pocis) |
| Qwen4-8.8B-A2.7B-Edge-VL-GGUF | No disponible / 2,7B activos | No disponible | 23,93 | Apache-2.0 | GGUF en HF (pocis) |

Las variantes 14,8B y 18,9B son las recomendadas por el autor para producción en dispositivos de 16 GB; la 10,8B es un punto experimental intermedio y la 8,8B es aún más agresiva. No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La poda del 75 % de expertos y la reducción a top_k=6 cruzan el umbral de retención de conocimiento: el autor advierte de deterioro notable en razonamiento general y código.
- PPL de WikiText-2 de 17,86 frente a 9,88 de la variante 18,9B, lo que indica una pérdida de calidad significativa.
- OCR de consola/dashboard limitado al 62,5 %, no apto para extracción crítica sin revisión humana.
- Riesgo de alucinación elevado por la compresión agresiva y la destilación KL; no se han publicado evaluaciones de sesgo ni de robustez.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Requiere una compilación reciente de llama.cpp con soporte de PLE y multimodal, y el chat_template.jinja externo para el formato conversacional.
- La tabla PLE/Engram de 20,27 GiB debe residir en SSD con mmap perezoso; sin ella el modelo no funciona correctamente.
- Licencia Apache-2.0 heredada de Qwen/Qwen4-35B-A3B: permite uso comercial, pero conviene verificar los términos de la licencia del modelo base.
- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta; no hay validación de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pocis/Qwen4-10.8B-A2.7B-Edge-VL-GGUF
- Variante recomendada (flagship): https://huggingface.co/pocis/Qwen4-18.9B-A3B-Edge-VL-GGUF
- Variante equilibrada: https://huggingface.co/pocis/Qwen4-14.8B-A3B-Edge-VL-GGUF
- Variante extrema: https://huggingface.co/pocis/Qwen4-8.8B-A2.7B-Edge-VL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (motor de inferencia): https://github.com/ggerganov/llama.cpp
