# yoshitomo-matsubara/wasd-repro-gpt2-base-students

## Resumen

Los checkpoints `wasd-repro-gpt2-base-students` son una reproducción experimental de la Tabla 2 del artículo *WASD: Wasserstein-based Knowledge Distillation for LLMs* (arXiv:2610.07706), publicada por yoshitomo-matsubara. Se trata de un conjunto de estudiantes GPT-2 Base (124M parámetros) destilados a partir de un profesor GPT-2 XL de 1.5B parámetros afinado sobre Dolly, comparando cinco funciones de divergencia distintas (KL directa, KL inversa, variación total, destilación de puntuaciones concretas y WASD).

El objetivo no es ofrecer un modelo listo para producción, sino servir como artefacto de reproducibilidad: cada carpeta contiene el checkpoint con mejor ROUGE-L de validación, los pesos de la última época y los registros de entrenamiento. El repositorio pesa 11 GB y aloja múltiples variantes (incluidas ablaciones de semilla y de kernel), lo que lo convierte en material de referencia para investigadores que estudien destilación de conocimiento en modelos de lenguaje pequeños.

La relevancia actual es metodológica: permite verificar empíricamente si una divergencia basada en Wasserstein con geometría de tokens (kernel coseno kNN, k=8) supera a las pérdidas de destilación clásicas en un régimen controlado, con un único corpus de instrucciones y un presupuesto de cómputo modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 Base) |
| Parametros totales | 124M (estudiante); profesor GPT-2 XL de 1.5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (contexto nativo de GPT-2) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El estudiante es la inicialización original de `gpt2` (124M parámetros, transformer decoder-only con atención causal completa y 1024 tokens de contexto). El profesor es `MiniLLM/teacher-gpt2-1.5B`, un GPT-2 XL afinado sobre Dolly. El entrenamiento se realizó con torchdistill durante 20 épocas, batch de 32, learning rate 1e-4 con decaimiento coseno, AdamW con weight decay 0.01 y autocast en bf16, empleando una GPU H200 por ejecución.

Los datos provienen exclusivamente de Dolly (`MiniLLM/dolly`, `raw.jsonl`): 11.435 ejemplos de entrenamiento y 1.000 de validación. No se usó corpus de preentrenamiento ni muestras on-policy; la pérdida es puramente de destilación. Se comparan cinco divergencias: KL directa (`OffPolicyKDLoss`), KL inversa, variación total, destilación de puntuaciones concretas a temperatura 1 y WASD en su configuración oficial (coste coseno kNN con k=8, épsilon 1e-3, lambda 100, temperatura de estudiante 2). Además se incluyen ablaciones: WASD con kernel identidad (sin geometría de tokens), WASD con épsilon 0.1 (kernel semántico no nulo) y réplicas con semillas 20 y 30.

## Capacidades

- Generación de texto condicionada a instrucciones en inglés, con plantilla tipo Alpaca/MiniLLM.
- Respuesta a tareas de instrucción sencillas del estilo Dolly (preguntas factuales, listas, reescritura breve).
- Muestreo con decodificación estocástica (temperature 1, top-k 0, top-p 1.0, `no_repeat_ngram_size=6`) tal como recomienda el autor.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento explícito.
- No tiene capacidades de visión, audio ni multimodalidad.
- Multilingüismo limitado al inglés; no se documenta soporte de otros idiomas.
- No se documenta soporte de agentes.

## Casos de uso

- Reproducción de experimentos de destilación: sirve para verificar los resultados de la Tabla 2 del artículo WASD comparando las cinco divergencias con idéntico presupuesto y datos.
- Estudio de geometría de tokens en destilación: las variantes `wasd_identity` y `wasd_eps0.1` permiten aislar el efecto del kernel coseno frente al kernel identidad en la calidad del estudiante.
- Análisis de estabilidad entre semillas: las réplicas `seed20` y `seed30` de WASD e identidad permiten estimar varianza de ROUGE-L entre ejecuciones.
- Docencia y formación: ejemplo didáctico de pipeline completo con torchdistill (profesor, estudiante, pérdida, validación por época y exportación de registros).
- Prototipado de evaluación: los checkpoints y `results.json` del Space asociado permiten construir comparativas de métricas (ROUGE-L sobre Dolly, Self-Instruct, Vicuna, Super-NI y UnNI) sin reentrenar.
- Referencia para ingeniería de destilación: útil para equipos que diseñen sus propias pérdidas de destilación y necesiten una línea base pública con hiperparámetros documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los valores de ROUGE-L sobre Dolly, Self-Instruct, Vicuna, Super-NI y UnNI (con 5 semillas de muestreo) están en el archivo `results.json` del Space `yoshitomo-matsubara/wasd-repro-2610.07706`, pero no se incluyen cifras en el repositorio del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB en fp32 para los 124M parámetros, aproximadamente 0,25 GB en fp16/bf16; el repositorio completo ocupa 11 GB por acumular múltiples variantes.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también CPU para inferencia puntual.
- Cabe holgadamente en GPU consumer, incluso en tarjetas con 4-6 GB de VRAM.
- Opciones de despliegue: transformers (probado por el autor), potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se publican pesos en ese formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor solo documenta entrenamiento en una H200 por ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| wasd-repro-gpt2-base-students (este) | 124M | 1024 | MIT | Destilación de GPT-2 XL con cinco divergencias | Hugging Face, safetensors |
| openai-community/gpt2 | 124M | 1024 | MIT | Modelo base preentrenado | Hugging Face |
| MiniLLM/gpt2-base (referencia MiniLLM) | 124M | 1024 | no disponible en la informacion | Destilación con KL inversa y política on-policy | Hugging Face |
| MiniLLM/teacher-gpt2-1.5B | 1,5B | 1024 | no disponible en la informacion | Profesor GPT-2 XL afinado en Dolly | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada para cuantificar diferencias entre estas alternativas.

## Limitaciones y advertencias

- El autor advierte explícitamente que son checkpoints de investigación entrenados solo con Dolly y no aptos para producción.
- Entrenados exclusivamente en inglés; el rendimiento en otros idiomas no está evaluado y previsiblemente será pobre.
- Riesgo alto de alucinación y de respuestas superficiales por el tamaño reducido (124M) y el corpus limitado (11.435 ejemplos).
- Ventana de contexto de 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Sesgos heredados de GPT-2 y de Dolly, sin mitigación documentada (no se menciona RLHF ni DPO).
- Sin soporte de tool calling, agentes ni razonamiento multi-paso.
- Licencia MIT, lo que permite uso comercial del código y pesos, pero la calidad no respalda un despliegue productivo.
- El repositorio contiene múltiples variantes; es necesario seleccionar el subfolder correcto al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoshitomo-matsubara/wasd-repro-gpt2-base-students
- Space de reproducibilidad: https://huggingface.co/spaces/yoshitomo-matsubara/wasd-repro-2610.07706
- Artículo WASD: https://arxiv.org/abs/2610.07706
- Modelo base GPT-2: https://huggingface.co/openai-community/gpt2
- Profesor: https://huggingface.co/MiniLLM/teacher-gpt2-1.5B
- Dataset Dolly (MiniLLM): https://huggingface.co/datasets/MiniLLM/dolly
- Dataset Dolly (Databricks): https://huggingface.co/datasets/databricks/databricks-dolly-15k
