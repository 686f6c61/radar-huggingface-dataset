# zhangsy28/wdscillm-lora

## Resumen

wdscillm-lora es un adaptador LoRA publicado por el usuario zhangsy28 sobre el modelo base Qwen3-8B. No se trata de un modelo completo, sino de un conjunto de pesos de ajuste fino (fine-tuning) que debe cargarse conjuntamente con el modelo base original de Qwen para poder realizar inferencia. El repositorio ocupa 0,2 GB e incluye únicamente los pesos del adaptador y los ficheros del tokenizador, no los pesos completos del modelo base.

El adaptador está orientado a generación de texto conversacional y, por el ejemplo incluido en la model card, parece vinculado a un dominio de investigación sobre previsión de demanda de agua urbana a corto plazo (el acrónimo wdscillm sugiere "water demand short-term forecasting" o similar, aunque el autor no lo explicita). El ejemplo de inferencia plantea una pregunta sobre por qué la previsión de demanda de agua a corto plazo es crítica para las empresas de servicios públicos, lo que apunta a un ajuste orientado a razonamiento técnico en ese ámbito.

Se trata de un artefacto de investigación con muy poca tracción (43 descargas y 1 like en el momento de la consulta), sin benchmarks publicados ni documentación sobre el dataset de entrenamiento. Su relevancia es limitada fuera del contexto académico concreto para el que fue creado, pero resulta útil como ejemplo de adaptador LoRA ligero sobre Qwen3-8B con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer decoder-only Qwen3-8B |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB; el modelo base Qwen3-8B tiene 8,2 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-8B, 32 768 tokens nativos, ampliable) |
| Tipos de cuantizacion | No disponible para el adaptador; el base Qwen3-8B admite bf16, fp16, int8, int4 (GGUF/AWQ/GPTQ) segun el ecosistema |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), compatible con transformers y PEFT 0.17.1 |

## Arquitectura y entrenamiento

El adaptador se construye mediante LoRA (Low-Rank Adaptation) sobre Qwen3-8B, un transformer decoder-only denso de 8,2 mil millones de parámetros desarrollado por el equipo Qwen de Alibaba. La model card indica que el entrenamiento se realizó con Llama-Factory (etiqueta `llama-factory`), aunque no se especifican el rango del adaptador, el alpha, los módulos objetivo ni la composición del dataset de ajuste fino. Tampoco se detallan el número de tokens de entrenamiento, si hubo RLHF/DPO ni hiperparámetros concretos.

El autor declara explícitamente que no se incluyen en el repositorio los datasets de entrenamiento ni de evaluación, ni los estados de reanudación del entrenamiento. La evaluación documentada emplea decodificación greedy (`do_sample=False`), sin system prompt, con el modo de razonamiento (thinking) desactivado mediante `enable_thinking=False` y un máximo de 3072 tokens nuevos. Esta configuración sugiere que el adaptador fue evaluado en un régimen determinista y sin cadena de pensamiento explícita, lo que conviene replicar para obtener resultados comparables.

## Capacidades

- Generación de texto conversacional en inglés (el ejemplo de la model card está en inglés; no se documentan otros idiomas).
- Razonamiento técnico y explicativo sobre dominios especializados, presumiblemente relacionados con la gestión y previsión de recursos hídricos.
- Respuesta a preguntas de tipo analítico y justificación de conceptos, según el ejemplo incluido.
- Compatibilidad con el chat template de Qwen3 (`apply_chat_template`) y con el flag `enable_thinking` del base.
- Soporte de tool calling y function calling: heredado del base Qwen3-8B, aunque no verificado ni documentado para este adaptador.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingües: no documentadas.
- Modo thinking: desactivado en la evaluación de referencia; no se reporta comportamiento con thinking activado.

## Casos de uso

