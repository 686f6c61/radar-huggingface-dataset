# reaperdoesntknow/GPT-X2-125M-CIx-Long-Context

## Resumen

GPT-X2-125M-CIx-Long-Context es un checkpoint de investigación derivado de AxiomicLabs/GPT-X2-125M, publicado por el usuario reaperdoesntknow. Se trata de un modelo de lenguaje causal decoder-only de 126 millones de parámetros (126.006.398 pesos según los metadatos del Hub) adaptado para experimentos de contexto largo y estudio de arquitectura. La ventana de contexto nominal es de 32.768 tokens, con soporte opcional de escalado de RoPE tipo YaRN.

El modelo destaca por incorporar dos mecanismos experimentales propios: el Symplectic Metric-RoPE Governor, que modula las frecuencias rotacionales mediante un estado de reloj hamiltoniano global y por capa, y CIxOpt, un optimizador heterogéneo que enruta distintos tipos de parámetros hacia reglas de actualización diferentes (AdamW, Lion, AdaMax, ASGD). La arquitectura emplea grouped-query attention (9 cabezas de consulta y 3 de clave/valor), RMSNorm, SwiGLU, embeddings atados y head_dim de 64.

Es relevante ahora porque combina en un modelo compacto (1,5 GB de repositorio) técnicas de contexto largo y optimización heterogénea que normalmente se estudian en modelos mucho mayores, lo que facilita ablaciones y experimentos en hardware modesto. Su licencia Apache 2.0 permite uso comercial, aunque el autor lo describe explícitamente como un checkpoint de investigación sin evaluaciones de seguridad ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer estilo GPT-X2, con grouped-query attention, RoPE, RMSNorm y SwiGLU |
| Parametros totales | 126.006.398 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (max_position_embeddings), con soporte opcional de escalado YaRN |
| Tipos de cuantizacion | No disponible (el repo solo distribuye safetensors en precisión completa; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers con custom code) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only con 30 bloques, hidden_size de 576, 9 cabezas de consulta y 3 cabezas de clave/valor (grouped-query attention con ratio 3:1), head_dim de 64, intermediate_size de 1536 y vocabulario de 32.768 tokens. Usa rotary position embeddings con rope_theta de 100.000,0, RMSNorm con epsilon 1e-6, capas MLP SwiGLU y embeddings de entrada y salida atados. Incluye caché dinámica para generación, manejo de position IDs compatible con left-padding y pérdida causal segura cuando las etiquetas están enmascaradas.

