# Xylolabs/Kolibri-1.1-MLX-8bit

## Resumen

Kolibri-1.1-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo Kolibri-1.1 de Aleph-Alpha, publicada por Xylolabs para su ejecución en hardware Apple Silicon mediante la librería `mlx-lm`. El modelo mantiene la arquitectura MoE del original y está orientado a generación de texto conversacional en alemán e inglés, con una ventana de contexto de 256K tokens. El repositorio ocupa 79,9 GB y está distribuido en `safetensors` bajo MLX.

La relevancia de esta ficha radica en que permite ejecutar el modelo base en equipos con memoria unificada (Mac Studio M5 Max de 128 GB o M5 Ultra desde 96 GB) sin una GPU NVIDIA, manteniendo un acuerdo de top-1 con los pesos BF16 originales superior al 92 % en los conjuntos de evaluación reportados por Xylolabs. La licencia Apache 2.0 y la naturaleza MoE del original convierten a Kolibri-1.1 en una alternativa abierta para despliegues multilingües de contexto largo en entornos macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; cuantización MLX 8-bit |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | 8-bit MLX (existe también variante 4-bit de 43,6 GB) |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

Kolibri-1.1-MLX-8bit es una cuantización a 8 bits realizada por Xylolabs sobre el modelo original `Aleph-Alpha/Kolibri-1.1`, que sigue una arquitectura transformer con capas MoE. La model card referencia explícitamente la etiqueta `moe`, pero no detalla el número de expertos, la proporción de parámetros activos ni la distribución de capas densas. Los pesos se han convertido al formato MLX y cuantizado con la herramienta de Xylolabs, lo que permite un tamaño de fichero de 79,85 GB frente a las decenas o cientos de gigabytes que ocuparían los pesos BF16 originales.

No hay información disponible sobre el dataset de entrenamiento, número de tokens, composición de datos o si se aplicaron técnicas de alineación como RLHF o DPO. La precisión reportada por Xylolabs se mide frente a los pesos BF16 originales: KL divergence de 0,037 en WikiText-2, 0,030 en Chat, 0,035 en Held-out y 0,024 en alemán, con acuerdos top-1 del 92,94 %, 94,04 %, 92,49 % y 93,47 % respectivamente. Bajo el contexto de cuantización, esto indica una pérdida mínima de fidelidad frente al modelo padre.

## Capacidades

- Generación de texto conversacional multi-turno en alemán e inglés.
- Razonamiento de largo alcance gracias a la ventana de contexto de 256K tokens.
- Inferencia sobre Apple Silicon con memoria unificada, sin necesidad de GPU NVIDIA.
- Uso como modelo base cuantizado para ajuste fino con MLX (`mlx-lm`) y adaptadores LoRA.
- Aplicaciones de chat documental con contexto extenso.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento explícitos en la model card.
- No se documentan capacidades multimodales (visión, audio) ni agentes autónomos.

## Casos de uso

- Chat conversacional local en Mac Studio: ejecutar Kolibri 8-bit mediante `mlx_lm.chat` con hasta 256K tokens de contexto para atención al cliente o asistencia personal en alemán e inglés, manteniendo los datos en el equipo sin salida a la nube.
- Análisis de documentos largos: contratos, informes técnicos o transcripciones de larga duración que superan la ventana típica de 8K–32K, aprovechando la ventana de 256K para resúmenes y preguntas-respuestas sobre el texto completo.
- Asistentes de programación y documentación: generación de explicaciones y snippets en inglés y alemán en entornos macOS, sin depender de proveedores externos.
- Prototipado de POCs de IA en investigación con presupuesto de hardware limitado: usar la variante 4-bit (43,6 GB) en un Mac Studio M5 Max de 64 GB para experimentar con un MoE de gran tamaño antes de escalar a infraestructura NVIDIA.
- Inferencia con memoria unificada como alternativa a H100: despliegues en equipos M5 Ultra de 96 GB o más, donde la versión 8-bit ocupa 79,9 GB del pool unificado y libera la GPU del sistema para otras tareas.
- Evaluación de cuantización y destilación: usar la tabla de KL/top-1 frente a BF16 para validar técnicas de cuantización en proyectos que necesiten reproducir el modelo original con menor huella de memoria.

