# spdasresearch/spdas-tinystories-gpt-slm

## Resumen

SPDas TinyStories GPT SLM es un modelo de lenguaje de tipo decoder-only desarrollado desde cero en PyTorch por el investigador independiente Shrikrishna Das (organización spdasresearch en Hugging Face). Se trata de un modelo de 29.995.392 parámetros (aproximadamente 30 millones) entrenado exclusivamente sobre el dataset TinyStories, un corpus sintético de cuentos infantiles cortos en inglés diseñado por Eldan y Li para estudiar el aprendizaje de lenguaje en modelos pequeños. El modelo se publica como una release experimental de investigación, no como un asistente de propósito general listo para producción.

Arquitectura y tamaño lo sitúan en la categoría de small language models (SLM): transformer GPT clásico con 6 capas, 6 cabezas de atención, dimensión de embedding 384 y ventana de contexto de solo 128 tokens. El vocabulario es el del tokenizador GPT-2 (50.257 tokens) implementado mediante `tiktoken`, con pesos de embedding y de salida compartidos (tied embeddings). El entrenamiento se completó en 20.000 pasos sobre una única GPU de consumo (NVIDIA RTX 5070 Laptop), lo que da una idea del carácter accesible y reproducible del proyecto.

Su relevancia es fundamentalmente didáctica y de investigación: sirve como referencia reproducible para quienes quieran entender el pipeline completo de un LLM (tokenización, preprocesado binario, bucle de entrenamiento con AdamW, evaluación de pérdida y perplejidad, inferencia autoregresiva con muestreo por temperatura y top-k). No compite con modelos de propósito general ni con SLM modernos de mayor escala; su valor está en la transparencia del proceso y en la documentación detallada de decisiones y limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (custom, PyTorch) |
| Parametros totales | 29.995.392 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (solo checkpoint PyTorch en fp32; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | mixed-licensing (license: other) |
| Formato de pesos | checkpoint PyTorch (`best_model_params.pt`); repo de 0,1 GB |

## Arquitectura y entrenamiento

El modelo implementa un transformer decoder-only de estilo GPT con las siguientes piezas: embeddings de token y posicionales aprendidos, atención causal con producto escalar escalado, red feed-forward con activación GELU, layer normalization, conexiones residuales y cabeza lineal de lenguaje con pesos atados a los embeddings de entrada. La configuración concreta es 6 capas, 6 cabezas de atención, dimensión de modelo 384, dimensión feed-forward 1.536, dropout 0,1 y bias activado. El vocabulario de 50.257 tokens corresponde al tokenizador GPT-2 usado a través de `tiktoken` con `encode_ordinary`.

El entrenamiento se realizó desde cero con AdamW (learning rate 1e-4, mínimo 1e-5, weight decay 0,1), batch size 4 con 8 pasos de acumulación de gradiente (batch efectivo 32), 1.000 pasos de warmup, semilla 42 y un total de 20.000 pasos con evaluación cada 500 pasos. El dataset es TinyStories, preprocesado a ficheros binarios `train.bin` y `validation.bin` con almacenamiento `uint16`. Una limitación reconocida por el autor es que el pipeline original no añadía el token EOT (end-of-text) de GPT-2 al final de cada cuento, lo que afecta a la capacidad del modelo para delimitar historias; se prevé corregir en la versión v1.1.0. No se documenta el número total de tokens vistos ni composición adicional del dataset más allá de TinyStories, ni se menciona RLHF, DPO ni ningún tipo de ajuste por preferencias.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada a cuentos infantiles cortos y continuación narrativa sencilla.
- Aprendizaje de patrones lingüísticos básicos: estructura de frase, diálogos simples entre personajes y vocabulario infantil.
- Inferencia configurable con temperatura y top-k, en CPU y CUDA.
- Carga del checkpoint desde Hugging Face Hub mediante el código custom del repositorio.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No tiene modo thinking, visión, audio ni capacidades multimodales.
- Multilingüismo limitado al inglés; no se documenta soporte de otros idiomas.

## Casos de uso

- Docencia y formación en LLM: el modelo sirve para explicar de extremo a extremo cómo se construye, entrena y evalúa un transformer decoder-only, con hiperparámetros y resultados de pérdida documentados y reproducibles.
- Reproducción de experimentos académicos: permite repetir el pipeline con semilla 42 y comparar perplejidad de validación (8,4346) frente a variantes propias, por ejemplo cambiando el preprocesado EOT.
- Estudio del efecto del tokenizador: al usar GPT-2 vía `tiktoken` con vocabulario de 50.257 tokens, es útil para analizar cómo un vocabulario grande afecta a un modelo de solo 30M de parámetros y contexto de 128 tokens.
- Generación de cuentos cortos con fines lúdicos o educativos: dado su entrenamiento en TinyStories, puede producir microrrelatos infantiles simples en inglés, siempre con revisión humana por su baja fiabilidad.
- Base para ablaciones de arquitectura: investigadores pueden modificar número de capas, cabezas o dropout y reentrenar en una GPU de consumo (el autor usó una RTX 5070 Laptop), usando este checkpoint como línea base.
- Análisis de limitaciones de contexto: con solo 128 tokens, es un banco de pruebas ideal para estudiar degradación de coherencia en ventanas cortas y para comparar con modelos de contexto largo.
- Prototipado de pipelines de inferencia custom: el código de generación con temperatura y top-k sirve para integrar y probar servidores de inferencia propios antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor reporta únicamente métricas internas de pérdida y perplejidad calculadas sobre 500 batches de evaluación con semilla 42:

| Metrica | Resultado |
|---|---|
| Pérdida de entrenamiento | 2,1075 |
| Pérdida de validación | 2,1323 |
| Perplejidad de entrenamiento | 8,2277 |
| Perplejidad de validación | 8,4346 |

El propio autor advierte que son estimaciones por muestreo de 500 batches, no cálculos sobre el corpus completo, y que deben tratarse como medidas a nivel de proyecto, no como benchmarks estandarizados.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (30M parámetros ocupan unos 120 MB de pesos; el resto es overhead de activaciones y contexto, mínimo con 128 tokens).
- GPU recomendadas: cualquier GPU CUDA con al menos 2 GB de VRAM es suficiente; el autor entrenó en una NVIDIA RTX 5070 Laptop.
- Cabe holgadamente en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: el repositorio proporciona código custom de inferencia en PyTorch; no se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos en GGUF ni safetensors estándar, la integración con esos ecosistemas requeriría conversión manual.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPDas TinyStories GPT SLM | 29.995.392 | 128 tokens | TinyStories, 20.000 pasos | mixed-licensing | Hugging Face (repo 0,1 GB) |
| Modelos TinyStories de referencia (p. ej. variantes de 1M-33M del paper de Eldan y Li) | ~1M-33M | típicamente 256-512 tokens | TinyStories | variable según release | Hugging Face / repos académicos |
| GPT-2 small | 124M | 1.024 tokens | WebText | MIT (pesos OpenAI) | Hugging Face, ecosistema amplio |
| SmolLM-135M | 135M | 2.048 tokens | FineWeb-Edu y otros | Apache 2.0 | Hugging Face, GGUF, vLLM |

No se dispone de datos de benchmarks comparativos publicados para este modelo, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad. Frente a GPT-2 small y SmolLM-135M, el modelo de SPDas es entre 4 y 4,5 veces más pequeño y con un contexto 8 a 16 veces menor, lo que refleja su orientación experimental y no competitiva.

## Limitaciones y advertencias

- Modelo experimental: el propio autor indica que no es un asistente de propósito general ni está listo para producción.
- Contexto muy corto (128 tokens), lo que limita la coherencia en generaciones largas y descarta casos de uso con documentos extensos.
- Solo inglés y entrenado exclusivamente en TinyStories: el vocabulario y los patrones aprendidos son infantiles y muy restringidos; fuera de ese dominio la calidad será baja.
- Preprocesado sin token EOT: el modelo no aprendió a delimitar el final de una historia, lo que puede producir continuaciones que no cierran y dificulta el control de longitud.
- Riesgo de alucinación y de generar texto incoherente o repetitivo, especialmente con temperaturas altas o prompts fuera de distribución.
- Licencia `mixed-licensing` con `license: other`: no se detallan los términos exactos en la model card, por lo que el uso comercial requiere revisar la licencia real y, en su caso, contactar con el autor; no debe asumirse permiso comercial.
- Sin datos de sesgos: no se documenta ninguna evaluación de sesgos, toxicidad o seguridad, y TinyStories puede contener patrones estereotipados de cuentos infantiles.
- Sin soporte de tooling estándar: al ser un checkpoint PyTorch custom sin safetensors ni GGUF, la integración con servidores de inferencia habituales exige trabajo adicional.
- Métricas de evaluación limitadas a pérdida y perplejidad muestreadas; no hay benchmarks de calidad generativa ni evaluaciones humanas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spdasresearch/spdas-tinystories-gpt-slm
- Perfil del autor en Hugging Face: https://huggingface.co/spdasresearch
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Repositorio del modelo (clonable vía git): https://huggingface.co/spdasresearch/spdas-tinystories-gpt-slm (instrucciones de instalación en la model card)
- Paper de TinyStories (Eldan y Li): no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
