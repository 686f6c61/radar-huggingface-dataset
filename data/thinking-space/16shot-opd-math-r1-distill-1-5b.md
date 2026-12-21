# Thinking-Space/16Shot-OPD-Math-R1-Distill-1.5B

## Resumen

16Shot-OPD-Math-R1-Distill-1.5B es un modelo de lenguaje de 1.777 millones de parametros (aproximadamente 1,78B) especializado en razonamiento matematico, desarrollado por Thinking-Space. Se obtiene mediante destilacion on-policy (OPD) del profesor JustRL-DeepSeek-1.5B sobre el estudiante DeepSeek-R1-Distill-Qwen-1.5B, utilizando unicamente 16 prompts semanticamente diversos extraidos de DAPO-Math-17k (uno por cluster de BGE-M3) durante 300 pasos de entrenamiento.

El modelo parte de la arquitectura Qwen2 (transformer decoder-only) heredada de DeepSeek-R1-Distill-Qwen-1.5B y se publica bajo licencia MIT, lo que facilita su uso comercial y su integracion en pipelines de investigacion. Su relevancia radica en que demuestra que un numero muy reducido de ejemplos representativos (16 prompts) puede recuperar una fraccion sustancial de la brecha entre el estudiante base y el profesor en tareas de matematicas competitivas, con una mejora media de casi 12 puntos en los benchmarks evaluados.

