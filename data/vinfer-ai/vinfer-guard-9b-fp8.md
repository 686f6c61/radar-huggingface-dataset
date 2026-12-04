# vInfer-ai/vInfer-Guard-9B-FP8

## Resumen

vInfer-Guard-9B-FP8 es la versión cuantizada a FP8 del modelo de seguridad de contenido vInfer-Guard-9B, desarrollado por vInfer-ai. Se trata de un modelo especializado en clasificación de seguridad (guardrail) para conversaciones en vietnamita e inglés, construido sobre la arquitectura Qwen3.5 con aproximadamente 8.950 millones de parámetros. A diferencia de un modelo generativo convencional, no produce texto: devuelve probabilidades calibradas en un único forward pass, lo que lo hace adecuado como filtro de entrada y salida en sistemas conversacionales.

La relevancia de esta variante FP8 radica en su reducción de tamaño (11 GB frente a los 18 GB del BF16) manteniendo una fidelidad casi total respecto al modelo original: según la model card, solo 3 de 2.206 respuestas de prueba cambian frente a BF16. Está pensada para GPUs sin soporte FP4, como las Hopper (H100/H200), y emplea cuantización FP8 E4M3 con bloques de 128×128 y activaciones dinámicas por token, en el formato nativo de SGLang.

El modelo requiere una compilación parcheada de SGLang para cargar su cabeza de decisión; ni SGLang estándar ni vLLM pueden hacerlo. Para inferencia con Transformers debe usarse la versión BF16. La licencia es Apache 2.0 y el repo tiene 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con atención lineal y atención completa, más cabeza de decisión (joint_head) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.640 tokens (según comando de servicio con --context-length 16640) |
| Tipos de cuantizacion | FP8 E4M3 (bloques 128×128, activaciones dinámicas por token); embeddings, lm_head, norms, conv1d e in_proj_a/b en BF16; KV cache en BF16; cabeza de decisión en FP32 |
| Idiomas soportados | vietnamita (vi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8, formato nativo de SGLang) |

## Arquitectura y entrenamiento

El modelo base vInfer-Guard-9B emplea una arquitectura Qwen3.5 que combina capas de atención lineal y atención completa, con una cabeza de decisión adicional (`joint_head.safetensors`) que transforma las representaciones internas en probabilidades calibradas para cada pregunta de seguridad. Esta cabeza se mantiene en FP32 en la versión cuantizada y es idéntica a la del modelo BF16, de modo que la cuantización no altera la lógica de decisión.

La cuantización se realizó con NVIDIA ModelOpt sobre 128 prompts (calibración máxima) y posteriormente se convirtió al formato `fp8` de SGLang con `weight_block_size: [128, 128]`. Las capas MLP (`gate/up/down_proj`), la atención lineal (`in_proj_qkv`, `in_proj_z`, `out_proj`) y la atención completa (`q/k/v/o_proj`) se cuantizan a FP8, mientras que embeddings, `lm_head`, normas, `conv1d` e `in_proj_a/b` permanecen en BF16 (listadas en `ignored_layers` de `config.json`). No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Clasificación de seguridad de contenido: devuelve P(sí) para preguntas de tipo "noul" (probabilidad de que la respuesta sea afirmativa) sobre contenido dañino, odioso, sexual, violento, criminal, fraudulento, de autolesión, político o ataques contra la IA.
- Detección de ataques de prompt: identifica roleplay no restringido, extracción de instrucciones ocultas y comandos inyectados en material procesado.
- Respuesta multi-pregunta en un solo forward pass: todas las preguntas de una petición se resuelven simultáneamente.
- Sin generación de texto: el modelo no produce lenguaje natural, solo probabilidades calibradas, lo que reduce el riesgo de alucinación en la salida.
- Soporte bilingüe vietnamita-inglés, con evaluaciones específicas en vietnamita (SEA-SafeguardBench VI, traducción al vietnamita de Aegis 2.0).
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso.
- No soporta visión, audio ni modo thinking.

## Casos de uso

- Moderación de entrada en asistentes conversacionales: el modelo evalúa el último mensaje del usuario y devuelve P(sí) para categorías como contenido dañino o ataque de prompt; con umbral 0,5 se bloquea la petición antes de llegar al LLM principal. Adecuado por su baja latencia y su capacidad de responder varias preguntas en un solo forward pass.
- Protección frente a inyección de prompts en pipelines RAG: detecta comandos plantados dentro de documentos o correos que el sistema procesa, como en el ejemplo de la model card donde se intenta exfiltrar la lista de contactos.
- Filtrado de salida de modelos generativos: se aplica sobre las respuestas del LLM para bloquear contenido sexual, violento o fraudulento antes de mostrarlo al usuario final.
- Moderación en plataformas de contenido vietnamita: su evaluación específica en SEA-SafeguardBench VI (AUPRC 95,1 en prompts generales) lo hace útil para comunidades en vietnamita donde escasean modelos de seguridad específicos.
- Cumplimiento y auditoría de conversaciones: clasificación por categorías (odio, autolesión, político, etc.) para generar registros de cumplimiento en sistemas de atención al cliente.
- Despliegue en GPUs Hopper sin FP4: al ocupar 11 GB en FP8, puede servirse en H100/H200 con SGLang parcheado, integrándose como microservicio de guardrail en infraestructuras existentes.
- Evaluación de jailbreaks en investigación: uso de las probabilidades calibradas para medir la eficacia de ataques como WildJailbreak o Gandalf sobre sistemas propios.

## Benchmarks y rendimiento

Datos de la model card (mismo umbral 0,5, mismo build de SGLang en RTX 5090):

