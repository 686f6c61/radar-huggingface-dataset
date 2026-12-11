# ronke21/rlcl-Qwen2.5-3B-chem-s123

## Resumen

`rlcl-Qwen2.5-3B-chem-s123` es un modelo de lenguaje de 3.085.938.688 parámetros (aproximadamente 3,09 mil millones) derivado de Qwen/Qwen2.5-3B mediante un proceso de ajuste fino identificado en sus etiquetas como "rlcl" (probablemente *reinforcement learning with continual learning* o una variante de *curriculum learning* con refuerzo) y con la anotación explícita "forgetting", lo que sugiere que el trabajo experimental se centra en el fenómeno del olvido catastrófico durante el ajuste. El sufijo "chem" apunta a un dominio de especialización en química.

El modelo lo publica el usuario ronke21 en Hugging Face, con acceso restringido (gated): es necesario aceptar condiciones en la plataforma antes de descargarlo. El repositorio ocupa 6,2 GB y contiene pesos en safetensors compatibles con la librería transformers, con arquitectura qwen2 y pipeline de text-generation. Las etiquetas indican que se trata de un LoRA fusionado (lora-merged) sobre el modelo base, es decir, los adaptadores se han integrado en los pesos finales.

La relevancia de esta ficha es doble: por un lado, documenta un experimento de ajuste con olvido controlado sobre una base Qwen2.5-3B; por otro, advierte de que la información pública es mínima (2 descargas, 0 likes, sin model card detallada, sin licencia declarada y sin idiomas especificados), por lo que cualquier evaluación rigurosa exige inspeccionar el repositorio y validar el comportamiento en el dominio químico antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen2 (tag `qwen2`) |
| Parámetros totales | 3.085.938.688 (≈3,09 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2.5-3B soporta hasta 32.768 tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin cuantizar; admite cuantización posterior vía GPTQ/AWQ/GGUF, no verificada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (acceso restringido/gated en Hugging Face) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-3B |
| Tipo de ajuste | LoRA fusionado (`lora-merged`) con metodología `rlcl` |
| Tamaño del repositorio | 6,2 GB |
| Pipeline | text-generation |
| Librería | transformers |
| Acceso | restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B: un transformer decoder-only con atención causal estándar, normalización RMSNorm, activaciones SwiGLU y embeddings RoPE, con 3,09 mil millones de parámetros. Sobre esta base se aplicó un ajuste fino mediante LoRA, cuyos adaptadores se han fusionado en los pesos finales (`lora-merged`), de modo que el checkpoint resultante es un modelo denso estándar cargable con `AutoModelForCausalLM` de transformers sin necesidad de cargar adaptadores por separado.

El entrenamiento se etiqueta como `rlcl` y `forgetting`. La etiqueta "forgetting" indica que el trabajo aborda explícitamente el olvido catastrófico: el objetivo declarado del experimento parece ser especializar el modelo en un dominio (química, por el sufijo `chem`) midiendo o mitigando la pérdida de capacidades generales del modelo base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset químico, el uso de RLHF/DPO, la configuración del LoRA (rango, alpha, módulos objetivo) ni la función de recompensa o el esquema de currículo empleado. El identificador `s123` sugiere una semilla o una ejecución concreta dentro de una serie de experimentos.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas heredados de Qwen2.5-3B (no verificados para este fine-tune).
- Especialización declarada en dominio químico (`chem`): se espera un comportamiento afinado en terminología, nomenclatura y preguntas de química, aunque no hay evaluación publicada que lo confirme.
- Razonamiento de un solo turno y multi-turno conversacional, según la etiqueta `conversational`.
- Compatibilidad con text-generation-inference (`text-generation-inference` en tags) y con endpoints compatibles (`endpoints_compatible`).
- Soporte de tool calling / function calling: no confirmado para este fine-tune (Qwen2.5-3B base lo soporta, pero el ajuste puede haber degradado esta capacidad).
- Capacidades de agente y razonamiento multi-paso: no confirmadas; el ajuste especializado y el posible olvido hacen arriesgado asumirlas.
- Capacidades multilingües: no disponibles; el modelo base es multilingüe, pero no hay datos del fine-tune.
- Modo thinking, visión o audio: no disponible; no se anuncia ninguno.

## Casos de uso

- Experimentación académica sobre olvido catastrófico: el modelo sirve como artefacto de referencia para reproducir y comparar curvas de olvido frente al Qwen2.5-3B original, midiendo la degradación en benchmarks generales (MMLU, GSM8K) frente a la mejora en tareas químicas.
- Asistente de consulta química acotada: para responder preguntas sobre nomenclatura, estequiometría o propiedades de compuestos en un entorno controlado, con validación humana de las respuestas por el riesgo de alucinación en datos científicos.
- Extracción de entidades químicas en pipelines de NLP: integrado vía transformers o TGI para etiquetar menciones de compuestos, fórmulas y reacciones en corpus científicos, siempre que se valide contra un conjunto de referencia.
- Generación de borradores de texto técnico en química: redacción de descripciones de procedimientos o resúmenes de literatura que un experto revisa después; el tamaño de 3 B permite desplegarlo en una sola GPU.
- Prototipado rápido en entornos con recursos limitados: al ser un modelo de 3 B en safetensors (6,2 GB en fp16), cabe en GPUs de consumo para pruebas de concepto sin infraestructura dedicada.
- Estudio de la transferencia de LoRA fusionado: útil para investigar cómo se comporta un adaptador fusionado en comparación con la carga dinámica de LoRA, especialmente en términos de estabilidad numérica y fidelidad de las respuestas.
- Evaluación comparativa de metodologías de ajuste: como punto de comparación en estudios que contrasten RLCL con SFT, DPO o ajuste con regularización frente al olvido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 7 y 9 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5 a 4,5 GB; en 4 bits (si se genera un GGUF o GPTQ/AWQ), alrededor de 2 a 3 GB.
- GPU recomendadas: A100 40/80 GB o H100 para servicio de alta concurrencia; L40S o RTX A6000 para despliegue profesional; RTX 4090, 4080 o 3090 para uso individual.
- GPU de consumo: sí cabe en RTX 4090, 4080, 3090, 3080 (10-12 GB) e incluso en GPUs de 8 GB con cuantización a 4 bits.
- Opciones de despliegue: transformers (nativo), text-generation-inference (tag presente), vLLM, llama.cpp/Ollama si se convierte a GGUF, y endpoints compatibles de Hugging Face.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| rlcl-Qwen2.5-3B-chem-s123 | 3,09 B | no disponible | no disponible | gated | Fine-tune químico con etiqueta de olvido; sin benchmarks |
| Qwen/Qwen2.5-3B | 3,09 B | hasta 32.768 tokens (según model card del base) | Apache 2.0 (según el base) | abierto | Modelo base; referencia para medir olvido y degradación |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | hasta 32.768 tokens (según model card del base) | Apache 2.0 (según el base) | abierto | Variante instruida del base, con soporte documentado de tool calling |
| Llama 3.2 3B Instruct | 3,21 B | 128.000 tokens (según model card) | Llama 3.2 Community License | abierto con condiciones | Alternativa de tamaño similar para comparar en tareas generales |

La comparación con el modelo base y su variante Instruct es la más informativa: cualquier uso en producción debería contrastar el rendimiento del fine-tune frente a Qwen2.5-3B-Instruct en tareas generales para cuantificar el olvido declarado en las etiquetas.

## Limitaciones y advertencias

- Ausencia de model card detallada: no hay información sobre datos de entrenamiento, hiperparámetros, evaluación ni limitaciones declaradas por el autor.
- Licencia no disponible: no se puede asumir uso comercial; el acceso es gated y requiere aceptar condiciones en Hugging Face.
- Riesgo de olvido catastrófico: la propia etiqueta `forgetting` indica que el ajuste puede haber degradado capacidades generales del modelo base (razonamiento, código, matemáticas, multilingüismo).
- Riesgo de alucinación en dominio científico: un modelo de 3 B especializado en química puede generar fórmulas, nombres o propiedades plausibles pero incorrectas; requiere validación experta.
- Idiomas no declarados: no se garantiza un comportamiento correcto fuera del inglés; el multilingüismo del base puede haberse visto afectado por el fine-tune.
- Contexto no confirmado: aunque el base soporta hasta 32.768 tokens, no hay garantía de que el fine-tune preserve esa ventana; conviene validarlo empíricamente.
- Tool calling y capacidades de agente no verificadas: no se debe asumir su funcionamiento en pipelines automáticos sin pruebas.
- Popularidad mínima (2 descargas, 0 likes): no hay evidencia comunitaria de calidad ni de estabilidad; trátese como artefacto experimental.
- Repositorio de 6,2 GB: el despliegue en fp16 exige al menos 8 GB de VRAM; en entornos con menos memoria es necesario cuantizar, lo que puede alterar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-3B-chem-s123
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Variante instruida del base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentación de transformers: https://huggingface.co/docs/transformers
- Documentación de text-generation-inference: https://huggingface.co/docs/text-generation-inference
