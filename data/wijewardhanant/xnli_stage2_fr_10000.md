# WijewardhanaNT/xnli_stage2_fr_10000

## Resumen

WijewardhanaNT/xnli_stage2_fr_10000 es un adaptador LoRA (PEFT) publicado en Hugging Face sobre el modelo base meta-llama/Llama-2-7b-hf. Por el identificador se deduce que se trata de un ajuste fino orientado a la tarea XNLI (inferencia de lenguaje natural entre idiomas) en su segunda etapa, con datos en francés y un volumen de 10 000 ejemplos, aunque el autor no documenta ninguno de estos extremos en la model card.

La model card es la plantilla por defecto de Hugging Face sin cumplimentar: todos los campos de descripción, datos de entrenamiento, hiperparámetros y evaluación figuran como "[More Information Needed]". El repositorio ocupa 0,5 GB, lo que es coherente con un adaptador LoRA de rango bajo sobre un modelo de 7 000 millones de parámetros, no con un modelo completo.

Su relevancia práctica es limitada y muy específica: sirve como ejemplo de adaptador de clasificación NLI multilingüe sobre Llama 2, pero carece de documentación, licencia declarada, idiomas especificados y cualquier métrica de evaluación, por lo que no debería emplearse en producción sin una validación previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 2 (base: meta-llama/Llama-2-7b-hf) |
| Parametros totales | 7 000 millones en el modelo base; el adaptador LoRA añade un número no disponible de parámetros (repo de 0,5 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama 2 admite 4096 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base al que se fusione) |
| Idiomas soportados | no disponible; el identificador sugiere francés ("fr") para la tarea XNLI |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se carga sobre meta-llama/Llama-2-7b-hf mediante la librería PEFT (versión 0.21.0 según la model card). Llama 2 es un transformer decoder-only con atención causal, normalización RMSNorm y 7 000 millones de parámetros; el adaptador añade matrices de bajo rango en las capas del modelo para especializarlo en una tarea concreta sin reentrenar los pesos completos.

No hay información sobre el procedimiento de entrenamiento: ni número de tokens, ni composición del dataset, ni hiperparámetros (rango, alpha, dropout, tasa de aprendizaje, épocas), ni si se aplicó RLHF o DPO. El nombre del repositorio apunta a la tarea XNLI (Cross-lingual Natural Language Inference) en una "stage2" con 10 000 ejemplos en francés, pero esto es una inferencia a partir del identificador y no un dato documentado por el autor.

## Capacidades

- Generación de texto condicionada por el adaptador; la pipeline declarada es text-generation.
- Clasificación de pares de frases para inferencia de lenguaje natural (XNLI), si se confirma la hipótesis sugerida por el identificador del repositorio.
- No hay evidencia documentada de soporte de tool calling, function calling ni razonamiento multi-paso.
- No hay evidencia documentada de capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües no verificadas; el identificador sugiere entrenamiento en francés, pero no se especifica el conjunto de idiomas cubiertos.
- Cualquier capacidad heredada de Llama 2 (generación de código, matemáticas básicas, diálogo) queda potencialmente alterada por el ajuste fino y no está evaluada.

## Casos de uso