La innovación principal es el Symplectic Metric-RoPE Governor, un mecanismo opcional que añade un estado de reloj global estilo hamiltoniano, un reloj simpléctico local por capa, módulos de proyección métrica y deltas de masa y espín que modulan las frecuencias rotacionales. Las proyecciones del governor se inicializan de forma que el comportamiento en el arranque sea idéntico al RoPE estándar, y las desviaciones se aprenden a partir de ahí. El entrenamiento se diseñó alrededor de CIxOpt, un optimizador heterogéneo que aplica actualizaciones tipo Lion con momentum de signo a matrices de proyección grandes, AdamW a parámetros de normalización sensibles, enrutamiento compatible con AdaMax a superficies de embedding y lm-head, y una ruta adaptativa precisa a los parámetros del governor. CIxOpt incluye vectorización foreach, centralización de gradientes, weight decay desacoplado, filtrado de cautela para actualizaciones de signo y estado del optimizador en fp32 para seguridad con fp16/bf16.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto causal en inglés con ventana nominal de 32.768 tokens.
- Razonamiento de contexto largo experimental, con posición codificada mediante RoPE y escalado YaRN opcional.
- Soporte de generación con caché dinámica y beam search (con reordenación segura del estado de reloj del governor).
- Modulación experimental de frecuencias posicionales mediante el Symplectic Metric-RoPE Governor, con diagnósticos de reloj opcionales.
- Punto de partida para fine-tuning de instrucciones y ablaciones de arquitectura.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en codificación posicional: el modelo permite comparar RoPE estándar frente a RoPE modulado por el governor simpléctico en tareas de recuperación dentro de contexto, activando o desactivando los campos de configuración symplectic_*.
- Ablaciones de optimizador: CIxOpt enruta parámetros por tipo, de modo que se pueden entrenar variantes del mismo checkpoint con distintas asignaciones (Lion frente a AdamW en proyecciones) y medir el efecto en pérdida y estabilidad.
- Fine-tuning ligero de instrucciones: con 126M de parámetros y embeddings atados, un ajuste supervisado en una sola GPU consumer es viable para estudiar cómo responde un modelo compacto a datos de instrucciones.
- Prototipos locales de generación de texto: el checkpoint cabe en menos de 1 GB en fp16, lo que permite desplegarlo en portátiles o equipos sin GPU dedicada para pruebas de prompts y formato.
- Experimentos de continuación de entrenamiento: el repositorio incluye utilidades de entrenamiento y configuración compatible con transformers, útil para estudiar dinámicas de aprendizaje en arquitecturas pequeñas.
- Estudio de escalado de contexto con YaRN: se puede evaluar hasta qué longitud mantiene coherencia un modelo de 125M al aplicar factores de escala posicional, como paso previo a replicar el experimento en modelos mayores.
- Docencia y reproducción de resultados: al ser un checkpoint pequeño con código propio, sirve para ilustrar en clase cómo se implementan GQA, RMSNorm, SwiGLU y RoPE desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que "Benchmark results are not yet included".

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp16 (126M parámetros × 2 bytes) más overhead de caché KV; en fp32, alrededor de 1 GB. Con contexto de 32.768 tokens, la caché KV con 3 cabezas de clave/valor y head_dim de 64 añade del orden de 0,4 GB en fp16 (30 capas × 2 × 3 × 64 × 32.768 × 2 bytes).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está claramente sobredimensionado para GPUs de datacenter.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia lenta.
- Opciones de despliegue: transformers con trust_remote_code (el modelo requiere custom code), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta dicha conversión en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GPT-X2-125M-CIx-Long-Context | 126M | 32.768 | Apache 2.0 | Checkpoint experimental con governor simpléctico y CIxOpt |
| AxiomicLabs/GPT-X2-125M | 125M (aproximado) | No disponible | Apache 2.0 (según modelo base) | Modelo base del que deriva este checkpoint |
| GPT-2 124M (OpenAI) | 124M | 1.024 | MIT | Referencia clásica de 124M; contexto mucho menor |
| SmolLM-135M (HuggingFace) | 135M | 2.048 (ampliable) | Apache 2.0 | Modelo compacto moderno con entrenamiento a gran escala |

La comparativa se basa en datos públicos de los modelos citados; no hay benchmarks del checkpoint evaluado que permitan comparar calidad de forma directa.

## Limitaciones y advertencias

- Puede alucinar hechos, fechas, citas o detalles técnicos; no debe usarse como fuente de verdad.
- Hereda las limitaciones del modelo base AxiomicLabs/GPT-X2-125M.
- Sensible al formato del prompt; no se ha ajustado con instrucciones.
- El soporte de contexto largo no garantiza razonamiento preciso a larga distancia.
- El comportamiento del Symplectic Metric-RoPE Governor es experimental y puede desviarse del RoPE estándar tras el entrenamiento.
- El entrenamiento con CIxOpt puede producir comportamientos distintos a los de una línea base entrenada con AdamW.
- El comportamiento de seguridad no se ha evaluado.
- Solo inglés; no hay soporte multilingüe documentado.
- Aunque la licencia es Apache 2.0, el autor advierte de que pueden aplicar restricciones de los términos del modelo base o de los datasets.
- No debe usarse en contextos de alto riesgo: consejo médico, legal, financiero, respuesta a emergencias, selección de personal, infraestructura crítica, vigilancia o ciberoperaciones autónomas.
- Requiere custom code (trust_remote_code) en transformers, lo que implica revisar el código del repositorio antes de ejecutarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/GPT-X2-125M-CIx-Long-Context
- Modelo base: https://huggingface.co/AxiomicLabs/GPT-X2-125M (referenciado en la model card; no se ha verificado su disponibilidad)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
