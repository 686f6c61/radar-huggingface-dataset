# patrickamadeus/textcraft_Llama-3.2-3B_SR_bs32_ILSR.187.187

## Resumen

textcraft_Llama-3.2-3B_SR_bs32_ILSR.187.187 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. El modelo forma parte de una línea de experimentación denominada "imagined-experience" que estudia cómo inyectar experiencias de razonamiento (early experience) en modelos pequeños mediante datos de reflexión generados y liberados por el autor. El objetivo declarado es mejorar el rendimiento en TextCraft, un entorno de benchmark orientado a tareas de crafteo y razonamiento multi-paso.

El modelo tiene 3.212.749.824 parámetros (3,2 mil millones) y se distribuye en formato safetensors, con un repositorio de 12,9 GB. La nomenclatura del nombre codifica la configuración exacta del entrenamiento: benchmark textcraft, modelo Llama-3.2-3B, ARM "SR" (self-reflection con filas de experto y filas de reflexión liberadas), batch efectivo de 32 filas y una única etapa de entrenamiento ILSR de 187 pasos sobre 187 programados (una época completa sobre 5.967 filas).

Es relevante ahora porque documenta de forma reproducible un experimento de ajuste fino con datos sintéticos de reflexión sobre un modelo base abierto de Meta, con resultados reportados (éxito 52,4; IL 43,5) y procedencia verificable en un repositorio GitHub. No obstante, se trata de un artefacto de investigación con muy poca tracción (23 descargas, 0 likes) y sin model card orientada a uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, derivado de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento); contexto nativo del base no especificado en la información disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del base Llama-3.2, no declarados en la model card) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.2, inicializado desde meta-llama/Llama-3.2-3B-Instruct y sometido a un ajuste fino completo (no LoRA) con LlamaFactory SFT. La configuración de entrenamiento reportada es: learning rate 5e-6, schedule coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento consta de una única etapa denominada ILSR (187 de 187 pasos, es decir, una época completa) sobre 5.967 filas: 2.992 filas de experto de un solo paso más 2.975 filas de reflexión liberadas, mezcladas y barajadas. Los datos provienen del dataset osunlp/early-experience. El ARM "SR" indica self-reflection: se combinan filas de experto con filas de reflexión generadas por el propio modelo o liberadas por el autor. La model card aclara que TextCraft no aparece en el paper original y que la configuración es propia del autor (decisiones D-81 y D-82 del repositorio). No se documentan innovaciones arquitectónicas adicionales (no hay decodificación especulativa, atención lineal ni mecanismos híbridos): se trata de un ajuste fino estándar sobre la arquitectura Llama existente.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del base Llama-3.2-3B-Instruct y reforzados con datos de reflexión para tareas de crafteo en TextCraft.
- Ejecución de tareas del benchmark TextCraft: el modelo está entrenado específicamente para el entorno de crafteo y razonamiento secuencial que define dicho benchmark.
- Razonamiento con reflexión: el ARM "SR" incorpora filas de auto-reflexión, orientadas a que el modelo verbalice pasos intermedios antes de actuar.
- Capacidades del base Llama-3.2-3B-Instruct: instrucciones generales, resumen, preguntas y respuestas y generación de código básico, en la medida en que el ajuste fino no las haya degradado (no se reporta evaluación de retención).
- Soporte de tool calling / function calling: no disponible de forma explícita en la model card; el base Llama-3.2-Instruct soporta plantillas de herramientas, pero no se verifica en este ajuste.
- Capacidades de agente y multi-step reasoning: parcialmente, vía el entrenamiento en TextCraft, que es un entorno de tareas multi-paso.
- Capacidades multilingües: no declaradas; dependen del base y no se evalúan.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre datos sintéticos de reflexión: el modelo sirve como artefacto reproducible para estudiar si las filas de auto-reflexión mejoran el rendimiento en tareas de razonamiento, comparando con el baseline Llama-3.2-3B-Instruct en el mismo test.
- Reproducción de experimentos de ajuste fino: dado que el nombre codifica batch, pasos y etapas, y que el repositorio GitHub incluye RESULTS.md y DECISIONS.md, es adecuado para replicar el pipeline con LlamaFactory y el dataset osunlp/early-experience.
- Evaluación en entornos de crafteo y planificación: el modelo está entrenado para TextCraft, por lo que se puede usar como referencia en benchmarks de planificación secuencial con recetas y recursos.
- Fine-tuning posterior como punto de partida: al ser un full fine-tune en safetensors, puede servir de inicialización para experimentos que añadan más etapas de reflexión o nuevos benchmarks.
- Estudio de degradación por sobreajuste a tarea: con una sola época sobre 5.967 filas y un modelo de 3B, es un caso útil para medir la pérdida de capacidades generales tras un ajuste fino estrecho.
- Docencia y divulgación: ejemplo compacto (3B, 12,9 GB en safetensors) de cómo se documenta un experimento de alineación con datos de reflexión y convenciones de nombres reproducibles.