- Investigación en NLI multilingüe: usar el adaptador como punto de partida para reproducir o comparar experimentos de inferencia de lenguaje natural en francés sobre Llama 2, siempre validando con un conjunto de evaluación propio.
- Prototipado de clasificación de pares de frases: cargar el adaptador con PEFT y transformers para etiquetar relaciones de implicación, contradicción o neutralidad en textos franceses, con revisión humana posterior.
- Estudio de adaptadores LoRA de bajo rango: analizar el efecto de un ajuste fino ligero sobre un modelo base de 7 000 millones de parámetros en una tarea downstream concreta.
- Base para un ajuste adicional: partir del adaptador y continuar el entrenamiento con datos propios en otros idiomas o dominios, dado el bajo coste de almacenamiento del artefacto (0,5 GB).
- Evaluación comparativa de técnicas PEFT: contrastar este adaptador con otras variantes LoRA sobre Llama 2 en tareas de clasificación de texto.
- Docencia y demostraciones: ilustrar el flujo completo de carga de un adaptador PEFT sobre un modelo base de Hugging Face en un entorno controlado y sin requisitos de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,5 GB; para inferencia hay que cargar además el modelo base Llama 2 de 7 000 millones de parámetros.
- VRAM estimada con el modelo base en fp16: en torno a 14 GB solo para pesos, más memoria para el contexto y el adaptador; en cuantización de 4 bits (por ejemplo, bitsandbytes) puede reducirse a unos 5-6 GB.
- GPU recomendadas: A100 40 GB o H100 para fp16 sin cuantizar con lotes grandes; RTX 4090 (24 GB) suficiente para fp16 con contexto moderado; RTX 3090 o RTX 4080 viables con cuantización.
- Cabe en GPU de consumo (RTX 3060 de 12 GB o superior) únicamente si se cuantiza el modelo base.
- Opciones de despliegue: transformers + PEFT para carga del adaptador; vLLM y TGI si se fusiona el adaptador con el modelo base; llama.cpp u Ollama requieren convertir y fusionar previamente los pesos.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WijewardhanaNT/xnli_stage2_fr_10000 | 7 000 M (base) + LoRA | no disponible (base: 4096) | Adaptador LoRA para NLI | no disponible | Hugging Face, 20 descargas |
| meta-llama/Llama-2-7b-hf | 7 000 M | 4096 | Modelo base decoder-only | Llama 2 Community License | Hugging Face, ampliamente usado |
| Adaptadores XNLI públicos sobre Llama 2 | 7 000 M (base) + LoRA | 4096 | Adaptadores LoRA para NLI | variable según autor | Hugging Face, disponibles |
| Modelos NLI multilingües tipo XLM-R large | ~560 M | 512 | Transformer encoder | MIT / CC-BY-NC según variante | Hugging Face, muy extendidos |

La comparación con modelos encoder especializados en NLI (XLM-R, mDeBERTa) es relevante porque ofrecen menor coste de inferencia y contextos más cortos, pero están entrenados específicamente para clasificación; este adaptador, en cambio, se apoya en un modelo generativo de 7 000 millones de parámetros sin evaluación publicada.

## Limitaciones y advertencias

- Model card sin cumplimentar: no hay información sobre datos de entrenamiento, hiperparámetros ni evaluación, lo que impide reproducir o auditar el ajuste.
- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; además, el modelo base Llama 2 tiene su propia licencia comunitaria con restricciones (por ejemplo, umbral de 700 millones de usuarios mensuales y cláusulas de uso aceptable).
- Idiomas no especificados: aunque el identificador sugiere francés, no se documenta el alcance multilingüe ni el rendimiento por idioma.
- Riesgo de alucinación heredado del modelo base, agravado por la ausencia de evaluación específica de la tarea.
- Sesgos del modelo base Llama 2 (género, origen étnico, religión, etc.) no analizados en el adaptador.
- Sin métricas de exactitud, F1 ni comparación con líneas base en XNLI; no se puede afirmar que el adaptador mejore al modelo base en la tarea.
- Descargas muy bajas (20) y ausencia de likes: poca validación por parte de la comunidad.
- Fecha de creación futura (2026-11-04) en los metadatos, lo que conviene verificar antes de citar el artefacto.
- Para producción se recomienda fusionar el adaptador con el modelo base, validar en un conjunto propio y revisar la licencia de Llama 2 con el equipo legal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WijewardhanaNT/xnli_stage2_fr_10000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Librería PEFT: https://github.com/huggingface/peft
- Paper de LoRA (Hu et al., 2021): https://arxiv.org/abs/2106.09685
- Paper de XNLI (Conneau et al., 2018): https://arxiv.org/abs/1809.05053
- Calculadora de impacto ambiental citada en la model card (Lacoste et al., 2019): https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019): https://arxiv.org/abs/1910.09700
