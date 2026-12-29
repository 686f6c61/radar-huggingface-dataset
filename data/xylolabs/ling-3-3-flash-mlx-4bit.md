# Xylolabs/Ling-3.3-flash-MLX-4bit

## Resumen

Ling-3.3-flash es un modelo de lenguaje multimodal nativo con arquitectura de mezcla de expertos (MoE), desarrollado por inclusionAI (el laboratorio de modelos abiertos de Ant Group). Cuenta con 560.000 millones de parámetros totales y 25.000 millones activos por token, y admite entradas de texto, imagen y vídeo con una ventana de contexto de 1 millón de tokens. Su relevancia inmediata radica en la mejora de capacidades de razonamiento científico, resolución de problemas complejos y automatización de flujos de trabajo respecto a su predecesor Ling-3.2-flash, del que hereda el mismo escalado de parámetros.

Esta ficha concreta documenta la versión cuantizada a 4 bits en formato MLX publicada por Xylolabs, que reduce el peso del repositorio de 566,7 GB (FP8 original) a 325,7 GB y está pensada para ejecutarse en hardware Apple Silicon mediante mlx-lm. Es importante señalar una limitación crítica de esta variante: aunque el modelo base es multimodal y soporta texto, imagen y vídeo, esta conversión MLX procesa únicamente texto. Además, sus requisitos de memoria (una estimación de 512 GB de Mac para 32K de contexto) la sitúan fuera del alcance de la mayoría de equipos de consumo.

El modelo se distribuye bajo licencia MIT y soporta inglés y chino. Para entornos de una sola GPU, el autor ofrece una variante alternativa denominada Strata.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (bailing_moe_v3_vl); conversión MLX solo texto |
| Parámetros totales | 560B (modelo base); no verificado en la conversión |
| Parámetros activos | 25B por token |
| Longitud de contexto | 1M tokens (modelo base); ~32K en MLX con 512 GB de Mac según estimación del autor |
| Tipos de cuantización | 4-bit (MLX); existe variante 3-bit del mismo autor |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 325,7 GB |
| Librería | mlx, mlx-lm (>=0.32.2) |
| Modelo base | inclusionAI/Ling-3.3-flash |

## Arquitectura y entrenamiento

Ling-3.3-flash emplea una arquitectura de mezcla de expertos (MoE) multimodal nativa identificada en los metadatos como `bailing_moe_v3_vl`. Con 560B de parámetros totales y 25B activos por token, mantiene el mismo escalado que Ling-3.2-flash pero incorpora mejoras sustanciales de rendimiento, lo que sugiere un entrenamiento posterior o refinamiento más intensivo. El modelo base es multimodal nativo (texto, imagen, vídeo) con ventana de 1M de tokens.

La conversión de Xylolabs aplica cuantización a 4 bits en MLX y elimina las capacidades multimodales, dejando solo texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas específicas de la arquitectura más allá de la propia MoE multimodal.

## Capacidades

- Generación de texto conversacional y de propósito general (esta variante MLX, solo texto).
- Razonamiento avanzado y resolución de problemas complejos, con mejoras medidas en Terminal-Bench-Science y HLE Diamond.
- Modo de razonamiento ("thinking") activable o desactivable mediante el argumento de plantilla de chat `enable_thinking`.
- Automatización de flujos de trabajo multi-paso (AutomationBench-AA).
- Comprensión de documentos profesionales y fiabilidad factual (GDP.pdf, AA-Omniscience).
- Capacidades de agente y uso de herramientas implícitas en los benchmarks con Claude Code (ProgramBench, SWE-Marathon, FrontierSWE, SkillsBench, Toolathlon, BrowseComp).
- Multilingüe limitado a inglés y chino.
- Capacidades multimodales (imagen y vídeo) presentes en el modelo base pero no en esta conversión MLX.

## Casos de uso

- Razonamiento científico y resolución de problemas complejos: el modelo base eleva su puntuación en Terminal-Bench-Science 0.1 del 19,1% al 39,0% y en HLE Diamond de 18,5 a 37,1, lo que lo hace adecuado para tareas de análisis técnico y científico asistido.
- Automatización de flujos multi-paso: con un AutomationBench-AA de 78,7, puede orquestar secuencias de acciones encadenadas en pipelines internos.
- Comprensión de documentos profesionales: su rendimiento en GDP.pdf (38,0% de tareas cumplidas) permite extracción y análisis de documentación técnica o financiera.
- Generación y revisión de código asistida por agente: los resultados en ProgramBench, SWE-Marathon y FrontierSWE, evaluados con Claude Code, respaldan su uso como motor de un agente de programación.
- Investigación web con gestión de contexto: la evaluación de BrowseComp emplea un agente único con compresión de contexto (umbral de 200.000 tokens), lo que indica aptitud para tareas de búsqueda y síntesis prolongadas.
- Atención al cliente y conversación multi-turno en inglés y chino: aunque esta variante MLX limita la ventana práctica a ~32K con 512 GB de memoria, el modelo base soporta hasta 1M de tokens para diálogos extensos con historial.
- Despliegue local en Mac de gama muy alta: mediante mlx-lm y su servidor compatible con la API de chat completions, puede servir peticiones en un entorno Apple Silicon con memoria unificada muy elevada (estimación de 512 GB para 32K).

