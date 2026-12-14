# wckwan/ALFWorld-Qwen3-8B-Adaptive-Random-Each

## Resumen

ALFWorld-Qwen3-8B-Adaptive-Random-Each es un ajuste fino por aprendizaje por refuerzo del modelo base Qwen3-8B, publicado por el usuario wckwan en Hugging Face. No se trata de un modelo de propósito general, sino de una política entrenada específicamente como agente de búsqueda multi-turno al estilo Search-R1, orientada a tareas de resolución de entornos tipo ALFWorld mediante llamadas repetidas a herramientas de búsqueda. El modelo parte de la arquitectura transformer densa de Qwen3-8B, con 8.000 millones de parámetros y licencia Apache 2.0.

La innovación principal es el método de entrenamiento denominado Process-GRPO: un esquema de Group Relative Policy Optimization en el que un modelo verificador de recompensa de proceso (Olmo-3-7B-Think) puntúa cada turno de la trayectoria, aplicando normalización de ventajas por grupo y posición de turno. Esto permite optimizar políticas de múltiples pasos donde la recompensa final es escasa o difícil de asignar, un problema habitual en agentes que interactúan con herramientas.

El modelo es relevante para investigadores que trabajan en agentes con uso de herramientas, razonamiento multi-paso y RL aplicado a modelos de lenguaje. Su disponibilidad es muy limitada: cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks publicados y sin idiomas declarados. Debe tratarse como un artefacto de investigación, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.000 millones (aproximado, heredado del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors, admite cuantizacion posterior con herramientas estándar (GPTQ, AWQ, GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-8B, sin modificaciones estructurales declaradas. El cambio sustancial está en el procedimiento de entrenamiento: se aplica Process-GRPO sobre el modelo base, con un verificador externo (Olmo-3-7B-Think) que evalúa cada turno de la trayectoria del agente. La normalización de ventajas se realiza por grupo y por posición de turno, y los prompts del verificador incluyen las respuestas de las herramientas recuperadas junto con la respuesta dorada. El entrenamiento se prolongó hasta el paso 400, que constituye la política final publicada en la raíz del repositorio.

Los datos de entrenamiento no se detallan en la model card: no se especifica el número de tokens, la composición del dataset ni si hubo fases adicionales de SFT o DPO. Las métricas de entrenamiento reportadas en el paso 400 son una puntuación media de recompensa de proceso de aproximadamente 0,93, un promedio de 2,6 búsquedas por trayectoria (lo que indica una política multi-búsqueda no colapsada y diversa) y una precisión de lote de entrenamiento de aproximadamente 0,49. No se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Generación de texto condicionada a la interacción con herramientas de búsqueda, en formato de agente multi-turno.
- Razonamiento multi-paso con llamadas repetidas a herramientas (promedio de 2,6 búsquedas por trayectoria en entrenamiento).
- Política entrenada para entornos tipo ALFWorld, con objetivos de navegación y manipulación de objetos descritos en lenguaje natural.
- Uso de herramientas al estilo Search-R1, con respuestas de herramientas incorporadas al contexto de la trayectoria.
- Aprendizaje por refuerzo con recompensa de proceso, lo que favorece la coherencia intermedia de la trayectoria y no solo el resultado final.
- Capacidades multilingües: no disponibles (no declaradas).
- No se declaran capacidades de visión, audio, modo thinking explícito ni function calling genérico fuera del esquema de búsqueda entrenado.

## Casos de uso

- Investigación en agentes con uso de herramientas: el modelo sirve como política de referencia para reproducir o comparar experimentos de Process-GRPO frente a GRPO estándar en tareas de búsqueda multi-turno.
- Evaluación de recompensas de proceso: al estar entrenado con un verificador por turno, permite estudiar cómo la señal intermedia afecta a la diversidad de búsquedas (2,6 de media) y a la precisión final (0,49 en lote de entrenamiento).
- Entornos de planificación tipo ALFWorld: útil para experimentar con agentes que deben encadenar acciones de búsqueda y manipulación en un mundo simulado descrito textualmente.
- Estudio de colapso de políticas: la métrica de búsquedas por trayectoria permite analizar si una política RL colapsa hacia una única acción o mantiene diversidad, un problema central en agentes.
- Base para ajuste posterior específico: al estar bajo Apache 2.0 y en safetensors, puede servir como punto de partida para fine-tuning supervisado en dominios concretos de agentes.
- Reproducción académica: los checkpoints intermedios bajo subcarpetas step_ permiten analizar la evolución de la política durante el entrenamiento y validar la estabilidad del método.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas internas de entrenamiento en el paso 400:

| Metrica (entrenamiento, paso 400) | Valor |
|---|---|
| Puntuacion media de recompensa de proceso | ~0,93 |
| Busquedas por trayectoria | ~2,6 |
| Precision de lote de entrenamiento | ~0,49 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 20-24 GB como mínimo.
- VRAM estimada en cuantización de 8 bits: en torno a 8-9 GB para pesos, con margen adicional para contexto.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): en torno a 5-6 GB para pesos, viable en GPU de consumo con 8 GB o más.
- GPU recomendadas para FP16: A100 40/80 GB, H100, L40S; para cuantización 4-8 bits: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 3090 (24 GB).
- Cabe en GPU de consumo: sí, especialmente en cuantizaciones de 4 y 8 bits; en FP16 requiere al menos 24 GB.
- Opciones de despliegue: transformers (soporte nativo declarado), vLLM y TGI para serving en FP16/BF16, llama.cpp y Ollama para cuantizaciones GGUF.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ALFWorld-Qwen3-8B-Adaptive-Random-Each | ~8B | No disponible | RL con recompensa de proceso para agentes de búsqueda | Apache 2.0 | 0 descargas, 0 likes |
| Qwen/Qwen3-8B (base) | ~8B | No disponible en esta ficha | Modelo generalista | Apache 2.0 | Ampliamente disponible |
| Políticas Search-R1 sobre modelos de 7-8B | ~7-8B | Variable según base | RL para búsqueda multi-turno | Variable | Repositorios de investigación |

La comparación con alternativas concretas de la misma categoría (políticas Search-R1 publicadas) no está disponible en la información proporcionada. El modelo base Qwen3-8B es la referencia natural, pero no se han publicado métricas comparativas directas.

## Limitaciones y advertencias

- Modelo de investigación con cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- Sin benchmarks públicos: el rendimiento real en tareas distintas del entrenamiento es desconocido.
- Entrenado específicamente para entornos tipo ALFWorld y búsqueda multi-turno; su comportamiento fuera de ese dominio no está caracterizado.
- Precisión de lote de entrenamiento de ~0,49: indica que aproximadamente la mitad de las trayectorias del lote no alcanzan la respuesta correcta, lo que sugiere una fiabilidad limitada incluso en su dominio objetivo.
- No se declaran idiomas soportados; el comportamiento multilingüe es incierto.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; al derivar de Qwen3-8B, hereda los sesgos no mitigados del modelo base.
- Riesgo de alucinación en las respuestas de búsqueda y en la planificación de acciones, sin evaluación publicada.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de garantías de calidad desaconseja su uso en producción sin evaluación propia.
- El método depende de un verificador externo (Olmo-3-7B-Think) durante el entrenamiento; reproducir el pipeline requiere acceso a ese modelo y a los prompts exactos, que no se detallan completamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wckwan/ALFWorld-Qwen3-8B-Adaptive-Random-Each
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio Search-R1 (referencia del enfoque): no disponible en la información proporcionada
- Paper de Process-GRPO: no disponible en la información proporcionada
- Verificador Olmo-3-7B-Think: no disponible en la información proporcionada
