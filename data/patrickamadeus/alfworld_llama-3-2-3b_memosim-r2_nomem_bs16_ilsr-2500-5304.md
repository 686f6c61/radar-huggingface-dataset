# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.2500.5304

## Resumen

Este modelo es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` orientado a tareas de agente en entornos de texto, concretamente el benchmark ALFWorld (TextWorld, tareas domésticas). Lo publica el usuario patrickamadeus como artefacto de investigación dentro de una metodología propia denominada MemoSim-r2, que combina filas de experto con filas de reflexión generadas sintéticamente. No es un modelo de propósito general, sino un checkpoint experimental pensado para evaluar el efecto de la simulación de memoria y la reflexión en el entrenamiento por imitación.

El checkpoint corresponde al paso 2.500 de un schedule de 5.304 pasos, es decir, un snapshot intermedio (0,94 épocas sobre 42.421 filas) y no el modelo final. Se ha entrenado con LlamaFactory en modo SFT, precisión bf16, learning rate 1e-5 y longitud máxima de 4.096 tokens. Su relevancia es acotada: interesa a quienes investigan agentes basados en LLM, aprendizaje por imitación y generación de datos sintéticos de reflexión, no como modelo de producción general.

El tamaño es de 3.606.752.256 parámetros (3,6B), con arquitectura transformer decoder-only heredada de Llama 3.2. La información disponible no incluye detalles sobre el contexto nativo más allá del usado en entrenamiento (4.096 tokens) ni sobre idiomas distintos del inglés implícito en ALFWorld.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento); contexto nativo de Llama 3.2 no confirmado en la información disponible |
| Tipos de cuantización | no disponible (el repo solo contiene safetensors en bf16/fp32) |
| Idiomas soportados | no disponible (entrenado sobre ALFWorld, en inglés) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: transformer decoder-only con atención causal estándar, ajustado mediante full fine-tune (no LoRA). El entrenamiento usa LlamaFactory SFT con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, bf16, AdamW 8-bit paginado, longitud máxima de 4.096 tokens y semilla 0. Un paso equivale a una actualización del optimizador sobre 16 filas (batch efectivo).

La etapa 1 (ILSR) mezcla y baraja dos conjuntos: 21.335 filas de experto liberadas del dataset `osunlp/early-experience` (`alfworld/expert_sft.jsonl`) y 21.086 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados simulados con MemoSim (r2), filtradas con el modelo base (criterios D-108 y D-128). En total, 42.421 filas, de las que el checkpoint al paso 2.500 representa 0,94 épocas. La innovación metodológica es la simulación de memoria (MemoSim) para producir datos de reflexión contrastados, no un cambio en la arquitectura.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en entornos textuales tipo ALFWorld: interpretación de observaciones, selección de acciones y planificación multi-paso.
- Razonamiento multi-paso con reflexión: el entrenamiento incluye filas de reflexión, por lo que el modelo está expuesto a patrones de auto-corrección.
- Seguimiento de instrucciones en formato conversacional (chat), al partir de una variante Instruct.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Capacidades multilingües: no documentadas; el entrenamiento se limita a ALFWorld en inglés.
- Capacidades especiales (visión, audio, modo thinking explícito): no disponibles.

## Casos de uso

- Investigación en agentes textuales: reproducir o comparar la metodología MemoSim-r2 frente a SFT con solo datos de experto en ALFWorld, usando este checkpoint como punto intermedio de la curva de entrenamiento.
- Evaluación de aprendizaje por imitación con datos sintéticos: medir el efecto de mezclar 21.086 filas de reflexión generadas por un modelo mayor (Qwen3.8-27B-FP8) con filas de experto reales.
- Baseline para ablaciones: al ser un snapshot al 47% del schedule (2.500/5.304), sirve para analizar la evolución del rendimiento a lo largo del entrenamiento.
- Prototipado de políticas de acción en entornos TextWorld: el modelo puede generar secuencias de comandos para tareas domésticas simuladas con una tasa de éxito reportada del 85,9% en el split seen.
- Estudio de currículos de entrenamiento: comparar etapas con y sin reflexión (etiquetas ILSR frente a variantes `nomem`) para aislar la contribución de la memoria simulada.
- Fine-tuning posterior sobre dominios de agente específicos: al ser un full fine-tune de 3,6B en safetensors, puede reciclarse como inicialización para otros entornos textuales con presupuesto de GPU moderado.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| ALFWorld (split seen) | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4, pesos en la actualización 2500/5304 | 85,9 de éxito |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 7,2 GB solo para pesos; con overhead de activaciones y caché KV para 4.096 tokens, aproximadamente 10-12 GB en inferencia.
- VRAM estimada en cuantización 8-bit: unos 4 GB de pesos; en 4-bit, unos 2,5 GB (requiere conversión a GGUF o GPTQ/AWQ, no incluida en el repo).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o L40S para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bf16; en RTX 4070 Ti (12 GB) con cuantización 8-bit o 4-bit.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama tras conversión a GGUF; al ser un modelo de agente, conviene envolverlo en un runtime que gestione el bucle observación-acción.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ALFWorld (seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Llama-3.2-3B + MemoSim-r2, paso 2500) | 3,6B | 4.096 (entrenamiento) | 85,9 | llama3.2 | Hugging Face, 18 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K (nativo) | no disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente ALFWorld de referencia (p. ej. variantes de osunlp/early-experience) | variable | variable | no disponible en la información | variable | variable |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.500 de 5.304), no el modelo final del schedule; el rendimiento puede mejorar o degradarse en pasos posteriores.
- Entrenado exclusivamente para ALFWorld; su comportamiento fuera de entornos de agente textuales no está evaluado y probablemente sea inferior al del modelo base.
- El resultado de 85,9% se ha medido sobre 128 episodios del split seen con semillas concretas; la varianza estadística de una muestra tan pequeña es apreciable y no debe extrapolarse al split unseen.
- Riesgo de alucinación y de generar acciones inválidas fuera de la gramática de acciones del entorno; el bucle del agente debe validar las salidas.
- Idiomas: no se documenta soporte multilingüe; el entrenamiento está en inglés.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); revisar los términos antes de cualquier despliegue en producción.
- Sesgos: no documentados por el autor; hereda los del modelo base y los del corpus ALFWorld.
- Procedencia incompleta: la model card termina en la sección "Provenance" sin contenido, por lo que no hay detalle adicional sobre la procedencia de los datos ni sobre el proceso de filtrado.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.2500.5304
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experto citado: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- ALFWorld (benchmark): https://alfworld.github.io/
