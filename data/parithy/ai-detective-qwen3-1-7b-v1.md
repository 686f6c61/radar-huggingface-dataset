# parithy/ai-detective-qwen3-1.7b-v1

## Resumen

`parithy/ai-detective-qwen3-1.7b-v1` es un adaptador LoRA entrenado por el usuario de Hugging Face "parithy" sobre el modelo base `unsloth/Qwen3-1.7B-Base-unsloth-bnb-4bit`. Se trata, por tanto, de un modelo derivado de Qwen3-1.7B-Base de Alibaba Qwen, ajustado mediante PEFT y la librería Unsloth, y publicado como repositorio de adaptador (tags `peft`, `lora`, `safetensors`). El nombre sugiere un ajuste orientado a una tarea de "detective de IA", pero la model card no documenta ningún caso de uso concreto ni el dataset de entrenamiento.

El repositorio tiene un tamaño de 0,1 GB, coherente con un adaptador LoRA y no con un modelo completo. El pipeline declarado es `text-generation` y la dependencia es la librería `peft`, lo que implica que para usar el modelo hay que cargar el adaptador sobre la base indicada. El autor no ha rellenado ninguno de los campos de la plantilla de model card: desarrollador, licencia, idiomas, datos de entrenamiento, hiperparámetros y evaluación figuran como "[More Information Needed]".

Su relevancia actual para un lector técnico es limitada y debe interpretarse con cautela: se publica sin documentación, sin métricas, sin licencia declarada y con cero descargas y cero likes en el momento de esta ficha. Es un artefacto experimental útil únicamente como referencia de cómo se empaqueta un adaptador LoRA sobre Qwen3-1.7B con Unsloth, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (base: Qwen3-1.7B-Base, cuantizado en 4 bits por Unsloth) |
| Parametros totales | No disponible para el adaptador; modelo base: 1,7 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha del adaptador (heredada del base Qwen3-1.7B) |
| Tipos de cuantizacion | Adaptador en safetensors; base en bnb-4bit (4 bits, según el identificador del base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base referenciado está en formato Unsloth bnb-4bit |
| Libreria | PEFT 0.22.0 (framework de entrenamiento: Unsloth) |
| Tamano del repositorio | 0,1 GB |
| Modelo base | unsloth/Qwen3-1.7B-Base-unsloth-bnb-4bit |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) sobre un modelo base transformer decoder-only de 1,7 mil millones de parámetros, la variante base de Qwen3 de Alibaba Qwen, en su versión preparada por Unsloth y cuantizada en 4 bits (`unsloth/Qwen3-1.7B-Base-unsloth-bnb-4bit`). La librería de integración es PEFT (versión 0.22.0 registrada en la carpeta de framework versions), y las etiquetas del repositorio indican `lora`, `unsloth` y `transformers`. El adaptador ocupa aproximadamente 0,1 GB, lo que confirma que solo contiene las matrices de bajo rango, no los pesos completos del modelo base.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset, técnica de alineamiento (RLHF, DPO, etc.), hiperparámetros (rango, alfa, tasa de aprendizaje, épocas), ni sobre si el ajuste partió de un checkpoint base o instruct. Tampoco se documenta ninguna innovación técnica ni ningún procedimiento de evaluación. La única referencia bibliográfica presente en los metadatos es el artículo de Lacoste et al. (2019) sobre huella de carbono del aprendizaje automático (`arxiv:1910.09700`), que aparece de forma automática en la plantilla de la model card.

## Capacidades