- Investigación académica en previsión de demanda de agua urbana: el adaptador puede emplearse para generar explicaciones y justificaciones sobre por qué la previsión a corto plazo es crítica para las utilities, tal como ilustra el ejemplo de la model card.
- Asistente técnico especializado en dominio hídrico: integrado en un pipeline de consulta-respuesta para ingenieros y gestores de recursos hídricos, aprovechando el ajuste fino sobre el corpus del estudio.
- Reproducción de experimentos: sirve para replicar los resultados del artículo asociado (pendiente de publicación) usando la configuración de evaluación documentada (greedy, sin system prompt, thinking desactivado).
- Base para nuevos ajustes LoRA: al ser un adaptador ligero sobre Qwen3-8B, puede combinarse o continuar entrenándose con PEFT para otras tareas del mismo dominio.
- Generación de documentación técnica: redacción de informes y notas explicativas sobre modelos de demanda y planificación de recursos, siempre con revisión humana por el riesgo de alucinación.
- Prototipado rápido en investigación: al requerir solo 0,2 GB de adaptador más el base, permite experimentar con bajo coste de almacenamiento en entornos con Qwen3-8B ya desplegado.
- Evaluación comparativa de adaptadores LoRA: útil como referencia en estudios sobre fine-tuning eficiente en dominios científicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 0,2 GB, pero requiere cargar el base Qwen3-8B completo. En bf16/fp16 se necesitan aproximadamente 16-17 GB de VRAM solo para pesos, más overhead de activaciones y KV cache; en cuantización int8 unos 9-10 GB; en int4 (GGUF/AWQ) unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 sin cuantizar; RTX 3090/4080 (16-24 GB) para int8; GPUs consumer de 8-12 GB solo con cuantización int4.
- Cabe en GPU consumer: sí, con cuantización int4 en GPUs de 8 GB o más; en bf16 requiere al menos 24 GB (RTX 4090, RTX 3090).
- Opciones de despliegue: transformers + PEFT (documentado por el autor), vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama (requiere fusionar el adaptador con el base y convertir a GGUF), TGI (soporte de adaptadores PEFT).
- Latencia y throughput estimados: no disponibles; dependen del hardware, la cuantización y la longitud de generación (hasta 3072 tokens nuevos en la configuración de evaluación).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| wdscillm-lora (este) | Adaptador sobre 8,2 B | No disponible | Apache 2.0 | safetensors (PEFT) | Ajuste de dominio, sin benchmarks |
| Qwen/Qwen3-8B | 8,2 B | 32 768 nativos (ampliable) | Apache 2.0 | safetensors, GGUF | Modelo base, benchmarks publicados por Qwen |
| Adaptadores LoRA de dominio sobre Qwen3-8B | Variable | Heredado del base | Segun autor | safetensors (PEFT) | Depende del dataset; sin comparativa estandarizada |
| Llama 3.1 8B | 8,0 B | 131 072 | Llama 3.1 Community License | safetensors, GGUF | Alternativa generalista con contexto mayor |

La comparación directa con otros adaptadores de dominio no es posible por la ausencia de benchmarks y de documentación del dataset. Frente al base Qwen3-8B, este adaptador sacrifica generalidad a cambio de especialización, sin datos públicos que cuantifiquen la mejora.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar y cargar Qwen3-8B, lo que implica ~16 GB de pesos en bf16 además del adaptador.
- Ausencia total de benchmarks: no hay evidencia pública de mejora sobre el base en ninguna tarea.
- Dataset de entrenamiento no documentado: se desconoce la composición, el tamaño y los posibles sesgos introducidos.
- Riesgo de alucinación: el propio autor advierte de posibles inexactitudes, agravado por el enfoque en un dominio técnico donde los datos erróneos tienen consecuencias.
- Idiomas no documentados: probablemente centrado en inglés; el rendimiento en castellano no está verificado.
- Contexto no especificado: se hereda del base, pero no se confirma que el ajuste preserve el comportamiento en ventanas largas.
- Uso previsto exclusivamente académico y de exploración según el autor, pese a la licencia Apache 2.0 que permitiría uso comercial.
- Configuración de evaluación muy concreta (greedy, sin system prompt, thinking desactivado): desviarse de ella puede degradar los resultados.
- Tracción mínima (43 descargas, 1 like): no ha sido validado por la comunidad.
- El artículo asociado aún no tiene información bibliográfica disponible, lo que impide citar la metodología.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/zhangsy28/wdscillm-lora
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Llama-Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- PEFT (librería de adaptadores): https://github.com/huggingface/peft
- Transformers: https://github.com/huggingface/transformers
