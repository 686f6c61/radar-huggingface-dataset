# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.3000.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.3000.5308` es un ajuste fino (fine-tune) del modelo instructivo de Meta `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario de Hugging Face `patrickamadeus`. El nombre del repositorio indica que se trata de un checkpoint intermedio de un proceso de entrenamiento orientado a ALFWorld, un entorno de referencia (benchmark) para agentes que ejecutan tareas de manipulación de objetos y navegación en mundos textuales simulados mediante instrucciones en lenguaje natural. El modelo se distribuye como pesos "solo inferencia": únicamente los pesos del paso 3.000 de un programa de 5.308 pasos, sin estado del optimizador.

Se trata, por tanto, de un artefacto de investigación más que de un modelo listo para producción. No hay model card descriptiva, ni datos de evaluación, ni documentación de la composición del dataset de ajuste; el README se limita a indicar la procedencia del checkpoint (run `srralfq38_s1`, rama `repro/srreal` del repositorio `imagined-experience`) y que la configuración exacta de entrenamiento, los hashes del dataset y el commit de git están en el directorio `resume/`. La relevancia es acotada: sirve como referencia reproducible para quien investigue el ajuste de Llama 3.2 3B en tareas de agentes con ALFWorld, no como un modelo generalista.

El tamaño real de parámetros declarado en los safetensors es de 3.606.752.256, coherente con la familia Llama 3.2 3B. El repositorio ocupa 7,2 GB, lo que sugiere pesos en precisión bf16/fp16 sin cuantizar. La licencia heredada es la Llama 3.2 Community License, con las restricciones habituales de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2; detalles de capas y cabezas no disponibles) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | No disponible; el repo contiene safetensors en precision completa (7,2 GB) |
| Idiomas soportados | No disponible (heredados del modelo base, sin confirmar) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU, RoPE para codificación posicional y atención con GQA (grouped-query attention). El fine-tune se ha realizado sobre el checkpoint instructivo, no sobre el base, lo que implica que conserva las capacidades de instrucción y diálogo del original.

El entrenamiento corresponde al paso 3.000 de un schedule de 5.308 pasos, con nombre de run `srralfq38_s1`, brazo `SRreal` y rama `repro/srreal` del repositorio `imagined-experience` del autor. El prefijo `alfworld` y la nomenclatura `ILSR` (posiblemente *imitation learning* con *self-reward* o similar, no confirmado) apuntan a un ajuste orientado a tareas de agente en el entorno ALFWorld. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO, la tasa de aprendizaje ni el tamaño de batch efectivo (el sufijo `bs16` sugiere batch de 16). El repositorio incluye un directorio `resume/` con la configuración exacta, hashes del dataset y commit de git, lo que permite reproducir el entrenamiento, pero esos datos no están publicados en la model card.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural, heredados del modelo base instructivo.
- Seguimiento de instrucciones multi-turno (capacidad del checkpoint instructivo original, presumiblemente preservada).
- Ejecución de tareas de agente en entornos textuales tipo ALFWorld: el ajuste está orientado a este dominio, aunque no hay evaluación publicada que lo confirme.
- Soporte de tool calling / function calling: no confirmado para este fine-tune; el modelo base Llama 3.2 3B Instruct sí lo soporta, pero el ajuste puede haber alterado este comportamiento.
- Capacidades multilingües: no disponibles; el modelo base soporta varios idiomas, pero no se ha verificado su preservación tras el ajuste.
- Modo thinking, visión o audio: no disponibles; el modelo es solo texto.

## Casos de uso

- Investigación en agentes textuales: usar el checkpoint como punto de partida o referencia para reproducir experimentos de ajuste de Llama 3.2 3B en ALFWorld, comparando el paso 3.000 con el checkpoint final del schedule.
- Reproducibilidad de experimentos: el directorio `resume/` con configuración, hashes y commit permite replicar el entrenamiento y auditar la metodología en publicaciones.
- Evaluación de ajuste fino sobre modelos instructivos: sirve para estudiar cómo el fine-tune en tareas de agente afecta a las capacidades generales del modelo base (olvido catastrófico, degradación de instrucciones).
- Prototipado de agentes de manipulación de objetos en entornos simulados: el modelo puede generar secuencias de acciones (ir a, coger, abrir, colocar) para tareas domésticas textuales, aunque sin garantías de calidad por falta de evaluación.
- Baseline en comparativas de métodos de entrenamiento por imitación: útil como referencia intermedia en estudios que comparen distintas estrategias de ajuste para agentes.
- Docencia y experimentación con recursos limitados: al ser un modelo de 3B parámetros, se puede ejecutar en una GPU de consumo para demostraciones de agentes basados en LLM sin infraestructura grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de ALFWorld, MMLU, HumanEval ni ninguna otra evaluación, ni comparaciones con el modelo base o con el checkpoint final del entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos cortos.
- Cuantización a 8 bits: alrededor de 4 GB de pesos; a 4 bits (GGUF Q4_K_M), alrededor de 2,2 GB, aunque no se distribuyen versiones cuantizadas en el repo.
- GPU recomendadas: RTX 4090, RTX 3090, A100, H100 para inferencia en precisión completa; RTX 3060 de 12 GB o superior para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en 6 GB o más con cuantización 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (previa conversión), transformers con `AutoModelForCausalLM`.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38 (este) | 3,6B | No disponible | Llama 3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de fine-tune para ALFWorld, sin evaluación |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | Llama 3.2 | Hugging Face, ampliamente usado | Modelo base instructivo, evaluado y documentado |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face | Alternativa permisiva con buen rendimiento en código y multilingüe |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face | Alternativa permisiva con contexto largo |

La comparación con el modelo base es la más relevante: este checkpoint no aporta métricas que permitan afirmar una mejora sobre `Llama-3.2-3B-Instruct` en tareas generales, y su utilidad se limita al dominio ALFWorld. Frente a Qwen2.5-3B y Phi-3.5-mini, la licencia Llama 3.2 es más restrictiva para uso comercial a gran escala.

## Limitaciones y advertencias

- Ausencia total de evaluación publicada: no hay benchmarks, ni métricas de ALFWorld, ni comparación con el modelo base; no se puede afirmar que el fine-tune mejore ninguna capacidad.
- Checkpoint intermedio: corresponde al paso 3.000 de 5.308, por lo que no es el modelo final del entrenamiento y puede presentar un rendimiento subóptimo respecto al checkpoint completo.
- Riesgo de olvido catastrófico: el ajuste sobre un dominio estrecho (ALFWorld) puede degradar capacidades generales del modelo instructivo, como el diálogo abierto o el tool calling.
- Sesgos: heredados del modelo base Llama 3.2, sin documentación específica ni mitigaciones aplicadas en este fine-tune.
- Alucinación: riesgo presente como en cualquier LLM; en tareas de agente, puede generar acciones inválidas o secuencias incoherentes sin que haya validación publicada.
- Idiomas: no se ha verificado el soporte multilingüe tras el ajuste; el entrenamiento en ALFWorld es probablemente en inglés.
- Licencia: Llama 3.2 Community License impone restricciones (por ejemplo, obligaciones de atribución y límites para entidades con más de 700 millones de usuarios mensuales); revisar antes de uso comercial.
- Reproducibilidad: la configuración de entrenamiento está en el directorio `resume/` del repo, pero no se detalla en la model card; la ausencia de estado del optimizador impide reanudar el entrenamiento exactamente.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.3000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento citado en la model card: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- ALFWorld (benchmark): no se proporciona enlace en la información disponible; referencia habitual en la literatura de agentes textuales.