## Benchmarks y rendimiento

La model card reporta únicamente dos métricas sobre el mismo test de TextCraft, sin especificar la definición exacta de cada una ni el modelo de comparación:

| Metrica | Valor |
|---|---|
| Success | 52,4 |
| IL | 43,5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. No se dispone de la puntuación del baseline Llama-3.2-3B-Instruct en el mismo test dentro de la información proporcionada, por lo que no es posible calcular la mejora atribuible al ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,5 GB solo para pesos (3,21B × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4,5 GB; en 4 bits, alrededor de 2-3 GB (las cuantizaciones no se publican, habría que generarlas a partir de los safetensors).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) sin cuantizar; en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB) requiere cuantización a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversión a GGUF), Ollama (tras conversión) y transformers con LlamaFactory para evaluación.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_SR (este) | 3,21B | 4.096 (entrenamiento) | llama3.2 | Hugging Face, 23 descargas | Ajuste fino específico para TextCraft con datos de reflexión |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K (nativo del base) | llama3.2 | Hugging Face, ampliamente disponible | Base sin ajuste; capacidades generales e instrucciones |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 (nativo) | Apache 2.0 | Hugging Face | Alternativa abierta de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128K | MIT | Hugging Face | Alternativa de tamaño similar orientada a razonamiento |

La comparación de rendimiento con estas alternativas no está disponible: la model card solo reporta métricas internas de TextCraft y no se han publicado evaluaciones cruzadas.

## Limitaciones y advertencias

- Modelo de investigación con tracción mínima (23 descargas, 0 likes, creado y actualizado el mismo día): no hay evidencia de uso en producción ni validación externa.
- Ajuste fino estrecho sobre un único benchmark (TextCraft) con una sola época: riesgo alto de sobreajuste a la tarea y de degradación de capacidades generales del base, no evaluada.
- Solo se reportan dos métricas (success 52,4; IL 43,5) sin definición, sin baseline comparable y sin intervalos de confianza; no es posible atribuir la mejora al método.
- Riesgo de alucinación: no evaluado; los datos de reflexión sintéticos pueden reforzar razonamientos plausibles pero incorrectos.
- Idiomas soportados no declarados: no se garantiza un comportamiento multilingüe adecuado tras el ajuste.
- Contexto limitado a 4.096 tokens en entrenamiento: aunque el base soporta ventanas mayores, el ajuste puede degradar el rendimiento más allá de esa longitud.
- Restricciones de licencia: se hereda la Llama 3.2 Community License, que impone condiciones de uso comercial, obligaciones de atribución ("Built with Llama") y restricciones de uso aceptable; revisar antes de cualquier despliegue comercial.
- El autor indica que TextCraft no está en el paper original y que la configuración es propia (D-81, D-82): los resultados no están avalados por una publicación revisada por pares.
- No se publican cuantizaciones GGUF ni versiones optimizadas; el despliegue requiere conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_SR_bs32_ILSR.187.187
- Repositorio GitHub del proyecto: https://github.com/patrickamadeus/imagined-experience
- Rama de reproducción del baseline: https://github.com/patrickamadeus/imagined-experience/tree/repro/baseline
- Resultados del proyecto: https://github.com/patrickamadeus/imagined-experience/blob/repro/baseline/report/RESULTS.md
- Decisiones del proyecto: https://github.com/patrickamadeus/imagined-experience/blob/repro/baseline/report/DECISIONS.md
- Convención de nombres y campos de subida: https://github.com/patrickamadeus/imagined-experience/blob/repro/baseline/HF_UPLOAD.md
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
