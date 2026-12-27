# Xylolabs/Ling-3.0-flash-Sante-MLX-4bit

## Resumen

Ling-3.0-flash-Sante-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo sanitario inclusionAI/Ling-3.0-flash-Sante, realizada por Xylolabs. El modelo original, desarrollado por inclusionAI, es un modelo especializado en salud construido sobre Ling-3.0-flash: un MoE híbrido de 124.000 millones de parámetros totales con 5,1B activos por token (de ahí el apodo "flash"), pensado para razonamiento médico, investigación sanitaria y flujos de trabajo asistidos por herramientas.

La versión cuantizada reduce los pesos a 71,84 GB (66,91 GiB), lo que permite ejecutarla en un Mac de 128 GB de memoria unificada (o en uno de 96 GB ajustando `iogpu.wired_limit_mb`). Es relevante para desarrolladores y equipos de investigación que quieran probar o desplegar localmente un modelo especializado de dominio con arquitectura híbrida Kimi Delta Attention + gated MLA + MoE disperso en hardware Apple Silicon.

La licencia MIT del modelo base se mantiene, y esta cuantización conserva la mayoría de la precisión del checkpoint BF16 según las mediciones publicadas por el autor de la cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con Kimi Delta Attention (KDA) + gated MLA y capas MoE dispersas; cuantización MLX group_size=64 |
| Parámetros totales | 124B (según el modelo base) |
| Parámetros activos | 5,1B por token |
| Longitud de contexto | 256K tokens (entrenamiento del modelo base) |
| Tipos de cuantización | 4-bit MLX para expertos enrutados (capas 2-41); tronco en Q8 con MLA absorbida; normas y routers en BF16/F32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (biblioteca mlx) |

## Arquitectura y entrenamiento

El modelo base utiliza una arquitectura híbrida lineal MoE que combina Kimi Delta Attention (KDA), attention MLA con compuerta (gated MLA) y capas MoE dispersas. El pipeline de cuantización de Xylolabs aplica 4-bit a los expertos enrutados de las capas 2 a 41, mantiene el tronco en Q8 con MLA absorbida (`embed_q`/`unembed_out`), conserva normas y routers en BF16/F32 y omite la capa MTP 42 (`num_nextn_predict_layers=0`). El `group_size` es 64.

El entrenamiento del modelo base incluye datos sanitarios y una ventana contextual extendida hasta 256K tokens, con modo de razonamiento (etiquetas think) activado por defecto. No se dispone de información detallada en esta ficha sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno con contexto largo de hasta 256K tokens.
- Razonamiento médico, conocimiento clínico y tareas sanitarias profesionales.
- Modo de razonamiento (thinking) habilitado por defecto mediante etiquetas think.
- Tool calling y function calling a través de frameworks de servicio compatibles.
- Flujos de trabajo multi-paso y colaboración multi-agente.
- Investigación profunda y síntesis de evidencia documental extensa.
- Capacidades generales heredadas de Ling-3.0-flash.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Síntesis de literatura médica: el modelo puede ingerir artículos y guías clínicas extensas gracias a su ventana de 256K tokens y producir resúmenes estructurados con citas.
- Investigación sanitaria asistida: empleo como motor de deep research en pipelines internos de revisión de evidencia, con verificación humana posterior.
- Flujos de trabajo clínicos asistidos por herramientas: integración mediante tool calling con bases de datos de fármacos o sistemas de historia clínica para generar borradores de informes.
- Evaluación y anotación de datasets médicos: uso en tareas de anotación y clasificación de textos clínicos dentro de estudios de investigación.
- Asistentes multi-agente en entornos sanitarios: el modelo puede actuar como agente coordinador que delega en herramientas y otros agentes en procesos de decisión complejos.
- Prototipado local en Apple Silicon: ejecución en Macs de 128 GB para experimentación offline sin depender de infraestructura en la nube, útil para equipos con requisitos de privacidad.
- Análisis de historiales largos: revisión de documentos clínicos extensos (p. ej. informes, evolución de pacientes) para extraer cronologías y hallazgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas de fidelidad de la cuantización frente al checkpoint BF16, medidas en NVIDIA H200:

| Build | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-4bit | 71,84 GB | 0,0132 | 96,74% | 0,0683 | 94,64% | 0,0072 | 96,23% | 0,0296 |

## Requisitos de hardware

- Memoria: los pesos ocupan 71,84 GB (66,91 GiB); se recomienda un Mac de 128 GB de memoria unificada o un Mac de 96 GB con `sudo sysctl iogpu.wired_limit_mb=77824`.
- GPUs: no se ha documentado uso en GPUs NVIDIA/AMD para esta build (especifica MLX). Las mediciones de fidelidad se tomaron en una H200 como referencia, pero el formato de pesos es MLX, orientado a Apple Silicon.
- GPU de consumo: no disponible; MLX está diseñado para SoCs Apple (M-series), no para GPUs de consumo x86.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`), según la model card; otras opciones (llama.cpp, vLLM, Ollama, TGI) no están soportadas para el formato MLX.
- Alternativas del mismo autor en otros tamaños: 3-bit (96 GB), 6-bit (128 GB con `wired_limit_mb=106496`), 8-bit (192 GB).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de comparación directa en la información proporcionada. Como referencias del mismo proyecto:

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Ling-3.0-flash-Sante (BF16) | 124B (5,1B activos) | 256K | MIT | safetensors |
| Ling-3.0-flash-Sante-MLX-4bit | 124B (5,1B activos) | 256K | MIT | MLX 4-bit |
| Ling-3.0-flash-Sante-MLX-8bit | 124B (5,1B activos) | 256K | MIT | MLX 8-bit |
| Ling-3.0-flash (base general) | no disponible | no disponible | MIT | safetensors |

## Limitaciones y advertencias

- Es un modelo de investigación, no un dispositivo médico: las salidas pueden ser incompletas o incorrectas y no deben sustituir consejo, diagnóstico o tratamiento profesional.
- Uso en entornos de alto riesgo exige revisión humana cualificada, verificación independiente y cumplimiento de normativas de privacidad, seguridad y salud aplicables.
- Riesgo de alucinación inherente en modelos de lenguaje, especialmente crítico en ámbitos clínicos.
- La cuantización a 4 bits introduce degradación medible frente al BF16 (KL medio 0,0296); para tareas sensibles conviene considerar las variantes 6-bit u 8-bit.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles.
- Licencia MIT permite uso comercial, pero el aviso de investigación sobre uso sanitario debe respetarse.
- La capa MTP está omitida en esta build, por lo que no se dispone de decodificación especulativa nativa con ese head.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante
- Commit del modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante/tree/f74bd27bd26ffc71a50dd847805f8f7666ff0b43
- Ling-3.0-flash (base general): https://huggingface.co/inclusionAI/Ling-3.0-flash
- Organización inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.0-flash-Sante
- Vercel AI Gateway: https://vercel.com/ai-gateway/models/ling-3.0-flash-sante
- Build NVFP4: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-NVFP4
- Build GGUF: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-GGUF
- Build MLX-3bit: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-3bit
- Build MLX-6bit: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-6bit
- Build MLX-8bit: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-8bit
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
