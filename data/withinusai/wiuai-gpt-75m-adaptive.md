# WithinUsAI/WIUAI-GPT-75M-Adaptive

## Resumen

WIUAI-GPT-75M-Adaptive es un modelo de lenguaje causal de tipo decoder-only desarrollado por WithinUsAI, publicado en Hugging Face bajo licencia Apache 2.0. A pesar del "75M" en su nombre, los pesos en safetensors suman 116.501.387 parámetros (aproximadamente 116,5 millones), lo que lo sitúa en la categoría de modelos pequeños (SLM). Está entrenado desde cero ("from-scratch") y emplea un tokenizador compatible con gpt-oss-20b, lo que facilita su integración en pipelines existentes de ese ecosistema.

El modelo se presenta como un "autonomous adaptive meta agent" con innovaciones declaradas como adaptive-compute, self-refinement, fast-memory y replay, además de atención con grouped-query attention (GQA) y RoPE escalado mediante YaRN para alcanzar una ventana de contexto declarada de 131.072 tokens. El repositorio incluye código personalizado (`custom_code`), por lo que su carga requiere confiar en implementaciones no estándar de la librería transformers.

Es relevante como objeto de estudio para investigadores interesados en arquitecturas adaptativas y mecanismos de auto-refinamiento en modelos de muy bajo coste computacional, así como para experimentación en entornos con recursos limitados. No obstante, el modelo tiene un acceso restringido (gated) y un historial de adopción prácticamente nulo (2 descargas, 0 likes en el momento de la ficha), lo que debe tenerse en cuenta antes de evaluarlo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con grouped-query attention (GQA) y YaRN-RoPE; módulos declarados de adaptive-compute, self-refinement, fast-memory y replay |
| Parametros totales | 116.501.387 (según safetensors; el nombre comercial indica "75M") |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | 131.072 tokens (declarado vía tag `context-131072` y YaRN-RoPE) |
| Tipos de cuantizacion | no disponible (no se publican pesos GGUF ni AWQ/GPTQ en la información disponible) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería PyTorch, con `custom_code`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only con grouped-query attention, una técnica que reduce el coste de memoria del KV-cache compartiendo cabezas clave/valor entre varias cabezas de consulta, algo especialmente útil en contextos largos. El uso de YaRN sobre RoPE permite extrapolar la ventana de atención más allá de la longitud vista durante el preentrenamiento, hasta los 131.072 tokens declarados. El modelo se entrenó desde cero (no es un fine-tune de otro checkpoint, pese a que el campo base_model apunta a sí mismo) y utiliza el tokenizador de gpt-oss-20b.

Las etiquetas del repositorio mencionan mecanismos adicionales: adaptive-compute (cómputo variable según dificultad de la petición), self-refinement (iteración interna sobre la propia respuesta), fast-memory y replay (posiblemente memoria de trabajo o de episodios con repetición de experiencias), y un componente denominado meta-adaptive-core. También aparecen referencias a "distilaciones" de otros modelos (GPT_OSS_20B, GPT_Astra, GPT_SOL, GPT_Luna, GPT_5.5, GPT_OSS_120B), aunque no se especifica el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. No se han publicado detalles sobre el corpus, el número de tokens vistos ni la metodología de alineación.

## Capacidades

- Generación de texto causal y conversacional en inglés.
- Razonamiento de múltiples pasos y auto-refinamiento declarado (self-refinement), con posible iteración interna antes de responder.
- Cómputo adaptativo (adaptive-compute): el modelo podría ajustar el esfuerzo de inferencia según la complejidad de la consulta.
- Manejo de contextos largos de hasta 131.072 tokens gracias a YaRN-RoPE, adecuado para documentos extensos o historiales de conversación prolongados.
- Memoria rápida y replay declarados, orientados a retener información entre turnos o episodios.
- Soporte de agentes autónomos según las etiquetas (`autonmoud-agent`, `AutonmousAdaptiveMetaAgent`), aunque no se documenta una API de tool calling o function calling estándar.
- Capacidades multilingües limitadas al inglés según la model card.
- No se declaran capacidades de visión, audio ni modo thinking explícito con etiquetas think.

## Casos de uso

