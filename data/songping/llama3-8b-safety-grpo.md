# songping/llama3-8b-safety-grpo

## Resumen

Llama-3-8B Safety GRPO es un adaptador LoRA sobre Meta-Llama-3-8B-Instruct, publicado por el usuario songping en Hugging Face. El adaptador se ha entrenado con GRPO (Group Relative Policy Optimization), una técnica de optimización de política basada en grupos de respuestas que se ha popularizado para alinear modelos mediante recompensas verificables. El objetivo declarado del autor es mejorar la seguridad del modelo base, es decir, reducir respuestas dañinas o no alineadas con políticas de uso.

El repositorio contiene únicamente los pesos del adaptador (`adapter_model.safetensors`) junto con el estado de entrenamiento reanudable (`optimizer.pt`, `scheduler.pt`, `rng_state_*.pth`, `trainer_state.json`), lo que explica el tamaño de 12,1 GB del repo, muy superior al de un adaptador LoRA típico. Se trata de un checkpoint intermedio (checkpoint-1355) de un proceso de entrenamiento, no de un modelo final empaquetado.

La relevancia de esta ficha es limitada: el modelo tiene 50 descargas y 1 like en el momento de la consulta, no incluye model card detallada sobre datos de entrenamiento, hiperparámetros, función de recompensa ni evaluación. Es un artefacto de investigación reproducible más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) con adaptador LoRA entrenado mediante GRPO |
| Parametros totales | 8 mil millones (modelo base); el adaptador LoRA añade un número no especificado de parámetros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Llama 3 8B Instruct soporta 8.192 tokens, dato del modelo base, no confirmado para este adaptador) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA); estado de entrenamiento en .pt y .pth |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Meta-Llama-3-8B-Instruct, un transformer decoder-only de 8 mil millones de parámetros con atención causal estándar, RoPE y normalización RMSNorm. El adaptador LoRA introduce matrices de baja dimensión en determinadas capas del modelo base, lo que permite un ajuste eficiente en memoria. El entrenamiento utiliza GRPO, un algoritmo de optimización de política que estima la ventaja de cada respuesta comparándola con un grupo de respuestas generadas para el mismo prompt, sin necesidad de un modelo crítico separado. Esta técnica se ha empleado habitualmente con recompensas verificables (por ejemplo, corrección de respuestas o filtros de seguridad).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la función de recompensa concreta utilizada para la seguridad, ni si se aplicaron etapas adicionales de DPO o RLHF. El checkpoint publicado (checkpoint-1355) sugiere un entrenamiento de al menos 1.355 pasos, pero se desconoce el tamaño de batch efectivo y el número total de pasos previstos. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Llama-3-8B-Instruct.
- Razonamiento y respuesta a instrucciones en formato chat (el modelo base usa plantillas de Llama 3).
- Alineación de seguridad: el adaptador está entrenado explícitamente con GRPO para reducir respuestas dañinas, aunque no se documenta la métrica de mejora.
- Soporte de tool calling y function calling: no confirmado para el adaptador; el modelo base Llama 3 Instruct incluye capacidades de tool use, pero el adaptador no documenta su preservación.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no disponibles; el modelo base soporta principalmente inglés y tiene cobertura limitada de otros idiomas.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en alineación de seguridad: el adaptador sirve como punto de partida para estudiar cómo GRPO modifica el comportamiento de rechazo de un modelo base, comparando respuestas antes y después del ajuste.
- Reproducción de experimentos de RL: al incluir `optimizer.pt`, `scheduler.pt` y estados RNG, permite reanudar el entrenamiento exactamente donde se dejó, lo que facilita la replicabilidad en laboratorios.
- Filtrado de contenido en pipelines internos: se puede desplegar junto al modelo base para generar respuestas más conservadoras en entornos donde se requiere una política de seguridad estricta, siempre que se valide con evaluaciones propias.
- Base para ajuste adicional con DPO o RLHF: el adaptador puede servir como inicialización para etapas posteriores de alineación, aprovechando que ya ha pasado por un proceso de optimización de política.
- Evaluación comparativa de técnicas de alineación: útil para comparar GRPO frente a SFT o DPO en tareas de seguridad con el mismo modelo base de 8B.
- Prototipado de asistentes conversacionales con requisitos de seguridad: en entornos de desarrollo, se puede cargar con PEFT y transformers para probar conversaciones multi-turno, aunque sin garantías de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa varios GB (el repo completo son 12,1 GB, incluyendo estado de entrenamiento), pero para inferencia solo se necesita `adapter_model.safetensors`, cuyo tamaño no se detalla.
- Para cargar el modelo base Llama-3-8B-Instruct en FP16 se requieren aproximadamente 16 GB de VRAM; en cuantización 8-bit unos 8-9 GB; en 4-bit unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 para cuantización 8-bit o 4-bit.
- Cabe en GPU de consumo (RTX 3060 12 GB, RTX 4060 Ti 16 GB) si se cuantiza el modelo base a 4-bit y se carga el adaptador en FP16.
- Opciones de despliegue: transformers + PEFT (el método documentado por el autor), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, llama.cpp si se fusiona el adaptador con el modelo base y se convierte a GGUF, Ollama tras fusión y conversión.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| songping/llama3-8b-safety-grpo | 8B (base) + LoRA | no disponible | GRPO para seguridad | no disponible | Hugging Face, 50 descargas |
| meta-llama/Meta-Llama-3-8B-Instruct | 8B | 8.192 tokens | SFT + RLHF de Meta | Llama 3 Community License | Hugging Face, ampliamente usado |
| Adaptadores de seguridad basados en Llama 3 (genéricos) | 8B (base) + LoRA | depende del base | SFT o DPO para seguridad | variable según autor | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- No se documenta la licencia del adaptador; el modelo base Llama 3 tiene su propia licencia comunitaria con restricciones de uso comercial y de denominación, que se heredan al usar el adaptador.
- El adaptador se distribuye como checkpoint intermedio (checkpoint-1355) con estado de entrenamiento, lo que sugiere que no es un artefacto final validado.
- No hay evaluación publicada de mejora en seguridad ni de posible degradación en capacidades generales (razonamiento, código, matemáticas) tras el entrenamiento con GRPO.
- Riesgo de alucinación inherente al modelo base de 8B, no mitigado por el adaptador.
- Idiomas soportados no documentados; el modelo base está optimizado para inglés y su rendimiento en castellano es limitado.
- El adaptador puede producir rechazos excesivos (over-refusal) si la función de recompensa priorizó en exceso la seguridad, aunque esto no está confirmado.
- No apto para producción sin una evaluación propia de seguridad, sesgos y calidad, dado el escaso historial de uso (50 descargas, 1 like).
- El tamaño del repo (12,1 GB) incluye estado de entrenamiento que no es necesario para inferencia; conviene descargar solo `adapter_model.safetensors`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/songping/llama3-8b-safety-grpo
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Documentación de PEFT: https://huggingface.co/docs/peft
- Repositorio de TRL (implementación de GRPO): https://github.com/huggingface/trl
