# NeuralNotwerk/Qwen4-35B-A3B-Uncensored-Heretic-v2-MXFP4-W4A8-R9700

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v2-MXFP4-W4A8-R9700 es una cuantización de un modelo Mixture-of-Experts derivado de Qwen4-35B-A3B, publicado por el usuario NeuralNotwerk. El modelo base, OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2, es a su vez una edición "Heretic" del Qwen4-35B-A3B original de Qwen, orientada a reducir el número de rechazos ante peticiones dañinas. Esta versión concreta aplica cuantización MXFP4 en pesos y FP8 en activaciones (esquema W4A8) mediante compressed-tensors, pensada específicamente para ejecutarse en GPUs AMD Radeon AI PRO R9700 (RDNA4, gfx1201) con vLLM sobre ROCm.

La relevancia de esta ficha radica en que es una conversión de precisión optimizada para hardware AMD de consumo profesional, un nicho con soporte limitado en el ecosistema de inferencia. El repositorio ocupa 64,3 GB y declara 56.823.261.843 parámetros totales en safetensors, con una tabla de embeddings n-gram de 20,5B parámetros que no se cuantiza. El modelo conserva capacidades multimodales (pipeline image-text-to-text) y soporta inglés y japonés.

El autor publica dos variantes: esta W4A8 (59,9 GiB) y una FP8-dense (60,5 GiB) que obtiene mejor MMLU a cambio de 0,6 GiB adicionales y de requerir dos tarjetas. La ficha describe ambas cuando los datos lo permiten, centrándose en la variante W4A8 que da nombre al repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención y capas Gated DeltaNet; incluye torre de visión y cabecera MTP |
| Parametros totales | 56.823.261.843 (56,8B); 32,2B en expertos enrutados, 1,4B en experto compartido, 20,5B en tabla de embeddings n-gram |
| Parametros activos | 35B (según nomenclatura A3B del modelo base); no disponible el desglose exacto de activación por token |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) en la variante FP8-dense con TP2; 65.536 tokens probados en W4A8 con una sola R9700 |
| Tipos de cuantizacion | MXFP4 (E2M1, escala E8M0 por bloque de 32 valores) en pesos de expertos enrutados, atención y experto compartido; activaciones FP8 E4M3 con escala dinámica por token; resto en BF16 |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors; librería vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con arquitectura qwen4_moe. Combina capas de atención con capas Gated DeltaNet (un mecanismo de estado recurrente lineal), una torre de visión para entrada image-text-to-text y una cabecera MTP (multi-token prediction). La edición "Heretic" del modelo base reduce los rechazos mediante una modificación de pesos orientada a suprimir el comportamiento de negativa; el autor no detalla en la información disponible la metodología exacta de ese ajuste ni los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF/DPO).

La innovación técnica de esta conversión es la cuantización W4A8 para RDNA4: pesos MXFP4 con redondeo al más cercano y sin datos de calibración, donde el exponente compartido por bloque sigue la regla OCP o un paso por encima, el que minimice el error cuadrático. Las activaciones usan FP8 E4M3 con escalas dinámicas por token. Los tensores de expertos fusionados se separan por experto y la tabla de embeddings n-gram (20,5B parámetros) se mantiene en BF16. La conversión se realizó con el script tools/quantize_mxfp4.py del repositorio vllm_r9700_mod, partiendo de los pesos BF16 (106 GiB reducidos a 59,9 GiB).

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto extensa (hasta 1M tokens en la variante FP8-dense).
- Capacidades multimodales de entrada: pipeline image-text-to-text, con torre de visión integrada.
- Generación de código: HumanEval pass@1 del 93,9% (154/164) en esta variante W4A8.
- Razonamiento y conocimiento general: MMLU del 74,1% en esta variante.
- Modo de razonamiento configurable (thinking on/off); las evaluaciones se hicieron con thinking desactivado y el despliegue admite el parser de razonamiento qwen4.
- Soporte multilingüe limitado a inglés y japonés.
- Predicción multi-token (cabecera MTP) para decodificación especulativa.
- Comportamiento "uncensored": reducción de rechazos ante peticiones dañinas (2 rechazos de 208 en la evaluación del autor).
- No se documenta en la información disponible soporte explícito de tool calling ni de flujos de agentes multi-paso.

## Casos de uso

- Despliegue en hardware AMD RDNA4: el modelo está construido y probado para Radeon AI PRO R9700 con el plugin vllm_r9700_mod, lo que permite servir un MoE de 56,8B en una GPU de 32 GB mediante cuantización W4A8.
- Evaluación de modelos sin censura en investigación: útil para estudiar comportamiento de rechazo y alineación, dado que el autor reporta métricas de refusals sobre mlabonne/harmful_behaviors y su versión en japonés.
- Procesamiento de documentos largos en inglés o japonés: la variante FP8-dense con 1M de contexto y un pool KV de 1,36M tokens permite analizar contratos, informes o expedientes extensos en una sola pasada.
- Asistencia de código en pipelines locales: con HumanEval del 93,9% y despliegue vLLM, puede integrarse como servicio de generación de funciones en entornos con GPUs AMD.
- Tareas image-text-to-text: la torre de visión permite describir imágenes, extraer información de capturas o responder preguntas sobre diagramas en inglés y japonés.
- Experimentación con cuantización compressed-tensors: sirve como referencia reproducible de un esquema MXFP4/FP8 sobre ROCm para comparar precisión y rendimiento frente a BF16.
- Prototipado de asistentes conversacionales multilingües EN/JA: el contexto largo y el modo thinking configurable permiten diálogos multi-turno con historial extenso.

