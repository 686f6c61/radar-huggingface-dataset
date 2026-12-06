# reaperdoesntknow/DualMind-GGUF

## Resumen

DualMind-GGUF es la versión cuantizada en formato GGUF de DualMind, un modelo de lenguaje de 1.700 millones de parámetros (2.031.739.904 parámetros reales en safetensors) desarrollado por Convergent Intelligence LLC: Research Division. El modelo implementa una arquitectura de razonamiento de doble cognición: genera un razonamiento libre, lo somete a una autocrítica adversarial y sintetiza una respuesta final a partir de ese diálogo interno. El objetivo es trasladar a un único conjunto de pesos lo que normalmente requeriría varios modelos en un esquema de debate o dialéctica multi-modelo.

La relevancia de esta publicación reside en su enfoque de destilación de conocimiento: el modelo deriva de una cadena que parte de Qwen3-1.7B, pasa por DistilQwen3 (sin censura) y Disctil (refinado con DISC), incorpora destilación de conocimiento desde Qwen3-30B-A3B-Thinking y termina con un SFT sobre el dataset LogicInference_OA. El resultado es un modelo compacto pensado para despliegue en CPU o en GPUs de 6 GB, con licencia Apache 2.0 y compatibilidad con llama.cpp, Ollama y LM Studio.

Esta ficha cubre específicamente la variante GGUF, que ofrece cuatro cuantizaciones (F16, Q8_0, Q5_K_M y Q4_K_M) con tamaños que van de 3,4 GB a 1,1 GB. El modelo base en safetensors está disponible por separado en el repositorio DualMind.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen3-1.7B con esquema de razonamiento dual (explore/examine/response) |
| Parametros totales | 2.031.739.904 (~1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-1.7B, un transformer decoder-only, y añade un esquema de razonamiento estructurado en tres fases que el modelo aprende a emitir mediante etiquetas propias: una fase de exploración libre (derivación y especulación), una fase de examen adversarial (detección de errores y autocrítica) y una fase de respuesta (síntesis limpia del diálogo interno). La model card describe esta arquitectura como "dialéctica multi-modelo colapsada en pesos compartidos".

La cadena de entrenamiento documentada es: Qwen3-1.7B → DistilQwen3 (sin censura) → Disctil (refinado con DISC) → destilación de conocimiento desde Qwen3-30B-A3B-Thinking → SFT de DualMind sobre el dataset LogicInference_OA. La model card menciona fundamentos matemáticos (Discrepancy Calculus, Topological Knowledge Distillation) que informan el pipeline de entrenamiento; según el autor, las fronteras estructurales detectadas por DISC quedan fijadas en los pesos y se preservan tras la cuantización. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento estructurado en tres fases (exploración, autocrítica y respuesta) mediante etiquetas internas propias.
- Razonamiento matemático y demostraciones formales, con entrenamiento específico sobre LogicInference_OA.
- Autocrítica y detección de errores dentro del propio proceso de razonamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del bucle interno explore/examine/response.
- Capacidades multilingües limitadas al inglés según el campo `language` de la model card.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Despliegue en dispositivos de borde: con la cuantización Q4_K_M (1,1 GB) el modelo cabe en CPU y en GPUs de 6 GB, lo que permite ejecutar razonamiento local sin conexión en portátiles y equipos de gama baja.
- Asistencia en demostraciones matemáticas: el bucle explore/examine/response está entrenado sobre LogicInference_OA, por lo que encaja en tareas de derivación formal donde la autocrítica reduce errores de paso.
- Prototipado rápido con Ollama: el modelo ya está publicado como `reaperdoesntrun/DualMinded-1.7B`, lo que permite integrarlo en flujos de experimentación con un solo comando.
- Filtrado y verificación de razonamientos: la fase de examen adversarial puede usarse para detectar inconsistencias en cadenas de razonamiento generadas por otros sistemas, como paso de validación previo a la respuesta final.
- Educación y tutoría técnica en inglés: el modelo puede explicar pasos intermedios de una derivación mostrando el proceso de exploración y crítica, útil en entornos de aprendizaje.
- Investigación sobre destilación de conocimiento: al estar documentada la cadena completa de destilación (Qwen3-1.7B → DistilQwen3 → Disctil → TKD → SFT), sirve como caso de estudio reproducible para experimentos de destilación en modelos pequeños.
- Evaluación de cuantizaciones: al ofrecer cuatro niveles (F16, Q8_0, Q5_K_M, Q4_K_M), permite medir la degradación de calidad del razonamiento estructurado según la precisión, un caso práctico para estudiar robustez de pesos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,4 GB en F16, ~1,8 GB en Q8_0, ~1,3 GB en Q5_K_M y ~1,1 GB en Q4_K_M (tamaños de archivo indicados en la model card).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para las cuantizaciones Q4_K_M y Q5_K_M; Q8_0 requiere alrededor de 2 GB adicionales para el contexto y estados de inferencia.
- Cabe en GPU de consumo: sí, en tarjetas de 6 GB o más (por ejemplo, RTX 3060, RTX 4060, RTX 2060) con Q4_K_M o Q5_K_M.
- Despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualMind-GGUF | ~1,7B | no disponible | GGUF | Apache 2.0 | Hugging Face, Ollama |
| Qwen3-1.7B (modelo base de partida) | ~1,7B | no disponible en la informacion | safetensors, GGUF | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B-Thinking (profesor TKD) | 30B totales (MoE) | no disponible en la informacion | safetensors | Apache 2.0 | Hugging Face |

La comparación con Qwen3-1.7B es la más directa, ya que DualMind parte de él y añade el esquema de razonamiento dual mediante destilación. No se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de bucles de enumeración: la model card recomienda explícitamente un `repeat_penalty` de 1,3 para prevenirlos, lo que indica una tendencia conocida del modelo a repetir secuencias.
- Alucinación: no se documentan evaluaciones de veracidad ni tasas de alucinación; al ser un modelo de 1,7B, la fiabilidad factual es limitada.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Contexto: la longitud de contexto no está especificada, lo que impide planificar despliegues con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece soporte documentado.
- Formato: al ser una cuantización, la calidad puede degradarse respecto al modelo base en BF16, especialmente en Q4_K_M para tareas de razonamiento largo.
- Madurez del ecosistema: el proyecto tiene pocas descargas y ningún "like" en el momento de la consulta, por lo que la validación por parte de la comunidad es escasa.

## Enlaces

- Modelo GGUF: https://huggingface.co/reaperdoesntknow/DualMind-GGUF
- Modelo base (safetensors): https://huggingface.co/reaperdoesntknow/DualMind
- Variante entrenada con Opus: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Variante GGUF de la anterior: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Variante thinking: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- Paper de metodología: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Paper Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Paper Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Colección DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
