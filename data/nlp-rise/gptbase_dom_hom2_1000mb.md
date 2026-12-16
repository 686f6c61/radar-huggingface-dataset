# NLP-RISE/gptbase_dom_hom2_1000mb

## Resumen

`gptbase_dom_hom2_1000mb` es un modelo de lenguaje de la familia GPT-2 publicado por el grupo NLP-RISE en Hugging Face. Se distribuye en formato safetensors con 124.770.816 parámetros (aproximadamente 125 M), lo que lo sitúa en la gama de modelos pequeños tipo GPT-2 medium/large. El repositorio ocupa 1,5 GB, un tamaño coherente con pesos en precisión alta más ficheros auxiliares de entrenamiento.

El modelo está etiquetado con los idiomas francés, español, portugués, italiano y gallego, lo que sugiere un entrenamiento o ajuste orientado a lenguas romances, probablemente dentro de un proyecto de modelos base multilingües de NLP-RISE (la nomenclatura `gptbase_dom_hom2_1000mb` apunta a un experimento de dominio con un presupuesto de datos o cómputo de 1000 MB). La etiqueta `generated-from-wandb` indica que los artefactos se exportaron desde un seguimiento de experimentos con Weights & Biases.

La relevancia práctica es limitada pero concreta: se trata de un modelo base pequeño, útil como punto de partida para ajuste fino en tareas de generación de texto en lenguas romances y para experimentación de bajo coste. El acceso está restringido (gated) y no se declara licencia en la información disponible, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parametros totales | 124.770.816 (~125 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización a FP16/BF16/INT8/INT4 posible a posteriori, no publicada) |
| Idiomas soportados | fr, es, pt, it, gl |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,5 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura declarada es GPT-2, es decir, un transformer decoder-only con atención causal y mecanismo de self-attention completo. Con ~125 M de parámetros, corresponde a la escala de GPT-2 medium (355 M sería large; 124 M es el GPT-2 small estándar, por lo que el recuento exacto de 124.770.816 encaja con la configuración de GPT-2 small/base). No se dispone de información sobre número de capas, dimensión de embedding, cabezas de atención ni longitud máxima de contexto en la documentación proporcionada.

No hay datos publicados sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de instrucción, RLHF o DPO. La etiqueta `generated-from-wandb` y el sufijo `1000mb` sugieren un entrenamiento gestionado con Weights & Biases y posiblemente acotado por un presupuesto de datos de 1000 MB, pero esto es una inferencia a partir de la nomenclatura y no un dato confirmado. Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal o arquitecturas híbridas.

## Capacidades

- Generación de texto autoregresiva en francés, español, portugués, italiano y gallego.
- Modelo base (no ajustado a instrucciones según la información disponible): no hay evidencia de soporte de chat, modo thinking ni razonamiento multi-paso guiado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes.
- No se documenta capacidad de visión, audio ni multimodalidad.
- Capacidad multilingüe limitada a las cinco lenguas romances listadas en las etiquetas.
- Al ser un modelo base, su uso principal esperado es el ajuste fino supervisado o la continuación de texto, no la conversación directa.

## Casos de uso

- Ajuste fino para clasificación o generación de texto en español y portugués: por su tamaño (~125 M), puede entrenarse en una única GPU consumer con técnicas de fine-tuning completo o LoRA, sirviendo como base para tareas de dominio acotado (resúmenes cortos, extracción de entidades, generación de titulares).
- Experimentación académica en lenguas romances de bajos recursos: el modelo cubre gallego e italiano además de las lenguas mayoritarias, lo que permite estudiar transferencia entre lenguas romances con un coste computacional bajo.
- Prototipado de pipelines de generación de texto: al caber en CPU o en GPU de gama baja, es adecuado para validar arquitecturas de servicio (tokenización, decodificación, post-procesado) antes de escalar a modelos mayores.
- Generación de texto en entornos con restricciones de memoria: con ~125 M de parámetros, la inferencia en FP16 ocupa del orden de 250 MB de pesos, lo que permite despliegue en dispositivos embebidos o en contenedores sin GPU.
- Investigación sobre sesgos y comportamiento lingüístico en modelos pequeños multilingües: su escala facilita análisis reproducibles de atribución y representaciones internas.
- Base para destilación o comparación de técnicas de entrenamiento: el sufijo `1000mb` y la trazabilidad con W&B lo hacen útil como punto de referencia en estudios de escalado de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 250 MB en FP16/BF16 y ~500 MB en FP32 para los pesos; con overhead de activaciones y KV cache, del orden de 0,5-1 GB en FP16 para contextos moderados (estimación basada en el recuento de parámetros, no en datos publicados).
- GPU recomendadas: cualquier GPU consumer moderna es sobrada (RTX 3060, RTX 4090); también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: al ser arquitectura GPT-2 y pesos safetensors, es compatible con Hugging Face Transformers, llama.cpp (previa conversión a GGUF), Ollama (previa conversión) y TGI. vLLM es posible pero sobredimensionado para este tamaño.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por escala, se espera inferencia en decenas de milisegundos por token en GPU consumer y de decenas a cientos de milisegundos por token en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| NLP-RISE/gptbase_dom_hom2_1000mb | ~125 M | no disponible | fr, es, pt, it, gl | no disponible | gated |
| GPT-2 small (OpenAI) | 124 M | 1024 tokens | principalmente inglés | MIT (según publicación original) | abierto |
| GPT-2 medium (OpenAI) | 355 M | 1024 tokens | principalmente inglés | MIT (según publicación original) | abierto |
| Modelos base multilingües pequeños tipo BERT/Multilingual MiniLM | ~118 M | 512 tokens (encoder) | más de 100 idiomas | variable (MIT/Apache según versión) | abierto |

La comparativa es aproximada: no hay benchmarks publicados para `gptbase_dom_hom2_1000mb`, por lo que la comparación se limita a parámetros, cobertura idiomática y condiciones de acceso. Frente a GPT-2 small, el modelo de NLP-RISE amplía la cobertura a lenguas romances pero con licencia y acceso no confirmados.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor; el acceso gated implica aceptar condiciones adicionales en Hugging Face.
- Modelo base sin ajuste a instrucciones documentado: no es adecuado para uso conversacional directo sin fine-tuning o prompting específico.
- Riesgo de alucinación alto en modelos de esta escala, especialmente en generación libre y en lenguas con menos datos de entrenamiento (gallego, italiano).
- Longitud de contexto no documentada: no se puede garantizar el manejo de entradas largas ni el rendimiento en tareas que requieran contexto extendido.
- Sesgos conocidos: no documentados; los modelos GPT-2 pequeños entrenados en corpus web heredan sesgos de género, raza y estereotipos, pero no hay evaluación publicada para este modelo concreto.
- Idiomas: aunque se listan cinco lenguas romances, no hay evaluación de calidad por idioma; el rendimiento en gallego es probablemente inferior al de español o francés.
- Repositorio con muy pocas descargas (2) y sin likes: no hay evidencia de uso comunitario ni de validación externa.
- La nomenclatura `dom_hom2_1000mb` sugiere un experimento de dominio con presupuesto de datos acotado, lo que puede implicar menor calidad respecto a modelos GPT-2 entrenados con corpus completos.

## Enlaces

- Hugging Face: https://huggingface.co/NLP-RISE/gptbase_dom_hom2_1000mb
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repositorios o demos) asociados al modelo.
