# Xylolabs/Muse-Glimmer-30B-MLX-4bit

## Resumen

Muse-Glimmer-30B-MLX-4bit es una cuantización en 4 bits, distribuida en formato MLX y safetensors, del modelo multimodal Muse-Glimmer-30B de meta-models. Lo publica Xylolabs con el objetivo de hacer viable la inferencia local de un modelo de 30.000 millones de parámetros (según la nomenclatura del modelo base) en equipos con Apple Silicon, reduciendo el tamaño del repositorio a 16,1 GB frente a los 29,6 GB de la variante en 8 bits del mismo autor.

El modelo cubre la tarea de image-text-to-text (entrada de imagen y texto, salida de texto) con un objetivo conversacional, e incluye pesos cuantizados mediante una mezcla de precisión affine de 4, 6 y 8 bits con grupo de 64. Según la model card, la cuantización preserva una concordancia top-1 del 94,56 % en WikiText-2 y del 94,45 % en prosa reservada frente a la referencia en BF16, con una divergencia KL media de aproximadamente 0,019.

Su relevancia actual reside en que permite ejecutar un modelo de 30B con capacidad multimodal en portátiles y equipos de escritorio Mac de 24 GB de memoria unificada en adelante, usando el stack mlx-lm. Es una pieza pensada para experimentación y despliegue local en entornos Apple, no para servidores Linux con GPU NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 30B según el nombre del modelo base; recuento verificado no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 32K según la tabla de hardware de la model card (8K en configuración de 24 GB); valor oficial del modelo base no disponible |
| Tipos de cuantización | 4 bits con mezcla affine 4/6/8 bits, grupo 64, normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura del modelo base Muse-Glimmer-30B (tipo de transformer, mecánica de atención, número de capas o composición del dataset de entrenamiento). Lo que sí se documenta es el proceso de cuantización aplicado por Xylolabs: cuantización post-entrenamiento con método OBS (Optimal Brain Surgeon), que asigna precisiones mixtas de 4, 6 y 8 bits con agrupación de 64 y mantiene las normas, escalas y sesgos en BF16. El pipeline declarado es image-text-to-text y la etiqueta conversacional, lo que indica un modelo ajustado para diálogo multimodal.

No se dispone de información sobre el número de tokens de entrenamiento, si hubo RLHF o DPO, ni sobre innovaciones técnicas específicas del modelo base. La cuantización se evaluó contra la referencia BF16 en WikiText-2 y en prosa reservada, midiendo divergencia KL media y concordancia top-1; estos son los únicos datos de entrenamiento o ajuste disponibles.

## Capacidades

- Generación de texto conversacional con entrada de imagen y texto (pipeline image-text-to-text).
- Comprensión de imágenes combinada con instrucciones en lenguaje natural, orientada a diálogo multi-turno.
- Razonamiento y generación de texto general, según la naturaleza del modelo base, aunque no hay evaluación desglosada disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el campo de idiomas no está documentado.
- Modo de razonamiento explícito (etiquetas think) u otras capacidades especiales: no disponible.

## Casos de uso

- Descripción y análisis de imágenes en local: el modelo procesa una imagen junto a una instrucción y devuelve una descripción o análisis textual, ejecutándose en un Mac con 24 GB o más de memoria unificada mediante mlx_lm.
- Asistente visual para accesibilidad: generación de descripciones detalladas de capturas de pantalla o fotografías en un portátil Apple, con ventanas de contexto de hasta 32K para incluir historial extenso de conversación.
- Extracción de información de documentos escaneados: dado que el pipeline es image-text-to-text, puede usarse para transcribir o resumir el contenido de una imagen en un flujo de trabajo personal sin enviar datos a la nube.
- Prototipado de aplicaciones conversacionales multimodales: un desarrollador puede integrar el modelo en una app macOS o en un script Python con MLX para validar funcionalidades de chat con imagen antes de pasar a infraestructura de producción.
- Evaluación de cuantizaciones y pipelines MLX: con 16,1 GB de pesos y métricas KL y top-1 publicadas frente a BF16, es un caso de estudio para medir el impacto de la cuantización 4 bits en tareas multimodales.
- Inferencia offline en entornos con restricciones de privacidad: al ejecutarse completamente en Apple Silicon sin GPU externa, encaja en escenarios donde los datos de imagen no pueden salir del equipo.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de capacidad (MMLU, HumanEval, GSM8K no están disponibles).

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Prosa reservada KL | Prosa reservada top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (mezcla 4/6/8 bits, g=64) | 16,07 GB | 0,019384 | 94,56 % | 0,019767 | 94,45 % |
| Xylolabs MLX 8-bit | 29,6 GB | 0,001147 | 98,63 % | 0,001155 | 98,68 % |

No se han publicado resultados de benchmarks de tareas (razonamiento, código, matemáticas o visión) en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima: 24 GB para ejecutar la variante de 4 bits con contexto de 8K; 36 GB o más para contexto de 32K, según la tabla de la model card.
- Equipos compatibles documentados: MacBook Pro, Mac mini (24, 36 y 48 GB), Mac Studio (64 y 128 GB) y Mac Studio Ultra (256 GB).
- GPU NVIDIA o AMD: no aplica; los pesos están en formato MLX, diseñado para Apple Silicon, y no se indica soporte para CUDA ni ROCm.
- Opciones de despliegue: mlx_lm (comando `mlx_lm.generate --model Xylolabs/Muse-Glimmer-30B-MLX-4bit --prompt "Hello"`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/Muse-Glimmer-30B-MLX-4bit | 30B (nombre del base) | 32K (8K en 24 GB) | 4 bits mixta 4/6/8 | Apache 2.0 | MLX (Apple Silicon) |
| Xylolabs/Muse-Glimmer-30B-MLX-8bit | 30B (nombre del base) | 32K | 8 bits | Apache 2.0 | MLX (Apple Silicon) |
| meta-models/Muse-Glimmer-30B | 30B (nombre del base) | no disponible | BF16 | Apache 2.0 | no disponible |

Frente a la variante de 8 bits, la de 4 bits ocupa aproximadamente la mitad de espacio (16,07 GB frente a 29,6 GB) a costa de una concordancia top-1 de 94,56 % frente a 98,63 % en WikiText-2. Otros modelos comparables de la misma categoría no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 4 bits introduce una divergencia KL de 0,019 frente a BF16; para tareas sensibles a la precisión puede ser preferible la variante de 8 bits.
- El repositorio está orientado exclusivamente a MLX y Apple Silicon; no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni GPUs NVIDIA.
- La longitud de contexto efectiva se reduce a 8K en equipos de 24 GB de memoria unificada.
- No hay información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- El recuento de parámetros de 30B proviene del nombre del modelo base y no está verificado según el propio aviso del repositorio.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan cláusulas adicionales del modelo base que pudieran aplicar.
- No se publican benchmarks de capacidad; no es posible evaluar su rendimiento en razonamiento, código o visión a partir de los datos disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Variante de 8 bits: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-8bit
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-30b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de referencia del proyecto Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