Al estar orientado a matematicas y razonamiento con etiquetas think (heredadas del linaje DeepSeek-R1), resulta adecuado para entornos academicos y de investigacion que necesiten un modelo pequeno, desplegable en GPU de consumo, con buen rendimiento en problemas matematicos de competicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.777.088.000 (aprox. 1,78B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el entrenamiento usa prompts de hasta 1.024 tokens y respuestas de hasta 7.168 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite cuantizacion estandar de transformers/GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2 con 1,78B de parametros, inicializado desde DeepSeek-R1-Distill-Qwen-1.5B. Sobre esa base se aplica destilacion on-policy (sampled-token) desde el profesor JustRL-DeepSeek-1.5B, un modelo de razonamiento matematico afinado con RL. El entrenamiento utiliza 16 prompts representativos de 16 clusters semanticos distintos de DAPO-Math-17k (seleccionados con BGE-M3), exportados en el paso 300 del proceso de generacion de datos.

La configuracion de entrenamiento es de 300 pasos, con 64 rollouts por paso, optimizador AdamW con tasa de aprendizaje 1e-6, y limites de 1.024 tokens para el prompt y 7.168 para la respuesta. La innovacion principal es metodologica: demuestra que la destilacion on-policy con un conjunto minimo de ejemplos diversos (16-shot) puede transferir capacidades de razonamiento del profesor al estudiante sin necesidad de grandes volumenes de datos, tal como se describe en el paper asociado arXiv:2609.04172.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso, con modo de razonamiento implicito mediante etiquetas think heredadas del linaje DeepSeek-R1.
- Resolucion de problemas de matematicas de competicion (MATH-500, AMC, AIME) con formato de respuesta en `\boxed{}`.
- Formato conversacional compatible con `apply_chat_template` de transformers.
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: parcial, orientado a cadenas de razonamiento matematico, no a agentes genericos.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales: modo de razonamiento extendido con hasta 16.384 tokens de generacion recomendados en el ejemplo de uso.

## Casos de uso

- Resolucion automatizada de problemas matematicos de competicion: el modelo puede generar cadenas de razonamiento extensas (hasta 16.384 tokens nuevos) y devolver la respuesta final en `\boxed{}`, lo que lo hace adecuado para evaluaciones tipo MATH-500, AMC o AIME en entornos de investigacion.
- Tutoria matematica interactiva: gracias al formato conversacional y a la ventana de generacion amplia, puede explicar paso a paso la resolucion de ecuaciones y problemas algebraicos en un chatbot educativo en ingles.
- Generacion de datos sinteticos de razonamiento: al estar afinado con destilacion on-policy, puede producir trazas de razonamiento de alta calidad para aumentar datasets de entrenamiento de modelos mayores.
- Evaluacion de metodos de destilacion: sirve como referencia reproducible (16 prompts, 300 pasos) para comparar tecnicas de OPD en entornos academicos con recursos limitados.
- Despliegue en GPU de consumo para prototipos: con 1,78B de parametros y licencia MIT, es viable en tarjetas como RTX 4090 o incluso RTX 3090 en cuantizacion de 8 o 4 bits para pruebas de inferencia local.
- Integracion en pipelines de evaluacion de razonamiento: mediante transformers y text-generation-inference, puede incorporarse a harnesses de benchmark para medir progreso en matematicas sin coste de licencia.
- Fine-tuning posterior en dominios matematicos especificos: al ser un modelo pequeno y permisivo (MIT), es una base adecuada para ajuste en tareas de fisica, estadistica o ingenieria con presupuesto reducido.

## Benchmarks y rendimiento

| Benchmark | Estudiante base (DeepSeek-R1-Distill-Qwen-1.5B) | 16Shot-OPD-Math-R1-Distill-1.5B | Profesor (JustRL-1.5B) |
|---|---:|---:|---:|
| MATH-500 | 83,93 | 89,58 | 91,47 |
| AMC 2023 | 70,31 | 86,88 | 88,43 |
| AIME 2025 | 22,92 | 36,25 | 38,33 |
| Media | 59,05 | 70,90 | 72,74 |

Los datos provienen de la model card del autor. El modelo recupera la mayor parte de la brecha respecto al profesor en MATH-500 (89,58 frente a 91,47) y AMC 2023 (86,88 frente a 88,43), con una mejora menor en AIME 2025 (36,25 frente a 38,33), donde la tarea es mas dificil.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,6 GB solo de pesos, mas overhead de activaciones y KV cache; en la practica se recomiendan 6-8 GB para contexto moderado.
- En cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits: alrededor de 1 GB, aunque la cuantizacion no esta documentada oficialmente en la model card.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A10, L4); para despliegue en servidor, A100 o H100 son sobradas pero innecesarias.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16, y en tarjetas de 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (recomendado en la model card), text-generation-inference (etiqueta `text-generation-inference` presente), y potencialmente llama.cpp u Ollama si se generan pesos GGUF (no disponibles en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | AMC 2023 | AIME 2025 | Licencia |
|---|---:|---|---:|---:|---:|---|
| 16Shot-OPD-Math-R1-Distill-1.5B | 1,78B | No disponible | 89,58 | 86,88 | 36,25 | MIT |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1,78B | No disponible | 83,93 | 70,31 | 22,92 | MIT |
| JustRL-DeepSeek-1.5B (profesor) | 1,78B | No disponible | 91,47 | 88,43 | 38,33 | No disponible |

La comparativa se limita a los tres modelos presentes en la informacion proporcionada (estudiante, modelo final y profesor). No se dispone de datos de otros modelos comparables de la misma categoria en el material consultado.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar entrenado solo en ingles y en datos matematicos, el sesgo linguistico y de dominio es probable.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; en matematicas puede producir cadenas de razonamiento plausibles pero incorrectas, especialmente en problemas de competicion (AIME 2025 solo alcanza 36,25).
- Limitaciones de contexto e idioma: el modelo solo declara soporte de ingles; la longitud de contexto efectiva no esta documentada y el entrenamiento uso prompts de hasta 1.024 tokens, lo que puede limitar el rendimiento con entradas mucho mas largas.
- Restricciones de licencia: licencia MIT, permite uso comercial sin restricciones relevantes, aunque se recomienda citar el paper asociado.
- Caveats para produccion: el modelo esta orientado a investigacion y matematicas; no se documentan capacidades de tool calling ni de agentes, y la cuantizacion no esta validada oficialmente. El ejemplo de uso recomienda `temperature=0.6`, `top_p=0.95` y hasta 16.384 tokens nuevos, lo que implica coste de generacion elevado en tareas de razonamiento.
- El modelo se creo y actualizo en diciembre de 2026 segun los metadatos del Hub; conviene verificar la vigencia de los enlaces y del paper asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thinking-Space/16Shot-OPD-Math-R1-Distill-1.5B
- Paper (arXiv): https://arxiv.org/abs/2609.04172
- Paper en HF: https://huggingface.co/papers/2609.04172
- Repositorio GitHub (One-Shot-OPD): https://github.com/Thinking-Space/One-Shot-OPD
- Coleccion HF (One-Shot-OPD): https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Profesor: https://huggingface.co/hbx/JustRL-DeepSeek-1.5B
- Dataset: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Anuncio en X: https://x.com/HBX_hbx/status/2095716853196747175
