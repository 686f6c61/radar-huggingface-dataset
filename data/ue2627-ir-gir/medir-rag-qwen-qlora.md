# ue2627-ir-gir/medir-rag-qwen-qlora

## Resumen

MedIR-RAG Qwen2.5-3B QLoRA es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen2.5-3B-Instruct para responder preguntas biomédicas en un pipeline de generación aumentada por recuperación (RAG). Lo publica el usuario ue2627-ir-gir en Hugging Face y se distribuye exclusivamente como adaptador PEFT, sin incluir los pesos del modelo base.

El adaptador se ha entrenado con QLoRA (cuantización 4-bit NF4 con doble cuantización y adaptadores de rango 16) sobre 5.156 ejemplos de entrenamiento y 573 de validación, con una longitud máxima de secuencia de 1.024 tokens. Su propósito es servir como banco de pruebas académico para evaluar el impacto de la adaptación LoRA en tareas de question answering biomédico con contexto recuperado (PubMed, BioASQ).

Su relevancia es metodológica más que práctica: la evaluación con RAGAS sobre 279 preguntas de BioASQ no muestra mejoras estadísticamente significativas tras la corrección de Holm, pero sí documenta una reducción del 64,29 % en VRAM pico de inferencia respecto a FP16 a costa de un aumento del 105,37 % en latencia media. Es un recurso útil para investigadores que diseñan experimentos comparativos de cuantización y PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptadores LoRA (PEFT) |
| Parametros totales | 3.085.938.688 en el modelo base (aproximadamente 3,09 mil millones) |
| Parametros activos | No es MoE; parámetros entrenables del adaptador: 7.372.800 (0,2383 % del total) |
| Longitud de contexto | Máxima durante entrenamiento: 1.024 tokens (la del modelo base Qwen2.5-3B-Instruct es de 32.768 tokens, aunque no se especifica en la documentación del adaptador) |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantización (bitsandbytes); el adaptador se puede cargar sobre base FP16, BF16 o cuantizada |
| Idiomas soportados | Inglés (etiqueta `language: en`); hereda las capacidades multilingües del base, no declaradas en la ficha |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT): `adapter_model.safetensors` y `adapter_config.json`; no se distribuyen pesos del modelo base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only autorregresivo de 3,09 mil millones de parámetros. La adaptación emplea LoRA con rango 16, alpha 32 y dropout 0,05, entrenado bajo QLoRA con cuantización 4-bit NF4 del modelo base y doble cuantización habilitada mediante bitsandbytes. No se realizó ajuste completo del modelo base.

La configuración de entrenamiento incluye una tasa de aprendizaje de 2e-4, 1 época, batch size 2 con 8 pasos de acumulación (batch efectivo 16) y longitud máxima de secuencia de 1.024 tokens. El conjunto de entrenamiento consta de 5.156 ejemplos y el de validación de 573, con 7.372.800 parámetros entrenables (0,2383 % del total). Al finalizar el entrenamiento se registró una pérdida de validación de 1,1609 y una exactitud por token de 0,7407. No se documenta el número de tokens totales vistos ni la composición detallada del dataset más allá de la referencia a BioASQ, PubMed y documentos recuperados.

## Capacidades

- Generación de texto en inglés orientada a question answering biomédico con documentos recuperados como contexto.
- Razonamiento sobre contexto documental: el adaptador está afinado para responder usando los fragmentos recuperados (hasta cinco documentos por pregunta en la evaluación).
- Soporte de tool calling y function calling: no documentado en la model card (heredado del base pero no validado tras la adaptación).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: la ficha declara únicamente inglés; el comportamiento en otros idiomas no está documentado.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles. Es un modelo exclusivamente de texto.

## Casos de uso

- Investigación en RAG biomédico: el adaptador sirve para comparar configuraciones de cuantización (FP16 frente a NF4) y adaptación (base frente a QLoRA) sobre el mismo pipeline de recuperación, con métricas RAGAS reproducibles.
- Evaluación de BioASQ en laboratorio: permite benchmarking de question answering biomédico sobre las 279 preguntas de la evaluación publicada, con y sin adaptador, para estudiar el efecto del fine-tuning.
- Desarrollo de prototipos de asistentes de literatura: integrar el adaptador en un sistema que recupere artículos de PubMed y genere respuestas citables, útil para validar el pipeline antes de invertir en modelos mayores.
- Estudio de eficiencia de memoria: su perfil de 2,0948 GiB de VRAM pico en NF4 frente a 5,8669 GiB en FP16 lo convierte en un caso práctico para medir compromisos memoria-latencia en GPUs de gama media.
- Docencia y formación en PEFT: es un ejemplo reproducible y ligero (7,37 M de parámetros entrenables) para enseñar QLoRA, bitsandbytes y evaluación con RAGAS.
- Banco de pruebas de inferencia con llama.cpp/vLLM: al ser un adaptador PEFT sobre un modelo de 3B con formato GGUF disponible para el base, sirve para validar despliegues con carga de adaptadores.

