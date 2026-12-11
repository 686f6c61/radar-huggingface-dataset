# ZETIC-ai/Qwen4-35B-A3B-Korean

## Resumen

Qwen4-35B-A3B-Korean es un ajuste fino en coreano del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollado por ZETIC-ai y publicado como un modelo único ya fusionado (merged) en BF16, sin necesidad de adaptadores PEFT/LoRA. El modelo base es una arquitectura MoE de tipo Qwen4 con 35B parámetros totales y 3B activos, más una tabla de embeddings N-gram PLE de 20B, y pipeline image-text-to-text (visión y lenguaje). El ajuste se realizó mediante SFT con rsLoRA 3D-MoE sobre NVIDIA B200 y una segunda etapa de DPO con anclaje RPO, combinados en un model soup al 35 % (65 % SFT + 35 % DPO).

El objetivo declarado es corregir el comportamiento lingüístico del modelo base en coreano: eliminar la mezcla de caracteres chinos simplificados en las respuestas (del 25 % al 0 %), lograr un 100 % de pureza en el idioma de las etiquetas think (frente al 0 % del base) y mejorar el rendimiento en evaluaciones específicas de coreano como KMMLU-Pro-2026 (+4,41 puntos) y HAE_RAE 1.1 (+2,27 puntos). Es relevante para equipos que necesitan un modelo multimodal con razonamiento en coreano que pueda desplegarse con transformers, vLLM, SGLang o llama.cpp sin capas adicionales de adaptadores.

El repositorio ocupa 113,7 GB, los pesos están en safetensors y el modelo conserva íntegra la estructura original Qwen4MoeForConditionalGeneration (visión, MTP, tokenizer y processor), por lo que se ejecuta igual que el modelo base. La licencia no está indicada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con tabla de embeddings N-gram PLE; multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (según safetensors); el autor lo describe como 35B MoE + 20B PLE N-gram Embedding |
| Parametros activos | 3B (según descripción del autor: 35B MoE / 3B active) |
| Longitud de contexto | no disponible (el ejemplo de vLLM usa --max-model-len 32768, pero no se confirma como contexto máximo oficial) |
| Tipos de cuantizacion | no disponible (el modelo se publica en BF16; no se listan cuantizaciones oficiales) |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16) |
| Otros datos | Modelo base: Qwen/Qwen4-35B-A3B; pipeline: image-text-to-text; librería: transformers (>=5.27.0 recomendado por el autor); repo: 113,7 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura MoE con 35B parámetros totales y 3B activos, complementada con una tabla de embeddings N-gram PLE de 20B parámetros (38,15 GiB en BF16) que el autor describe como parte del diseño del modelo base. La estructura completa Qwen4MoeForConditionalGeneration se preserva al 100 %, incluyendo módulos de visión, MTP, tokenizer y processor, de modo que el modelo fusionado es equivalente al original en términos de arquitectura y puede cargarse con Qwen4MoeForCausalLM (solo texto) o Qwen4MoeForConditionalGeneration (multimodal).

El entrenamiento se realizó en dos etapas sobre NVIDIA B200. La etapa 1 consistió en SFT con rsLoRA 3D-MoE en BF16: 147,3 minutos, 433 pasos, 29,89 millones de tokens y 27.880 ejemplos, con un modo dual que combina 10.063 ejemplos con etiquetas think en coreano (effort=high) y 17.817 ejemplos de respuesta directa (effort=off); la pérdida de validación bajó de 1,2449 a 0,8181 (PPL -34,6 %). La etapa 2 aplicó DPO con referencias precalculadas y anclaje RPO: 53,7 minutos, 224 pasos y 7,4 (dato truncado en la model card) de algún volumen de tokens o ejemplos no especificado completamente. Los adaptadores resultantes se fusionaron mediante un model soup al 35 % (0,65 SFT + 0,35 DPO) con precisión bit-exacta. El autor indica que la evaluación se hizo con semilla 42, mismos prompts y verificación de contaminación de datos del 0 % sobre 7.911 elementos hash.

## Capacidades

- Generación de texto y razonamiento en coreano e inglés, con modo de razonamiento explícito controlado mediante el parámetro reasoning_effort ("high" para etiquetas think en coreano, "off" para respuesta directa).
- Comprensión multimodal image-text-to-text: el pipeline declarado es image-text-to-text y se conservan los módulos de visión del modelo base.
- Razonamiento multi-paso y resolución de problemas (el ejemplo de la model card es un problema de lógica de disposición circular).
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada (los tags no lo confirman).
- Capacidades de agente: no disponible explícitamente; el modo de razonamiento y el soporte de plantillas de chat permiten integraciones, pero no se documenta un framework de agentes.
- Multilingüismo limitado a coreano e inglés según los metadatos de idioma.
- Pureza lingüística mejorada: 100 % de etiquetas think en coreano y 0 % de mezcla de caracteres chinos simplificados en respuestas (frente al 25 % del base).
- Compatibilidad con transformers, vLLM, SGLang y llama.cpp sin adaptadores LoRA/PEFT.
- Soporte de decodificación con plantilla de chat (apply_chat_template) con control de preservación de etiquetas think.

## Casos de uso