## Benchmarks y rendimiento

Datos del modelo base (Ling-3.3-flash) frente a Ling-3.2-flash, según la model card:

| Benchmark | Ling-3.2-flash | Ling-3.3-flash |
|---|---:|---:|
| Artificial Analysis Intelligence Index v5.1.1 | 30 | 41 |
| Terminal-Bench-Science 0.1 | 19,1% | 39,0% |
| HLE Diamond | 18,5 | 37,1 |
| AutomationBench-AA | 64,4 | 78,7 |
| GDP.pdf (tareas cumplidas) | 24,8% | 38,0% |
| AA-Omniscience (tasa de alucinación) | 34,7% | 20,8% |
| AA-Omniscience (precisión) | 31,8% | 34,0% |

Métricas de fidelidad de la cuantización MLX respecto a los pesos FP8 del modelo base (divergencia KL, menor es mejor):

| Cuantización | Tamaño | KL chat | KL WikiText-2 | KL held-out | KL 32K tokens | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 257,2 GB | 0,0974 | 0,0926 | 0,0613 | 0,0837 | 90,1% |
| Xylolabs MLX 4-bit | 325,7 GB | 0,0568 | 0,0321 | 0,0261 | 0,0282 | 93,0% |

La model card indica que la variante 4-bit tiene una divergencia KL de chat un 42% inferior a la de 3-bit. No se han publicado resultados de benchmarks de la conversión MLX frente a otros modelos.

## Requisitos de hardware

- VRAM/memoria estimada: el peso del repositorio es de 325,7 GB; la model card indica una estimación de 512 GB de Mac (límite cableado por defecto) para 32K de contexto.
- No cabe en GPU de consumo estándar (RTX 4090, etc.); requiere memoria unificada o VRAM de gama muy alta.
- El autor ofrece una variante para una sola GPU denominada Strata (no detallada en esta ficha).
- Despliegue: mlx-lm >= 0.32.2 mediante `mlx_lm.server --model ... --trust-remote-code --port 8080`, con servidor compatible con la API de chat completions.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros (total/activos) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.3-flash (base) | 560B / 25B | 1M | MIT | HF (inclusionAI) |
| Ling-3.3-flash MLX 4-bit (este) | 560B / 25B | ~32K práctico en MLX | MIT | HF (Xylolabs), 230 descargas |
| Ling-3.3-flash MLX 3-bit | 560B / 25B | ~32K práctico en MLX | MIT | HF (Xylolabs), 257,2 GB |
| Ling-3.2-flash | mismo escalado | 1M | MIT | HF (inclusionAI) |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada; los benchmarks de la model card comparan principalmente con Ling-3.2-flash.

## Limitaciones y advertencias

- Esta conversión MLX solo procesa texto; pierde las capacidades de imagen y vídeo del modelo base.
- Requisitos de memoria extremadamente altos (325,7 GB de pesos; estimación de 512 GB de Mac para 32K de contexto), lo que restringe su uso a hardware muy especializado.
- Soporte de idiomas limitado a inglés y chino; no se declara castellano.
- Riesgo de alucinación: aunque el modelo base reduce la tasa en AA-Omniscience del 34,7% al 20,8%, sigue siendo del 20,8%.
- La cuantización a 4 bits introduce divergencia respecto a los pesos FP8 (KL de chat 0,0568, Top-1 93,0%), aunque inferior a la de 3-bit.
- El contexto práctico en MLX (~32K) es muy inferior al 1M del modelo base.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero se recomienda consultar los ficheros LICENSE y NOTICE del repositorio.
- El recuento de parámetros no está verificado en esta conversión; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face (esta variante): https://huggingface.co/Xylolabs/Ling-3.3-flash-MLX-4bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.3-flash-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Variante para una GPU (Strata): https://huggingface.co/Xylolabs/Ling-3.3-flash-Strata
- Variante 3-bit MLX: https://huggingface.co/Xylolabs/Ling-3.3-flash-MLX-3bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Organización inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- Ling-3.3-flash en ModelScope: https://modelscope.cn/models/inclusionAI/Ling-3.3-flash
- Predecesor Ling-3.2-flash: https://huggingface.co/inclusionAI/Ling-3.2-flash
