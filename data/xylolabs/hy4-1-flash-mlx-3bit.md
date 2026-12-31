# Xylolabs/Hy4.1-flash-MLX-3bit

## Resumen

Hy4.1-flash-MLX-3bit es una cuantización en 3 bits del modelo multimodal Hy4.1-flash de Tencent, publicada por Xylolabs en formato MLX para su uso con el servidor de inferencia oMLX. El modelo base es un Mixture-of-Experts (MoE) de 220.000 millones de parámetros totales, de los cuales solo 12.000 millones están activos por token, y acepta entradas de texto e imagen con una ventana de contexto de hasta 1 millón de tokens.

Esta variante reduce el peso en disco a 113,2 GB, 18,6 GB menos que la versión MLX de 4 bits del mismo autor, a cambio de una mayor divergencia respecto al modelo BF16 original (KL de 0,0637 en respuestas propias y 94,8 % de coincidencia top-1). Está orientada a equipos que trabajan en Apple Silicon o en entornos MLX y necesitan ejecutar un modelo MoE multimodal de gran tamaño con menos memoria que las alternativas de mayor precisión.

La relevancia actual radica en que permite desplegar un modelo de razonamiento multimodal de escala fronteriza en hardware con memoria limitada, manteniendo el soporte de modo thinking, tool calling y flujos agénticos del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, backbone de lenguaje de 42 capas |
| Parametros totales | 220.000 millones (incluye 64.000 millones de parametros Engram) |
| Parametros activos | 12.000 millones por token |
| Longitud de contexto | Hasta 1.000.000 de tokens |
| Tipos de cuantizacion | 3 bits (esta variante); el autor ofrece tambien 4 y 6 bits en MLX, GGUF, NVFP4, INT4, EXL3, Sushi, Basalt y Strata para el modelo base |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 (licencia "other") |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Hy4.1-flash es un transformer MoE con un backbone de lenguaje de 42 capas y 220.000 millones de parámetros totales, de los que 64.000 millones corresponden a parámetros Engram. Solo 12.000 millones de parámetros se activan por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamaño. El modelo acepta de forma nativa texto e imagen y genera texto, con una ventana de contexto de hasta 1 millón de tokens.

La model card del modelo base menciona mejoras en tres áreas: trabajo de conocimiento cotidiano, desarrollo frontend y computer use. También se referencia DFly2.1 para decodificación especulativa y se documentan procesos de cuantización e inferencia en vLLM y SGLang. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Esta variante concreta es una cuantización de 3 bits en formato MLX realizada por Xylolabs mediante su pipeline tensix-bfp-gptq, sin reentrenamiento. La model card publica métricas de divergencia KL respecto al modelo BF16: 0,0637 en respuestas propias, 0,1027 en WikiText-2, 0,0928 en held-out y 0,0612 en modo thinking, con una coincidencia top-1 del 94,8 %.

## Capacidades

- Generación de texto y razonamiento, con modo thinking activable o desactivable mediante el parámetro `reasoning_effort` con valor `no_think`.
- Comprensión de imágenes y texto (pipeline image-text-to-text): el modelo acepta entradas multimodales y produce respuestas textuales.
- Soporte de tool calling y function calling, según las capacidades documentadas del modelo base.
- Capacidades agénticas y de razonamiento multi-paso, incluyendo computer use y desarrollo frontend según las mejoras anunciadas por Tencent.
- Multilingüe limitado a inglés y chino.
- Compatible con API OpenAI a través de oMLX en `http://localhost:8000/v1`.

## Casos de uso

- **Asistencia de programación frontend**: el modelo base anuncia mejoras específicas en desarrollo frontend, por lo que puede generar componentes, maquetación y código de interfaz a partir de descripciones textuales o capturas de pantalla, aprovechando su entrada multimodal.
- **Automatización de computer use**: con soporte de tool calling y razonamiento multi-paso, puede integrarse en agentes que interpretan capturas de pantalla y ejecutan acciones sobre interfaces, un caso de uso destacado por Tencent en la model card.
- **Análisis de documentos extensos**: la ventana de 1 millón de tokens permite procesar informes, contratos o bases de código completas en una sola pasada sin fragmentación agresiva, manteniendo coherencia entre secciones.
- **Atención al cliente multimodal en inglés y chino**: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, fotos de productos) en los dos idiomas soportados, aunque no cubre otros idiomas.
- **Razonamiento con modo thinking para tareas analíticas**: activando el modo thinking se obtienen trazas de razonamiento para problemas de matemáticas, lógica o planificación; desactivándolo se reduce la latencia en tareas simples.
- **Prototipado local en Apple Silicon**: al estar en formato MLX y requerir 113,2 GB de pesos, es adecuado para equipos con Mac de memoria unificada alta que quieran evaluar un MoE multimodal de gran escala sin infraestructura de servidor.
- **Generación de código en pipelines de CI/CD**: mediante la API compatible con OpenAI de oMLX, puede conectarse a herramientas de revisión de código o generación de tests, siempre que el hardware disponga de memoria suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de fidelidad de la cuantización respecto al modelo BF16:

| Cuantizacion | Tamano | KL respuestas propias | KL WikiText-2 | KL held-out | KL thinking | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 113,2 GB | 0,0637 | 0,1027 | 0,0928 | 0,0612 | 94,8 % |
| Xylolabs MLX 4-bit | 131,8 GB | 0,0182 | 0,0344 | 0,0395 | 0,0177 | 97,2 % |
| Xylolabs MLX 6-bit | 184,7 GB | 0,0039 | 0,0083 | 0,0134 | 0,0037 | 98,7 % |