- Atención al cliente en coreano: el modelo puede gestionar conversaciones multi-turno con respuestas en coreano puro, sin mezcla de caracteres chinos, lo que reduce errores de tono y mejora la percepción de calidad en mercados coreanos.
- Generación de correos y comunicaciones comerciales: con reasoning_effort="off" produce respuestas directas y rápidas, adecuadas para borradores de emails de atención al cliente, avisos de retraso de entrega o comunicaciones internas, como se muestra en el ejemplo de la model card.
- Razonamiento lógico y resolución de acertijos en coreano: el modo effort="high" genera cadenas de pensamiento en coreano con hasta 1.536 tokens nuevos recomendados, útil para problemas de lógica, planificación y análisis estructurado.
- Asistentes multimodales con imágenes: al conservar los módulos de visión, puede emplearse en aplicaciones que combinan texto e imagen (descripción de documentos, extracción de información de capturas o gráficos) con salida en coreano.
- Evaluación académica y benchmarking en coreano: los resultados en KMMLU-Pro-2026 (62,65 %) y HAE_RAE 1.1 (65,91 %) lo hacen adecuado como modelo de referencia para experimentos de evaluación lingüística en coreano.
- Despliegue en backend de aplicaciones vía API compatible con OpenAI: con vLLM o SGLang se puede servir como endpoint /v1/chat/completions y consumirlo desde SDK de Python, Node o móvil, facilitando la integración en productos existentes.
- Investigación en ajuste fino eficiente: la publicación separada de adaptadores LoRA (SFT/DPO) y la receta de model soup permiten reproducir o extender el entrenamiento en entornos con GPUs B200.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan el modelo base con el ajuste coreano bajo las mismas condiciones (semilla 42, mismos prompts, 7.911 elementos hash, 0 % de contaminación de datos).

| Métrica | Baseline Qwen4-35B-A3B | Qwen4-35B-A3B-Korean | Cambio |
|---|---:|---:|---:|
| KMMLU-Pro-2026 (340 preguntas, 68 materias) | 58,24 % (198) | 62,65 % (213) | +4,41 pp |
| HAE_RAE_BENCH 1.1 (220 preguntas) | 63,64 % (140) | 65,91 % (145) | +2,27 pp |
| Fluency Suite: pureza de etiquetas think en coreano | 0,00 % | 100,00 % | +100,00 pp |
| Fluency Suite: tasa de mezcla de chino simplificado en respuestas | 25,00 % | 0,00 % | -25,00 pp |
| Media de proporción de hangul en 4 diagnósticos clave | 73,70 % | 97,8 % | +24,1 pp |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- Inferencia en BF16 completa: aproximadamente 103,4 GiB para el módulo de texto (Qwen4MoeForCausalLM), lo que requiere GPU de 120 GB o más (B200, H200) o tensor parallelism con TP=2.
- Ejecución en una única GPU de 80 GB (H100/A100): es posible manteniendo la tabla PLE N-gram de 38,15 GiB en RAM de host y cargando solo 65,26 GiB en GPU, sin pérdida por cuantización. Se recomienda al menos 128 GiB de RAM de host.
- Cabe en GPU de consumo: no disponible; el tamaño en BF16 (más de 100 GiB) impide su uso en GPUs consumer convencionales (RTX 4090 de 24 GB, etc.) sin cuantización, y no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers (>=5.27.0), vLLM (dtype bfloat16, trust-remote-code, TP=2 o GPU de 120 GB+), SGLang y llama.cpp según el autor.
- Dependencias recomendadas: accelerate>=1.16.0, safetensors>=0.8.0, tiktoken>=0.14.0, xgrammar>=0.2.9, flash-linear-attention>=0.6.1.
- Configuración de generación sugerida: max_new_tokens >= 1.536 para razonamiento en coreano, temperatura 0,8, top_p 0,95, top_k 20.
- Latencia y throughput: no disponibles en la información proporcionada. El autor reporta tiempos de entrenamiento (147,3 min para SFT y 53,7 min para DPO) pero no métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| ZETIC-ai/Qwen4-35B-A3B-Korean | 56,8B totales (3B activos) | no disponible | ko, en | no disponible | Ajuste coreano con DPO/RPO y model soup; multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE + 20B PLE (3B activos) | no disponible | no disponible en la información | no disponible | Base sin ajuste coreano; 58,24 % en KMMLU-Pro-2026 y 0 % de pureza think en coreano |
| ZETIC-ai/Qwen4-35B-A3B-Korean-LoRA | no disponible | no disponible | ko, en | no disponible | Adaptadores SFT/DPO separados, misma receta; requiere PEFT |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal con especialización en coreano) en los datos proporcionados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen4-35B-A3B, hereda los sesgos del modelo base, no evaluados aquí.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasa de alucinación para este ajuste.
- Limitaciones de idioma: solo se declaran coreano e inglés; el rendimiento en otros idiomas no está evaluado y podría degradarse respecto al base.
- Restricciones de licencia: la licencia no está indicada, por lo que no se puede confirmar el uso comercial; es imprescindible verificar la licencia del modelo base Qwen/Qwen4-35B-A3B y del repositorio antes de producción.
- Requisitos de hardware elevados: más de 100 GiB en BF16 y dependencia de GPUs de 80-120 GB o configuraciones con offload de la tabla PLE a CPU; no hay cuantizaciones oficiales publicadas.
- Dependencia de versiones concretas: el autor exige transformers>=5.27.0 y otras dependencias específicas; versiones anteriores pueden fallar al cargar el modelo.
- Configuración delicada: el modo de razonamiento requiere max_new_tokens >= 1.536 y parámetros de muestreo concretos; valores distintos pueden degradar la calidad o truncar las etiquetas think.
- Evaluación limitada: los benchmarks publicados son propios (KMMLU-Pro-2026, HAE_RAE 1.1, Fluency Suite) y no incluyen métricas estándar ampliamente comparables; la reproducibilidad externa no está verificada.
- Datos de entrenamiento parcialmente truncados en la model card (etapa DPO), lo que impide auditar completamente la receta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZETIC-ai/Qwen4-35B-A3B-Korean
- Adaptadores LoRA (SFT/DPO): https://huggingface.co/ZETIC-ai/Qwen4-35B-A3B-Korean-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
