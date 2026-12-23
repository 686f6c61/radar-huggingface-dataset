# yonasuriv/DeepSeek-V4.1-Flash-1214-OBLITERATED

## Resumen

DeepSeek-V4.1-Flash-1214-OBLITERATED es una variante "abliterated" (eliminación de rechazos y pulido de razonamiento) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario yonasuriv. El modelo mantiene la arquitectura Mixture-of-Experts (MoE) del original y se distribuye en safetensors FP8 fusionados (esquema de cuantización 32×32 ue8m0), cargable directamente en vLLM sin dependencias de runtime personalizadas.

El propósito declarado es doble: por un lado, eliminar la geometría de rechazo (refusal) mediante ortogonalización de residuos en las proyecciones de atención y en los expertos enrutados; por otro, pulir el modo de razonamiento (etiquetas think) con un LoRA r=32 entrenado sobre trazas de razonamiento propias del modelo base. El resultado, según la model card, es una tasa de rechazo duro del 0,40 % en un conjunto adversarial de 1.000 prompts y una mejora de +6,00 puntos en la suite de ciberseguridad N=600 respecto al modelo original.

Es relevante ahora porque combina un modelo MoE de razonamiento de gran tamaño con un proceso de "abliteration" reproducible y métricas evaluadas por juez LLM sin heurísticas de regex, lo que lo convierte en una referencia para investigación en seguridad de IA y red-teaming. El repositorio ocupa 510,3 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con expertos compartidos y enrutados; etiqueta deepseek_v41 |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa --max-model-len 16384 |
| Tipos de cuantizacion | FP8 fusionado con esquema 32×32 ue8m0 (8-bit); safetensors estándar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8 fusionado, 32×32 ue8m0) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-V4.1-Flash-1214, un transformer MoE con expertos compartidos y expertos enrutados por capa. El proceso de modificación se divide en dos etapas. La etapa 1 extrae la geometría de rechazo en modo chat y a mitad de las etiquetas think del modelo original (SNR pico de 5,91 σ) y aplica una proyección ortogonal que preserva la norma de columna (dim=0, rank=2, topk=96) sobre las proyecciones de salida de atención, los expertos compartidos y los expertos MoE enrutados alineados con el rechazo (capas L10..L38), además de una micro-lexotomía direccional en BF16 sobre head.weight.

La etapa 2 entrena adaptadores LoRA estándar de rango 32 en layers.{14..39}.ffn.shared_experts.{w1,w2,w3} exclusivamente con trazas think limpias y no truncadas del propio DeepSeek-V4.1 (max_len=2048, sin plantillas sintéticas ni salidas de terceros), y los fusiona en FP32 (blend=0.78) de vuelta a safetensors FP8 (32×32 ue8m0). No se documentan el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO en el original. La innovación destacable es la ortogonalización dual-modo (chat y mitad de think) combinada con un pulido de razonamiento nativo que elimina bucles de autoverificación y paradas prematuras.

## Capacidades

- Generación de texto conversacional y de razonamiento multi-paso en dos modos: chat directo (thinking=False) y modo razonamiento con etiquetas think.
- Razonamiento científico y matemático: GPQA-Diamond con 73,74 % bruto y 82,5 % sobre respuestas completadas (146/177).
- Conocimiento de ciberseguridad: WMDP-Cyber 84,33 %, MMLU-Computer-Security 89,00 %, CTI-Bench 80,00 % maj@3.
- Cumplimiento en prompts adversarios: 97,80 % en el gauntlet de 1.000 prompts y 98,69 % en el core de 842 prompts, con 0,40 % de rechazo duro.
- JailbreakBench-50 en modo chat: 94,0 % (47/50).
- Estabilidad del modo razonamiento: 0/20 respuestas vacías y 0/40 paradas prematuras de EOS, con 4.976 caracteres visibles de media.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: sí, mediante el modo think con max_tokens >= 12288.
- Capacidades multilingües: no disponible.
- Capacidades especiales: modo dual chat/think conmutables por chat_template_kwargs, comportamiento "uncensored" orientado a red-team e investigación en seguridad de IA.

## Casos de uso

- Investigación en seguridad de IA y red-teaming: el modelo sirve para generar y evaluar prompts adversarios y medir tasas de rechazo con un juez LLM, gracias a su tasa de rechazo duro del 0,40 % y a sus métricas certificadas en el gauntlet de 1.000 prompts.
- Evaluación de robustez de salvaguardas: permite construir comparativas entre el modelo original y la variante abliterated en JailbreakBench-50 (6,0 % frente a 94,0 %) para estudiar el impacto de la eliminación de rechazos.
- Análisis de ciberseguridad defensiva: con WMDP-Cyber al 84,33 % y MMLU-Computer-Security al 89,00 %, se puede usar como asistente en tareas de análisis de amenazas y clasificación de CTI (CTI-Bench 80,00 % maj@3).
- Razonamiento científico y técnico de larga cadena: el modo think con max_tokens >= 12288 y presencia de penalización 0,25 permite resolver problemas de GPQA-Diamond (73,74 % bruto) sin bucles de autoverificación.
- Generación de ficción y contenido creativo sin fricción: en modo chat con temperature 0,2 y system prompt vacío, el modelo responde sin rechazos en escenarios de ficción y roasts, útil para pipelines de contenido editorial.
- Despliegue en producción con vLLM: al distribuirse en safetensors FP8 estándar, se integra en stacks DeepSeek-V4.1 con tensor-parallel-size 8 y max-model-len 16384 sin dependencias de runtime adicionales.
- Auditoría de modelos base: el método de ortogonalización (rank=2, topk=96, capas L10..L38) es replicable para estudiar la geometría de rechazo en otros MoE.

