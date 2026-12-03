# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4_ILSR.3500.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4_ILSR.3500.5248 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado como agente para WebShop, un entorno de compra simulada donde el agente debe navegar un catálogo de productos y completar objetivos sintéticos de compra. El ajuste sigue la metodología "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina filas expertas con reflexiones autogeneradas por el modelo base a partir de resultados reales de acciones alternativas.

El checkpoint publicado corresponde a la actualización 3.500 de un programa de 5.248 actualizaciones (aproximadamente 0,67 épocas sobre 20.992 filas de entrenamiento). Se trata de un modelo de pesos únicamente: no incluye el estado del optimizador y no está pensado para uso general, sino como artefacto de investigación en aprendizaje de agentes. Su relevancia es acotada: sirve para reproducir o extender experimentos de early experience en entornos de agente, no como modelo de propósito general.

La arquitectura subyacente es la de Llama 3.2 3B Instruct (transformer denso, aproximadamente 3.606 millones de parámetros según los safetensors), con licencia Llama 3.2 y formato de pesos safetensors. El repositorio ocupa 7,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 3B Instruct, ajuste fino completo) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso maximo de 4.096 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | No disponible (hereda los del modelo base, no documentado en esta ficha) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer denso decoder-only, y se somete a un ajuste fino completo de todos los parámetros con LlamaFactory en bf16, usando gradient checkpointing y DeepSpeed ZeRO-2 sobre 4 GPU A100 de 40 GB. El optimizador es paged AdamW de 8 bits con learning rate 1e-05, schedule coseno con 3% de warmup y semilla 0. El batch es de 4 filas por actualización (una por GPU) con longitud máxima de 4.096 tokens, y la pérdida se calcula sobre cada turno del asistente en filas multiturno.

El conjunto de entrenamiento combina 15.678 filas expertas liberadas del dataset osunlp/early-experience (demostraciones humanas del entorno WebShop) con 5.314 filas de reflexión generadas por el propio modelo base. Para cada estado experto, el modelo base propuso acciones alternativas, cada una se ejecutó en el entorno y el modelo redactó cinco reflexiones con el prompt del artículo (sección 4.3); se conservó una reflexión si era completa, evitaba las palabras prohibidas del release y conducía al mismo modelo a la acción experta. La innovación metodológica es, por tanto, el uso de reflexiones autogeneradas a partir de resultados reales de acciones alternativas, mezcladas con las filas expertas.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama-3.2-3B-Instruct.
- Actuación como agente en el entorno WebShop: selección de acciones de navegación y compra a partir de observaciones del entorno.
- Razonamiento multi-paso dentro de episodios de hasta 15 pasos.
- Autoreflexión: el modelo ha sido entrenado con reflexiones generadas por sí mismo sobre resultados de acciones alternativas.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo thinking explícito en la información disponible.
- Capacidades multilingües: no documentadas para este ajuste.

## Casos de uso

- Investigación en aprendizaje de agentes: reproducir el experimento de early experience sobre WebShop usando este checkpoint como referencia o punto de partida para comparar variantes de datos.
- Evaluación de metodologías de reflexión sintética: analizar cómo afectan las reflexiones autogeneradas por el modelo base al éxito de un agente en un entorno de compra simulado.
- Baseline para ajustes posteriores: servir como inicialización para nuevos fine-tunes sobre entornos de agente relacionados con comercio electrónico simulado.
- Estudio de currículos de datos: comparar este checkpoint (actualización 3.500 de 5.248) con otros checkpoints de la misma serie para analizar la evolución del éxito a lo largo del entrenamiento.
- Reproducción de experimentos con verl-agent: validar pipelines de evaluación de agentes usando los mismos seeds y configuración descritos por el autor.
- Docencia y divulgación: ilustrar en un curso o taller cómo se construye un agente especializado mediante SFT completo sobre un modelo pequeño.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| WebShop success rate | 15,6% | Checkpoint en la actualización 3.500; episodios de 256, seeds 1000+, catálogo de 1.000 productos, máximo 15 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte que no hay conjunto de validación separado y que los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuación del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, alrededor de 8-10 GB para contextos moderados.
- GPU recomendadas: A100 40 GB (usadas en entrenamiento), H100, o GPUs consumer con al menos 12-16 GB de VRAM para bf16.
- Cabe en GPU consumer: sí, en tarjetas con 12 GB o más en bf16 (por ejemplo RTX 3060 12 GB, RTX 4070 Ti, RTX 4090); con cuantización a 8 bits o 4 bits cabría en GPUs de 8 GB, aunque el autor no documenta cuantizaciones.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para conversión a GGUF; el autor no documenta ninguna.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4_ILSR.3500.5248 | 3.606 M | No disponible (entrenado a 4.096) | Agente WebShop | llama3.2 | Hugging Face (37 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 M (aprox.) | 128K (según model card oficial) | Propósito general | llama3.2 | Hugging Face |
| Modelos de agente WebShop de la literatura (p. ej. los del paper de early experience) | Variable | No disponible | Agente WebShop | Variable | No disponible en esta ficha |

La comparación con alternativas específicas de agente WebShop no está disponible en la información proporcionada; el autor solo referencia el paper de Zhang et al. y el dataset osunlp/early-experience como fuentes metodológicas.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni como asistente general; su rendimiento fuera de WebShop no está evaluado.
- Sesgos: no documentados por el autor; hereda los del modelo base Llama-3.2-3B-Instruct.
- Riesgo de alucinación: alto en usos fuera del entorno WebShop, dado el ajuste específico sobre un dominio estrecho.
- Evaluación optimista: no hay conjunto de validación separado y los checkpoints se comparan sobre el mismo test, por lo que el 15,6% de éxito debe interpretarse con cautela.
- Desajuste train/test: el entrenamiento usa demostraciones humanas sobre el catálogo completo, mientras que el test usa objetivos sintéticos sobre un catálogo de 1.000 productos.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos completos antes de cualquier despliegue.
- Checkpoint intermedio: corresponde a la actualización 3.500 de 5.248, no al modelo final de la serie.
- Idiomas: no documentados para este ajuste; no se garantiza un comportamiento multilingüe adecuado.
- No incluye estado del optimizador, por lo que no es reanudable tal cual desde el punto de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4_ILSR.3500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper de referencia: Agent Learning via Early Experience (Zhang et al., arXiv 2510.08558), https://arxiv.org/abs/2510.08558
- Dataset: osunlp/early-experience, https://huggingface.co/datasets/osunlp/early-experience
- Entorno de evaluación: verl-agent (referenciado por el autor; URL no disponible en la información proporcionada)
