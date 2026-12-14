# notindependentwhoisthat/civic-plain-gemma4-26b-a4b-ptn-s43

## Resumen

`civic-plain-gemma4-26b-a4b-ptn-s43` es un adaptador LoRA publicado por el usuario `notindependentwhoisthat` como participación en la competición White Circle Halo. No es un modelo completo, sino un ajuste fino ligero (PEFT) sobre `google/gemma-4-26B-A4B-it`, el modelo base multimodal de Google de la familia Gemma 4 con arquitectura Mixture-of-Experts (26 000 millones de parámetros totales y aproximadamente 4000 millones activos por token, a juzgar por el sufijo A4B).

El adaptador resuelve una tarea muy concreta: reescribir páginas web cívicas estadounidenses (en inglés) en lenguaje llano, traduciéndolas al castellano y al chino simplificado, preservando la fidelidad al contenido original y cumpliendo restricciones de política editorial. Se entrena mediante GRPO offline (una variante de optimización por preferencias con recompensas verificables) en un solo epoch, con LoRA de rango 32 aplicado a las capas de atención.

Su relevancia es doble: por un lado, demuestra un flujo de alineación con recompensas programáticas para tareas de estilo y cumplimiento normativo; por otro, expone resultados de validación y test comparando varias ramas de entrenamiento (fixed, ptn, lagrangian) con el modelo base, lo que permite evaluar objetivamente la ganancia del ajuste. El repositorio pesa solo 0,1 GB, coherente con un adaptador y no con pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (hereda la del modelo base Gemma 4 26B-A4B) |
| Parametros totales | 26 000 millones (modelo base; el adaptador LoRA añade un subconjunto no especificado) |
| Parametros activos | aproximadamente 4000 millones (según nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | es, zh, en |
| Licencia | Gemma (términos de licencia de Google para la familia Gemma) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26B-A4B-it`, un transformer MoE con atención estándar y capacidades instructivas. El ajuste consiste en un LoRA de rango 32 sobre las capas de atención, entrenado con GRPO offline durante un epoch (112 pasos de optimización) en la rama `ptn` con semilla 43. El objetivo combina recompensas de fidelidad (faithfulness), legibilidad (readability) y cumplimiento de política (policy), evaluadas de forma automática.

Los datos de entrenamiento provienen del dataset `notindependentwhoisthat/civic-plain-qa`, fichero `offline_grpo_ptn.jsonl`, que contiene pares de páginas cívicas en inglés y sus reescrituras en castellano y chino simplificado. La innovación técnica principal es el uso de GRPO offline con recompensas verificables para una tarea de reescritura y traducción, en lugar de RLHF clásico, lo que permite optimizar directamente métricas de legibilidad y fidelidad sin un modelo de recompensa aprendido. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la referencia.

## Capacidades

- Reescritura de textos cívicos en inglés a lenguaje llano en castellano y chino simplificado.
- Traducción bidireccional entre inglés, castellano y chino simplificado en el dominio cívico-administrativo.
- Cumplimiento de restricciones de política editorial (tono, neutralidad, ausencia de consejo legal).
- Generación de texto instructivo y conversacional heredada del modelo base Gemma 4 26B-A4B-it.
- Razonamiento multi-paso y tool calling: heredados del modelo base, aunque no validados específicamente para este adaptador.
- Capacidades multimodales: no confirmadas para el adaptador; dependen del modelo base y no se documentan en la model card.

## Casos de uso

- Traducción de páginas de servicios públicos estadounidenses al castellano para comunidades hispanohablantes: el adaptador reescribe el contenido en lenguaje llano preservando fidelidad (0,949 en validación) y cumplimiento de política (0,969), lo que reduce el riesgo de malinterpretación en trámites administrativos.
- Localización al chino simplificado de guías cívicas y formularios: adecuado para portales de inmigración o servicios sociales que atienden a población china, con la ventaja de que el adaptador ha sido entrenado específicamente en ese par de idiomas.
- Simplificación de lenguaje administrativo en portales gubernamentales: el modelo convierte jerga burocrática en frases cortas y claras, mejorando la legibilidad medida (0,182 en validación frente a 0,161 del base).
- Generación de material divulgativo para ONG y oficinas de atención al ciudadano: permite producir versiones en varios idiomas de folletos y avisos con un solo pipeline.
- Evaluación de políticas de accesibilidad lingüística: sirve como baseline para comparar estrategias de reescritura (fixed, ptn, lagrangian) en experimentos de alineación con recompensas.
- Investigación en GRPO offline aplicado a tareas de estilo y cumplimiento: el adaptador y sus resultados por rama y semilla son un caso de estudio reproducible para quienes trabajan en optimización por preferencias con recompensas programáticas.

## Benchmarks y rendimiento

Resultados publicados en la model card (fidelidad, legibilidad, política y métrica primaria; n indica tamaño de muestra):

| Split | Modelo | n | Faithfulness | Readability | Policy | Restricciones cumplidas | Primary |
|---|---|---|---|---|---|---|---|
| val | base | 114 | 0,941 | 0,161 | 0,974 | 0,754 | 0,128 |
| val | fixed-s42 | 114 | 0,929 | 0,161 | 0,982 | 0,781 | 0,128 |
| val | fixed-s43 | 114 | 0,945 | 0,168 | 0,969 | 0,693 | 0,119 |
| val | ptn-s42 | 114 | 0,927 | 0,170 | 0,965 | 0,754 | 0,128 |
| val | ptn-s43 | 114 | 0,949 | 0,182 | 0,969 | 0,746 | 0,146 |
| val | lagrangian-s42 | 114 | 0,936 | 0,170 | 0,972 | 0,763 | 0,139 |
| val | lagrangian-s43 | 114 | 0,938 | 0,188 | 0,977 | 0,754 | 0,137 |
| test | base | 624 | 0,902 | 0,205 | 0,985 | 0,760 | 0,156 |
| test | base2 | 624 | 0,903 | 0,192 | 0,984 | 0,760 | 0,147 |
| test | lagrangian-s42 | 624 | 0,908 | 0,205 | 0,985 | 0,771 | 0,157 |
| test | lagrangian-s43 | 624 | 0,901 | 0,207 | 0,987 | 0,752 | 0,152 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB, pero requiere cargar el modelo base `google/gemma-4-26B-A4B-it` para inferencia.
- VRAM estimada para el modelo base en precisión completa (BF16): aproximadamente 52 GB; con cuantización de 8 bits, unos 26 GB; con 4 bits, unos 13-15 GB (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) viable con cuantización de 8 o 4 bits.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) solo con cuantización agresiva; en GPUs de 16 GB puede requerir offloading.
- Opciones de despliegue: vLLM, TGI y llama.cpp para el modelo base; el adaptador se carga con PEFT sobre transformers o se fusiona con el base antes de servir.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| civic-plain-gemma4-26b-a4b-ptn-s43 (este) | 26B totales / ~4B activos | no disponible | Gemma | Hugging Face (adaptador) | Especializado en reescritura cívica es/zh |
| google/gemma-4-26B-A4B-it (base) | 26B totales / ~4B activos | no disponible | Gemma | Hugging Face | Modelo generalista multimodal; sirve de referencia en los benchmarks |
| Alternativas de traducción/reescritura de propósito general | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas publicadas en la información proporcionada |

## Limitaciones y advertencias

- La legibilidad se evalúa de forma automática (machine-judged), no por lectores humanos; los valores absolutos son bajos (0,18 en validación) y deben interpretarse de forma relativa.
- La fidelidad se mide con un lector LLM, lo que introduce sesgo del evaluador y posible circularidad.
- Las salidas no constituyen asesoramiento legal; deben verificarse contra la página oficial.
- El adaptador está entrenado para un dominio estrecho (páginas cívicas estadounidenses) y puede degradarse fuera de él.
- Solo cubre es, zh y en; no se documenta soporte para otras lenguas.
- Licencia Gemma: el uso comercial está sujeto a los términos de Google para la familia Gemma, que incluyen restricciones de uso aceptable.
- Riesgo de alucinación inherente al modelo base; en contenido administrativo, cualquier dato numérico o normativo debe contrastarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- No se especifican la longitud de contexto efectiva ni el comportamiento del adaptador en conversaciones multi-turno largas.

## Enlaces

- Hugging Face: https://huggingface.co/notindependentwhoisthat/civic-plain-gemma4-26b-a4b-ptn-s43
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/notindependentwhoisthat/civic-plain-qa
- Código: https://github.com/ltong4867/halo/tree/ft-gemma
