# RockTheBoat/DataDecide-300M-OPRD-D51-B-attention-50

## Resumen

DataDecide-300M-OPRD-D51-B-attention-50 es un checkpoint experimental de investigación publicado por el usuario RockTheBoat en Hugging Face. Se trata de un modelo base de tipo Llama de aproximadamente 371 millones de parámetros, obtenido mediante un proceso de destilación de conocimiento (knowledge distillation) a partir de `allenai/DataDecide-dolma1_7-300M`, un modelo de la familia DataDecide del Allen Institute for AI.

El modelo corresponde a la ablación `d51_ablation_attention` del proyecto OPRD (On-Policy Reverse Distillation, según el código de entrenamiento enlazado), ejecutada sobre el checkpoint step42500-seed-default tomando como profesor el step45787-seed-default. Los pesos se han convertido a la arquitectura Llama para facilitar su carga con herramientas estándar.

Su relevancia es exclusivamente de investigación: se trata de un experimento de ablación de atención dentro de un estudio de destilación sobre datos Dolma 1.7, con una mejora marginal en la pérdida NLL held-out (2.3600716 frente a 2.3606719 del modelo de partida). No está pensado para uso en producción ni cuenta con model card completa, licencia declarada ni idiomas especificados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Llama), pesos convertidos a arquitectura Llama |
| Parámetros totales | 371.491.840 (metadatos del Hub) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors, probablemente convertible a GGUF/INT8/INT4 con llama.cpp) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 0,7 GB |
| Modelo base | allenai/DataDecide-dolma1_7-300M |
| Tags | safetensors, llama, experimental, knowledge-distillation, oprd |

## Arquitectura y entrenamiento

El modelo es un transformer de arquitectura Llama con 371,49 millones de parámetros, derivado de `allenai/DataDecide-dolma1_7-300M`. La model card indica que los pesos originales se han convertido a la arquitectura Llama, lo que permite cargarlo con implementaciones estándar (transformers, llama.cpp, vLLM) sin necesidad de código específico.

El entrenamiento corresponde a la ablación `d51_ablation_attention` del proyecto OPRD, realizada sobre el checkpoint `step42500-seed-default` y usando como profesor el checkpoint `step45787-seed-default`. Los hiperparámetros reportados son batch de 64 y learning rate máximo de 2e-05. La pérdida NLL held-out en Dolma alcanzada es 2.3600716, frente a 2.3606719 del modelo de partida, una mejora muy pequeña (en torno a 0,0006) que sugiere que esta ablación de atención apenas modifica el comportamiento del modelo. No se especifican en la información disponible el número de tokens vistos, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva como modelo de lenguaje base (no ajustado por instrucciones).
- Capacidad de modelado de lenguaje y asignación de probabilidad (perplejidad/NLL) orientada a evaluación experimental.
- No consta soporte de tool calling, function calling ni modo de razonamiento explícito.
- No consta soporte de visión ni audio.
- Capacidades multilingües no documentadas (el dataset base Dolma 1.7 es mayoritariamente inglés, pero no se especifica en la information disponible).
- Uso previsto: experimentación en investigación sobre destilación y ablaciones de atención, no uso general.

## Casos de uso

- Investigación sobre destilación de conocimiento: el modelo sirve como punto de comparación frente a otros checkpoints de la misma familia OPRD/DataDecide para evaluar el efecto de la ablación de atención en la pérdida NLL.
- Estudio de ablaciones de atención: al ser un experimento concreto (`d51_ablation_attention`), permite analizar cómo variaciones en los mecanismos de atención afectan al comportamiento de un modelo de 300M durante el entrenamiento por destilación.
- Reproducción de experimentos: el código de entrenamiento está enlazado en el repositorio GitHub del proyecto, lo que permite reproducir o extender el experimento con otros checkpoints base y profesores.
- Evaluación de pipelines de conversión de pesos: al estar convertido a arquitectura Llama en safetensors, puede usarse para validar flujos de conversión y carga con herramientas estándar (transformers, llama.cpp).
- Benchmarking de modelos pequeños (~300M): como baseline en estudios sobre modelos de tamaño reducido entrenados con datos Dolma, comparando perplejidad y capacidad de generación.
- Pruebas de integración y CI en proyectos de investigación: al ser un repo pequeño (0,7 GB) y con pesos en safetensors, es adecuado para tests de carga y generación en entornos de desarrollo, no para aplicaciones reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la pérdida NLL held-out en Dolma:

| Métrica | Valor |
|---|---|
| NLL held-out Dolma (modelo final) | 2.3600716 |
| NLL held-out Dolma (modelo de partida) | 2.3606719 |
| Diferencia | ~0,0006 (mejora marginal) |

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,5 GB en FP16/BF16 (371M parámetros × 2 bytes) más overhead de activaciones y KV cache; aproximadamente 0,75 GB en INT8 y 0,4 GB en INT4.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también funciona en CPU sin GPU.
- Cabe holgadamente en GPU consumer, incluso en GPUs con 4-8 GB de VRAM.
- Opciones de despliegue: transformers (PyTorch), llama.cpp, Ollama (previa conversión a GGUF), vLLM y TGI son compatibles al ser arquitectura Llama en safetensors.
- Latencia y throughput: no disponibles; por el tamaño (300M) se espera alta velocidad en GPU consumer y uso viable en CPU, pero no hay datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RockTheBoat/DataDecide-300M-OPRD-D51-B-attention-50 | 371M | no disponible | NLL Dolma 2.3600716 (experimental) | no disponible | Hugging Face, repo de 0,7 GB |
| allenai/DataDecide-dolma1_7-300M (modelo base) | ~300M | no disponible | NLL Dolma 2.3606719 (referencia en esta ficha) | no disponible | Hugging Face |
| Modelos Llama de 300M de otros proyectos (p. ej. TinyLlama, SmolLM) | ~360M-1.350M | 2K-8K (según modelo) | Benchmarks públicos variados | Apache 2.0 / MIT (según modelo) | Hugging Face |

La comparación detallada con alternativas no está disponible en la información proporcionada; los datos de TinyLlama y SmolLM se incluyen solo como referencia de categoría y no deben tomarse como valores verificados en esta ficha.

## Limitaciones y advertencias

- Modelo experimental y de investigación: no apto para uso en producción ni para aplicaciones de usuario final.
- Sin licencia declarada: no se puede asumir permiso de uso comercial; es necesario contactar al autor o revisar la licencia del modelo base (allenai/DataDecide-dolma1_7-300M).
- Sin model card completa: faltan datos de contexto, idiomas, datos de entrenamiento y evaluación, lo que dificulta su uso responsable.
- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni tiene alineación de seguridad.
- Mejora marginal sobre el modelo de partida (NLL 2.3600716 frente a 2.3606719), lo que sugiere que la ablación tiene un efecto muy limitado.
- Riesgo de alucinación propio de un modelo de lenguaje base de 371M parámetros, agravado por su reducido tamaño y falta de datos de evaluación.
- Idiomas y cobertura lingüística no documentados; probable dominio principal del inglés por el dataset Dolma.
- Sin datos de sesgos conocidos publicados; no se han realizado evaluaciones de seguridad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D51-B-attention-50
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Código de entrenamiento: https://github.com/adamo1139/OPRD-Link/tree/62fa848/olmicro
