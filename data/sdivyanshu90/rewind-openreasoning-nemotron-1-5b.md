# sdivyanshu90/rewind-openreasoning-nemotron-1.5b

## Resumen

Rewind es un adaptador LoRA (PEFT) construido sobre el checkpoint `nvidia/OpenReasoning-Nemotron-1.5B`, un derivado de Qwen2.5 que NVIDIA distribuye bajo licencia CC BY 4.0. El adaptador, publicado por el usuario `sdivyanshu90`, no es un modelo de propósito general: está entrenado para una tarea muy concreta de razonamiento temporal, consistente en decidir si un aviso o noticia era conocido antes de una fecha de corte y si aplica a una fecha de entrada en vigor, y en ordenar los avisos admitidos por fecha de publicación.

La relevancia es acotada pero clara: se trata de un componente especializado para pipelines de gestión documental, cumplimiento normativo o vigilancia regulatoria, donde hace falta filtrar y ordenar eventos por su vigencia temporal. Al ser un adaptador LoRA sobre una base de 1.5B parámetros, el coste de despliegue es bajo y puede ejecutarse en GPU de consumo.

El repositorio está vacío (0.0 GB), sin descargas ni interacciones, y la model card no aporta datos sobre volumen de entrenamiento, composición del dataset sintético ni métricas de evaluación. Cualquier evaluación de su calidad debe hacerse empíricamente antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre proyecciones query y value |
| Parametros totales | 1.5B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Base entrenada en 4-bit NF4; cuantizaciones del adaptador no disponibles |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (PEFT/LoRA); requiere el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `nvidia/OpenReasoning-Nemotron-1.5B` (revision `f7e9c457f57387ce4eefa856795a5afa0622ec56`), un transformer decoder-only derivado de Qwen2.5. El entrenamiento LoRA modifica exclusivamente las proyecciones query y value, y se realizó con los pesos base cuantizados en 4-bit NF4. El método de entrenamiento citado es "White Circle Halo", sin más detalle técnico en la información disponible.

El dataset de entrenamiento es sintético y consiste en comparaciones de fechas orientadas a la tarea de ranking temporal. No se especifica el número de ejemplos, la composición exacta ni si hubo etapas de RLHF o DPO. Tampoco se documentan hiperparámetros del LoRA (rank, alpha, dropout) ni la duración del entrenamiento.

## Capacidades

- Clasificación temporal: determinar si un aviso era conocido antes de una fecha de corte.
- Evaluación de aplicabilidad: decidir si un aviso aplica a una fecha de entrada en vigor dada.
- Ranking: ordenar avisos admitidos por fecha de publicación.
- Razonamiento sobre fechas y comparaciones temporales en el dominio de la evidencia documental.
- Generación de texto heredada del modelo base (Qwen2.5 de 1.5B), sujeta a la degradación que impone la especialización del adaptador.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Filtrado de avisos regulatorios: dado un lote de comunicados con fecha de publicación y fecha de entrada en vigor, el adaptador descarta los que no eran conocidos antes de la fecha de corte y conserva los aplicables.
- Cumplimiento normativo: en un proceso de auditoría, ordenar cronológicamente las notificaciones admitidas para reconstruir qué información estaba disponible en cada momento.
- Gestión de incidencias y cambios: clasificar tickets o cambios de sistema según si su publicación precede a una ventana de mantenimiento y si afectan a esa ventana.
- Vigilancia de fuentes documentales: priorizar por fecha de publicación los avisos que superan el filtro de corte antes de pasarlos a un revisor humano.
- Enriquecimiento de pipelines RAG: usar el adaptador como reranker temporal de fragmentos documentales antes de la generación final.
- Prototipado de bajo coste: al ser un LoRA sobre 1.5B, permite experimentar con lógica temporal en una sola GPU de consumo antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1.5B en FP16 ocupa aproximadamente 3 GB de pesos; en 4-bit NF4, alrededor de 1-1.5 GB. El adaptador LoRA añade una fracción pequeña adicional.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, con margen amplio en las de gama alta.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6-8 GB de VRAM en cuantización de 4 bits.
- Opciones de despliegue: transformers con PEFT, vLLM (con soporte LoRA), llama.cpp/Ollama tras convertir el adaptador a GGUF, y TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rewind (este adaptador) | 1.5B + LoRA | no disponible | Ranking temporal de avisos | CC BY 4.0 | Hugging Face, sin descargas |
| nvidia/OpenReasoning-Nemotron-1.5B | 1.5B | no disponible | Razonamiento general | CC BY 4.0 | Hugging Face (NVIDIA) |
| Qwen2.5-1.5B-Instruct | 1.5B | 32K (según model card de Qwen) | Instrucciones generales | Apache 2.0 | Hugging Face |

La comparación con alternativas especializadas en razonamiento temporal no está disponible: no se conocen adaptadores públicos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Repositorio vacío (0.0 GB): no contiene pesos publicados, por lo que el adaptador no es descargable ni utilizable tal cual.
- Sin descargas ni validación de la comunidad: no hay evidencia externa de que el entrenamiento haya producido el comportamiento descrito.
- Dataset sintético: el rendimiento en fechas reales, formatos heterogéneos o zonas horarias puede degradarse respecto al dominio de entrenamiento.
- Especialización estrecha: el adaptador puede degradar capacidades generales del modelo base fuera de la tarea temporal.
- Sin datos de idiomas: no se puede garantizar soporte multilingüe; probablemente esté sesgado hacia el idioma del dataset sintético.
- Riesgo de alucinación en la interpretación de fechas ambiguas o rangos solapados.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero exige mantener los avisos de copyright y licencia.
- Requiere cargar el modelo base de NVIDIA por separado y respetar su licencia.
- No hay información sobre sesgos, evaluación de seguridad ni robustez frente a entradas adversarias.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/sdivyanshu90/rewind-openreasoning-nemotron-1.5b
- Modelo base en NVIDIA: https://huggingface.co/nvidia/OpenReasoning-Nemotron-1.5B
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
