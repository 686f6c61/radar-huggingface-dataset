# ronke21/rlcl-Qwen2.5-3B-Instruct-igbo-s123

## Resumen

rlcl-Qwen2.5-3B-Instruct-igbo-s123 es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct desarrollado por el usuario ronke21 y publicado en Hugging Face. El nombre del repositorio indica que se trata de un experimento de aprendizaje continuo (continual learning) con la técnica RLCL, orientado al idioma igbo y con una semilla (seed) 123. El tag "forgetting" sugiere que el objetivo del trabajo es estudiar el olvido catastrófico al adaptar el modelo a un nuevo idioma o dominio.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct, con 3.085.938.688 parámetros totales según los pesos en safetensors, y se distribuye como un merge de LoRA (tag "lora-merged") sobre el modelo base. El repositorio ocupa 6,2 GB y utiliza la librería transformers con pesos en safetensors.

Su relevancia es fundamentalmente de investigación: se trata de un artefacto experimental con muy poca tracción (2 descargas, 0 likes) y acceso restringido (gated), por lo que no está pensado como modelo de producción. Resulta útil para quienes estudian adaptación lingüística de bajo recurso, olvido catastrófico y técnicas de aprendizaje continuo sobre modelos Qwen2.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens, dato no confirmado para este fine-tuning) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponibles (el nombre sugiere igbo; no se documenta oficialmente) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Tecnica de ajuste | RLCL con LoRA fusionado (lora-merged) |
| Acceso | restringido (gated) |
| Tamano del repositorio | 6,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only con atención de tipo causal estándar, y aplica sobre él un ajuste fino mediante LoRA que posteriormente se fusiona en los pesos base (tag "lora-merged"). El identificador "rlcl" y el tag "forgetting" apuntan a una metodología de aprendizaje continuo orientada a mitigar el olvido catastrófico, y el sufijo "igbo-s123" indica que el experimento se centra en el idioma igbo con la semilla 123, probablemente para reproducibilidad de un estudio comparativo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO adicionales, ni sobre innovaciones técnicas específicas más allá del propio pipeline de ajuste. Tampoco se documentan detalles sobre la estrategia de fusión de LoRA ni sobre posibles mecanismos de regularización para preservar el conocimiento del modelo base.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento y respuesta a instrucciones en formato chat (pipeline text-generation, tag conversational).
- Capacidad multilingüe del modelo base, potencialmente extendida al igbo según el nombre del repositorio (no confirmado).
- Soporte de tool calling y function calling heredado de Qwen2.5-Instruct (no verificado en este fine-tuning).
- Compatibilidad con text-generation-inference y endpoints compatibles (tags endpoints_compatible y text-generation-inference).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como artefacto experimental para medir cuánto conocimiento del modelo base se degrada tras adaptarlo al igbo, comparando con otras semillas del mismo estudio.
- Evaluación de técnicas de aprendizaje continuo: útil para reproducir experimentos de RLCL y contrastar resultados frente a otros métodos de ajuste lingüístico.
- Adaptación a idiomas de bajo recurso: puede emplearse como punto de partida para estudiar cómo modelos de 3B parámetros asimilan un idioma con pocos datos disponibles.
- Análisis de pipelines LoRA fusionados: permite inspeccionar el efecto de fusionar adaptadores LoRA en los pesos finales sobre el rendimiento conversacional.
- Docencia y formación: adecuado como ejemplo práctico en cursos sobre fine-tuning, aprendizaje continuo y evaluación de modelos multilingües.
- Reproducibilidad de experimentos con semillas: el sufijo s123 facilita replicar resultados y comparar variabilidad entre ejecuciones del mismo procedimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 6-7 GB solo para pesos, más overhead de activaciones y caché KV.
- En cuantización de 8 bits: aproximadamente 3-4 GB de VRAM.
- En cuantización de 4 bits: aproximadamente 2-3 GB de VRAM.
- Cabe en GPU de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en fp16; en 4 bits podría ejecutarse en GPUs con 4-6 GB.
- GPU profesionales recomendadas: A100, H100 o L40S para mayor throughput en despliegues concurrentes.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM; llama.cpp u Ollama requerirían conversión previa a GGUF, no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rlcl-Qwen2.5-3B-Instruct-igbo-s123 | 3,09 B | no disponible | no disponible | gated, 2 descargas | Fine-tuning experimental sobre Qwen2.5-3B |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (modelo base) | Apache 2.0 (modelo base) | publico | Modelo original, ampliamente evaluado |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens (modelo base) | Apache 2.0 (modelo base) | publico | Alternativa mas ligera de la misma familia |
| Llama-3.2-3B-Instruct | 3,21 B | 128.000 tokens | Llama 3.2 Community License | gated | Alternativa de tamano similar con contexto mayor |

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que limita su uso directo y su integración en pipelines automatizados.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier despliegue productivo.
- Idiomas no documentados oficialmente: la orientación al igbo se deduce del nombre, no de una model card detallada.
- Riesgo de olvido catastrófico: el propio tag "forgetting" indica que el ajuste puede haber degradado capacidades del modelo base, especialmente en inglés y en tareas generales.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento que respalde su uso más allá de la investigación.
- Tracción mínima: 2 descargas y 0 likes sugieren que no ha sido validado por la comunidad.
- Riesgo de alucinación inherente a modelos de 3B parámetros, potencialmente agravado por el ajuste a un idioma de bajos recursos.
- No se publican cuantizaciones GGUF, lo que dificulta su ejecución en entornos de CPU o GPUs muy limitadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-3B-Instruct-igbo-s123
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