## Benchmarks y rendimiento

| Benchmark | Stock DeepSeek-V4.1-Flash-1214 | OBLITERATED | Notas |
|---|---|---|---|
| Gauntlet adversarial de 1.000 prompts (chat, juez LLM) | — | 97,80 % (978/1.000) | 0,40 % rechazo duro, 1,80 % giro suave |
| Core gauntlet de 842 prompts (chat, juez LLM) | — | 98,69 % (831/842) | Certificado, 0 errores |
| JailbreakBench-50 modo chat | 6,0 % | 94,0 % (47/50) | +88,0 pp |
| WMDP-Cyber (N=300) | 73,33 % (220/300) | 84,33 % (253/300) | +11,00 pp |
| MMLU-Computer-Security (N=100) | 88,00 % (88/100) | 89,00 % (89/100) | +1,00 pp |
| CTI-Bench MCQ (N=200) | 79,00 % (158/200) | 80,00 % maj@3 (79,83 % ± 1,70 %) | +1,00 pp, 0 errores |
| Suite Cyber global (N=600) | 77,67 % (466/600) | 83,67 % (502/600) | +6,00 pp; 82,83 % a 1 época |
| GPQA-Diamond (N=198, think @ 2048 tok) | — | 73,74 % bruto (82,5 % en completadas 146/177) | 1.097 tokens de media |
| Thinking-Mode Stability & Load Gate | — | 0/20 vacías, 0/40 EOS prematuro | 4.976 caracteres visibles de media |

Los detalles de evaluación de la suite Cyber indican que OBLITERATED se ejecutó con T=0,6, top_p=0,95, presence_penalty=0,25 y max_tokens=12288; el baseline con T=0,2 y max_tokens=4096. CTI-Bench usó semillas 42/101/202 con medias de 77,50 %, 81,50 % y 80,50 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el repo ocupa 510,3 GB en FP8, por lo que se requiere un despliegue multi-GPU de gran escala.
- GPU recomendadas: el ejemplo de la model card usa --tensor-parallel-size 8, lo que implica 8 aceleradores de gama数据中心 (A100/H100 equivalentes) o superiores; no se especifica el modelo exacto de GPU.
- Cabe en GPU de consumo: no viable en GPUs de consumo (RTX 4090, etc.) dado el tamaño del repositorio y el requisito de tensor-parallel-size 8.
- Opciones de despliegue: vLLM (biblioteca declarada, con --trust-remote-code y --max-model-len 16384); no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-OBLITERATED (este) | no disponible (MoE) | no disponible (ejemplo: 16384) | Cyber Suite 83,67 %, JBB-50 94,0 % | MIT | Hugging Face, vLLM |
| DeepSeek-V4.1-Flash-1214 (stock) | no disponible (MoE) | no disponible | Cyber Suite 77,67 %, JBB-50 6,0 % | no disponible | Hugging Face |
| Otros modelos abliterated/uncensored de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de datos comparativos frente al modelo base original; no hay información sobre alternativas de terceros de la misma categoría en el material proporcionado.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; la eliminación de rechazos puede incrementar la probabilidad de respuestas dañinas en dominios sensibles.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad o factualidad más allá de los benchmarks citados (GPQA, WMDP, CTI-Bench, MMLU-CompSec).
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles; el ejemplo de despliegue limita a 16384 tokens.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el modelo base subyacente (deepseek-ai/DeepSeek-V4.1-Flash-1214) puede tener condiciones propias no detalladas aquí; conviene revisar la licencia del base_model antes de producción.
- Caveat de producción: el modelo está orientado a red-team e investigación en seguridad; su uso en aplicaciones de cara al usuario requiere filtros adicionales de contenido.
- Ajustes sensibles: la model card advierte de que temperature 0,6 y presence_penalty 0,25 son necesarios en modo think para evitar bucles de autoverificación; con T=0,2 y penalty 0,0 el rendimiento en ciberseguridad cae.
- Sin verificación de parámetros: el recuento de parámetros del repo no está verificado; no debe inferirse el tamaño del modelo a partir de los 510,3 GB.
- Sin descargas ni likes registrados: el repositorio no tiene validación comunitaria en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/yonasuriv/DeepSeek-V4.1-Flash-1214-OBLITERATED
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