## Benchmarks y rendimiento

Xylolabs no publica MMLU, HumanEval ni GSM8K; publica métricas de fidelidad frente a los pesos BF16 originales (KL divergence y top-1 agreement):

| Modelo | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Aleman KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 79,85 GB | 0,037269 | 92,94 % | 0,030178 | 94,04 % | 0,034909 | 92,49 % | 0,024459 | 93,47 % |
| Xylolabs MLX 4-bit | 43,61 GB | 0,049350 | 91,22 % | 0,041060 | 92,37 % | 0,047258 | 90,35 % | 0,036535 | 91,76 % |

## Requisitos de hardware

- Memoria unificada mínima para 8-bit: 96 GB (Mac Studio M5 Ultra). Recomendado 128 GB (Mac Studio M5 Max) para dejar margen a la caché KV de 256K de contexto.
- Alternativa 4-bit de 43,6 GB: cabe en Mac Studio M5 Max de 64 GB con contexto completo.
- GPU NVIDIA: la model card no documenta ejecución en CUDA; la conversión MLX está orientada a Apple Silicon.
- No cabe en GPUs de consumo estándar (RTX 4090 de 24 GB) ni en portátiles Apple con menos de 64 GB.
- Despliegue: `mlx-lm==0.32.2` con `mlx_lm.generate` y `mlx_lm.chat`, usando `--trust-remote-code`. No hay información sobre vLLM, llama.cpp, Ollama o TGI para este fichero.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---:|---|
| Xylolabs/Kolibri-1.1-MLX-8bit | MoE, totales no disponibles | 256K | Apache 2.0 | Hugging Face (MLX) | KL/top-1 frente a BF16 documentados arriba |
| Xylolabs/Kolibri-1.1-MLX-4bit | MoE, totales no disponibles | 256K | Apache 2.0 | Hugging Face (MLX) | KL 0,049 / top-1 91,2 % en WikiText-2 |
| Aleph-Alpha/Kolibri-1.1 (BF16) | no disponible | 256K (asumido) | Apache 2.0 | Hugging Face | Reference original de las métricas |
| Otros MoE abiertos de contexto largo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta alemán e inglés; los idiomas taggeados son `de` y `en`, por lo que el rendimiento en castellano u otros idiomas no está avalado.
- La cuantización 8-bit introduce una pérdida de fidelidad no nula frente a BF16 (KL de 0,037 en WikiText-2); para tareas muy sensibles puede ser preferible el modelo original.
- El modelo hereda los sesgos, riesgos de alucinación y limitaciones del modelo base `Aleph-Alpha/Kolibri-1.1`; la model card no documenta filtros de seguridad adicionales.
- Requiere `--trust-remote-code`, lo que implica ejecutar código del repositorio; conviene auditar los scripts antes de desplegar en producción.
- Restringido de facto a Apple Silicon: no hay ruta de ejecución CUDA documentada para este fichero cuantizado.
- No se documentan capacidades de tool calling, function calling ni agentes; si se necesitan, hay que construir el envoltorio externo.
- La licencia Apache 2.0 permite uso comercial, pero se deben conservar los avisos del modelo original y del `NOTICE` que cita el autor.
- Los benchmarks publicados son de fidelidad de cuantización, no de calidad de tarea (MMLU, HumanEval, GSM8K); no hay evidencia directa de rendimiento en tareas downstream.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-8bit
- Modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- Variante 4-bit: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-4bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/kolibri-1.1-mlx-8bit/
- Repositorio MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio de conversión/benchmarks de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-8bit/resolve/main/BENCHMARKS.md
- Gráfico de KL por tamaño: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-8bit/resolve/main/accuracy-kl-dark.png
- Gráfico de top-1 por tamaño: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-8bit/resolve/main/accuracy-top1-dark.png
