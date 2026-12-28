# Xylolabs/gemma-4-12B-it-MLX-6bit

## Resumen

Gemma 4 12B IT es el modelo de lenguaje instructivo de 12.000 millones de parámetros desarrollado por Google, y esta ficha cubre la cuantización de 6 bits publicada por Xylolabs en formato MLX (`Xylolabs/gemma-4-12B-it-MLX-6bit`), pensada para ejecutarse con `mlx-lm` en Apple Silicon. El modelo base resuelve tareas de generación de texto y conversación, y esta versión comprimida reduce el peso de los pesos a 9,676 GB manteniendo una fidelidad del 85,1 % de acuerdo top-1 con el modelo BF16 original y una divergencia KL media de 0,2952.

La relevancia de esta publicación es práctica: permite desplegar un modelo de 12B en un Mac con 16 GB de memoria unificada, algo inviable con los pesos BF16. La cuantización se realizó con la metodología propia de Xylolabs (tensix-bfp-gptq), que según la model card obtiene métricas de fidelidad notablemente mejores que cuantizaciones de terceros de 3 bits (0,2952 KL frente a 6,7379 KL en la alternativa de 3 bits de salohcin714).

El repositorio acumula 886 descargas en tres semanas desde su publicación el 8 de diciembre de 2026 y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como `gemma4_unified`; no se detalla en la informacion proporcionada) |
| Parametros totales | 12B (segun el nombre del modelo base `google/gemma-4-12B-it`; el recuento del repositorio no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (pesos MLX); existen versiones hermanas de 3, 4 y 8 bits del mismo publicador |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`), pensado para `mlx-lm` |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base `google/gemma-4-12B-it`. La etiqueta de arquitectura registrada en el repositorio es `gemma4_unified`, y el pipeline es `text-generation` con la libreria `mlx`. No se indican número de tokens de entrenamiento, composición del dataset, ni métodos de alineación como RLHF o DPO.

Lo único documentado es el proceso de cuantización: Xylolabs aplicó su pipeline `tensix-bfp-gptq` para generar pesos de 6 bits en formato MLX. El resultado ocupa 9,676 GB y se evalúa frente al modelo BF16 en WikiText-2, texto de chat y texto retenido, midiendo divergencia KL media (0,2952) y acuerdo top-1 (85,1 %). La model card compara estos valores con sus propias versiones de 3, 4 y 8 bits, y con una cuantización de 3 bits de salohcin714 (KL 6,7379, top-1 16,9 %), que queda muy por detrás.

## Capacidades

- Generación de texto conversacional en modo instructivo (`-it`), según el pipeline declarado.
- Ejecución en Apple Silicon mediante `mlx-lm` (quickstart con `mlx_lm.generate`).
- Compatibilidad con agentes de programación: la model card incluye un prompt pensado para que un agente de código ejecute el modelo automáticamente.
- No se documentan capacidades específicas de razonamiento, código, matemáticas, tool calling, visión, audio, modo thinking ni multilingüismo. La información disponible no permite confirmarlas ni descartarlas.

## Casos de uso

- **Asistente local en Mac**: el modelo cabe en un Mac de 16 GB de memoria unificada (9,676 GB de pesos), lo que permite ejecutar un modelo de 12B en local sin GPU dedicada ni conexión a la nube, usando `mlx_lm.generate` o `mlx-lm` como librería.
- **Prototipado de chat instructivo en Apple Silicon**: el sufijo `-it` indica formato instructivo, adecuado para conversaciones multi-turno en aplicaciones de escritorio o notebooks en Mac.
- **Evaluación de cuantizaciones**: el repositorio publica métricas KL y top-1 frente al BF16, lo que lo convierte en una referencia útil para comparar esquemas de cuantización MLX en investigación sobre inferencia local.
- **Integración en pipelines de agentes de código**: la model card incluye un prompt para que un agente instale y ejecute el modelo automáticamente, pensado para flujos de `mlx-lm` reproducibles.
- **Inferencia offline con requisitos de privacidad**: al ejecutarse en local con MLX, el modelo es adecuado para escenarios donde los datos no pueden salir del dispositivo.
- **Selección de compromiso tamaño/fidelidad**: con un 85,1 % de acuerdo top-1 frente a BF16, es una opción razonable cuando se requiere casi la calidad del original con un 24 % menos de peso (9,676 GB frente a los pesos BF16 equivalentes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). La model card sí publica métricas de fidelidad de cuantización:

| Cuantizacion | Tamano (GB) | KL media | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 5,071 | 2,0230 | 53,6 % |
| salohcin714 MLX 3-bit | 5,211 | 6,7379 | 16,9 % |
| Xylolabs MLX 4-bit | 6,896 | 0,8527 | 70,3 % |
| **Xylolabs MLX 6-bit** | **9,676** | **0,2952** | **85,1 %** |
| Xylolabs MLX 8-bit | 12,652 | 0,2192 | 87,5 % |

Las métricas KL y top-1 se comparan con el modelo BF16 sobre WikiText-2, chat y texto retenido. Menor KL y mayor top-1 son mejores.

## Requisitos de hardware

- **VRAM/memoria**: 9,676 GB de pesos; la model card indica que caben en un Mac con 16 GB de memoria unificada.
- **GPU recomendadas**: no disponibles en la información proporcionada; el formato MLX está orientado a Apple Silicon (series M).
- **Consumer GPU**: no se documenta compatibilidad con GPU NVIDIA o AMD mediante este repositorio; requiere Apple Silicon con `mlx-lm`.
- **Despliegue**: `mlx-lm==0.32.2` (comando `mlx_lm.generate --model Xylolabs/gemma-4-12B-it-MLX-6bit`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | KL / Top-1 vs BF16 | Licencia |
|---|---|---|---|---|---|
| Xylolabs gemma-4-12B-it-MLX-6bit | 12B (base) | no disponible | 6 bits | 0,2952 / 85,1 % | Apache 2.0 |
| Xylolabs gemma-4-12B-it-MLX-4bit | 12B (base) | no disponible | 4 bits | 0,8527 / 70,3 % | Apache 2.0 (segun repositorio) |
| Xylolabs gemma-4-12B-it-MLX-8bit | 12B (base) | no disponible | 8 bits | 0,2192 / 87,5 % | Apache 2.0 (segun repositorio) |
| salohcin714 gemma-4-12B-it-3bit-mlx | 12B (base) | no disponible | 3 bits | 6,7379 / 16,9 % | no disponible |

No se dispone de comparativas con modelos de otras familias de 12B en la información proporcionada.

## Limitaciones y advertencias

- **Pérdida de fidelidad**: la cuantización de 6 bits mantiene un 85,1 % de acuerdo top-1 con el BF16; un 14,9 % de las predicciones de siguiente token difieren, lo que puede acumularse en generaciones largas.
- **Hardware restringido**: el formato MLX y la libreria `mlx-lm` implican Apple Silicon; no se documenta soporte para CUDA ni para otros runtimes.
- **Datos de arquitectura y entrenamiento ausentes**: no se documentan arquitectura interna, contexto, idiomas ni proceso de alineación; cualquier decisión de producción debe verificarse contra la ficha del modelo base `google/gemma-4-12B-it`.
- **Idiomas desconocidos**: no hay declaración de idiomas soportados, por lo que el rendimiento multilingüe no está garantizado.
- **Riesgo de alucinación**: no documentado en la model card; aplica el riesgo genérico de cualquier modelo instructivo de 12B sin benchmarks publicados.
- **Versión de dependencia fijada**: el quickstart fija `mlx-lm==0.32.2`; otras versiones pueden no ser compatibles.
- **Licencia**: Apache 2.0 en este repositorio, pero conviene revisar la licencia y los términos del modelo base de Google, que pueden imponer condiciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-12b-it-mlx-6bit/
- Repositorio del método de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Cuantización hermana 3-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-3bit
- Cuantización hermana 4-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit
- Cuantización hermana 8-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-8bit
- Cuantización de referencia de terceros: https://huggingface.co/salohcin714/gemma-4-12B-it-3bit-mlx
- Notas de benchmarks: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-6bit/blob/main/BENCHMARKS.md
