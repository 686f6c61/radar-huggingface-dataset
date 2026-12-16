# reaperdoesntknow/LFM2.5-8B-A1B-Opus-Distil

## Resumen

LFM2.5-8B-A1B-Opus-Distil es un checkpoint de ajuste fino experimental publicado por el usuario reaperdoesntknow sobre el modelo base LiquidAI/LFM2.5-8B-A1B, un Liquid Foundation Model de tipo causal con arquitectura híbrida y mezcla de expertos. El ajuste se realizó sobre el conjunto de datos angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k, orientado a generar respuestas con estilo de razonamiento en inglés, y emplea un stack de optimización propio denominado CIxOpt con participación dispersa de parámetros.

El modelo conserva los 8.467.856.832 parámetros del backbone original (8B totales, 1B activos según la nomenclatura A1B del modelo base) y la licencia Apache 2.0 heredada. Su relevancia es fundamentalmente metodológica: sirve para estudiar si un backbone LFM puede adaptarse de forma eficiente modificando solo superficies selectivas (capas superiores de proyección y normalización) en lugar de reentrenar el modelo completo.

Se trata de un checkpoint de investigación, no de un modelo listo para producción. El propio autor advierte de que no ha sido evaluado de forma exhaustiva en seguridad, factualidad, código, matemáticas ni seguimiento de instrucciones, y desaconseja su uso como único responsable de decisiones en dominios de alto riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid Foundation Model (LFM) / modelo causal híbrido con mezcla de expertos (lfm2_moe) |
| Parametros totales | 8.467.856.832 (aproximadamente 8,47B) |
| Parametros activos | 1B (según la nomenclatura A1B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en safetensors; el autor no documenta cuantizaciones publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-8B-A1B, un Liquid Foundation Model de tipo causal con arquitectura híbrida y mezcla de expertos (etiqueta lfm2_moe en el Hub). El ajuste fino se llevó a cabo sobre el dataset angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k, procesado en formato de chat compatible con el tokenizador y con filtrado previo de ejemplos vacíos o malformados. No se documenta el número de tokens de entrenamiento ni la composición detallada del dataset más allá de su nombre y su orientación a trazas de razonamiento.

La innovación técnica declarada es el optimizador CIxOpt, un stack de enrutamiento heterogéneo por tipo de parámetro: momentum de signo estilo Lion para matrices de proyección grandes, actualizaciones estilo AdamW para superficies de normalización sensibles, manejo estilo Adamax para embeddings y cabezas de lenguaje, estado del optimizador en fp32 para seguridad con modelos bf16/fp16, centralización de gradientes en matrices elegibles, filtrado de cautela consciente de discrepancia en actualizaciones de signo, weight decay desacoplado y gradient clipping. La estrategia de participación dispersa congela la mayor parte de la estructura preentrenada y adapta sobre todo capas superiores de proyección y normalización, preservando el sustrato representacional inferior. No se menciona RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto causal en inglés con estilo de razonamiento y explicaciones analíticas.
- Compresión de trazas de razonamiento y generación de explicaciones técnicas.
- Seguimiento de instrucciones en formato conversacional (chat), sujeto a la sensibilidad al formato del prompt que advierte el autor.
- Capacidades multilingües: limitadas al inglés según los metadatos del modelo.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: únicamente como backbone experimental, sin garantías.
- Capacidades especiales: no se documentan visión, audio ni modo de pensamiento explícito; el autor advierte de que el ajuste sobre datos de razonamiento no garantiza razonamiento correcto.

## Casos de uso

- Investigación sobre ajuste fino de Liquid Foundation Models: el checkpoint permite comparar el efecto de la adaptación dispersa frente al modelo base LFM2.5-8B-A1B en tareas de razonamiento en inglés.
- Experimentos de optimizador con CIxOpt: útil para reproducir y analizar el enrutamiento heterogéneo por tipo de parámetro en un backbone MoE de 8B.
- Generación de respuestas analíticas y explicaciones técnicas: el ajuste sobre trazas de razonamiento favorece respuestas explicativas en inglés, adecuadas para prototipos de documentación técnica.
- Compresión de trazas de razonamiento: el modelo puede resumir cadenas de razonamiento largas en explicaciones más cortas, aunque el autor advierte de que tiende a sobreproducir explicaciones cuando se prefieren respuestas breves.
- Backbone experimental para agentes: puede integrarse en prototipos de agentes de pequeño alcance, siempre que se añadan guardrails y verificación externa.
- Evaluación comparativa de modelos pequeños o con adaptación dispersa: sirve como punto de referencia en estudios de comportamiento de modelos de 8B con 1B de parámetros activos.
- Adaptación continua a dominio: el checkpoint está pensado para seguir ajustándose; su licencia Apache 2.0 facilita el trabajo derivado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el modelo no ha sido evaluado de forma completa en conjuntos de seguridad, factualidad, código, matemáticas ni seguimiento de instrucciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 8,47B parámetros, en bf16 serían necesarios aproximadamente 17 GB de pesos más overhead de activaciones y KV cache; en cuantización de 8 bits, unos 9-10 GB; en 4 bits, unos 5-6 GB. Estas cifras son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no documentadas. Por tamaño, cabría en GPUs de 24 GB (RTX 3090/4090) en bf16 con margen limitado, y en A100/H100 para despliegues con mayor contexto o concurrencia.
- Cabe en GPU de consumo: previsiblemente sí en RTX 4090/3090 en bf16 o con cuantización; no confirmado por el autor.
- Opciones de despliegue: transformers con trust_remote_code=True (único método documentado en la model card). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la arquitectura lfm2_moe puede requerir soporte específico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-Opus-Distil | 8,47B totales / 1B activos | no disponible | Apache 2.0 | Hugging Face (1.858 descargas, 12 likes) | Ajuste experimental sobre LFM2.5-8B-A1B con CIxOpt |
| LiquidAI/LFM2.5-8B-A1B | 8,47B totales / 1B activos | no disponible | Apache 2.0 (según metadatos heredados) | Hugging Face (modelo base oficial) | Modelo base sin ajuste de razonamiento |
| Alternativas de 8B densos (p. ej. familias Llama 3 8B o Mistral 7B) | 7-8B | 8k-32k según variante | licencias variables | Hugging Face | Comparativa no verificada en esta ficha; sin datos de rendimiento del checkpoint |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas; la comparación anterior es estructural y de licencia.

## Limitaciones y advertencias

- Checkpoint experimental: no ha sido evaluado de forma exhaustiva en seguridad, factualidad, código, matemáticas ni seguimiento de instrucciones.
- Riesgo de alucinación: puede inventar hechos, citas, fechas o atribuciones de fuentes.
- Sesgos: puede heredar sesgos o artefactos del modelo base y de los datos de ajuste.
- Sobregeneración de razonamiento: tiende a producir explicaciones largas cuando se prefieren respuestas breves.
- Sensibilidad al formato del prompt: el rendimiento puede variar según el formato de chat empleado.
- Idioma: solo inglés; no hay soporte multilingüe documentado.
- Adaptación desigual: la participación dispersa puede dejar algunas capacidades cercanas al modelo base y modificar otras de forma no uniforme.
- Razonamiento no garantizado: el ajuste sobre datos de razonamiento no asegura razonamiento correcto.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el autor desaconseja su uso como único responsable en diagnóstico médico, juicios legales, decisiones financieras, respuesta a emergencias, automatización ciberofensiva, cribado de personal, vigilancia o cualquier contexto que exija precisión factual verificada.
- Para despliegue: se recomienda evaluar contra suites conocidas, medir toxicidad y sesgo, probar comportamiento de rechazo, medir tasa de alucinación, comparar con el modelo base y añadir guardrails y verificación con recuperación.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/LFM2.5-8B-A1B-Opus-Distil
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Dataset de ajuste: https://huggingface.co/datasets/angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k
