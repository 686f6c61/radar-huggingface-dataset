# UniverseHQ/sabitou-possi-1

## Resumen

Sabitou-Possi-1 es un ajuste fino mediante LoRA del modelo base Qwen3.5-4B, desarrollado por UniverseHQ. Se presenta como el primer paso de una línea de investigación orientada a sistemas de toma de decisiones para entornos agénticos, más que como un modelo conversacional de propósito general. El modelo parte de un transformer denso de aproximadamente 4.000 millones de parámetros y se especializa en clasificación de decisiones dentro de flujos de trabajo multi-paso.

La propuesta del autor se articula en torno a la tesis "Task = Model x Context x Compute", que subraya la dependencia del rendimiento respecto al contexto disponible y al cómputo de inferencia. El ajuste se realizó con LoRA y la herramienta Unsloth, y la evaluación reportada se limita a métricas de clasificación sobre un conjunto de validación reservado, con una precisión del 71,5 %.

Es relevante ahora porque ejemplifica una tendencia creciente: adaptaciones ligeras de modelos abiertos compactos para tareas muy específicas (decision-making, calibración, selección de acciones) en lugar de entrenamientos desde cero. Su licencia Apache 2.0 y su tamaño reducido lo hacen fácil de desplegar, aunque su madurez y validación externa son todavía muy limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3.5-4B) con adaptador LoRA |
| Parametros totales | ~4.000 millones (modelo base Qwen3.5-4B); adaptador LoRA de rango bajo |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no especificada en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Sabitou-Possi-1 no introduce una arquitectura nueva: es un ajuste fino por LoRA sobre Qwen3.5-4B, un transformer denso de aproximadamente 4.000 millones de parámetros. El adaptador se entrenó con Unsloth, junto con lo que el autor denomina "Unsloth decision model" y las APIs "lava/clef". El repositorio ocupa 1,2 GB, lo que sugiere que se publican tanto los pesos del adaptador como, probablemente, los del modelo base o una mezcla de ambos.

No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. La model card indica únicamente que el modelo aprendió "comportamiento estructurado de toma de decisiones a partir de datos específicos de la tarea". La evaluación se realizó sobre un holdout con métricas de precisión de clasificación, pérdida y calibración, reportando un 71,5 % de accuracy. No hay información sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de decisiones: el modelo está orientado a elegir entre acciones o categorías en el contexto de sistemas agénticos.
- Razonamiento estructurado multi-paso: heredado parcialmente del modelo base, aunque el ajuste se centra en la decisión final.
- Generación de texto: capacidad residual del modelo base Qwen3.5-4B, no el foco del ajuste.
- Tool calling / function calling: no documentado explícitamente en la model card.
- Soporte de agentes: el modelo se enmarca en sistemas agénticos, pero no se detallan mecanismos de orquestación.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Enrutamiento de decisiones en pipelines agénticos: dado un estado y un conjunto de acciones candidatas, el modelo clasifica la acción más adecuada, aprovechando su ajuste específico en decision-making.
- Evaluación de políticas de selección de herramientas: integrar el modelo como clasificador que decide qué herramienta invocar en un agente, con métricas de calibración para filtrar decisiones de baja confianza.
- Investigación en calibración de modelos: usar las salidas de confianza para estudiar la alineación entre certeza predicha y acierto real, ámbito que el autor declara haber medido.
- Filtrado y triaje en flujos de atención al cliente: clasificar solicitudes entrantes en categorías de acción (escalar, responder, derivar) con un modelo compacto y desplegable en hardware modesto.
- Baseline para ajustes finos específicos: servir como punto de partida reproducible para experimentos de LoRA y comparación de técnicas de decisión.
- Prototipado de sistemas de decisión bajo restricciones: al ser un modelo de ~4B, permite iterar rápidamente en entornos con recursos limitados antes de escalar a modelos mayores.
- Evaluación comparativa de contextos: estudiar cómo varía la precisión de decisión al modificar la información de contexto, en línea con la tesis del autor.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto |
|---|---|---|
| Accuracy de clasificación | 71,5 % | Holdout del autor |
| Pérdida | No disponible (reportada pero sin valor numérico) | Holdout del autor |
| Calibración | Reportada sin cifra concreta | Holdout del autor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única cifra verificable es el 71,5 % de accuracy sobre un holdout propio, sin comparación con líneas base.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 8 GB para los pesos de un modelo de 4B, más overhead de activaciones y contexto.
- VRAM estimada en cuantización de 8 bits: en torno a 5-6 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 3-4 GB (si se generan pesos GGUF, no documentados).
- GPU recomendadas: RTX 4090, RTX 3090, A10G, L4 o superiores para FP16; A100/H100 no necesarias por tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16 y en 6 GB o más con cuantización.
- Opciones de despliegue: transformers (soporte nativo declarado); vLLM, TGI, llama.cpp u Ollama no están confirmados al no publicarse pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sabitou-Possi-1 | ~4B (LoRA sobre Qwen3.5-4B) | No disponible | Clasificación de decisiones | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | ~4B | No disponible | Propósito general | Según modelo base | Hugging Face |
| Otros ajustes LoRA de 4B para agentes | ~4B | Variable | Variable | Variable | Hugging Face |

No se dispone de comparaciones de rendimiento con alternativas, ya que no se han publicado benchmarks estándar ni líneas base. La comparación más directa es con su propio modelo base, Qwen3.5-4B, del que hereda arquitectura y capacidades generales.

## Limitaciones y advertencias

- Validación muy limitada: una única métrica de accuracy (71,5 %) sobre un holdout no descrito, sin líneas base ni benchmarks públicos.
- Riesgo de sobreajuste al dataset de decisión específico del autor; comportamiento fuera de distribución incierto.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente al modelo base, agravado si se usa fuera de su tarea de clasificación.
- Sesgos: no documentados; dependen del dataset de ajuste, no publicado.
- Licencia Apache 2.0 permite uso comercial, pero el autor recomienda consultar la licencia del modelo base y de los datos de entrenamiento antes de redistribuir.
- Madurez: modelo recién publicado (diciembre de 2026), sin descargas ni validación de la comunidad.
- No se documentan cuantizaciones oficiales, lo que puede complicar el despliegue en producción con herramientas como llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/UniverseHQ/sabitou-possi-1
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Unsloth (framework de ajuste): https://github.com/unslothai/unsloth