## Benchmarks y rendimiento

Evaluación RAGAS sobre 279 preguntas de BioASQ con cinco documentos recuperados por pregunta, ambos en cuantización 4-bit NF4:

| Metrica | Base NF4 | QLoRA NF4 |
|---|---:|---:|
| Faithfulness | 0,8120 | 0,7829 |
| Answer Relevance | 0,8180 | 0,8502 |
| Context Precision | 0,8030 | 0,7899 |

Ablación computacional:

| Metrica | Base FP16 | QLoRA NF4 |
|---|---:|---:|
| VRAM pico de inferencia (GiB) | 5,8669 | 2,0948 |
| Latencia media de inferencia (ms) | 3525,31 | 7239,79 |
| Parámetros entrenables potenciales | 3.085.938.688 | 7.372.800 |

Resultados de validación del entrenamiento: pérdida 1,1609 y exactitud por token 0,7407.

Según la model card, los resultados no muestran una mejora estadísticamente significativa en las métricas RAGAS tras la corrección de Holm. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la información disponible.

## Requisitos de hardware

- VRAM pico de inferencia medida en la ablación: 5,8669 GiB en base FP16 y 2,0948 GiB en QLoRA NF4 (con adaptador).
- Cabe en GPU de consumo: modelos de 3B en 4-bit ocupan del orden de 2-3 GiB de pesos, por lo que es viable en tarjetas con 6-8 GiB (RTX 3060, RTX 4060, RTX 2070) y holgadamente en RTX 4090 o superiores.
- GPU profesionales: A100, H100 y L40S soportan carga con holgura; para entrenamiento del adaptador LoRA un único A100 de 40 GB o una RTX 3090 de 24 GB son suficientes para secuencias de 1.024 tokens y batch efectivo 16.
- Latencia registrada: 3525,31 ms media por respuesta en base FP16 y 7239,79 ms en QLoRA NF4 durante la evaluación (no se especifica el hardware exacto).
- Opciones de despliegue: vLLM o TGI con carga de adaptadores PEFT/LoRA; llama.cpp y Ollama mediante conversión del adaptador a GGUF o fusión previa de pesos; transformers con peft y bitsandbytes.
- No se documentan cifras de throughput (tokens por segundo) en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedIR-RAG Qwen2.5-3B QLoRA (este) | 3,09 mil millones (7,37 M entrenables) | 1.024 tokens en entrenamiento | Adaptador LoRA para RAG biomédico | No disponible | Hugging Face, adaptador PEFT |
| Qwen/Qwen2.5-3B-Instruct | 3,09 mil millones | 32.768 tokens (según ficha del base) | Instrucción generalista | Qwen Research/ Apache 2.0 según variante; no verificado aquí | Hugging Face |
| MedIR (modelos de recuperación biomédica) | Variable | No disponible | Recuperación densa, no generación | No disponible | No disponible |
| BioMistral-7B | 7 mil millones | No disponible en esta ficha | LLM biomédico generalista | No disponible | No disponible |

Datos de benchmarks comparativos directos entre estos modelos y el adaptador no están publicados en la información disponible; la comparación se limita a especificaciones estructurales.

## Limitaciones y advertencias

- No se ha demostrado mejora estadísticamente significativa en las métricas RAGAS tras la corrección de Holm; el adaptador debe tratarse como resultado experimental, no como mejora garantizada sobre el base.
- El adaptador no incluye los pesos del modelo base: es necesario descargar Qwen/Qwen2.5-3B-Instruct por separado y la licencia conjunta dependerá de la del base y de la del adaptador (esta última no disponible).
- Licencia no disponible; antes de uso comercial hay que confirmar términos con el autor y con la licencia del modelo base.
- Entrenado solo en inglés y en el dominio biomédico de BioASQ/PubMed; fuera de ese dominio el comportamiento no está caracterizado.
- Longitud máxima de secuencia durante el entrenamiento: 1.024 tokens. Excederla en producción puede degradar la calidad aunque el base soporte contextos mucho mayores.
- Riesgo de alucinación inherente a modelos de 3B; no apto para decisiones clínicas ni consejo médico, según la propia model card.
- El aumento de latencia del 105,37 % en NF4 frente a FP16 es un compromiso relevante para aplicaciones interactivas.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de 0,0 GB (adaptador pequeño); se trata de un recurso muy reciente (creado el 26 de diciembre de 2026) sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ue2627-ir-gir/medir-rag-qwen-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de evaluación: https://huggingface.co/datasets/ue2627-ir-gir/medir-rag-m3-eval
- Resultados experimentales: https://huggingface.co/datasets/ue2627-ir-gir/medir-rag-m3-results
