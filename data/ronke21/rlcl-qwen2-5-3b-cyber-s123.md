# ronke21/rlcl-Qwen2.5-3B-cyber-s123

## Resumen

rlcl-Qwen2.5-3B-cyber-s123 es un ajuste fino (fine-tune) del modelo Qwen2.5-3B de Alibaba, publicado por el usuario ronke21 en Hugging Face. El nombre sugiere que se trata de un experimento de "reinforcement learning con currículo" (RLCL) orientado a dominio ciberseguridad, con semilla o checkpoint identificado como s123. El tag `lora-merged` indica que se aplicó un adaptador LoRA y posteriormente se fusionó con los pesos base, mientras que el tag `forgetting` apunta a que el trabajo estudia o mide el olvido catastrófico tras el ajuste.

El modelo conserva la arquitectura y el tamaño del Qwen2.5-3B original: 3.085.938.688 parámetros, transformer denso con atención causal, pesos en safetensors y compatibilidad con la librería transformers y text-generation-inference. No se ha publicado información sobre el dataset de entrenamiento, la licencia efectiva del derivado ni los idiomas soportados más allá de los del modelo base.

La relevancia de esta ficha es limitada pero concreta: sirve como referencia para quienes investigan ajustes finos de bajo coste sobre modelos de 3B en dominios especializados y quieren evaluar el impacto del olvido catastrófico. El acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención causal (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Qwen2.5-3B soporta 32.768 tokens, pero no se confirma para este derivado) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, sin GGUF confirmado) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-3B |
| Tecnica de ajuste | LoRA fusionado (lora-merged) |
| Acceso | Restringido (gated) |
| Tamano del repositorio | 6.2 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B: un transformer decoder-only denso con atención causal, normalización RMSNorm, activación SwiGLU y embeddings de tokens compartidos con la cabeza de salida. El modelo tiene 3.085.938.688 parámetros, lo que coincide con el recuento del checkpoint base. No se dispone de información sobre la composición del dataset de ajuste ni sobre el número de tokens utilizados.

El entrenamiento consistió, según los tags, en un ajuste fino con LoRA posteriormente fusionado en los pesos base. El prefijo `rlcl` sugiere un esquema de reinforcement learning con currículo, y el tag `forgetting` indica que el trabajo mide o mitiga el olvido catastrófico del modelo original tras la especialización en ciberseguridad. No se han publicado detalles sobre hiperparámetros, fases de RLHF/DPO, tamaño del adaptador ni estrategia de currículo. Tampoco hay evidencia de innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en el estilo del Qwen2.5-3B base.
- Razonamiento y respuesta a instrucciones en formato chat (tag `conversational`).
- Especialización declarada en dominio de ciberseguridad, aunque no se documenta el alcance exacto.
- Compatibilidad con text-generation-inference y endpoints compatibles, lo que permite despliegue como API.
- Soporte de tool calling: no confirmado para este derivado (el base Qwen2.5 lo soporta, pero no hay evidencia en la model card).
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación sobre olvido catastrófico: el tag `forgetting` indica que el modelo está pensado para estudiar cómo un ajuste fino en un dominio estrecho degrada capacidades generales del Qwen2.5-3B base; útil para comparar evaluaciones antes y después del ajuste.
- Análisis de seguridad defensiva en laboratorio: el modelo puede generar explicaciones sobre conceptos de ciberseguridad y servir como asistente en entornos controlados de formación, siempre que se valide su comportamiento.
- Evaluación de pipelines de ajuste fino con LoRA fusionado: sirve como referencia reproducible de cómo se comporta un adaptador fusionado frente al modelo base en tareas de generación.
- Prototipado de asistentes conversacionales de bajo coste: con 3B parámetros, puede desplegarse en una GPU consumer para pruebas de diálogo multi-turno.
- Despliegue en TGI o endpoints compatibles: permite montar un servicio HTTP de generación de texto con un modelo pequeño y especializado.
- Benchmarking de derivados de Qwen2.5-3B: útil para comparar el impacto de distintos ajustes finos sobre el mismo checkpoint base en tareas de seguridad y razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y caché KV (estimación práctica de 8-10 GB).
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 2-2,5 GB para pesos.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4, A100 o H100 para despliegue en producción.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB o superiores en fp16; en 4 bits cabe en GPUs de 6-8 GB.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (si se convierte a formato compatible), llama.cpp/Ollama solo si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rlcl-Qwen2.5-3B-cyber-s123 | 3,09B | No disponible | No disponible | Gated en HF |
| Qwen/Qwen2.5-3B | 3,09B | 32.768 tokens | Apache 2.0 (según el modelo base) | Público en HF |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | Apache 2.0 | Público en HF |
| Llama-3.2-3B-Instruct | 3,21B | 128.000 tokens | Llama 3.2 Community License | Gated en HF |

La comparativa se limita a parámetros, contexto y licencia porque no hay benchmarks publicados para el derivado. Frente al Qwen2.5-3B base, este modelo añade una especialización en ciberseguridad a costa de un posible olvido de capacidades generales, y pierde la licencia clara y el acceso abierto del original.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; el modelo base Qwen2.5-3B es Apache 2.0, pero el derivado no declara licencia.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción para reproducibilidad y auditoría.
- Riesgo de olvido catastrófico: el propio tag `forgetting` sugiere que el ajuste puede haber degradado capacidades generales del modelo base; conviene evaluar antes de usar en producción.
- Riesgo de alucinación: como todo modelo de 3B ajustado en un dominio estrecho, puede generar afirmaciones incorrectas con alta confianza, especialmente en temas de seguridad.
- Idiomas no documentados: no se confirma el soporte multilingüe más allá del comportamiento del Qwen2.5-3B base.
- Contexto no confirmado: no se documenta la longitud de contexto efectiva del derivado.
- Sin benchmarks ni model card detallada: no hay evidencia pública de rendimiento, lo que limita su uso en entornos regulados.
- Especialización en ciberseguridad sin salvaguardas documentadas: puede producir contenido sensible; debe desplegarse con filtros y supervisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-3B-cyber-s123
- Modelo base Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
- Modelo base instructivo Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
