# Thinking-Space/FullData-OPD-Math-Llama-3.2-3B

## Resumen

FullData-OPD-Math-Llama-3.2-3B es un modelo de lenguaje de 3.606.752.256 parámetros obtenido mediante destilación on-policy (OPD) del profesor GT-Llama-3.2-3B-Instruct-MATH sobre el modelo base Llama-3.2-3B-Instruct de Meta. Lo desarrolla el grupo Thinking-Space y está especializado en razonamiento matemático en inglés, con salida de razonamiento paso a paso y respuesta final en formato `\boxed{}`.

El modelo se entrena con el conjunto completo DAPO-Math-17k (aproximadamente 17.000 prompts) durante 300 pasos, con 64 rollouts por paso y una tasa de aprendizaje de 1e-6 (AdamW), usando longitudes máximas de 1.024 tokens de prompt y 7.168 tokens de respuesta. Su relevancia radica en que un estudiante de 3B iguala o supera ligeramente al profesor en los benchmarks publicados (media de 40,94 frente a 40,50), lo que demuestra que la destilación on-policy con datos completos permite transferir capacidades matemáticas de un modelo del mismo tamaño sin aumentar el coste de inferencia.

La arquitectura es la de Llama 3.2 3B Instruct (transformer decoder-only con RoPE, GQA y tokenizer de Llama 3), por lo que hereda su ventana de contexto y su licencia Llama 3.2. El modelo está pensado para investigación y evaluación de técnicas de destilación, no como un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct, con RoPE y GQA) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Llama-3.2-3B-Instruct) |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | Llama 3.2 (llama3.2) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Dataset de entrenamiento | BytedTsinghua-SIA/DAPO-Math-17k |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.606.752.256 parámetros con atención agrupada por consultas (GQA) y codificación posicional rotatoria (RoPE). Sobre esa base se aplica destilación on-policy (OPD) con muestreo de tokens: el estudiante genera sus propias trayectorias y se supervisa token a token contra la distribución del profesor GT-Llama-3.2-3B-Instruct-MATH, en lugar de imitar directamente las secuencias del profesor. El profesor es, a su vez, un ajuste matemático del mismo modelo base de 3B, de modo que la destilación es entre modelos de igual tamaño.

El entrenamiento usa el conjunto completo DAPO-Math-17k (unos 17.000 prompts matemáticos) durante 300 pasos, con 64 rollouts por paso, optimizador AdamW y tasa de aprendizaje 1e-6. Las longitudes máximas son de 1.024 tokens de prompt y 7.168 tokens de respuesta, lo que permite cadenas de razonamiento largas. El checkpoint publicado corresponde al paso 300. No se documentan en la información disponible detalles sobre datos de RLHF/DPO adicionales, composición exacta del dataset ni innovaciones de decodificación (por ejemplo, decodificación especulativa).

## Capacidades

- Generación de texto y razonamiento matemático paso a paso en inglés, con respuesta final en formato `\boxed{}`.
- Resolución de problemas de matemáticas de competición (MATH-500, AMC 2023) y de aritmética y álgebra de nivel escolar y universitario.
- Formato conversacional (chat template de Llama 3) con roles de sistema, usuario y asistente.
- Capacidad de generar cadenas de razonamiento extensas (hasta 7.168 tokens de respuesta en entrenamiento).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de pensamiento explícito con etiquetas think.
- Capacidades multilingües limitadas al inglés según los metadatos del modelo.
- No se documenta soporte de razonamiento general fuera del dominio matemático.

## Casos de uso

- Evaluación de técnicas de destilación on-policy: el modelo sirve como referencia reproducible para comparar OPD con destilación supervisada clásica o con RL, ya que el autor publica el profesor, el dataset y el checkpoint del paso 300.
- Resolución automática de problemas matemáticos de competición: se puede usar en pipelines de generación de soluciones para MATH-500 o AMC con formato de respuesta `\boxed{}`, útil para generar datos sintéticos de entrenamiento o para evaluar sistemas de corrección automática.
- Generación de datos matemáticos anotados: al producir cadenas de razonamiento largas y consistentes, puede emplearse para aumentar datasets de entrenamiento de modelos mayores o para crear pares pregunta-respuesta con traza de razonamiento.
- Tutoría matemática en inglés: integrado en un chat con el template de Llama 3, puede explicar paso a paso la resolución de ecuaciones y problemas de álgebra, aunque con las limitaciones de un modelo de 3B.
- Benchmarking de infraestructura de inferencia: su tamaño de 3,6B y su formato safetensors lo hacen adecuado para medir throughput y latencia en GPUs consumer y para validar despliegues con transformers o TGI.
- Investigación académica sobre transferencia de capacidades entre modelos del mismo tamaño: permite estudiar cuánto conocimiento matemático puede transferirse de un profesor de 3B a un estudiante de 3B sin aumentar parámetros.
- Filtrado y verificación de soluciones matemáticas: puede usarse como generador de soluciones candidatas en un ensemble con verificación simbólica, aprovechando su formato de respuesta estructurado.

