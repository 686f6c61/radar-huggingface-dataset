# RTM8878/nexora-v3-coder

## Resumen

nexora-v3-coder es un ajuste fino (fine-tune) del modelo Gemma 2 de 9B parámetros en su variante instruction-tuned, partiendo concretamente del checkpoint cuantizado a 4 bits de Unsloth (`unsloth/gemma-2-9b-it-bnb-4bit`). Lo desarrolla el usuario RTM8878 y está publicado en Hugging Face bajo licencia Apache 2.0. Por el nombre y la etiqueta "coder" se infiere una especialización hacia generación de código, aunque la model card no documenta el dataset de entrenamiento ni los objetivos concretos del ajuste.

La relevancia de esta ficha es limitada: el repositorio no incluye información sobre datos de entrenamiento, hiperparámetros, benchmarks ni evaluación. El modelo base (Gemma 2 9B) es una arquitectura transformer decoder-only de Google con 9.000 millones de parámetros y una ventana de contexto de 8.192 tokens. Este fine-tune hereda esas características, pero no aporta métricas propias verificables.

Se trata, por tanto, de un experimento de ajuste fino comunitario, con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado y con un tamaño de repositorio de 0,3 GB (compatible con pesos cuantizados a 4 bits). No debe considerarse un modelo listo para producción sin una evaluación independiente previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), fine-tune |
| Parametros totales | 9.000 millones (heredados del modelo base Gemma 2 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (heredada de Gemma 2 9B) |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); no se documentan otras en el repo |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 2 9B, un transformer decoder-only con atención por ventanas alternas (sliding window attention) y atención global, normalización RMSNorm y activación GeGLU. La variante base utilizada es la instruction-tuned (it) y, además, cuantizada a 4 bits con bitsandbytes mediante el flujo de Unsloth. El fine-tune se realizó con la librería TRL y el framework Unsloth, que el autor indica que permitió entrenar "2x más rápido", aunque no se especifican tokens de entrenamiento, composición del dataset, número de épocas, tasa de aprendizaje ni si hubo RLHF o DPO adicional.

No hay información sobre la innovación técnica del ajuste, el dataset utilizado para la especialización en código ni el procedimiento de evaluación. La model card es la plantilla automática de Unsloth sin contenido adicional más allá de los metadatos. Cualquier afirmación sobre calidad del ajuste carece de respaldo documental en el repositorio.

## Capacidades

- Generación de texto en inglés, heredada de Gemma 2 9B instruction-tuned.
- Presunta especialización en código por el nombre del modelo, sin evidencia documentada en la model card.
- Razonamiento y matemáticas básicas, heredadas del modelo base.
- Soporte de tool calling: no documentado en el repositorio; el modelo base Gemma 2 no lo incluye de forma nativa.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según la model card (Gemma 2 base soporta más idiomas, pero el autor declara solo "en").
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Prototipado de asistentes de código en inglés: el modelo puede generar fragmentos de código y explicaciones en un entorno de desarrollo, siempre que se valide su calidad frente al Gemma 2 original, dado que no hay benchmarks del ajuste.
- Experimentación académica con fine-tuning: sirve como ejemplo de pipeline Unsloth + TRL sobre un modelo cuantizado a 4 bits, útil para reproducir el flujo de entrenamiento en una sola GPU.
- Generación de documentación técnica en inglés: tareas de redacción de READMEs, docstrings y comentarios de código, aprovechando la ventana de 8.192 tokens.
- Base para nuevos ajustes comunitarios: al estar en Apache 2.0 y en formato safetensors, puede reutilizarse como punto de partida para especializaciones posteriores.
- Evaluación comparativa de fine-tunes: útil como caso de estudio de modelos comunitarios sin evaluación publicada, para contrastar con el modelo base en tareas controladas.
- Pruebas de despliegue con TGI: al incluir la etiqueta `text-generation-inference`, puede cargarse en un servidor TGI para medir latencia y throughput en un entorno de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 4 bits: en torno a 6-8 GB para los pesos, más overhead de contexto y activaciones (aproximadamente 10-12 GB en total con contexto largo).
- VRAM estimada en fp16: aproximadamente 18-20 GB para los pesos, más overhead (24 GB recomendados).
- GPU recomendadas: RTX 4090 (24 GB) para fp16 o cuantización agresiva; A100 40 GB o H100 para despliegue en fp16 con contexto completo.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16 o en GPUs de 12-16 GB con cuantización a 4 bits.
- Opciones de despliegue: transformers, TGI (etiqueta declarada), vLLM, llama.cpp/Ollama (requiere conversión a GGUF, no incluida en el repo), Unsloth para fine-tuning.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Benchmarks publicados |
|---|---|---|---|---|---|
| nexora-v3-coder (este) | 9B | 8.192 | Apache 2.0 | Hugging Face, 0 descargas | No |
| Gemma 2 9B IT (Google) | 9B | 8.192 | Gemma Terms of Use | Hugging Face, ampliamente usado | Si (MMLU, GSM8K, HumanEval) |
| Qwen2.5-Coder 7B | 7B | 32.768 | Apache 2.0 | Hugging Face, muy usado | Si (HumanEval, MBPP) |
| CodeLlama 7B | 7B | 16.384 | Llama 2 Community License | Hugging Face, ampliamente usado | Si (HumanEval, MBPP) |

El modelo de este repositorio no aporta métricas propias que permitan una comparación cuantitativa; la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Ausencia total de evaluación publicada: no hay benchmarks, tests ni métricas que respalden la calidad del ajuste.
- Model card mínima: la plantilla de Unsloth no documenta dataset, hiperparámetros ni metodología, lo que impide reproducir el entrenamiento.
- Riesgo de alucinación: inherente a los modelos de 9B, sin mitigaciones documentadas en el ajuste.
- Sesgos: no evaluados; el modelo base Gemma 2 presenta sesgos conocidos de género, idioma y dominio que este fine-tune no aborda explícitamente.
- Limitación de idioma: la model card declara únicamente inglés, lo que restringe su uso en castellano u otros idiomas.
- Contexto limitado a 8.192 tokens, inferior al de alternativas especializadas en código (Qwen2.5-Coder ofrece 32.768).
- Licencia Apache 2.0 declarada por el autor, pero conviene verificar la compatibilidad con los términos de Gemma 2 (Gemma Terms of Use) al derivar de un modelo de Google.
- Cero descargas y cero likes: sin validación por parte de la comunidad; no recomendable para producción sin auditoría previa.
- El repositorio de 0,3 GB sugiere pesos cuantizados a 4 bits; la calidad de la inferencia puede degradarse respecto al modelo en fp16.

## Enlaces

- Hugging Face: https://huggingface.co/RTM8878/nexora-v3-coder
- Modelo base en Hugging Face: https://huggingface.co/unsloth/gemma-2-9b-it-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Modelo Gemma 2 9B IT de Google: https://huggingface.co/google/gemma-2-9b-it
- Documentación de TRL: https://huggingface.co/docs/trl
