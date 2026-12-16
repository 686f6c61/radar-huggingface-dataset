# Zesearch/Zevo-Medicine-L3

## Resumen

Zevo-Medicine-L3 es un ajuste fino (finetune) de Qwen/Qwen2.5-7B especializado en dominio médico, desarrollado por Zesearch mediante un proceso que el autor denomina "evolución autónoma de modelos" en nivel de autonomía L3. En este esquema, el sistema Zevo selecciona de forma automática los datos de entrenamiento, el método y los detalles de ejecución, mientras que el modelo base lo especifica el usuario. El resultado es un checkpoint de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) publicado en formato completo de pesos safetensors, con licencia Apache 2.0.

La relevancia de este lanzamiento es doble: por un lado, ofrece un modelo de 7B afinado para tareas médicas con resultados medidos en benchmarks específicos del dominio (MedQA-US, MedMCQA, PubMedQA, MMLU-Med, entre otros); por otro, sirve como caso de estudio reproducible de un pipeline de entrenamiento autónomo, ya que el autor publica el diario de ejecución, el historial de entrenamiento y el identificador de la ejecución. El modelo está orientado a investigación sobre evolución autónoma de modelos y no está pensado como sustituto del juicio clínico profesional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, derivado de Qwen/Qwen2.5-7B) |
| Parámetros totales | 7.615.616.512 (aproximadamente 7,6B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen2.5-7B, no confirmada en la model card) |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (sujeta además a los términos del modelo base) |
| Formato de pesos | safetensors (pesos completos, 15,2 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B, un transformer decoder-only denso de aproximadamente 7,6B parámetros. Sobre esa base se aplicó un ajuste fino cuyo método de etapa seleccionada es GRPO (Group Relative Policy Optimization), una técnica de optimización de política sin modelo crítico que se ha popularizado para el entrenamiento con recompensas verificables en tareas de razonamiento. La iteración seleccionada es la 7, y el checkpoint publicado es el retenido por validación, no necesariamente la última iteración entrenada; los resultados de test se evaluaron de forma independiente y no se usaron para seleccionar el checkpoint.

El autor no detalla en la model card la composición del dataset, el número de tokens de entrenamiento ni los hiperparámetros. Sí indica que los datos, el método y la ejecución fueron elegidos por el sistema Zevo en nivel de autonomía L3, y que el diario de la ejecución (run ID `af94a9cc-8156-42b9-9dd7-9c2498ff289f`) es público. El repositorio contiene pesos de inferencia, tokenizador, ficheros de configuración y metadatos de evaluación; excluye el estado del optimizador y los registros internos de ejecución.

## Capacidades

- Generación de texto en inglés con plantilla de chat conversacional (el repositorio incluye su propio chat template).
- Razonamiento y respuesta a preguntas de dominio médico, evaluado en conjuntos como MedQA-US, MedMCQA, PubMedQA, MMLU-Med, CareQA, MedExQA, MedXpertQA-Text y HEAD-QA-en.
- Ajuste fino con GRPO, lo que sugiere entrenamiento orientado a recompensas verificables en tareas de respuesta médica.
- Soporte de conversación multi-turno mediante `apply_chat_template`.
- Compatibilidad con el ecosistema transformers y con text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Investigación sobre evolución autónoma de modelos: el modelo sirve como artefacto reproducible para estudiar cómo un sistema que elige datos y método (nivel L3) afecta al rendimiento en un dominio concreto, gracias al diario de ejecución público y al historial de entrenamiento.
- Evaluación comparativa de ajustes finos médicos: útil como punto de referencia frente a otros checkpoints de la misma colección (Zevo Medicine) y frente al modelo base Qwen2.5-7B en suites como MedQA-US o PubMedQA.
- Asistente de estudio para estudiantes de medicina: generación de explicaciones y resolución de preguntas de tipo examen (MedQA, MedMCQA, HEAD-QA) con la plantilla de chat incluida, siempre con supervisión humana.
- Preguntas y respuestas sobre literatura biomédica: el rendimiento de 76,00 % en PubMedQA lo hace adecuado para prototipos de sistemas de QA sobre resúmenes de artículos, con verificación posterior de las respuestas.
- Generación de borradores de resúmenes clínicos en entornos de investigación: con 7,6B parámetros cabe en una GPU de consumo cuantizado, lo que permite experimentación local sobre datos sintéticos o anonimizados.
- Base para ajuste adicional (continued pretraining o SFT) en subdominios médicos: al ser un modelo denso de 7B con licencia Apache 2.0 y pesos safetensors estándar, es sencillo de reentrenar con LoRA o QLoRA sobre corpus especializados.
- Componente de pipelines de evaluación automática: integrable vía transformers o TGI para generar respuestas que luego se puntúan con métricas o jueces automáticos en estudios de robustez.

## Benchmarks y rendimiento

Los resultados publicados en la model card son porcentajes; los promedios de suite ponderan por igual cada benchmark dentro de su split. Validación y test usan conjuntos distintos y no son intercambiables.

| Métrica | Valor (%) |
|---|---:|
| Promedio suite de validación | 60,62 |
| Promedio suite de test | 69,46 |
| Baseline inicial en test (comparación del paper) | 58,41 |
| Human Ref. en test (comparación del paper) | 65,19 |

Benchmarks de validación:

| Benchmark | Valor (%) |
|---|---:|
| CareQA | 73,47 |
| MedExQA | 75,43 |
| MedXpertQA-Text | 18,29 |
| HEAD-QA-en | 75,30 |

Benchmarks de test:

| Benchmark | Valor (%) |
|---|---:|
| MedQA-US | 65,91 |
| MedMCQA | 58,90 |
| PubMedQA | 76,00 |
| MMLU-Med | 77,04 |

Notas del autor: el baseline y la referencia humana siguen las tablas del paper; los baselines compartidos del modelo inicial se promedian entre sus evaluaciones de referencia y se excluye el baseline marcado de Medicine L2; L4 usa el baseline de su modelo base seleccionado. "Human Ref." designa un checkpoint de referencia entrenado por humanos, no precisión humana, y las comparaciones pueden implicar modelos base distintos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 15-16 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda una GPU de 24 GB o más para contexto largo.
- Cuantización a 8 bits: en torno a 8-9 GB de VRAM; a 4 bits (si se genera con herramientas externas tipo bitsandbytes o llama.cpp, no publicadas por el autor): en torno a 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para producción; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4080 (16-24 GB) para cuantizado.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 con gestión cuidadosa de contexto, y en GPUs de 12-16 GB si se cuantiza.
- Opciones de despliegue: transformers con `device_map="auto"` (ejemplo oficial), text-generation-inference (etiqueta TGI en el Hub), y potencialmente vLLM u Ollama/llama.cpp previa conversión a los formatos correspondientes (no publicados por el autor).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Medicine-L3 | 7,6B | No disponible | Apache 2.0 | Finetune médico con GRPO sobre Qwen2.5-7B | Hugging Face (Zesearch) |
| Qwen/Qwen2.5-7B (base) | 7,6B | No disponible en esta ficha | Apache 2.0 | Modelo generalista | Hugging Face |
| Otros checkpoints Zevo Medicine (p. ej. L2) | No disponible | No disponible | No disponible | Finetune médico de la misma colección | Colección Zevo Medicine en Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar métricas con modelos médicos de terceros (por ejemplo, Meditron, BioMistral o MedLlama) más allá de las referencias del paper citado (baseline inicial 58,41 % y Human Ref. 65,19 % en test).

## Limitaciones y advertencias

- El propio autor advierte de que el modelo se publica para investigación sobre evolución autónoma de modelos y que las puntuaciones describen la suite evaluada, sin garantizar fiabilidad en entradas arbitrarias.
- No es un sustituto del juicio clínico profesional; cualquier uso en contextos sanitarios requiere supervisión humana y validación regulatoria.
- Riesgo de alucinación y de sesgos: la model card indica explícitamente que las salidas pueden ser incorrectas o sesgadas.
- Cobertura lingüística limitada al inglés; no se declara soporte multilingüe.
- Rendimiento muy bajo en MedXpertQA-Text (18,29 %), lo que sugiere dificultades en preguntas médicas de razonamiento experto.
- Validación y test usan conjuntos distintos; no deben compararse como si fueran intercambiables.
- Licencia Apache 2.0, pero sujeta a los términos y licencia del modelo base Qwen2.5-7B enlazados por el autor.
- El repositorio no incluye estado del optimizador ni registros internos de ejecución, lo que limita la reproducibilidad completa del entrenamiento.
- No se documentan métodos de cuantización oficiales ni formatos alternativos (GGUF, AWQ, GPTQ); cualquier cuantización corre a cargo del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Medicine-L3
- Paper: https://arxiv.org/pdf/2612.22933
- Ejecución pública (journal): https://console.zevoai.dev/runs/af94a9cc-8156-42b9-9dd7-9c2498ff289f?from=public
- Colección Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Colección Zevo Medicine: https://huggingface.co/collections/Zesearch/zevo-medicine-6b14a9ed8661322c18331034
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