- Experimentación académica en arquitecturas adaptativas: el modelo sirve como banco de pruebas de bajo coste para estudiar mecanismos de adaptive-compute y self-refinement en un transformer de ~116M de parámetros, sin necesidad de grandes clústeres.
- Prototipado de asistentes conversacionales en inglés: su ventana de 131k tokens permite mantener historiales largos en demos y pruebas de concepto antes de migrar a modelos mayores.
- Procesamiento de documentos extensos en local: con un contexto declarado de 131.072 tokens, puede resumir o extraer información de contratos, informes o artículos largos en una sola pasada, siempre que se valide la calidad real de la atención en longitudes extremas.
- Investigación sobre agentes autónomos: las etiquetas de meta-agent y replay permiten usarlo como núcleo de experimentos con bucles de planificación y memoria episódica en entornos controlados.
- Generación de texto de bajo coste en edge o CPU: con ~116M de parámetros, es viable en dispositivos con recursos limitados si se convierte a GGUF (aunque no se publican pesos cuantizados oficiales).
- Educación y divulgación: útil para explicar el funcionamiento interno de un LLM pequeño con GQA y RoPE escalado, al ser entrenado desde cero y con licencia permisiva.
- Fine-tuning específico de dominio: al ser Apache 2.0 y pequeño, se puede adaptar a tareas concretas (clasificación, extracción, generación de plantillas) con presupuestos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,23 GB solo para pesos (116,5M × 2 bytes), más overhead de activaciones y KV-cache; en la práctica, menos de 1 GB para contextos moderados.
- VRAM estimada en fp32: alrededor de 0,47 GB para pesos, más overhead.
- KV-cache: con 131.072 tokens de contexto, el coste del KV-cache puede dominar el uso de memoria; conviene limitar la longitud efectiva o usar atención con ventana deslizante si la implementación lo permite.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de gama baja e incluso en CPU para inferencia por lotes pequeños.
- Cabe en consumer GPU: sí, en todas las GPU consumer con al menos 2-4 GB de VRAM libres para contextos cortos.
- Opciones de despliegue: PyTorch con transformers y `trust_remote_code=True` (obligatorio por `custom_code`); no se publican pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión manual; vLLM y TGI no está garantizado que soporten el código personalizado sin adaptación.
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera un throughput alto en GPU (cientos a miles de tokens por segundo en lotes), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WIUAI-GPT-75M-Adaptive | 116,5M | 131.072 (declarado) | Apache 2.0 | Gated en HF, 2 descargas | Código personalizado, sin benchmarks publicados |
| GPT-2 small | 124M | 1.024 | MIT | Abierto, ampliamente adoptado | Referencia clásica, sin GQA ni contexto largo |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Abierto | Entrenado con datos curated, benchmarks publicados |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Abierto | Mayor tamaño y contexto, buen rendimiento en inglés y multilingüe |

La comparación directa es difícil porque WIUAI-GPT-75M-Adaptive no publica benchmarks ni pesos cuantizados, y su acceso está restringido. Frente a GPT-2 small y SmolLM-135M, ofrece un contexto declarado mucho mayor, pero carece de validación pública de calidad. Frente a Qwen2.5-0.5B, es más pequeño y barato de ejecutar, pero con menor capacidad demostrada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que añade fricción para uso en producción y para auditorías externas.
- Requiere `trust_remote_code=True` por el uso de `custom_code`; esto implica ejecutar código no auditado del autor, con el riesgo de seguridad asociado.
- Sin benchmarks publicados: no hay evidencia objetiva de calidad en MMLU, HumanEval, GSM8K ni tareas similares.
- Solo inglés: la model card declara únicamente `en`, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: como todo modelo causal pequeño, la probabilidad de generar información falsa es alta, especialmente en tareas de conocimiento factual.
- Ventana de contexto declarada de 131k: la calidad de la atención en longitudes extremas con YaRN no está validada; es probable que el rendimiento degrade en los extremos.
- Adopción prácticamente nula (2 descargas, 0 likes): no hay comunidad, issues ni reportes de uso que permitan contrastar el comportamiento real.
- Nomenclatura confusa: el nombre indica "75M" pero los pesos suman 116,5M; conviene verificar el checkpoint real antes de desplegar.
- Etiquetas de "distilación" de modelos propietarios o no públicos (GPT_5.5, GPT_Luna, etc.) sin documentación: la procedencia de los datos de entrenamiento no está clara, lo que puede tener implicaciones legales.
- Licencia Apache 2.0 permite uso comercial, pero la falta de documentación sobre el dataset de entrenamiento impide descartar riesgos de contaminación o de derechos de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/WithinUsAI/WIUAI-GPT-75M-Adaptive
- Tokenizador de referencia: https://huggingface.co/openai/gpt-oss-20b (tokenizador compatible declarado)
- Repositorio del autor: no disponible
- Paper o blog técnico: no disponible
- Demo: no disponible
