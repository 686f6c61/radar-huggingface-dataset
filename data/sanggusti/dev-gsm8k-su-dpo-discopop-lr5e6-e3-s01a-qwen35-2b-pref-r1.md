# sanggusti/dev-gsm8k-su-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-su-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de investigación publicado en Hugging Face por el usuario `sanggusti`. Se trata de un ajuste fino por DPO (Direct Preference Optimization) sobre una base Qwen 3.5 de aproximadamente 1.880 millones de parámetros (1,88 B), según los pesos en safetensors. El nombre del repositorio codifica el experimento: dataset GSM8K, variante "su" (probablemente *stratified/unbalanced* o similar), DPO con preferencias generadas por un modelo "pref-r1", learning rate 5e-6, 3 épocas y semilla 01a.

El modelo está pensado para generación de texto conversacional y resolución de problemas matemáticos de nivel escolar (GSM8K). La relevancia es acotada: no es un modelo de producción, sino un artefacto de ablation study que permite reproducir o auditar una configuración concreta de DPO sobre una base pequeña. La model card está generada automáticamente y no aporta información sustantiva sobre datos, hiperparámetros o evaluación.

No hay información publicada sobre licencia, idiomas, arquitectura exacta ni resultados de benchmarks. Todo lo que sigue se basa en los metadatos del Hub, el tamaño de los pesos y las convenciones del ecosistema TRL/Qwen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, tag `qwen3_5_text`); detalles internos no disponibles |
| Parámetros totales | 1.881.825.088 (≈1,88 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en el repo; al ser safetensors en bf16/fp16 es cuantizable a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 3,9 GB) |

## Arquitectura y entrenamiento

La arquitectura base es la de Qwen 3.5 en su variante texto (`qwen3_5_text`), un transformer decoder-only con atención causal estándar. No se dispone de detalles sobre número de capas, dimensión oculta, cabezas de atención ni vocabulario; el tag de arquitectura solo confirma la familia. El tamaño de 1,88 B de parámetros y un repo de 3,9 GB son coherentes con pesos en bf16 (≈3,76 GB) más tokenizer y ficheros auxiliares.

El entrenamiento es un DPO (Direct Preference Optimization) sobre la base Qwen 3.5 2B, ejecutado con la librería TRL (tags `trl`, `dpo`). El nombre del checkpoint sugiere: dataset GSM8K, preferencias generadas por un modelo "pref-r1" (probablemente un R1-distill o similar usado como anotador), learning rate 5e-6, 3 épocas y semilla 01a. No hay información sobre el número de pasos, tamaño de batch, beta del DPO, composición exacta del dataset de preferencias ni si hubo SFT previo. Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional en formato chat (tag `conversational`).
- Razonamiento matemático de nivel escolar, presumiblemente orientado a GSM8K por el nombre del checkpoint.
- Alineación por preferencias: el DPO está pensado para favorecer respuestas correctas y bien razonadas frente a alternativas incorrectas.
- No hay evidencia publicada de soporte de tool calling, function calling ni agentes multi-paso.
- No hay evidencia de capacidades multimodales (visión, audio) ni de modo "thinking" explícito.
- Capacidades multilingües: no disponibles; el nombre del experimento sugiere foco en inglés (GSM8K es un dataset en inglés).

## Casos de uso

- Reproducción de experimentos de DPO: sirve para replicar la configuración lr=5e-6, 3 épocas, semilla 01a sobre Qwen 3.5 2B y comparar con otras semillas o learning rates del mismo autor.
- Ablation de anotadores de preferencias: permite estudiar cómo afecta usar un modelo "pref-r1" como generador de pares preferidos frente a otras alternativas.
- Investigación sobre alineación en modelos pequeños: con 1,88 B de parámetros es viable entrenar y evaluar en una sola GPU consumer, lo que facilita estudios controlados.
- Evaluación de razonamiento matemático: útil como baseline DPO en GSM8K para medir la ganancia respecto a la base sin alinear.
- Docencia y formación: ejemplo práctico de pipeline TRL + DPO con nombres de checkpoint autoexplicativos para talleres de fine-tuning.
- Auditoría de artefactos de investigación: al estar publicado en el Hub con tags claros, permite inspeccionar pesos y configuración de un experimento concreto sin necesidad de reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye sección de evaluación con datos y el autor no documenta métricas de GSM8K, MMLU ni similares para este checkpoint.

## Requisitos de hardware

- VRAM estimada en bf16: ≈3,8 GB solo para pesos; con overhead de activaciones y KV cache, entre 5 y 7 GB para contextos moderados.
- VRAM estimada en cuantización 8 bits: ≈2 GB de pesos; en 4 bits (GGUF Q4_K_M): ≈1,2 GB.
- GPU recomendadas: cualquier GPU consumer con ≥8 GB (RTX 3060 Ti, RTX 4060, RTX 4070) para bf16; ≥4 GB para cuantización 4 bits (RTX 3050, GTX 1660 con llama.cpp).
- GPU de datacenter: A100/H100 no son necesarias para inferencia; sí útiles para reentrenar el DPO con batches grandes.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas con ≥6 GB en cuantización.
- Opciones de despliegue: `transformers` + `accelerate`, vLLM, TGI, llama.cpp (tras conversión a GGUF), Ollama (tras conversión), LM Studio.
- Latencia y throughput: no disponibles; para un modelo de 1,88 B en una RTX 4090 en bf16 es razonable esperar decenas de tokens por segundo, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (Qwen 3.5 2B + DPO) | 1,88 B | no disponible | no disponible | Hugging Face, 0 descargas | Artefacto de investigación, sin evaluación publicada |
| Qwen 2.5 1.5B Instruct | 1,54 B | 32k (típico en la familia) | Apache 2.0 | Hugging Face, ampliamente usado | Base oficial con evaluación publicada; contexto y licencia documentados |
| Qwen 2.5 Math 1.5B | 1,54 B | 32k (típico) | Apache 2.0 | Hugging Face | Especializado en matemáticas; referencia natural para GSM8K |
| SmolLM2 1.7B Instruct | 1,7 B | 8k | Apache 2.0 | Hugging Face | Alternativa pequeña con model card completa y benchmarks |

La comparación es aproximada: no hay datos de rendimiento del checkpoint evaluado, por lo que solo se comparan parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Model card autogenerada: no documenta datos de entrenamiento, hiperparámetros, evaluación ni uso previsto; no debe tratarse como fuente fiable de comportamiento.
- Licencia no disponible: no se puede asumir uso comercial; hay que contactar con el autor o tratar el modelo como no licenciado para producción.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validación por la comunidad.
- Riesgo de alucinación y de sobreajuste al formato de GSM8K: el DPO sobre un dataset concreto puede degradar el comportamiento general fuera de ese dominio.
- Idiomas no documentados: probablemente inglés por el dataset, pero no confirmado; no usar en producción multilingüe sin evaluar.
- Contexto no documentado: no se puede planificar aplicaciones de contexto largo sin medir experimentalmente el límite efectivo.
- Sesgos: no evaluados; al derivar de Qwen 3.5 hereda los sesgos de la base, sin que el DPO los mitigue necesariamente.
- Checkpoint de investigación: el nombre codifica hiperparámetros y semilla, lo que sugiere que forma parte de una batería de experimentos y no de un release estable.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-su-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Paper de DPO (referencia del método): https://arxiv.org/abs/2305.18290
- Paper de TRL (librería usada): https://arxiv.org/abs/2404.14763
- Paper citado en los tags (ML Impact calculator): https://arxiv.org/abs/1910.09700
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Repositorio TRL: https://github.com/huggingface/trl
