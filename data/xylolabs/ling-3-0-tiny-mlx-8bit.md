# Xylolabs/Ling-3.0-tiny-MLX-8bit

## Resumen
Ling-3.0-tiny-MLX-8bit es una cuantización en 8 bits para el runtime MLX de Apple Silicon del modelo inclusionAI/Ling-3.0-tiny, publicada por Xylolabs. Su objetivo es ejecutar Ling-3.0-tiny en Macs con memoria unificada, reduciendo el peso del repositorio a 8,868 GB y manteniendo una divergencia KL media de 0,011073 y un 95,44 % de acuerdo top-1 con la referencia BF16 en WikiText-2, además de 6/7 en comprobaciones de respuesta.

El modelo utiliza la arquitectura bailing_hybrid indicada en las etiquetas del repositorio, aunque no se publica información detallada sobre el entrenamiento, dimensiones exactas o datos lingüísticos del modelo original. La licencia MIT permite uso comercial sin restricciones adicionales, y el pipeline declarado es text-generation.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (transformer híbrido, según etiquetas) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 32K tokens (según compatibilidad de hardware declarada; no se especifica capacidad oficial del modelo base) |
| Tipos de cuantización | 8-bit (MLX); el ecosistema Xylolabs ofrece variantes 3, 4 y 6-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX con safetensors (8,9 GB) |

## Arquitectura y entrenamiento
Ling-3.0-tiny-MLX-8bit mantiene la arquitectura bailing_hybrid del modelo base inclusionAI/Ling-3.0-tiny, que emplea código personalizado (custom_code). La model card no incluye información sobre número de capas, dimensión oculta, número de cabezas, datos de entrenamiento, técnicas de alineación como RLHF o DPO, ni innovaciones técnicas concretas. La cuantización en MLX se ha validado mediante divergencia KL y acuerdo top-1 frente a BF16 en WikiText-2, chat y prosa no vista.

No hay datos disponibles sobre el proceso de entrenamiento del modelo original ni sobre el procedimiento de cuantización (por ejemplo, si se aplicó calibración específica o métodos de cuantización post-entrenamiento).

## Capacidades
- Generación de texto y conversación multi-turno, según la etiqueta `conversational`.
- Razonamiento y generación de contenido en texto plano.
- Soporte de contextos largos de hasta 32K tokens en hardware con al menos 24 GB de memoria unificada.
- Ejecución optimizada en Apple Silicon mediante MLX y la librería `mlx-lm`.
- No se dispone de información sobre tool calling, function calling, agentes, capacidades multimodales ni modo de razonamiento explícito (etiquetas think).

## Casos de uso
- Asistentes conversacionales en local para desarrolladores en Mac: permite mantener conversaciones con contexto de 32K tokens en equipos con 24 GB o más de memoria unificada sin depender de la nube.
- Generación de texto en prototipos de aplicaciones macOS: uso de `mlx_lm.generate` para integrar generación de texto en herramientas nativas con modelos en formato MLX.
- Procesamiento de documentos largos: resumir o extraer información de textos de hasta 32K tokens, adecuado para informes, contratos o documentación técnica en entornos locales.
- Evaluación de cuantizaciones: con métricas KL y top-1 publicadas frente a BF16, sirve como referencia para comparar fidelidad de otras cuantizaciones en el ecosistema MLX.
- Desarrollo de asistentes de edición de contenidos: generación y reescritura de texto en una aplicación de escritorio para Mac con latencia local y sin costes de API.
- Laboratorio de investigación en Apple Silicon: modelo de tamaño reducido (repo de 8,9 GB) para experimentar con arquitectura bailing_hybrid y contextos de 32K en hardware de gama alta de Apple.
- Demostraciones offline: su licencia MIT y formato MLX permiten ejecutar demostraciones en ferias o entornos sin conexión en portátiles Mac.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas generales (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas de fidelidad frente a la referencia BF16:

| Cuantización Xylolabs | Tamaño (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **MLX 8-bit** | 8,868 | 0,011073 | 95,44 % | 0,005724 | 96,97 % | 0,008039 | 95,87 % | 6/7 |
| MLX 6-bit | 6,607 | 0,016817 | 94,14 % | 0,008599 | 96,29 % | 0,012662 | 94,72 % | 6/7 |
| MLX 4-bit (<4,5 bpw) | 5,521 | 0,061203 | 89,65 % | 0,027711 | 93,25 % | 0,038613 | 90,60 % | 6/7 |
| MLX 3-bit (<4,5 bpw) | 4,062 | 0,189333 | 81,98 % | 0,090432 | 87,89 % | 0,130691 | 83,74 % | 6/7 |

## Requisitos de hardware
- Memoria unificada mínima: 16 GB en MacBook Air o Mac mini para la variante 8-bit con contexto de 8K.
- Memoria unificada recomendada: 24 GB o más (MacBook Pro o Mac mini) para contexto de 32K; compatible hasta Mac Studio Ultra de 256 GB.
- No está diseñado para GPUs NVIDIA; la cuantización MLX está orientada a Apple Silicon.
- Despliegue: `mlx_lm.generate --model Xylolabs/Ling-3.0-tiny-MLX-8bit --prompt "Hello"` o integración con la librería `mlx-lm`.
- Latencia y throughput: no disponibles.
- Alternativa para entornos con menos memoria: variantes 6-bit, 4-bit y 3-bit del mismo modelo, con repositorios separados.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño (GB) | KL WikiText-2 | Top-1 | Licencia | Hardware objetivo |
|---|---|---:|---:|---:|---|---|
| Xylolabs Ling-3.0-tiny 8-bit | 8-bit MLX BPW alto | 8,868 | 0,011073 | 95,44 % | MIT | Apple Silicon |
| Xylolabs Ling-3.0-tiny 6-bit | 6-bit MLX | 6,607 | 0,016817 | 94,14 % | MIT | Apple Silicon |
| Xylolabs Ling-3.0-tiny 4-bit | 4-bit MLX | 5,521 | 0,061203 | 89,65 % | MIT | Apple Silicon, menor memoria |
| Xylolabs Ling-3.0-tiny 3-bit | 3-bit MLX | 4,062 | 0,189333 | 81,98 % | MIT | Apple Silicon, equipos limitados |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; no se especifica composición del corpus de entrenamiento.
- Riesgo de alucinación: no cuantificado; el modelo no ha publicado evaluaciones de tareas de conocimiento general.
- Idiomas: no se especifica cobertura lingüística.
- Restricciones de licencia: licencia MIT, sin restricciones conocidas para uso comercial y redistribución.
- El contenedor indica que el recuento de parámetros no está verificado; no se puede inferir el tamaño de pesos ni la VRAM a partir de las etiquetas.
- La arquitectura bailing_hybrid requiere `custom_code` y la librería MLX; no es portable directamente a otros runtimes sin conversión.
- La cuantización a 8 bits introduce pequeñas desviaciones frente a BF16 (KL 0,011 en WikiText-2) y acierta en 6 de 7 comprobaciones de respuesta; para tareas de precisión crítica conviene validar con datos propios.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Variante 4-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-3bit
- Guía de Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.0-tiny-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
