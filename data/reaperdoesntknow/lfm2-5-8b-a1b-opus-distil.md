# reaperdoesntknow/LFM2.5-8B-A1B-Opus-Distil

## Resumen

LFM2.5-8B-A1B-Opus-Distil es un checkpoint de ajuste fino supervisado (SFT) desarrollado por el usuario independiente reaperdoesntknow sobre el modelo base LiquidAI/LFM2.5-8B-A1B, un Liquid Foundation Model de tipo híbrido causal publicado por Liquid AI. El ajuste se realizó sobre el dataset angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k, orientado a generar respuestas con estilo de razonamiento, y emplea una pila de optimización propia denominada CIxOpt, basada en enrutamiento heterogéneo de parámetros y participación dispersa (sparse fine-tuning) en lugar de una modificación completa del backbone.

El modelo cuenta con 8.467.856.832 parámetros totales según los pesos en safetensors, un repositorio de 33,9 GB y licencia Apache 2.0 heredada del modelo base. Su propósito declarado es la investigación: estudiar la adaptación eficiente de modelos de la familia LFM bajo restricciones de cómputo, probar el optimizador CIxOpt y evaluar la transferencia de estilos de razonamiento sobre un backbone líquido.

Es relevante ahora porque explora una vía poco común en el ecosistema: la combinación de un modelo base híbrido (Liquid Foundation Model) con una estrategia de ajuste que congela la mayor parte de la estructura preentrenada y adapta selectivamente capas superiores de proyección y normalización. Esto lo convierte en un objeto de estudio útil para quienes investigan optimizadores alternativos y adaptación de bajo coste, más que en un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid Foundation Model / modelo causal híbrido (familia lfm2_moe) |
| Parametros totales | 8.467.856.832 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas en la informacion disponible) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-8B-A1B, un Liquid Foundation Model de tipo causal híbrido (etiquetado como lfm2_moe en los tags de Hugging Face). La model card no detalla la composición interna de capas, el número de expertos ni la ventana de contexto efectiva, por lo que esos datos deben considerarse no disponibles en la información proporcionada. El tamaño total de parámetros (8,47 mil millones) sitúa al modelo en la gama media, y el repositorio de 33,9 GB es coherente con pesos en bf16/fp16 sin cuantizar.

El ajuste fino se realizó mediante SFT sobre el dataset angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k, procesado en formato de chat compatible con el tokenizer y con filtrado de ejemplos vacíos o malformados. La innovación técnica principal es el optimizador CIxOpt, que aplica enrutamiento heterogéneo según el tipo de parámetro y la estructura del tensor: momentum de signo estilo Lion para matrices de proyección grandes, actualizaciones estilo AdamW para superficies de normalización sensibles, manejo estilo Adamax para embeddings o cabezas de lenguaje, estado del optimizador en fp32 para seguridad con bf16/fp16, centralización de gradientes en gradientes matriciales, filtrado de cautela consciente de discrepancia para actualizaciones de signo, weight decay desacoplado y clipping de gradientes. La estrategia de participación dispersa congela la mayor parte del backbone preentrenado y adapta selectivamente módulos de proyección y normalización de capas superiores, preservando el sustrato representacional inferior. No se especifican en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto causal en inglés con estilo de razonamiento explícito.
- Razonamiento analítico y compresión de trazas de razonamiento (reasoning trace compression).
- Explicación técnica y generación de respuestas analíticas.
- Seguimiento de instrucciones (instruction-following) tras el ajuste SFT.
- Capacidad de servir como backbone experimental para agentes de pequeña escala.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking explícito: no confirmado; la model card menciona estilo de razonamiento, no etiquetas think verificadas.

## Casos de uso

