# VillanovaAI/Villanova2-15B-A3B-Base

## Resumen

Villanova2-15B-A3B-Base es un modelo fundacional de tipo mixture-of-experts (MoE) disperso, desarrollado por VillanovaAI y entrenado desde cero sobre corpus en inglés, italiano, alemán, español y francés. Utiliza el backbone híbrido Qwen3-Next, con 15.496 millones de parámetros totales y 3.936 millones activos por token, lo que permite un coste de inferencia cercano a un modelo de 4B pese a la capacidad representacional de uno de 15,5B.

El modelo cubre una ventana de contexto de 131.072 tokens y se distribuye como base model (no instruction-tuned), pensado como punto de partida para fine-tuning, alineación y adaptación de dominio. Su relevancia actual radica en la combinación de escala, contexto largo y apertura (pesos Apache 2.0 y datos de entrenamiento documentados fuente a fuente), junto con un enfoque explícito de soberanía tecnológica europea en el entrenamiento multilingüe.

La familia incluye variantes instruction-tuned y visión-lenguaje, así como un modelo dense de 2,4B con el mismo curriculum de pre-entrenamiento de 4,7T tokens, mismo tokenizer y misma receta de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso decoder con backbone híbrido Qwen3-Next |
| Parametros totales | 15.496.409.024 (15,496B) |
| Parametros activos | 3.935.858.624 (3,936B); sin embeddings: 14,827B totales / 3,266B activos |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés, italiano, alemán, español, francés (soporte parcial fuera de estos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

Datos adicionales: vocabulario de 131.072 tokens (BPE), 130.816 filas de embedding con input/output sin atar (untied). Tamaño del repositorio: 31,0 GB.

## Arquitectura y entrenamiento

La arquitectura es un decoder MoE disperso construido sobre el backbone híbrido Qwen3-Next, con 15.496B parámetros totales de los cuales 3,936B se activan por token (14,827B totales y 3,266B activos sin contar embeddings). Emplea un tokenizador BPE de 131.072 tokens con embeddings de entrada y salida sin atar.

El pre-entrenamiento cubre 4,7 billones de tokens sobre un curriculum compartido con el resto de la familia Villanova2. Las fuentes documentadas incluyen FineWeb-Edu, FineWeb-2, FinePDFs, FinePDFs-Edu, FineWiki, FineMath, Stack-Edu, Nemotron-CC-Math-v1, Nemotron-CC-v2, DCLM-Baseline-1.0, FineWeb2-HQ, Common Pile (comma v0.1), Dolmino Mix 1124 y un conjunto propio de evaluación de 39 benchmarks. No se indica en la información disponible si hubo RLHF o DPO (al tratarse de un base model, no procede alineación por preferencias).

## Capacidades

- Generación de texto y continuación de documentos en inglés, italiano, alemán, español y francés.
- Aprendizaje few-shot mediante prompts con ejemplos y prefixes; el modelo está diseñado para continuar texto, no para responder instrucciones directamente.
- Ventana de contexto de 131.072 tokens, adecuada para documentos largos y tareas de recuperación.
- Capacidad de razonamiento básico y matemáticas: el conjunto de entrenamiento incluye FineMath, Nemotron-CC-Math-v1 y Dolmino Mix, aunque el modelo no está optimizado para aritmética fiable ni matemáticas de varios pasos.
- Capacidades multilingües parciales más allá de los cinco idiomas principales.
- No soporta tool calling ni function calling de forma nativa (es un modelo base sin alineación).
- No incluye modo thinking ni capacidades de visión; las variantes VL existen como modelos separados.
- Soporte de decodificación especulativa y attention lineal dependen del backbone Qwen3-Next, según la información técnica disponible.

## Casos de uso

- Continuación de pre-entrenamiento y adaptación de dominio: el modelo sirve como base para seguir entrenando con corpus especializados (legal, sanitario, científico) manteniendo el conocimiento multilingüe adquirido en los 4,7T tokens.
- Fine-tuning supervisado (SFT) para asistentes de chat o modelos de tarea: se puede aplicar SFT y ajuste por preferencias sobre la variante base para construir asistentes en los cinco idiomas soportados.
- Generación de texto few-shot en producción: adecuado para tareas de completado de plantillas, redacción asistida y generación de contenido en EN/IT/DE/ES/FR con prompts de ejemplos.
- Procesamiento de documentos largos: la ventana de 131k tokens permite tareas de resumen, extracción y preguntas sobre documentos extensos sin troceado agresivo.
- Investigación en modelos multilingües pequeños y de contexto largo: útil para estudiar eficiencia MoE, routing y comportamiento en contexto extendido con datos abiertos.
- Evaluación comparativa y reproducibilidad: al ser open weight y data, permite reproducir experimentos de escalado y comparar recetas de entrenamiento.
- Despliegue con decodificación especulativa: el backbone Qwen3-Next soporta esta técnica, lo que reduce la latencia en despliegues con GPU.

## Benchmarks y rendimiento

| Benchmark | Villanova-2B-Base-2603 (dense, 2,4B) | Villanova2-15B-A3B-Base |
|---|---:|---:|
| Media de 39 benchmarks (5-shot) | 52,28 | 73,21 |
| RULER @ 4k | 73,3 | 92,1 |
| RULER @ 16k | 52,8 | 86,6 |
| RULER @ 32k | 47,0 | 79,6 |

Los resultados del modelo de 2603 pueden diferir por proceder de una suite más pequeña (18 tareas) no directamente comparable; no se dispone de la evaluación re-evaluada en la suite de 39 tareas en la información proporcionada. No se publican resultados desglosados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 15.496B parámetros totales ocupan aproximadamente 31 GB de pesos, por lo que se necesita un mínimo de 32 GB de VRAM (más overhead de KV cache). En cuantizaciones de 4 bits (int4) se estima por debajo de 10 GB, aunque el modelo recomienda dtype bfloat16 en los ejemplos oficiales.
- GPU recomendadas: A100 40/80 GB, H100 (80 GB), L40S (48 GB) para el modelo completo en bf16. RTX 4090 (24 GB) no puede cargar el modelo completo en bf16; sería necesario cuantizar o usar offloading.
- Cabe en consumer GPU: solo con cuantización agresiva o mediante CPU/offloading; la documentación no confirma soporte de cuantización en esta ficha.
- Opciones de despliegue: transformers (librería oficial), con soporte de device_map="auto". Otras herramientas como vLLM, llama.cpp, Ollama o TGI no están confirmadas en la información disponible para esta arquitectura híbrida Qwen3-Next.
- Latencia y throughput estimados: no disponibles. Los parámetros activos de 3,936B sugieren un coste computacional por token cercano a un modelo de 4B, lo que reduce la latencia frente a un dense de 15B en hardware equivalente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas |
|---|---|---|---|---|
| Villanova2-15B-A3B-Base | 15,496B totales / 3,936B activos (MoE) | 131.072 | Apache 2.0 | EN, IT, DE, ES, FR |
| Villanova2-2B-Base | 2,4B dense | 32.768 | Apache 2.0 | EN, IT, DE, ES, FR |
| Villanova2-15B-A3B | 15,496B / 3,936B activos (instruction-tuned) | 131.072 | Apache 2.0 | EN, IT, DE, ES, FR |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría (MoE abiertos multilingües de ~15B) con resultados de benchmarks directamente revalidables. La comparativa principal es dentro de la propia familia Villanova2. El modelo de 2603 obtuvo 52,28 en la media de 39 benchmarks y RULER@4k de 73,3, frente a 73,21 y 92,1 del modelo actual.

## Limitaciones y advertencias

- Es un modelo base, no instruction-tuned: no debe desplegarse directamente como asistente conversacional; requiere SFT o prompt engineering de continuación.
- Riesgo de alucinación inherente a modelos de lenguaje sin alineación por preferencias y sin filtros de seguridad.
- No es fiable para aritmética o matemáticas de varios pasos, según la propia model card.
- Soporte fuera de los cinco idiomas principales no garantizado en calidad.
- Sesgos conocidos: no disponible; los datos de entrenamiento provienen de corpus web filtrados que tienden a infrarrepresentar contenidos de baja presencia digital.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones estándar (atribución, inclusión de la licencia). No obstante, los datos de entrenamiento están sujetos a sus propios términos individuales.
- En producción se recomienda validar el comportamiento con cuantización y verificar el soporte de la arquitectura híbrida Qwen3-Next en el framework de despliegue elegido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VillanovaAI/Villanova2-15B-A3B-Base
- Informe técnico (arXiv): https://arxiv.org/abs/2612.35911
- Variante instruction-tuned: https://huggingface.co/VillanovaAI/Villanova2-15B-A3B
- Variante visión-lenguaje: https://huggingface.co/VillanovaAI/Villanova2-15B-A3B-VL
- Variante dense 2B base: https://huggingface.co/VillanovaAI/Villanova2-2B-Base
- Variante dense 2B instruction-tuned: https://huggingface.co/VillanovaAI/Villanova2-2B
- Variante dense 2B visión-lenguaje: https://huggingface.co/VillanovaAI/Villanova2-2B-VL
- Logo y recursos: https://huggingface.co/spaces/VillanovaAI/README/resolve/main/Logo_VILLANOVA_colore.svg