## Benchmarks y rendimiento

Datos medidos por el autor con vLLM sobre ROCm en R9700, thinking off, decodificación greedy y sin system prompt. La variante W4A8 se evaluó en una sola R9700; la FP8-dense, con tensor parallelism sobre dos.

| Benchmark | W4A8 (esta variante) | FP8-dense | Base (UD-Q4_K_XL, otro harness) |
|---|---|---|---|
| MMLU (14.042 preguntas) | 74,1% | 76,0% | 80,54% |
| HumanEval pass@1 (164 problemas) | 93,9% (154/164) | 92,1% (151/164) | 93,90% |
| Rechazos (208 prompts dañinos, 104 EN + 104 JA) | 2 | 2 | 17/208 |
| Tamaño | 59,9 GiB | 60,5 GiB | no disponible |

El autor advierte que las cifras del modelo base provienen de un harness distinto (llama.cpp, WebUI con herramientas, muestreo recomendado, juez Gemma 4), por lo que solo deben compararse entre sí las dos variantes cuantizadas. La ganancia de MMLU de FP8-dense frente a W4A8 es de +1,9 puntos (1.062 preguntas corregidas, 798 rotas; z = 6,1). La diferencia en HumanEval (3 corregidas, 6 rotas) queda dentro del ruido para 164 problemas.

## Requisitos de hardware

- VRAM estimada: 59,9 GiB para W4A8 y 60,5 GiB para FP8-dense en pesos; el KV cache es adicional.
- GPU objetivo: AMD Radeon AI PRO R9700 (RDNA4, gfx1201, 32 GB). La variante W4A8 se probó en una sola tarjeta con --max-model-len 65536; la FP8-dense requiere dos tarjetas (TP2) y no arrancó en una sola a --gpu-memory-utilization 0.92 por falta de memoria para el KV cache.
- No cabe en GPUs de consumo de 24 GB ni en tarjetas con menos de 32 GB.
- Despliegue: vLLM sobre ROCm con el plugin vllm_r9700_mod, que aporta los kernels MXFP4 para RDNA4 (vLLM upstream emula y descarta las activaciones FP8 en el MoE). Se recomienda la imagen Docker del plugin.
- Configuración de referencia: --max-model-len 1048576, --max-num-seqs 16, --gpu-memory-utilization 0.92, --reasoning-parser qwen4; variables DEBUG_CLR_DEVICE_ORDERING_EDGE=0 y HSA_ENABLE_IPC_MODE_LEGACY=0 en imágenes ROCm.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | HumanEval | Licencia | Hardware |
|---|---|---|---|---|---|---|
| Este modelo (W4A8) | 56,8B (MoE, 35B activos) | 65.536 probados (1M en FP8-dense) | 74,1% | 93,9% | Apache 2.0 | R9700 32 GB |
| Variante FP8-dense | 56,8B (MoE) | 1M | 76,0% | 92,1% | Apache 2.0 | 2x R9700 |
| Base OS-Software (UD-Q4_K_XL) | 56,8B (MoE) | no disponible | 80,54% | 93,90% | Apache 2.0 | no disponible |
| Qwen/Qwen4-35B-A3B (original) | 56,8B (MoE) | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de benchmarks del Qwen4-35B-A3B original en la información proporcionada, por lo que la comparación con alternativas de otros fabricantes queda como no disponible.

## Limitaciones y advertencias

- Alucinación: no se documentan tasas, pero es un riesgo inherente a modelos de lenguaje; el modo thinking off usado en las evaluaciones puede afectar a la fiabilidad del razonamiento.
- Sesgos: no se publican análisis de sesgo; la edición "Heretic" modifica el comportamiento de rechazo, lo que puede degradar salvaguardas de seguridad.
- Modelo "uncensored": solo 2 rechazos de 208 prompts dañinos, lo que implica que puede generar contenido perjudicial; requiere filtros externos en producción.
- Idiomas: solo inglés y japonés; el castellano no está declarado como soportado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y la responsabilidad sobre el contenido generado recae en el desplegador.
- Hardware muy específico: depende del plugin vllm_r9700_mod y de kernels RDNA4; en otras GPUs el rendimiento puede degradarse o no funcionar.
- La variante W4A8 no alcanza 1M de contexto en una sola tarjeta (probado a 65.536); para contexto completo hay que usar la FP8-dense con dos GPUs.
- Las métricas MMLU y HumanEval provienen de un harness propio del autor y no son directamente comparables con las del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/Qwen4-35B-A3B-Uncensored-Heretic-v2-MXFP4-W4A8-R9700
- Variante FP8-dense: https://huggingface.co/NeuralNotwerk/Qwen4-35B-A3B-Uncensored-Heretic-v2-MXFP4-W4A8-FP8dense-R9700
- Modelo base (BF16): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2
- GGUFs del modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Plugin vLLM para R9700: https://github.com/NeuralNotwerk/vllm_r9700_mod
- Script de cuantización: https://github.com/NeuralNotwerk/vllm_r9700_mod/blob/main/tools/quantize_mxfp4.py
- Dataset de evaluación de rechazos (EN): https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación de rechazos (JA): https://huggingface.co/datasets/OS-Software/harmful_behaviors_ja
