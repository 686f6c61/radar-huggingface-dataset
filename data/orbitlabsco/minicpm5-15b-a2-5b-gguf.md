# OrbitLabsCo/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B-GGUF es una cuantización comunitaria del modelo MiniCPM5-15B-A2.5B de OpenBMB, publicada por OrbitLabsCo en formato GGUF para su uso con llama.cpp. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 15.002.556.640 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, lo que lo sitúa en la gama de modelos eficientes en cómputo pero con una huella de parámetros considerable.

El interés de esta publicación reside en su estrategia de cuantización selectiva: en lugar de aplicar una cuantización uniforme a todos los tensores, mantiene atención, experto compartido, primer bloque denso, embeddings y capa de salida en Q8_0, y cuantiza únicamente los expertos enrutados con esquemas mixtos (IQ3_S/IQ4_XS o Q5_K/Q4_K). Según los datos de la model card, esta aproximación supera a la cuantización Q4_K_M de referencia de OpenBMB en divergencia KL respecto al BF16 (0.0149 frente a 0.0381 con el fichero Q5_K-Q4_K) y en acuerdo top-1 (95.07% frente a 91.74%).

La licencia Apache 2.0 y la compatibilidad con endpoints facilitan su integración en producción, aunque el repositorio no incluye información sobre idiomas soportados, pipeline ni resultados de benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); detalles completos no disponibles |
| Parametros totales | 15.002.556.640 |
| Parametros activos | Aproximadamente 2.500 millones (según nomenclatura A2.5B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ3_S/IQ4_XS (8.29 GB), Q5_K/Q4_K (9.74 GB); atención, experto compartido, primer bloque denso, embeddings y salida en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 15.000 millones de parámetros totales y unos 2.500 millones activos por token. La model card de la cuantización confirma la presencia de expertos enrutados, un experto compartido, un primer bloque denso, embeddings y una capa de salida diferenciada, lo que es coherente con una arquitectura MoE con atención estándar. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento.

La innovación técnica de esta publicación es la cuantización selectiva por tipo de tensor. OrbitLabsCo generó una importance matrix con `llama-imatrix` sobre 800 ventanas de 512 tokens (texto de código fuente, descripciones de workflows, documentación de paquetes open source y conversaciones de tool-calling renderizadas con la plantilla de chat), y aplicó `llama-quantize --tensor-type` para preservar en Q8_0 los componentes sensibles y comprimir solo los expertos enrutados. La validación se hizo con `llama-perplexity --kl-divergence` sobre 24 ventanas reservadas de 2.048 tokens sin solapamiento con el texto de calibración.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio.
- Soporte de tool calling: la model card indica que pasan las comprobaciones de llamada única, paralela, CDATA, argumentos anidados, streaming y revelación diferida de herramientas en llama.cpp b12966.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Razonamiento, código, matemáticas o visión: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes conversacionales multi-turno: el modelo puede mantener diálogos con historial gracias a su plantilla de chat y su naturaleza conversacional, desplegado con llama.cpp en servidores con recursos moderados al tener solo 2.500 millones de parámetros activos.
- Automatización de tool calling en agentes: las comprobaciones de llamadas paralelas, argumentos anidados y streaming indican que puede integrarse en orquestadores de agentes que invocan APIs externas de forma secuencial o concurrente.
- Despliegue en entornos con GPU de gama media: el fichero IQ3_S/IQ4_XS de 8.29 GB cabe en GPUs consumer con 12 GB o más de VRAM, lo que permite servir el modelo en estaciones de trabajo sin infraestructura de centro de datos.
- Prototipado rápido de aplicaciones LLM: al estar en GGUF, se puede cargar con llama.cpp u Ollama para validar flujos conversacionales antes de migrar a un despliegue mayor.
- Generación asistida de código y documentación: la calibración con código fuente y documentación sugiere buen comportamiento en tareas de texto técnico, aunque no hay benchmarks que lo confirmen.
- Investigación sobre cuantización: los ficheros publicados incluyen métricas de KLD y acuerdo top-1 frente al BF16, lo que los hace útiles como referencia para estudiar el impacto de la cuantización selectiva en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de fidelidad de la cuantización frente al BF16:

| Fichero | Expertos enrutados | Tamano | KLD media vs BF16 | Acuerdo top-1 |
|---|---|---:|---:|---:|
| IQ3_S / IQ4_XS | IQ3_S / IQ4_XS | 8.29 GB | 0.0313 | 92.70% |
| Q5_K / Q4_K | Q5_K / Q4_K | 9.74 GB | 0.0149 | 95.07% |
| OpenBMB Q4_K_M (referencia) | Q4_K mixto | 9.12 GB | 0.0381 | 91.74% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8.3 GB con el fichero IQ3_S/IQ4_XS y 9.7 GB con el Q5_K/Q4_K, más overhead de contexto KV.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB) o superiores; A100 y H100 para despliegues concurrentes.
- Cabe en GPU consumer: sí, en tarjetas con 12 GB o más de VRAM para el fichero IQ3_S y con 12-16 GB para el Q5_K, dependiendo de la longitud de contexto.
- Opciones de despliegue: llama.cpp (versión b12966 o superior recomendada), Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (OrbitLabs GGUF) | 15.0B | ~2.5B | No disponible | Apache 2.0 | GGUF |
| MiniCPM5-15B-A2.5B (OpenBMB, referencia) | 15.0B | ~2.5B | No disponible | Apache 2.0 | BF16 GGUF, safetensors |
| Otras alternativas MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con modelos de otras familias en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No se han publicado benchmarks de capacidad (razonamiento, código, matemáticas) del modelo base en la información disponible, por lo que su calidad real en tareas下游 no está verificada.
- La plantilla de chat embebida en el GGUF es más antigua que la `chat_template.jinja` actual de OpenBMB; la model card recomienda pasar la plantilla actual con `--chat-template-file` para evitar comportamientos inconsistentes.
- La cuantización introduce degradación respecto al BF16: el fichero IQ3_S/IQ4_XS tiene un acuerdo top-1 del 92.70%, lo que implica que aproximadamente 7 de cada 100 tokens predichos difieren del modelo original.
- Riesgo de alucinación inherente a los modelos generativos; no hay datos específicos de evaluación en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento adecuado fuera del inglés sin evaluación previa.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base de OpenBMB antes de un uso comercial a gran escala.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es una publicación reciente y poco validada por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/OrbitLabsCo/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUF oficial BF16 de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Plantilla de chat actual: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/blob/main/chat_template.jinja
