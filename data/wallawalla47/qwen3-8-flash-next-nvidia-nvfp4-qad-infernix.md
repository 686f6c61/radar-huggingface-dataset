# wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix

## Resumen

Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix es un empaquetado del checkpoint Qwen3.8-Flash-Next-NVFP4-QAD de NVIDIA, una destilación con conciencia de cuantización (QAD) del modelo multimodal Qwen3.8-Flash-Next, adaptado para ejecutarse en el motor de inferencia Infernix, un runtime C++/CUDA desarrollado por Wallawalla47. El objetivo es permitir la ejecución de un modelo MoE de gran escala (48 capas, 512 expertos enrutados por capa, top-10) en una única GPU de consumo, concretamente una RTX 5090 de 32 GB, mediante una combinación de caché en VRAM, RAM de host fijada y lectura de una tabla n-gram PLE desde NVMe.

La relevancia de este artefacto radica en su estrategia de despliegue: los 24.576 expertos enrutados (63,3 GiB) se reparten entre una caché en VRAM para los más activos y RAM de host para el resto, con la CPU calculando parte de los fallos de caché de cada capa. Además, el modelo incorpora un drafter MTP, visión y una tabla PLE n-gram de 52 GB que no se incluye en el repositorio y debe descargarse por separado. La conversión es bit-exacta respecto a los pesos de NVIDIA (expertos NVFP4, proyecciones MXFP8, pesos BF16 y tabla FP8).

El autor advierte explícitamente que se trata de trabajo de aficionado, generado en gran parte con asistencia de IA, y que puede ser incompleto o inexacto. El modelo está publicado bajo la NVIDIA Open Model License y requiere una versión concreta de Infernix (commit `eac2b3d8` o posterior) para cargarse correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 48 capas, 512 expertos enrutados por capa (top 10), experto compartido NVFP4 por capa, drafter MTP y visión |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top 10 de 512 expertos enrutados por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados y compartidos), MXFP8 (proyecciones GDN, atención e indexer), BF16 (mezcladores de hiperconexión, proyecciones PLE, mezclador final y `lm_head`), FP8 (tabla n-gram PLE) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (el repositorio incluye también Qwen Community License 1.0) |
| Formato de pesos | `.infernix` (tres partes: 32 GB + 32 GB + 13,7 GB), más `conversion.json` |

## Arquitectura y entrenamiento

El modelo base es una destilación con conciencia de cuantización (QAD) de Qwen3.8-Flash-Next, realizada por NVIDIA con 100 actualizaciones de optimizador a partir de un profesor BF16 congelado. La receta QAD cuantiza más componentes que la versión NVFP4 estándar de NVIDIA: los expertos compartidos pasan de BF16 a NVFP4, y las proyecciones GDN, de atención e indexer pasan de BF16 a MXFP8 (el indexer permanece congelado). La tabla n-gram PLE, el drafter MTP, la visión, los routers y el `lm_head` se mantienen congelados desde la release NVFP4.

La arquitectura es un transformer MoE con 48 capas y 512 expertos enrutados por capa con activación top-10, más un experto compartido por capa. Incluye un drafter MTP para decodificación especulativa (en Infernix, el borrador solo afecta a la velocidad, ya que el modelo completo verifica cada borrador) y capacidades de visión. El empaquetado para Infernix es bit-exacto: los expertos NVFP4, las proyecciones MXFP8, los pesos BF16 y la tabla n-gram FP8 se conservan tal como los almacena el checkpoint, y los expertos se ejecutan con la aritmética de 4 bits de NVIDIA. Infernix ejecuta el experto compartido NVFP4 como un registro de experto adicional por capa, mantenido en VRAM, con la misma aritmética de 4 bits y sus propias escalas de activación.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `image-text-to-text`).
- Procesamiento multimodal de imagen y texto.
- Razonamiento y matemáticas (heredado del modelo base Qwen3.8-Flash-Next).
- Generación de código (heredado del modelo base).
- Decodificación especulativa mediante drafter MTP, que acelera la generación sin alterar la salida verificada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE multimodal de gran escala en una única RTX 5090: el artefacto está diseñado específicamente para ejecutar los 24.576 expertos enrutados (63,3 GiB) repartiendo los expertos activos entre caché VRAM y RAM de host fijada, lo que permite desplegar un modelo que de otro modo requeriría varias GPU de datacenter.
- Investigación en cuantización y destilación QAD: al ser una conversión bit-exacta del checkpoint de NVIDIA, sirve para estudiar el impacto de cuantizar expertos compartidos a NVFP4 y proyecciones a MXFP8 frente a la release NVFP4 estándar, comparando perplejidad y velocidad.
- Evaluación de motores de inferencia alternativos: el artefacto requiere Infernix (commit `eac2b3d8` o posterior) y permite comparar su rendimiento frente a vLLM sobre GB300, que es la plataforma validada por NVIDIA.
- Procesamiento de documentos con imágenes: el pipeline `image-text-to-text` permite extraer y razonar sobre información de capturas, diagramas o documentos escaneados en local, sin enviar datos a servicios externos.
- Experimentación con decodificación especulativa: el drafter MTP integrado permite medir la aceleración de la generación especulativa en un entorno de un solo usuario con GPU de consumo, con verificación completa por parte del modelo principal.
- Prototipado de asistentes conversacionales con contexto largo: la arquitectura MoE con 48 capas y la tabla PLE n-gram de 52 GB están pensadas para mantener coherencia en conversaciones extensas, aunque la longitud exacta de contexto no está documentada.
- Pruebas de despliegue híbrido CPU/GPU: el reparto de expertos entre VRAM y RAM de host, con la CPU calculando parte de los fallos de caché, es un banco de pruebas para técnicas de offloading en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. NVIDIA indica que no reporta una ganancia de precisión estadísticamente establecida sobre la misma receta sin QAD, y no evaluó MTP sobre estos pesos.

