# s3raphim/llama-3.2-3b-nigeria-aviation-lora

## Resumen

`s3raphim/llama-3.2-3b-nigeria-aviation-lora` es un adaptador LoRA entrenado mediante supervisión fina (SFT) sobre el modelo base `unsloth/Llama-3.2-3B-Instruct-bnb-4bit`, una versión cuantizada a 4 bits del Llama 3.2 3B Instruct de Meta. El nombre del repositorio sugiere una especialización en el dominio de la aviación nigeriana, aunque la model card no documenta el conjunto de datos ni el procedimiento de entrenamiento. El autor es el usuario de Hugging Face `s3raphim`.

El modelo se publica en formato PEFT (adaptador LoRA) con pesos en safetensors y un tamaño de repositorio de 0,1 GB, lo que indica que solo se distribuyen los pesos del adaptador y no el modelo base completo. La model card está sin completar: la mayoría de las secciones contienen el texto plantilla "More Information Needed", por lo que no hay información sobre licencia, idiomas, datos de entrenamiento, hiperparámetros ni evaluación.

Su relevancia es limitada y experimental: se trata de un adaptador de bajo perfil (0 descargas, 0 likes en el momento de la consulta) que ilustra el flujo típico de fine-tuning con Unsloth, PEFT y TRL sobre un modelo de 3B cuantizado, pero carece de documentación suficiente para evaluar su calidad o idoneidad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) con adaptador LoRA |
| Parametros totales | no disponible (modelo base: 3,2 mil millones; adaptador LoRA: no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la ficha (el modelo base Llama 3.2 3B soporta 128 000 tokens) |
| Tipos de cuantizacion | el modelo base está cuantizado a 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | unsloth/Llama-3.2-3B-Instruct-bnb-4bit |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se construye sobre Llama 3.2 3B Instruct, un transformer decoder-only con atención agrupada por consultas (GQA) y RoPE. La versión base utilizada es la cuantizada a 4 bits con bitsandbytes publicada por Unsloth, lo que reduce el consumo de memoria durante el entrenamiento y la inferencia. Sobre ella se aplica un adaptador LoRA (Low-Rank Adaptation) entrenado con SFT mediante la librería TRL, según las etiquetas del repositorio (`lora`, `sft`, `trl`, `transformers`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el rango y alpha del LoRA, la tasa de aprendizaje, el número de épocas ni si hubo etapas de RLHF o DPO. El nombre del repositorio apunta a un dominio específico (aviación nigeriana), pero la model card no lo confirma ni detalla qué datos se usaron. La versión de PEFT registrada en la model card es 0.22.0.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento básico y respuesta a instrucciones en formato chat.
- Generación de código y matemáticas a nivel de un modelo de 3B (capacidad limitada en comparación con modelos mayores).
- Soporte de tool calling y function calling: no documentado en la ficha; el modelo base Llama 3.2 3B Instruct sí lo soporta, pero no hay confirmación de que el adaptador lo preserve.
- Capacidades multilingües: no documentadas; el modelo base soporta oficialmente ocho idiomas (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés), pero el adaptador no especifica idiomas.
- Modo de razonamiento extendido (thinking): no disponible.
- Visión y audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Asistente conversacional de dominio aeronáutico nigeriano: el adaptador podría emplearse para responder consultas sobre procedimientos, normativa o terminología de aviación en Nigeria, siempre que el entrenamiento haya cubierto ese dominio; la falta de documentación impide verificarlo.
- Prototipado de chatbots especializados con recursos limitados: al ser un adaptador de 0,1 GB sobre un modelo de 3B cuantizado a 4 bits, puede cargarse en GPUs de consumo para experimentar con respuestas específicas de dominio.
- Investigación sobre fine-tuning eficiente: sirve como ejemplo reproducible del flujo Unsloth + PEFT + TRL para SFT de bajo coste sobre Llama 3.2 3B.
- Evaluación comparativa de adaptadores LoRA: útil como caso de estudio para medir el impacto de un adaptador de dominio sobre un modelo base pequeño.
- Generación de texto en entornos con restricciones de memoria: el modelo base cuantizado a 4 bits permite inferencia en GPUs con 6-8 GB de VRAM, y el adaptador añade una sobrecarga mínima.
- Integración en pipelines de generación de texto con la librería `transformers` y PEFT: el adaptador se carga con `PeftModel.from_pretrained` sobre el modelo base, lo que facilita su incorporación en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3,2B en 4 bits ocupa aproximadamente 2-3 GB de VRAM; el adaptador LoRA añade una sobrecarga mínima (del orden de decenas de MB). En fp16 el modelo base requeriría unos 6-7 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el modelo base cuantizado a 4 bits (RTX 3060, RTX 4060, RTX 4070, RTX 4090); para fp16 se recomienda una GPU con 8-16 GB (RTX 4080, A10, L4). No se dispone de datos específicos del adaptador.
- Cabe en GPU de consumo: sí, en GPUs con 6-8 GB de VRAM usando la versión bnb-4bit del modelo base.
- Opciones de despliegue: `transformers` + PEFT (carga del adaptador sobre el modelo base), vLLM (con soporte de adaptadores LoRA), TGI y llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF. No hay instrucciones de despliegue en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| s3raphim/llama-3.2-3b-nigeria-aviation-lora | 3,2B (base) + LoRA | no disponible (base: 128k) | no disponible | Hugging Face, 0 descargas | Adaptador experimental sin documentar |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128 000 tokens | Llama 3.2 Community License | Hugging Face, ampliamente usado | Modelo base oficial, documentado y evaluado |
| unsloth/Llama-3.2-3B-Instruct-bnb-4bit | 3,2B (4 bits) | 128 000 tokens | Llama 3.2 Community License | Hugging Face | Versión cuantizada del base usada para entrenar este adaptador |
| Qwen2.5-3B-Instruct | 3,1B | 32 768 tokens | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

La comparativa se limita a modelos de la misma categoría (3B, texto, instrucciones); no hay datos de rendimiento del adaptador para comparar empíricamente.

## Limitaciones y advertencias

- Model card sin completar: no hay información sobre licencia, idiomas, datos de entrenamiento, hiperparámetros ni evaluación, lo que impide evaluar su idoneidad para producción.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; además, el modelo base Llama 3.2 está sujeto a la Llama 3.2 Community License, que impone sus propias restricciones.
- Riesgo de alucinación: inherente a los modelos de 3B y no mitigado por documentación alguna; el dominio específico (aviación nigeriana) puede inducir respuestas plausibles pero incorrectas si el entrenamiento fue limitado.
- Sesgos conocidos: no documentados; el modelo base Llama 3.2 tiene sesgos conocidos de los datos web de entrenamiento.
- Limitaciones de contexto e idioma: no documentadas; el adaptador podría degradar capacidades multilingües o de contexto largo del modelo base si el SFT se realizó con secuencias cortas.
- Caveat para producción: al ser un adaptador LoRA sobre un modelo cuantizado a 4 bits, la calidad final depende de la cuantización y de la fusión correcta del adaptador; no se proporcionan instrucciones de carga ni de fusión.
- Perfil experimental: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/s3raphim/llama-3.2-3b-nigeria-aviation-lora
- Modelo base (Unsloth, 4 bits): https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
- Modelo original Llama 3.2 3B Instruct: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental: https://mlco2.github.io/impact#compute