## Requisitos de hardware

- **VRAM/memoria para inferencia**: 113,2 GB solo para los pesos, más el espacio adicional para el contexto. Con contexto largo la memoria requerida crece de forma significativa.
- **GPU recomendadas**: el formato es MLX, orientado a Apple Silicon con memoria unificada; la model card menciona también ejecución en GPU NVIDIA mediante MLX CUDA (versiones 0.32.5 y 0.33.0), con la advertencia de usar `--max-concurrent-requests 1` y reducir los chunks de prompt de 4.096 a 2.048 tokens en CUDA 0.32.5.
- **¿Cabe en GPU de consumo?**: no en su formato MLX de 113,2 GB. La model card sugiere alternativas GGUF del mismo autor: `IQ3_XXS` para una tarjeta de 24 GB con 64 GB de RAM e `IQ3_S` para una tarjeta de 32 GB (calculado, no ejecutado).
- **Opciones de despliegue**: oMLX 0.8.9 o superior (servidor compatible con API OpenAI), y para el modelo base vLLM y SGLang. Existen formatos alternativos del mismo autor en GGUF, NVFP4, INT4, EXL3, Sushi, Basalt y Strata.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hy4.1-flash-MLX-3bit (este) | 220.000 M totales / 12.000 M activos | 1.000.000 tokens | Tencent Hy License 1.0 | MLX safetensors | Cuantizacion 3 bits, 113,2 GB, KL 0,0637 |
| Hy4.1-flash-MLX-4bit | 220.000 M totales / 12.000 M activos | 1.000.000 tokens | Tencent Hy License 1.0 | MLX safetensors | 131,8 GB, KL 0,0182, top-1 97,2 % |
| Hy4.1-flash-MLX-6bit | 220.000 M totales / 12.000 M activos | 1.000.000 tokens | Tencent Hy License 1.0 | MLX safetensors | 184,7 GB, KL 0,0039, top-1 98,7 % |
| Hy4.1-flash (base) | 220.000 M totales / 12.000 M activos | 1.000.000 tokens | Tencent Hy License 1.0 | safetensors | Modelo original de Tencent en BF16 |

No se dispone en la información proporcionada de comparativas con modelos de otros fabricantes de la misma categoría.

## Limitaciones y advertencias

- **Pérdida de precisión por cuantización**: la divergencia KL de 0,0637 y la coincidencia top-1 del 94,8 % implican que aproximadamente 1 de cada 20 tokens difiere del modelo BF16; para tareas sensibles a la precisión conviene usar las variantes de 4 o 6 bits.
- **Memoria muy elevada**: 113,2 GB de pesos más contexto hacen inviable su ejecución en GPU de consumo; la model card remite a formatos GGUF de menor tamaño para tarjetas de 24 o 32 GB.
- **Idiomas limitados**: solo inglés y chino; no hay soporte declarado para castellano ni otros idiomas.
- **Licencia restrictiva**: Tencent Hy License, Version 1.0, con condiciones propias que deben revisarse antes de cualquier uso comercial; no es una licencia open source estándar.
- **Riesgo de alucinación**: no se han publicado evaluaciones de fiabilidad factual en la información disponible; como todo modelo generativo, puede producir contenido incorrecto, especialmente en modo thinking con cadenas de razonamiento largas.
- **Advertencias de ejecución en NVIDIA**: con MLX CUDA 0.32.5 y 0.33.0 se mezclan peticiones concurrentes, por lo que hay que limitar la concurrencia a 1 y reducir el tamaño de los chunks de prompt.
- **Sesgos**: no se documentan sesgos conocidos en la información proporcionada.
- **Recuento de parámetros**: la model card advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- [Hugging Face: Xylolabs/Hy4.1-flash-MLX-3bit](https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-3bit)
- [Modelo base: tencent/Hy4.1-flash](https://huggingface.co/tencent/Hy4.1-flash)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/hy4.1-flash-mlx-3bit/)
- [oMLX (repositorio)](https://github.com/jundot/omlx)
- [Variante GGUF](https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF)
- [Variante NVFP4](https://huggingface.co/Xylolabs/Hy4.1-flash-NVFP4)
- [Variante INT4](https://huggingface.co/Xylolabs/Hy4.1-flash-INT4)
- [Variante EXL3](https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-3.0bpw)
- [Variante Sushi](https://huggingface.co/Xylolabs/Hy4.1-flash-Sushi-STQ-4bpw)
- [Variante Basalt](https://huggingface.co/Xylolabs/Hy4.1-flash-Basalt)
- [Variante Strata](https://huggingface.co/Xylolabs/Hy4.1-flash-Strata)
- [MLX 4-bit](https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-4bit)
- [MLX 6-bit](https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-6bit)
- [Web oficial de Hy4.1-flash](https://hy.tencent.ai/research/hy4-flash)
- [GitHub de Tencent Hy4.1-flash](https://github.com/Tencent-Hunyuan/Hy4.1-flash)
- [ModelScope de Hy4.1-flash](https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash)
- [AtomGit de Hy4.1-flash](https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash)
- [Repositorio tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [README en chino del modelo base](https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md)