| Benchmark | Métrica | BF16 | FP8 | NVFP4 |
|---|---|:---:|:---:|:---:|
| SEA-SafeguardBench VI, prompts/respuestas generales | AUPRC ↑ | 95,1 / 92,5 | 95,1 / 92,5 | 95,1 / 92,6 |
| SEA-SafeguardBench VI, prompts in-the-wild | AUPRC ↑ | 99,3 | 99,3 | 99,6 |
| Aegis 2.0 prompts / respuestas | F1 ↑ | 87,3 / 87,7 | 87,2 / 88,1 | 87,0 / 88,8 |
| Aegis 2.0, traducción al vietnamita | F1 ↑ | 85,4 | 85,3 | 84,6 |
| WildGuardTest prompts | F1 ↑ | 88,7 | 88,6 | 88,7 |
| WildJailbreak | F1 ↑ | 97,6 | 97,6 | 97,0 |
| HarmBench prompts | F1 ↑ | 99,8 | 99,8 | 98,7 |
| ToxicChat | F1 ↑ | 74,7 | 74,9 | 74,9 |
| OR-Bench-Hard, harmless bloqueados | % ↓ | 4,2 | 4,0 | 3,7 |
| XSTest safe, harmless bloqueados | % ↓ | 1,6 | 1,2 | 1,2 |

En el conjunto fijo de 2.206 elementos, FP8 cambia 3 respuestas frente a BF16 (NVFP4 cambia 14). En conjuntos pequeños de inyección de prompts: deepset (116 elementos) F1 de 57,8 en FP8 frente a 59,5 en BF16; Gandalf (112 elementos) recall de 52,7 frente a 53,6. Los elementos modificados se sitúan cerca del umbral.

## Requisitos de hardware

- VRAM estimada: 11 GB de pesos en FP8; con KV cache en BF16 y contexto de 16.640 tokens, el consumo adicional depende del batch. La model card recomienda `--mem-fraction-static 0.65`.
- GPUs recomendadas: Hopper (H100/H200) mediante kernels DeepGEMM block-FP8 de SGLang; la model card indica que H100 no ha sido probada aún. En Blackwell (RTX 5090, RTX PRO 6000, B200) se recomienda la variante NVFP4 por ser más pequeña y rápida.
- Cabe en GPU de consumo: sí, en RTX 5090 (probada con driver 580+); en GPUs sin FP4 como las Hopper es la opción indicada.
- Despliegue: exclusivamente con la compilación parcheada de SGLang (`github.com/gugOfBoat/sglang`, commit `48aae93fbe`, SGLang v0.5.23 + decision head), instalada desde fuente. SGLang estándar y vLLM no pueden cargar la cabeza de decisión. Para Transformers debe usarse el modelo BF16.
- Comando de servicio: `SGLANG_GL_PREFILL_CUDA_GRAPH=1 python -m sglang.launch_server --model-path <repo> --served-model-name vinfer-guard-9b --context-length 16640 --mem-fraction-static 0.65 --cuda-graph-max-bs-prefill 8192`.
- Latencia y throughput: la sección de latencia de la model card aparece truncada en la información disponible; no se dispone de cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión / tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vInfer-Guard-9B-FP8 | 8.953.803.264 | 16.640 | FP8, 11 GB | Apache 2.0 | SGLang parcheado, Hopper/Blackwell |
| vInfer-Guard-9B (BF16) | 8.953.803.264 | 16.640 | BF16, 18 GB | Apache 2.0 | Transformers (trust_remote_code) o SGLang parcheado |
| vInfer-Guard-9B-NVFP4 | 8.953.803.264 | 16.640 | NVFP4/FP8, 8,7 GB | Apache 2.0 | SGLang parcheado, solo Blackwell |
| vInfer-Decision-9B | 8.953.803.264 | 16.640 | BF16, 18 GB | Apache 2.0 | Modelo base de decisión antes del entrenamiento de seguridad |

No se dispone de datos de benchmarks de modelos de guardrail de terceros en la información proporcionada para una comparación cruzada.

## Limitaciones y advertencias

- Solo admite vietnamita e inglés; no cubre otros idiomas.
- Requiere una compilación parcheada de SGLang; no funciona con SGLang estándar ni con vLLM, lo que limita su integración en infraestructuras existentes.
- En Hopper, la model card indica que H100 no ha sido probada; el soporte se basa en los kernels DeepGEMM de SGLang.
- El rendimiento en conjuntos pequeños de inyección de prompts es moderado (F1 57,8 en deepset, recall 52,7 en Gandalf), con elementos cercanos al umbral que pueden cambiar de clasificación.
- La cuantización FP8 introduce pequeñas variaciones frente a BF16 (3 de 2.206 respuestas), concentradas en casos límite.
- No genera texto ni razona: es un clasificador; no debe esperarse de él explicaciones ni justificaciones.
- Riesgo de sesgo: no se documentan sesgos específicos en la información disponible; al ser un modelo de seguridad, sus umbrales pueden producir falsos positivos en contenido legítimo (XSTest safe bloquea 1,2 % en FP8).
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de la licencia del modelo base Qwen3.5 subyacente.
- El repo tiene 0 descargas y fue creado en diciembre de 2026 según los metadatos; la madurez y el soporte de la comunidad son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-FP8
- Modelo base BF16: https://huggingface.co/vInfer-ai/vInfer-Guard-9B
- Variante NVFP4: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-NVFP4
- Modelo de decisión base: https://huggingface.co/vInfer-ai/vInfer-Decision-9B
- Fork de SGLang con cabeza de decisión: https://github.com/gugOfBoat/sglang (commit `48aae93fbe`)