- Generación de texto autoregresiva en inglés y otros idiomas potenciales, heredada del modelo base Qwen3-1.7B-Base; el ajuste específico puede haber alterado o especializado estas capacidades, pero no hay documentación que lo indique.
- Razonamiento y matemáticas a nivel de un modelo de 1,7 mil millones de parámetros: capacidad limitada por el tamaño, no hay evaluación.
- Generación de código: posible como en el base, pero no verificada tras el ajuste.
- Soporte de tool calling / function calling: no disponible / no documentado.
- Soporte de agentes y razonamiento multi-paso: no disponible / no documentado.
- Capacidades multilingües: no disponibles; la ficha no declara idiomas.
- Modo de razonamiento con etiquetas think: no documentado para este adaptador; no se asume su presencia.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- **Prototipado rápido de ajustes LoRA sobre Qwen3-1.7B**: el repositorio sirve como plantilla para reproducir el flujo de trabajo PEFT + Unsloth sobre la base `unsloth/Qwen3-1.7B-Base-unsloth-bnb-4bit`, cargando el adaptador con `PeftModel.from_pretrained(base_model, "parithy/ai-detective-qwen3-1.7b-v1")`.
- **Investigación de reproducibilidad de adaptadores pequeños**: con 0,1 GB de peso, el adaptador permite estudiar cómo un ajuste de bajo rango sobre un modelo base de 1,7B modifica el comportamiento sin almacenar pesos completos.
- **Experimentos de "detective de IA" / clasificación o análisis de texto**: el nombre del modelo sugiere un ajuste orientado a detectar o analizar texto generado por IA; sería el caso de uso probable si el autor publica documentación que lo confirme, pero no hay datos verificables.
- **Inferencia en hardware de consumo**: cargando el adaptador sobre el base en 4 bits, el modelo cabe en GPU de gama media (ver sección de hardware) y permite generar texto localmente sin escribir el modelo completo en VRAM.
- **Base para comparativas de ajuste fino**: sirve como referencia para comparar el efecto de un LoRA sobre el modelo base con otros adaptadores de la misma familia, aunque la ausencia de benchmarks del autor limita el punto de partida.
- **Integración en pipelines de `transformers` con PEFT**: el adaptador puede envolverse en cualquier script de generación de texto estándar (`pipeline("text-generation")` + `PeftModel`), lo que simplifica la prueba rápida en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del autor contiene todos los apartados de evaluación como "[More Information Needed]" y no aporta métricas (MMLU, HumanEval, GSM8K ni otras) ni protocolos de evaluación.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el adaptador es pequeño (0,1 GB), pero requiere cargar el modelo base Qwen3-1.7B. En 4 bits (bnb-4bit), los pesos del base rondan los 1,0–1,2 GB, más overhead de activaciones y contexto; en fp16/bf16, unos 3,4 GB.
- **GPU recomendadas**: RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores para fp16; cualquier GPU NVIDIA con 4–8 GB de VRAM puede bastar para el base en 4 bits con contexto corto. A100 40 GB y H100 80 GB son innecesarias pero compatibles.
- **¿Cabe en GPU de consumo?** Sí, es uno de los puntos fuertes del modelo: sobre un base de 1,7B en 4 bits, el adaptador cabe en GPU consumer (RTX 3060, RTX 4070, incluso GPUs de 8 GB) con contexto moderado.
- **Opciones de despliegue**: `transformers` + PEFT (forma nativa); `llama.cpp`/`Ollama` requieren convertir base + adaptador a GGUF, proceso no documentado aquí; vLLM y TGI son compatibles con LoRA sobre el base si se sirve el modelo base y se monta el adaptador.
- **Latencia y throughput estimados**: no disponibles; no se han publicado mediciones de tokens/s ni latencia. Con un base de 1,7B en 4 bits sobre una RTX 4090 el throughput suele superar ampliamente los 100 tokens/s, pero no es un dato reportado por el autor.
- **Nota**: la base lleva el sufijo `bnb-4bit`, lo que implica que el adaptador fue entrenado o pensado para cargarse sobre esa versión cuantizada, y su uso sobre un base en fp16 puede requerir revalidación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parithy/ai-detective-qwen3-1.7b-v1 (este) | 1,7B base + LoRA (0,1 GB) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, repositorio experimental |
| Qwen3-1.7B-Base (Alibaba Qwen, modelo base) | 1,7B | Heredada de Qwen3 (según base; no documentada aquí) | Benchmarks públicos de la familia Qwen3 | No disponible en esta ficha (consultar ficha oficial de Qwen3) | Hugging Face / ModelScope |
| unsloth/Qwen3-1.7B-Base-unsloth-bnb-4bit (modelo base exacto) | 1,7B cuantizado a 4 bits | Heredada de Qwen3 | Benchmarks públicos de Qwen3 (no específicos de Unsloth) | No disponible en esta ficha (consultar ficha de Unsloth) | Hugging Face |
| Otros adaptadores LoRA de 1,7B en Hugging Face | 1,7B + LoRA | Variable | Raramente documentados | Variable | Hugging Face |

La comparativa se limita a los modelos parentales de la misma familia porque no hay datos verificables de rendimiento de este adaptador. Frente al base Qwen3-1.7B, este repositorio no publica mejoras de rendimiento; frente a otros LoRA de la comunidad, comparte la falta general de documentación y evaluación.

## Limitaciones y advertencias

- **Sin licencia declarada**: la ficha no indica licencia, lo que impide saber si se permite uso comercial o redistribución. Debe tratarse como uso experimental hasta que el autor aclare la licencia y confirme la del modelo base.
- **Sin documentación de entrenamiento**: no se conocen datos, hiperparámetros, objetivos ni si el ajuste preserva las capacidades del base. Existe riesgo real de que el ajuste haya degradado el comportamiento base de forma no documentada.
- **Sin benchmarks**: no hay métricas de calidad, por lo que no puede evaluarse su rendimiento frente al base ni frente a alternativas.
- **Riesgo de alucinación**: inherente a un modelo de 1,7B, y potencialmente mayor si el ajuste se entrenó con datos escasos o muy especializados (típico en LoRA de uso personal).
- **Sesgos conocidos**: no disponibles; al no haber dataset documentado, no se pueden caracterizar sesgos específicos del ajuste. Los sesgos del base Qwen3-1.7B son los de la familia Qwen.
- **Idiomas y contexto**: no declarados; aunque el base Qwen3 soporta múltiples idiomas y contexto largo, el adaptador puede degradar la cobertura multilingüe o la coherencia en contextos largos.
- **Estado del repositorio**: cero descargas, cero likes, creado el 2026-12-26, sin documentación completada. No debe usarse en producción sin una evaluación exhaustiva y sin confirmación de licencia.
- **Compatibilidad**: fue entrenado sobre la versión bnb-4bit de Unsloth; cargarlo sobre otra cuantización o sobre un base distinto puede dar resultados inesperados.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/parithy/ai-detective-qwen3-1.7b-v1
- Modelo base: https://huggingface.co/unsloth/Qwen3-1.7B-Base-unsloth-bnb-4bit
- Paper de huella de carbono citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental: https://mlco2.github.io/impact
- Librería PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
