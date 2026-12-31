# Xylolabs/Ling-3.0-flash-Sante-MLX-8bit

## Resumen

Ling-3.0-flash-Sante-MLX-8bit es una cuantizacion en 8 bits (con `group_size=64`) del modelo inclusionAI/Ling-3.0-flash-Sante, un modelo MoE especializado en dominios sanitarios y desarrollado por inclusionAI sobre su base Ling-3.0-flash. La conversion a formato MLX la firma Xylolabs, que mantiene una familia de builds alternativos (NVFP4, GGUF y MLX de 3, 4 y 6 bits). El modelo resuelve tareas de razonamiento medico, investigacion sanitaria, deep research y flujos asistidos por herramientas, conservando las capacidades generales del modelo base.

El modelo original tiene 124.000 millones de parametros totales y 5.100 millones activos por token, con una arquitectura hibrida que combina Kimi Delta Attention (KDA), gated MLA y capas MoE dispersas. El entrenamiento se extiende hasta 256K tokens de contexto, lo que lo hace adecuado para analisis de documentos largos y sintesis de evidencia.

Esta build concreta ocupa 135,58 GB (126,27 GiB) y esta pensada para ejecutarse en Apple Silicon con `mlx-lm`, concretamente en un Mac Studio de 192 GB de memoria unificada (o 256 GB o mas para contextos largos). La licencia es MIT, lo que facilita su uso comercial y la experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con Kimi Delta Attention (KDA) y gated MLA (`bailing_hybrid`) |
| Parametros totales | 124B (modelo base) |
| Parametros activos | 5.1B por token |
| Longitud de contexto | Hasta 256K tokens en entrenamiento |
| Tipos de cuantizacion | 8 bits MLX con `group_size=64` (expertos enrutados en 8 bits, tronco en BF16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

Ling-3.0-flash-Sante parte de Ling-3.0-flash y emplea una arquitectura MoE hibrida: capas de atencion lineal Kimi Delta Attention (KDA) combinadas con gated MLA (Multi-head Latent Attention) y capas MoE dispersas. Activa 5.1B de sus 124B parametros por token, lo que reduce el coste computacional en inferencia. El contexto de entrenamiento alcanza los 256K tokens.

En esta build de Xylolabs, los expertos enrutados (capas 2 a 41) se cuantizan a 8 bits con `group_size=64`, mientras que el tronco permanece en BF16 con MLA absorbida (`embed_q`/`unembed_out`); las normas y los routers se mantienen en BF16/F32. No se incluye el drafter MTP porque `mlx-lm` no lo carga. Los datos de entrenamiento del modelo base (composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Razonamiento medico, conocimiento sanitario y evaluacion de tareas clinicas profesionales.
- Modo de razonamiento (etiquetas think) activado por defecto.
- Tool calling y function calling a traves de frameworks de serving compatibles.
- Deep research, sintesis de evidencia y analisis de documentos largos (hasta 256K tokens).
- Flujos asistidos por herramientas y colaboracion multi-agente.
- Generacion de texto y conversacion (pipeline `text-generation`).
- Capacidades generales heredadas de Ling-3.0-flash.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de historiales clinicos largos: el contexto de 256K tokens permite procesar expedientes extensos y sintetizar antecedentes relevantes para revision humana.
- Investigacion bibliografica y deep research: el modelo puede integrar busquedas asistidas por herramientas y resumir literatura medica en varios pasos.
- Asistencia en redaccion de documentos sanitarios: generacion de resumenes de evidencia, informes preliminares y borradores sujetos a validacion profesional.
- Sistemas de soporte a decision clinica en investigacion: evaluacion de casos complejos combinando razonamiento explicito (think) y llamadas a herramientas de calculo o bases de datos.
- Pipelines de anonimizacion y extraccion estructurada: uso de tool calling para clasificar y extraer entidades en registros medicos.
- Desarrollos de investigacion en Apple Silicon: ejecucion local en Mac Studio de 192 GB para prototipos que requieren privacidad de datos sin salida a la nube.
- Educacion y divulgacion sanity: generacion de explicaciones y preguntas de estudio, siempre con revision humana.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad de la cuantizacion frente al checkpoint BF16 original, medidas en NVIDIA H200 sobre WikiText-2, chat y texto reservado:

| Build | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 135.58 GB | 0.0040 | 98.63% | 0.0387 | 96.74% | 0.0028 | 98.21% | 0.0152 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Memoria: los pesos ocupan 135,58 GB (126,27 GiB); se recomienda un Mac Studio de 192 GB para uso general y 256 GB o mas para contextos largos.
- Solo Apple Silicon: la build es MLX y no esta pensada para GPU NVIDIA o AMD.
- Tier alternativos de la familia: MLX 3 bits cabe en 96 GB; 4 bits en 128 GB; 6 bits entre 128 y 192 GB.
- Despliegue: `mlx-lm` (`mlx_lm.generate` con `--model Xylolabs/Ling-3.0-flash-Sante-MLX-8bit`). No hay soporte directo en vLLM, TGI ni llama.cpp para esta build MLX concreta (la version GGUF existe como build separada).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-flash-Sante-MLX-8bit | 124B / 5.1B | 256K | Metricas de cuantizacion (Mean KL 0.0152) | MIT | Hugging Face, MLX |
| inclusionAI/Ling-3.0-flash-Sante (BF16) | 124B / 5.1B | 256K | Referencia BF16 | MIT | Hugging Face, ModelScope |
| Xylolabs/Ling-3.0-flash-Sante-GGUF | 124B / 5.1B | 256K | No disponible | MIT | Hugging Face, GGUF |
| Xylolabs/Ling-3.0-flash-Sante-NVFP4 | 124B / 5.1B | 256K | No disponible | MIT | Hugging Face, NVFP4 |

No se dispone de datos de benchmarks comparativos frente a otros modelos MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion, no dispositivo medico: las salidas pueden ser incompletas o incorrectas y no sustituyen consejo, diagnostico o tratamiento profesional.
- Uso en entornos de alto riesgo exige revision humana cualificada, verificacion independiente y cumplimiento de normativa de privacidad, seguridad y sanidad.
- Riesgo de alucinacion en afirmaciones clinicas; no se han publicado tasas de alucinacion.
- No se incluye el drafter MTP en esta build, por lo que no hay decodificacion especulativa via `mlx-lm`.
- Requisito de memoria muy alto (135,58 GB), limitado practicamente a Apple Silicon de gama alta.
- Idiomas soportados no documentados.
- Sesgos conocidos no disponibles.
- La licencia MIT permite uso comercial, pero el autor advierte explicitamente contra su uso como sustituto de atencion medica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-8bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante
- Modelo base en ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.0-flash-Sante
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/ling-3.0-flash-sante-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Build NVFP4: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-NVFP4
- Build GGUF: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-GGUF
- Build MLX-3bit: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-3bit
- Build MLX-4bit: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-4bit
- Build MLX-6bit: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-6bit
- Ling-3.0-flash base: https://huggingface.co/inclusionAI/Ling-3.0-flash
- Repo de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
