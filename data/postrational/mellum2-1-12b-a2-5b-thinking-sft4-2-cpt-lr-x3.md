# postrational/Mellum2.1-12B-A2.5B-Thinking-sft4.2-cpt-lr-x3

## Resumen

Mellum2.1-12B-A2.5B-Thinking-sft4.2-cpt-lr-x3 es un ajuste fino (fine-tuning) del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking, desarrollado por el usuario postrational y publicado bajo licencia Apache 2.0. Se trata de un modelo de generación de texto en inglés especializado en razonamiento con modo thinking, derivado de la familia Mellum de JetBrains. El nombre del checkpoint sugiere una etapa de entrenamiento supervisado (SFT) seguida de un continual pre-training (CPT) con una tasa de aprendizaje multiplicada por tres, aunque la model card no detalla la composición exacta del dataset ni la metodología.

El modelo cuenta con 12.149.923.072 parámetros totales (aproximadamente 12,15 mil millones) y una arquitectura de mezcla de expertos (MoE) con 2.500 millones de parámetros activos, según se deduce de la nomenclatura A2.5B. Está pensado para tareas de razonamiento multi-paso, generación de código y conversación, e incluye soporte para las etiquetas think que permiten separar el proceso de razonamiento de la respuesta final.

Su relevancia radica en que ofrece un modelo MoE de tamaño medio con un coste de inferencia reducido (solo 2,5B parámetros activos) y licencia permisiva, lo que facilita su despliegue en entornos de producción. Sin embargo, la información pública disponible es muy limitada: la model card es mínima y no se han publicado benchmarks ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer (derivada de JetBrains Mellum2.1) |
| Parametros totales | 12.149.923.072 (12,15B) |
| Parametros activos | 2.500.000.000 (2,5B, segun nomenclatura A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors, compatible con cuantizacion via Unsloth/GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint JetBrains/Mellum2.1-12B-A2.5B-Thinking, que a su vez pertenece a la familia Mellum de JetBrains. La arquitectura es de mezcla de expertos (MoE) con 12,15B parámetros totales y 2,5B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. No se dispone de información detallada sobre el número de capas, dimensión oculta, número de expertos ni mecanismo de enrutamiento en la información proporcionada.

En cuanto al entrenamiento, la model card indica únicamente que fue entrenado con Unsloth y la librería TRL de Hugging Face, lo que permitió un entrenamiento "2x más rápido". El nombre del checkpoint (sft4.2-cpt-lr-x3) sugiere una fase de SFT (supervised fine-tuning) seguida de continual pre-training con tasa de aprendizaje triplicada, pero no se especifican el número de tokens, la composición del dataset, ni si hubo RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá del modo thinking heredado del modelo base.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-paso mediante modo thinking (etiquetas think que separan el razonamiento de la respuesta final).
- Generación de código y tareas de programación (heredadas de la familia Mellum de JetBrains, orientada a código).
- Razonamiento matemático y lógico (presumible por el modo thinking, aunque no verificado con benchmarks).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: parcial, vía modo thinking, sin documentación específica de integración con frameworks de agentes.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistencia de programación en IDE: el modelo puede autocompletar y explicar código en inglés, aprovechando el modo thinking para descomponer problemas de depuración. Es adecuado por su bajo coste de inferencia (2,5B activos) y su origen en la familia Mellum de JetBrains, orientada a código.
- Razonamiento matemático paso a paso: para problemas que requieren cadena de pensamiento, el modo thinking permite generar el desarrollo antes de la respuesta final, útil en entornos educativos o de validación.
- Generación de documentación técnica: dado un fragmento de código, el modelo puede producir explicaciones y comentarios en inglés, con contexto suficiente para módulos de tamaño moderado (siempre que el contexto real lo permita, dato no disponible).
- Chatbot de soporte técnico en inglés: conversaciones multi-turno con razonamiento explícito, desplegable en infraestructura modesta gracias a los 2,5B parámetros activos.
- Prototipado rápido de pipelines de NLP: al estar en formato transformers/safetensors y ser compatible con text-generation-inference, se puede integrar en servicios de inferencia estándar.
- Investigación sobre fine-tuning y MoE: el checkpoint sirve como caso de estudio de SFT + CPT con Unsloth, útil para reproducir recetas de ajuste eficiente.
- Evaluación comparativa de modos thinking: permite estudiar cómo el razonamiento explícito afecta a la calidad de respuesta en modelos MoE de tamaño medio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 24-25 GB solo para pesos (12,15B parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: ~12-13 GB; en 4 bits (GGUF/AWQ/GPTQ): ~7-8 GB.
- GPU recomendadas: A100 40GB, H100, L40S para FP16; RTX 4090 (24 GB) para FP16 justo o 8 bits con margen; RTX 3090/4080 para cuantización 4-8 bits.
- Cabe en GPU de consumo: sí, en cuantización 4 bits en GPUs con 8-12 GB (RTX 3060 12GB, RTX 4070, etc.), y en 8 bits en GPUs de 16 GB o más.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp/Ollama (previa conversión a GGUF), Unsloth para fine-tuning.
- Latencia y throughput estimados: no disponibles; al ser MoE con 2,5B activos, el throughput debería ser superior al de un denso de 12B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Thinking-sft4.2-cpt-lr-x3 (este) | 12,15B / 2,5B | no disponible | Apache 2.0 | Hugging Face |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking (base) | 12,15B / 2,5B | no disponible | no disponible en la informacion | Hugging Face |
| Modelos MoE de tamano similar (p. ej. Mixtral 8x7B) | 46,7B / 12,9B | 32k | Apache 2.0 | Hugging Face |
| Modelos densos de ~12B (p. ej. Mistral-Nemo 12B) | 12B / 12B | 128k | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo del modelo frente a estas alternativas, por lo que la comparación se limita a parámetros, contexto y licencia. El contexto de Mistral-Nemo y Mixtral se incluye como referencia de la categoría; el contexto real de este checkpoint no está documentado.

## Limitaciones y advertencias

- Idiomas: solo inglés según la model card; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Sesgos: no documentados; al derivar de un modelo base de código, puede presentar sesgos hacia dominios de programación y inglés técnico.
- Riesgo de alucinación: no evaluado; el modo thinking puede generar cadenas de razonamiento plausibles pero incorrectas.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar su uso en tareas de contexto largo.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base (JetBrains/Mellum2.1) podría tener condiciones adicionales no reflejadas en esta ficha; conviene verificar la licencia del modelo base antes de producción.
- Model card mínima: no hay información sobre dataset, metodología de entrenamiento, evaluación de seguridad ni limitaciones específicas.
- Sin benchmarks: no se puede verificar su calidad frente a alternativas; se recomienda evaluación propia antes de adoptarlo.
- Fine-tuning de terceros: al ser un ajuste de un usuario independiente (postrational) y no del desarrollador original, no cuenta con el respaldo ni las garantías de JetBrains.
- Fecha de creación futura (2026-11-29): verificar la autenticidad y procedencia del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/postrational/Mellum2.1-12B-A2.5B-Thinking-sft4.2-cpt-lr-x3
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
- Paper, blog o demo oficial: no disponible en la informacion proporcionada.
