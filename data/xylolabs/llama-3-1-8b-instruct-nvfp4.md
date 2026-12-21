# Xylolabs/Llama-3.1-8B-Instruct-NVFP4

## Resumen

Llama-3.1-8B-Instruct-NVFP4 es una versión cuantizada en formato NVFP4 (FP4 de 4 bits con escalas de bloque) del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs. El modelo base es un transformer denso de 8.000 millones de parámetros con una ventana de contexto de 128.000 tokens, orientado a generación de texto conversacional e instrucciones. Esta variante cuantizada reduce el peso del repositorio a 6,03 GB, lo que facilita su despliegue en GPUs con soporte nativo para FP4 (arquitecturas Blackwell de NVIDIA) mediante vLLM.

La relevancia de esta ficha radica en que ofrece una alternativa de bajo coste de memoria para servir un modelo instructivo consolidado en entornos de producción, manteniendo una fidelidad medida frente a la referencia BF16 con una divergencia KL media de 0,032744 en WikiText-2 y un 91,78 % de coincidencia top-1. La cuantización afecta a 224 proyecciones lineales y se ha generado con el flujo OBS/GPTQ de ModelOpt.

El modelo conserva la licencia Llama 3.1 Community License del modelo original y está pensado para usuarios que necesitan ejecutar Llama 3.1 8B Instruct con menor huella de VRAM y mayor throughput en hardware compatible con NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1) |
| Parametros totales | 8.000 millones (modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (según modelo base) |
| Tipos de cuantizacion | NVFP4 (4 bits, escalas de bloque), 224 proyecciones lineales cuantizadas |
| Idiomas soportados | no disponible (el modelo base soporta inglés y multilingüe oficial de Llama 3.1) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantización NVFP4 del checkpoint meta-llama/Llama-3.1-8B-Instruct (revisión `0e9e39f2`). La arquitectura subyacente es un transformer denso de tipo Llama 3.1 con 8.000 millones de parámetros, atención con RoPE y ventana de contexto de 128.000 tokens. La cuantización se ha aplicado a 224 proyecciones lineales mediante el pipeline OBS/GPTQ de ModelOpt, generando pesos en formato NVFP4 con escalas de bloque.

No se dispone de información sobre el proceso de entrenamiento original más allá de lo publicado por Meta en la model card del modelo base. La model card de Xylolabs indica que los pesos cuantizados se publicaron el 7 de diciembre de 2026 junto con métricas KL frente a la referencia BF16, un CSV y gráficas de precisión frente a tamaño de archivo.

## Capacidades

- Generación de texto conversacional e instrucciones en inglés y otros idiomas del modelo base.
- Razonamiento multi-paso y respuesta a preguntas.
- Generación de código y tareas de programación (heredadas del modelo base Llama 3.1 8B Instruct).
- Soporte de tool calling y function calling (capacidad del modelo base Llama 3.1).
- Soporte de agentes y razonamiento multi-paso (capacidad del modelo base).
- Capacidades multilingües según la model card del modelo base (no detalladas en esta ficha).
- Compatible con endpoints y text-generation-inference según las etiquetas del repositorio.
- No se ha documentado modo de razonamiento explícito ni capacidades de visión o audio en esta variante.

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a los 128.000 tokens de ventana heredados del modelo base, manteniendo un coste de memoria reducido al estar cuantizado en NVFP4.
- **Generación de código en producción**: soporta tool calling y puede integrarse en pipelines de CI/CD para sugerencias de código, revisión automática o generación de tests, con menor huella de VRAM que la versión BF16.
- **Asistentes conversacionales en edge/on-premise**: al ocupar 6,03 GB en disco, puede desplegarse en GPUs con soporte NVFP4 (por ejemplo, Blackwell) en entornos con restricciones de memoria.
- **Resumen y extracción de información de documentos largos**: la ventana de 128.000 tokens permite procesar contratos, informes o artículos extensos en una sola pasada.
- **RAG (generación aumentada por recuperación)**: el modelo puede integrarse como generador en pipelines RAG con vLLM, aprovechando la cuantización para aumentar el throughput por GPU.
- **Agentes autónomos con herramientas**: el soporte de function calling del modelo base permite construir agentes que invocan APIs y ejecutan tareas multi-paso.
- **Evaluación y benchmarking de cuantizaciones**: útil como referencia para comparar la fidelidad de NVFP4 frente a otras cuantizaciones (GPTQ, AWQ, FP8) sobre el mismo modelo base.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 6,03 GB | 0,032744 | 91,78 % | 0,022928 | 93,65 % | 0,031570 | 91,29 % | 6/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente 6 GB para los pesos en NVFP4, más memoria para KV cache y overhead de runtime; con contexto de 128.000 tokens la KV cache puede requerir varios GB adicionales.
- **GPU recomendadas**: GPUs con soporte nativo NVFP4 (arquitecturas Blackwell de NVIDIA, como B200). El despliegue documentado usa vLLM con `--quantization modelopt_fp4`.
- **Compatibilidad con consumer GPU**: no disponible; NVFP4 requiere hardware compatible con FP4, por lo que GPUs consumer tipo RTX 4090 (Ada Lovelace) no tienen soporte nativo NVFP4.
- **Opciones de despliegue**: vLLM (`vllm serve Xylolabs/Llama-3.1-8B-Instruct-NVFP4 --quantization modelopt_fp4`), text-generation-inference y endpoints compatibles según las etiquetas del repositorio. No se documenta soporte para llama.cpp, Ollama ni GGUF.
- **Latencia y throughput estimados**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-Instruct-NVFP4 | 8B | 128.000 | NVFP4 | Llama 3.1 Community | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128.000 | BF16 | Llama 3.1 Community | Hugging Face |
| Otras cuantizaciones de Llama 3.1 8B Instruct (GPTQ, AWQ, FP8) | 8B | 128.000 | GPTQ/AWQ/FP8 | Llama 3.1 Community | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a otras cuantizaciones en la información proporcionada, salvo la referencia BF16 utilizada para calcular las métricas KL.

## Limitaciones y advertencias

- **Requisito de hardware específico**: NVFP4 solo es eficiente en GPUs con soporte nativo FP4 (Blackwell); en otras arquitecturas el despliegue puede no ser posible o requerir emulación con pérdida de rendimiento.
- **Dependencia de vLLM y ModelOpt**: el flujo de ejecución documentado depende de vLLM con `--quantization modelopt_fp4`; otros runtimes no están soportados oficialmente.
- **Riesgo de alucinación**: heredado del modelo base Llama 3.1 8B Instruct; la cuantización añade una divergencia KL media de ~0,03 frente a BF16, lo que puede degradar ligeramente la precisión en tareas sensibles.
- **Sesgos conocidos**: los del modelo base Llama 3.1, no documentados específicamente en esta ficha.
- **Restricciones de licencia**: Llama 3.1 Community License con Acceptable Use Policy; el uso comercial está permitido bajo condiciones, pero requiere revisar los términos de la licencia y la política de uso aceptable.
- **Idiomas**: no se detallan los idiomas soportados en esta variante; se heredan los del modelo base.
- **Contexto largo**: aunque el modelo base soporta 128.000 tokens, el uso de contexto largo incrementa significativamente el consumo de KV cache y puede requerir GPUs con más VRAM.
- **Caveat de producción**: la cuantización NVFP4 reduce la fidelidad frente a BF16; para tareas críticas se recomienda validar el impacto de la cuantización en el dominio de aplicación.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-NVFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