## Benchmarks y rendimiento

| Benchmark | Estudiante base (Llama-3.2-3B-Instruct) | FullData-OPD-Math-Llama-3.2-3B | Profesor (GT-Llama-3B-Math) |
|---|---:|---:|---:|
| MATH-500 | 38,90 | 52,18 | 51,90 |
| AMC 2023 | 17,50 | 29,69 | 29,10 |
| Media | 28,20 | 40,94 | 40,50 |

Los datos provienen de la model card del autor. El modelo supera al estudiante base en 13,28 puntos en MATH-500 y en 12,19 puntos en AMC 2023, y supera ligeramente al profesor en ambos benchmarks. No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB de pesos más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits: alrededor de 2,5 GB de pesos (cuantizaciones no publicadas por el autor, pero aplicables con herramientas estándar sobre safetensors).
- GPU recomendadas: A100 40/80 GB, H100 80 GB para producción con lotes grandes; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en fp16 con contexto moderado; RTX 4080/4070 Ti (16 GB) viable en fp16 con contexto corto o en 8 bits.
- Cabe en GPU consumer: sí, en RTX 4090, 3090, 4080 y 4070 Ti en fp16 con gestión de contexto; en GPUs de 8 GB requiere cuantización a 8 o 4 bits.
- Opciones de despliegue: transformers (código de ejemplo en la model card), text-generation-inference (etiqueta `text-generation-inference` en el Hub), endpoints compatibles; también es compatible con llama.cpp, Ollama y vLLM tras conversión a GGUF o carga directa de safetensors, aunque el autor no publica artefactos para esas herramientas.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| FullData-OPD-Math-Llama-3.2-3B | 3,6B | No disponible (heredado de Llama 3.2 3B) | 52,18 | Llama 3.2 | Hugging Face (Thinking-Space) |
| Llama-3.2-3B-Instruct (base) | 3,6B | No disponible en la información | 38,90 | Llama 3.2 | Hugging Face (Meta) |
| GT-Llama-3.2-3B-Instruct-MATH (profesor) | 3,6B | No disponible en la información | 51,90 | Llama 3.2 | Hugging Face (zhang-wei-cheng) |

No se dispone en la información proporcionada de datos comparativos con otros modelos matemáticos de tamaño similar (por ejemplo, Qwen2.5-Math-1.5B/7B o DeepSeek-Math), por lo que la comparativa se limita a los tres modelos documentados por el autor.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste se realiza únicamente sobre DAPO-Math-17k, por lo que el rendimiento fuera del dominio matemático puede degradarse respecto al modelo base.
- Idioma: solo inglés según los metadatos; no se garantiza un buen comportamiento en castellano u otros idiomas.
- Riesgo de alucinación en pasos intermedios de razonamiento: como todo modelo de 3B, puede producir cadenas plausibles pero incorrectas; conviene verificar con herramientas simbólicas.
- Sesgos heredados de Llama 3.2 y de los datos de entrenamiento del modelo base y del profesor, no evaluados en la model card.
- Licencia Llama 3.2: uso comercial permitido bajo los términos de la licencia de Meta, con restricciones de atribución y de uso aceptable; es necesario revisar la licencia completa antes de desplegar en producción.
- Longitud de contexto no documentada explícitamente en la información disponible; el entrenamiento usa 1.024 tokens de prompt y 7.168 de respuesta, lo que sugiere que contextos muy largos pueden no estar bien soportados.
- Modelo de investigación: 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria ni soporte del autor más allá de la model card.
- El checkpoint corresponde al paso 300 de un entrenamiento concreto; no se documentan curvas de entrenamiento ni variabilidad entre ejecuciones.
- No se publican cuantizaciones oficiales; cualquier cuantización es responsabilidad del usuario y puede afectar al rendimiento matemático.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thinking-Space/FullData-OPD-Math-Llama-3.2-3B
- Paper (arXiv): https://arxiv.org/abs/2609.04172
- PDF del paper: https://arxiv.org/pdf/2609.04172
- Página del paper en Hugging Face: https://huggingface.co/papers/2609.04172
- Repositorio GitHub (One-Shot-OPD): https://github.com/Thinking-Space/One-Shot-OPD
- Colección en Hugging Face: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo profesor: https://huggingface.co/zhang-wei-cheng/GT-Llama-3.2-3B-Instruct-MATH
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Anuncio en X/Twitter: https://x.com/HBX_hbx/status/2095716853196747175