- Investigación sobre optimizadores alternativos: el checkpoint permite reproducir y comparar el comportamiento de CIxOpt frente a AdamW o Lion estándar en un backbone LFM, midiendo la degradación o mejora de capacidades tras el ajuste disperso.
- Estudio de adaptación eficiente: sirve para analizar qué capas (proyección y normalización superiores) concentran la transferencia de estilo de razonamiento y cuáles permanecen intactas respecto al modelo base.
- Generación de explicaciones técnicas: el ajuste sobre datos de razonamiento lo hace adecuado para producir respuestas analíticas paso a paso en dominios como arquitecturas de modelos o fundamentos de aprendizaje automático.
- Compresión de trazas de razonamiento: puede emplearse para resumir cadenas de razonamiento largas en explicaciones más concisas, un caso de uso declarado por el autor.
- Backbone para agentes experimentales: al ser un modelo de 8,47 mil millones de parámetros, puede integrarse en prototipos de agentes de un solo paso con requisitos moderados de VRAM.
- Evaluación comparativa de modelos pequeños o con adaptación dispersa: útil como punto de referencia en estudios de comportamiento de modelos de la familia LFM frente a otros causales de tamaño similar.
- Adaptación de dominio posterior: al conservar la mayor parte del backbone, es un punto de partida razonable para fine-tuning adicional específico de dominio con coste reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el modelo no ha sido evaluado de forma completa en suites de seguridad, factualidad, código, matemáticas o seguimiento de instrucciones.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 17-18 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: aproximadamente 9-10 GB de pesos, viable en GPUs de 16 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 5-6 GB de pesos, viable en GPUs consumer de 8-12 GB, aunque las cuantizaciones GGUF no están publicadas en la información disponible.
- GPUs recomendadas: A100 40/80 GB o H100 para inferencia en precisión completa con contexto largo; RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3090, 4080 o 4070 Ti para cuantización de 8 bits.
- Cabe en GPU consumer: sí, en RTX 4090 en bf16 y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: transformers (soporte nativo según la model card, con trust_remote_code), y potencialmente vLLM, TGI o llama.cpp si se generan conversiones compatibles; no se confirma soporte explícito en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LFM2.5-8B-A1B-Opus-Distil | 8,47 B | no disponible | Apache 2.0 | Checkpoint experimental con CIxOpt y ajuste disperso |
| LiquidAI/LFM2.5-8B-A1B (base) | 8,47 B | no disponible | Apache 2.0 | Backbone original sin ajuste de razonamiento |
| Modelos causales de ~8B (p. ej. Llama 3.1 8B, Qwen2.5 7B) | ~7-8 B | 128K (Llama 3.1), 128K (Qwen2.5) | Licencias comunitarias variables | Referencia de categoría; no comparables directamente por familia arquitectónica distinta |

La comparación directa con modelos de la misma categoría no está disponible en la información proporcionada, ya que no se han publicado métricas del checkpoint ni del modelo base en la model card.

## Limitaciones y advertencias

- Modelo experimental: el autor lo describe como checkpoint de investigación, no apto para despliegue autónomo de alto riesgo sin evaluación adicional.
- Riesgo de alucinación: puede inventar hechos, citas, fechas o atribuciones de fuentes.
- Sesgos heredados: puede arrastrar sesgos del modelo base y del dataset de ajuste.
- Sobregeneración de razonamiento: tiende a producir explicaciones largas cuando se prefieren respuestas breves.
- Sensibilidad al formato de prompt: el rendimiento puede variar según el formato de chat empleado.
- Idiomas: solo inglés declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en seguridad, factualidad, código, matemáticas o instrucción.
- Adaptación dispersa desigual: algunas capacidades pueden permanecer cercanas al modelo base mientras otras cambian de forma no uniforme.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las dependencias upstream y el dataset podrían imponer condiciones adicionales no detalladas.
- Uso prohibido por el autor: diagnóstico médico, juicio legal, decisiones financieras, respuesta a emergencias, automatización ofensiva en ciberseguridad, selección de personal, vigilancia o decisiones de targeting, y cualquier contexto que exija precisión factual verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/LFM2.5-8B-A1B-Opus-Distil
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Dataset de ajuste: https://huggingface.co/datasets/angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k
- Liquid AI (organización): https://huggingface.co/LiquidAI
