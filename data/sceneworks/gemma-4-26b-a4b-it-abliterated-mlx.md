# SceneWorks/gemma-4-26b-a4b-it-abliterated-mlx

## Resumen

SceneWorks/gemma-4-26b-a4b-it-abliterated-mlx es una cuantización en formato MLX del modelo huihui-ai/Huihui-gemma-4-26B-A4B-it-abliterated, que a su vez deriva de google/gemma-4-26B-A4B-it. El modelo base es un modelo multimodal de tipo imagen-texto-a-texto con arquitectura MoE (Mixture of Experts), con 26.000 millones de parámetros totales y aproximadamente 4.000 millones de parámetros activos por token, según se deduce de la nomenclatura "26B-A4B". La versión de huihui-ai aplica la técnica de "abliteration" para eliminar los mecanismos de rechazo del modelo original.

Este repositorio concreto proporciona tres carpetas de pesos completas (q4, q8 y bf16) optimizadas para mlx-llm, la biblioteca de inferencia de Apple Silicon. La cuantización q4 usa grupos afines de 64 bits con proyecciones del decodificador y bancos de expertos MoE a 4 bits, mientras que el codificador de visión, el proyector de visión, el router, las normas y los escalares permanecen en bf16. Es relevante porque permite ejecutar un modelo multimodal MoE de 26B en hardware Apple Silicon con requisitos de memoria reducidos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen-texto-a-texto) |
| Parametros totales | 26B (según nomenclatura del modelo) |
| Parametros activos | ~4B (según nomenclatura "A4B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 (grupos afines de 64), q8 (grupos afines de 64), bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con capacidades multimodales de visión y lenguaje. La nomenclatura "26B-A4B" indica 26.000 millones de parámetros totales con aproximadamente 4.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. Incluye un codificador de visión y un proyector de visión que permanecen en bf16 incluso en las versiones cuantizadas q4 y q8.

La versión de huihui-ai aplica abliteration sobre el modelo oficial de Google, eliminando las direcciones de activación asociadas al rechazo. El repositorio incluye un archivo `DIFFERENCES_FROM_OFFICIAL.json` que lista cada tensor en el que la fuente difiere de google/gemma-4-26B-A4B-it; ninguno de esos cambios afecta al codificador de visión, al proyector de visión ni al embedding de tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen-texto-a-texto).
- Procesamiento de imágenes mediante codificador y proyector de visión en bf16.
- Arquitectura MoE con activación selectiva de expertos (~4B activos de 26B totales).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento (etiquetas think): no disponible.
- El ajuste de abliteration elimina los mecanismos de rechazo del modelo original.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX con cuantización q4 permite ejecutar un modelo multimodal MoE de 26B en equipos con memoria unificada, usando mlx-llm como motor de inferencia.
- Análisis de imágenes en local: el codificador y proyector de visión en bf16 permiten tareas de descripción, extracción de información y respuesta a preguntas sobre imágenes sin enviar datos a la nube.
- Prototipado de aplicaciones multimodales: la disponibilidad de tres niveles de cuantización (q4, q8, bf16) permite ajustar el equilibrio entre calidad y consumo de memoria según el entorno de desarrollo.
- Investigación sobre modelos MoE: el repositorio incluye `SOURCE_REVISION.json` y `DIFFERENCES_FROM_OFFICIAL.json`, lo que facilita la reproducibilidad y el análisis de las diferencias respecto al modelo oficial de Google.
- Evaluación de modelos sin restricciones de contenido: la variante abliterated es útil para investigar el comportamiento de modelos sin mecanismos de rechazo, con las advertencias de seguridad correspondientes.
- Despliegue en pipelines de procesamiento de documentos con imágenes: combinando entrada de imagen y texto para tareas de extracción estructurada, siempre que el hardware sea compatible con MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio completo ocupa 95,3 GB, pero cada carpeta es una instantánea independiente. La carpeta q4 (4 bits en decodificador y expertos, 8 bits en embedding) es la más ligera; la bf16 es la más pesada.
- Hardware objetivo: Apple Silicon (MLX). El formato MLX affine de grupos de 64 está pensado para mlx-llm; otro software puede no cargarlo.
- GPU recomendadas: no disponible para hardware NVIDIA; el formato está orientado a Apple Silicon.
- Cabe en GPU de consumo: depende de la memoria unificada del equipo Apple; con q4 es viable en equipos de memoria unificada alta, aunque no se especifica el mínimo exacto.
- Opciones de despliegue: mlx-llm (SceneWorks/inference). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| SceneWorks/gemma-4-26b-a4b-it-abliterated-mlx | 26B totales / ~4B activos | no disponible | Apache-2.0 | safetensors (MLX) |
| huihui-ai/Huihui-gemma-4-26B-A4B-it-abliterated | 26B totales / ~4B activos | no disponible | Apache-2.0 | safetensors |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos | no disponible | no disponible | safetensors |

La diferencia principal entre estas tres variantes es el formato y el ajuste: el repositorio de SceneWorks cuantiza para MLX, huihui-ai aplica abliteration sobre el modelo oficial, y google/gemma-4-26B-A4B-it es la versión oficial sin modificar.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o dañino; requiere filtros adicionales en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas para esta variante.
- La cuantización q4 y q8 puede degradar la calidad respecto a bf16; se recomienda validar la tarea concreta antes de usar q4 en producción.
- Los formatos q4 y q8 usan grupos afines de 64 de MLX y están pensados para mlx-llm; otro software puede no cargarlos correctamente.
- Licencia Apache-2.0 en este repositorio, pero conviene verificar las condiciones de la licencia del modelo base oficial de Google antes de uso comercial.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni benchmarks.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SceneWorks/gemma-4-26b-a4b-it-abliterated-mlx
- Modelo base (huihui-ai): https://huggingface.co/huihui-ai/Huihui-gemma-4-26B-A4B-it-abliterated
- Revisión del modelo base: https://huggingface.co/huihui-ai/Huihui-gemma-4-26B-A4B-it-abliterated/tree/bfa658000df7d734e0946595ab832abb7e34b1be
- Modelo oficial de Google: google/gemma-4-26B-A4B-it (referenciado en la model card, sin URL directa proporcionada)
