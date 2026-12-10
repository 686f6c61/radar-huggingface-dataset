# WithinUsAI/GOD.Agent.147m

## Resumen

GOD.Agent.147m es un modelo de lenguaje causal de 146,8 millones de parámetros desarrollado por WithinUsAI y publicado en Hugging Face bajo acceso restringido. Se presenta como un modelo construido desde cero (from-scratch) y orientado específicamente a tareas de agente: tool calling, razonamiento en cadena (chain-of-thought) y auto-refinamiento. Su tamaño reducido lo sitúa en la categoría de modelos pequeños aptos para despliegue en hardware modesto, aunque con las limitaciones de capacidad que ello implica.

La model card lo etiqueta con un conjunto amplio de características técnicas: atención con grouped-query attention (GQA), RoPE con escalado YaRN para extender el contexto hasta 131.072 tokens, adaptive compute, fast-memory, meta-learning y mecanismos de replay. Estas etiquetas sugieren un diseño híbrido que combina un transformer causal estándar con componentes de memoria y computación adaptativa, si bien no se dispone de documentación detallada que confirme la implementación exacta de cada uno de estos mecanismos.

El modelo solo declara soporte para inglés y no especifica licencia en la información disponible. Está marcado como gated, por lo que requiere aceptar condiciones en Hugging Face antes de descargarlo. Con 20 descargas y ningún like en el momento de la consulta, se trata de una publicación muy reciente y de adopción todavía incipiente, lo que hace recomendable tratarla con cautela en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con grouped-query attention (GQA) y RoPE con escalado YaRN; etiquetado como self-evolving, adaptive-compute y fast-memory |
| Parametros totales | 146.819.200 (146,8 M) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 131.072 tokens (según etiqueta context-131072) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La información disponible describe un modelo causal-LM construido desde cero sobre una base transformer con grouped-query attention, lo que reduce el coste de memoria de la caché KV en inferencia. El uso de RoPE con escalado YaRN se asocia a la ventana de contexto declarada de 131.072 tokens, una extensión notable para un modelo de este tamaño. Las etiquetas adicionales (adaptive-compute, fast-memory, meta-learning, replay, self-refinement) apuntan a componentes de memoria externa o efímera y a mecanismos de aprendizaje por refuerzo o auto-mejora, pero no se proporciona detalle sobre su implementación, su coste computacional ni cómo interactúan con la atención estándar.

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones verificables como decodificación especulativa o atención lineal. Dado que el modelo se declara como fine-tune de sí mismo (base_model:finetune:WithinUsAI/GOD.Agent.147m), es probable que exista una fase de ajuste posterior sobre una base previa del mismo autor, pero los detalles no están publicados en la información disponible.

## Capacidades

- Generación de texto causal en inglés.
- Tool calling y function calling, según las etiquetas del repositorio.
- Razonamiento en cadena (chain-of-thought) y razonamiento multi-paso orientado a agentes.
- Auto-refinamiento (self-refinement) y mecanismos de replay declarados en las etiquetas.
- Computación adaptativa (adaptive-compute) y memoria rápida (fast-memory) como características declaradas, sin documentación técnica pública.
- Ventana de contexto extendida de hasta 131.072 tokens mediante YaRN.
- Capacidades multilingües: limitadas al inglés según el campo de idiomas.
- No se declaran capacidades de visión, audio ni modo thinking explícito más allá de las etiquetas de razonamiento.

## Casos de uso

- Automatización de agentes con tool calling: el modelo puede integrarse como planificador en pipelines donde invoque APIs o funciones externas, aprovechando su orientación explícita a function calling y su contexto largo para mantener el estado de la conversación.
- Procesamiento de documentos largos en inglés: con 131.072 tokens de contexto declarados, es adecuado para resumir o extraer información de contratos, informes o transcripciones extensas en una sola pasada.
- Asistentes conversacionales multi-turno: su tamaño reducido permite desplegarlo en entornos con recursos limitados para chatbots de soporte en inglés con historial prolongado.
- Prototipado de investigación en agentes auto-evolutivos: las etiquetas de self-refinement, meta-learning y replay lo hacen útil como banco de pruebas académico para estudiar bucles de auto-mejora en modelos pequeños.
- Generación de código asistida en flujos de CI/CD: puede emplearse para tareas acotadas de autocompletado o generación de parches en inglés, siempre con validación humana dado su tamaño.
- Extracción de información estructurada: con contexto largo y tool calling, puede convertir documentos extensos en JSON u otras estructuras mediante llamadas a funciones.
- Despliegue en edge o entornos con GPU de consumo: sus 146,8 M de parámetros permiten inferencia en GPUs modestas o incluso CPU con cuantización, útil para demos y entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,3 GB solo para pesos (146,8 M × 2 bytes), más caché KV y overhead del runtime; en la práctica, menos de 1 GB para contextos moderados.
- En cuantización de 8 bits: en torno a 0,15 GB de pesos; en 4 bits, aproximadamente 0,08 GB, aunque no se documentan formatos de cuantización oficiales.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060); también cabe en A100, H100 y RTX 4090 sin problema, aunque estaría infrautilizando el hardware.
- Cabe en GPU de consumo y en CPU: es viable en portátiles y dispositivos edge.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible, aunque al ser un transformer causal estándar en safetensors deberían poder adaptarse.
- Latencia y throughput estimados: no disponibles. Con 146,8 M de parámetros se espera una latencia baja en GPU, pero el contexto de 131.072 tokens incrementaría notablemente el coste de atención y memoria KV.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GOD.Agent.147m | 146,8 M | 131.072 | no disponible | Gated en HF | Orientado a agentes y tool calling; solo inglés |
| SmolLM2-135M (HuggingFaceTB) | 135 M | 8.192 | Apache 2.0 | Abierto | Modelo pequeño generalista, sin enfoque agente declarado |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache 2.0 | Abierto | Mayor tamaño y contexto, multilingüe, con soporte de tool calling |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache 2.0 | Abierto | Mayor capacidad general, contexto corto |

La comparación con SmolLM2-135M y Qwen2.5-0.5B es la más directa por rango de parámetros. GOD.Agent.147m declara un contexto mucho mayor que sus pares, pero carece de licencia publicada y de benchmarks, lo que dificulta una evaluación objetiva frente a alternativas abiertas y documentadas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es un riesgo legal relevante para producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción a la automatización de descargas y despliegues.
- Solo inglés: no hay soporte multilingüe declarado, incluido el castellano.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en MMLU, HumanEval, GSM8K ni tareas de agente.
- Riesgo de alucinación: con 146,8 M de parámetros, la fiabilidad factual es limitada y se recomienda validación humana en tareas críticas.
- Etiquetas no verificadas: características como adaptive-compute, fast-memory o meta-learning no están documentadas técnicamente y podrían no estar implementadas como se sugiere.
- Contexto declarado vs. efectivo: la ventana de 131.072 tokens depende del escalado YaRN; el rendimiento real en contextos largos no está validado.
- Adopción muy baja (20 descargas, 0 likes) y publicación reciente: sin comunidad que reporte problemas ni correcciones.
- Sin información sobre sesgos: no se documentan evaluaciones de sesgo ni de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WithinUsAI/GOD.Agent.147m
- Perfil del autor: https://huggingface.co/WithinUsAI
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