Los únicos datos numéricos disponibles son de rendimiento de decodificación y calidad en Infernix:

| Metrica | Este artefacto | Alternativa Dense8 |
|---|---|---|
| Perplejidad | 3,4422 | 3,4385 |
| Velocidad de decodificación (tok/s), ejecución 1 | 249,4 | 254,0 |
| Velocidad de decodificación (tok/s), ejecución 2 | 250,8 | 269,4 |

## Requisitos de hardware

- VRAM estimada: 32 GB (una RTX 5090). Los expertos enrutados se reparten entre caché VRAM y RAM de host fijada; el repositorio ocupa 78 GB en disco.
- Almacenamiento: se recomienda NVMe para la tabla PLE n-gram de 52 GB, que se lee desde disco durante la inferencia y no está incluida en el repositorio.
- GPU recomendadas: RTX 5090 (32 GB) es el objetivo declarado. No se documentan otras GPU compatibles; el artefacto usa NVFP4 y MXFP8, formatos asociados a la arquitectura Blackwell.
- Cabe en GPU de consumo: sí, en una RTX 5090, según el autor.
- Opciones de despliegue: exclusivamente el motor Infernix (C++/CUDA), compilado desde GitHub `main` en el commit `eac2b3d8` o posterior, o una release de Windows posterior a `windows-2026.11.07`. Las builds anteriores fallan al arrancar con el error "missing logical parameter text/layers/0/moe/shared/gate". No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 249-251 tok/s de decodificación en las dos ejecuciones reportadas por el autor.
- Requisito adicional: descargar la tabla n-gram con `hf download Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix.ngram --local-dir <nvme dir>` y pasarla con `--ngram-volume`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma de ejecucion |
|---|---|---|---|---|---|
| Este artefacto (Infernix) | MoE, 48 capas, 512 expertos top-10 | no disponible | NVFP4 + MXFP8 + BF16 + FP8 | NVIDIA Open Model License | Infernix, RTX 5090 |
| nvidia/Qwen3.8-Flash-Next-NVFP4-QAD | MoE, misma arquitectura | no disponible | NVFP4 (expertos compartidos en BF16) | NVIDIA Open Model License | vLLM sobre GB300 (validado por NVIDIA) |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | MoE, misma arquitectura | no disponible | NVFP4, proyecciones en BF16 | NVIDIA Open Model License | vLLM / ecosistema NVIDIA |
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix | MoE, misma arquitectura | no disponible | NVFP4 + MXFP8 + BF16 en 8 bits | NVIDIA Open Model License | Infernix, RTX 5090 |

La diferencia principal entre este artefacto y la release NVFP4 de NVIDIA es que QAD cuantiza los expertos compartidos a NVFP4 y las proyecciones GDN, de atención e indexer a MXFP8, mientras que la release NVFP4 las mantiene en BF16. Frente a la variante Dense8, este artefacto conserva todos los pesos de NVIDIA sin cambios a costa de una perplejidad ligeramente superior (3,4422 frente a 3,4385) y una velocidad de decodificación algo menor.

## Limitaciones y advertencias

- El autor advierte que el artefacto, la receta de conversión, el motor y la mayor parte de la model card fueron generados con asistencia de IA (principalmente Claude Opus 5.5) y que es trabajo de aficionado, probablemente incompleto o inexacto.
- Requiere una build concreta de Infernix (commit `eac2b3d8` o posterior); las builds anteriores fallan al cargar el modelo.
- Requiere descargar por separado una tabla n-gram PLE de 52 GB desde otro repositorio; sin ella el modelo no funciona según lo documentado.
- La tabla n-gram debe residir en un NVMe, lo que añade un requisito de almacenamiento y latencia de disco a la inferencia.
- NVIDIA no reporta una ganancia de precisión estadísticamente establecida sobre la misma receta sin QAD, y no evaluó MTP sobre estos pesos.
- Licencia NVIDIA Open Model License: es necesario revisar sus términos para uso comercial; el repositorio incluye además la Qwen Community License 1.0, que puede imponer condiciones adicionales.
- No se documentan sesgos conocidos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- El pipeline declarado es `image-text-to-text`, pero no se detallan las capacidades de visión más allá de su existencia.
- El modelo está pensado para una sola RTX 5090 con reparto a RAM de host; no se documenta su comportamiento en otras configuraciones de hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix
- Modelo base: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4-QAD
- Release NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Tabla n-gram PLE recomendada: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix/blob/main/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix.ngram
- Variante Dense8: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
