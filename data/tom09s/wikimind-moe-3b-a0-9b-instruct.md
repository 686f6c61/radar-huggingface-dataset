# Tom09S/wikimind-moe-3B-A0.9B-instruct

## Resumen

wikimind-moe-3B-A0.9B-instruct es un modelo de conversación en francés de tipo Mixture-of-Experts desarrollado por Tom09S. Parte de wikimind-moe-3B-A0.9B, un modelo obtenido mediante upcycling de Qwen3-0.6B-Base, al que se le añadieron expertos hasta alcanzar aproximadamente 3 mil millones de parámetros totales, de los cuales unos 0,9 mil millones se activan por token (10 expertos por capa, top-2). Esta versión es el resultado de un fine-tuning supervisado (SFT) con LoRA sobre el modelo base.

El objetivo del SFT es enseñar al modelo a responder preguntas, detenerse en el momento adecuado y contestar en el idioma del usuario, no añadir conocimiento nuevo. El autor advierte explícitamente de que el modelo sigue siendo pequeño, se equivoca e inventa. Está pensado como un modelo conversacional ligero para francés, con algo de inglés, bajo licencia Apache-2.0.

Su relevancia radica en su tamaño reducido (3B totales, 0,9B activos) y su entrenamiento en hardware modesto (una Tesla T4 de Kaggle durante 8 horas), lo que lo convierte en un candidato para despliegues con recursos limitados y para experimentación con arquitecturas MoE de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3MoeForCausalLM (Mixture-of-Experts, 10 expertos por capa, top-2) |
| Parametros totales | 2.974.507.008 (~3B) |
| Parametros activos | ~0,9B por token |
| Longitud de contexto | no disponible (ejemplos de entrenamiento de 1024 tokens máximo) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q4_K_M, Q3_K_M, Q2_K (GGUF) |
| Idiomas soportados | francés (prioritario), inglés (limitado) |
| Licencia | Apache-2.0 (pesos); licencias de los datasets a verificar por separado |
| Formato de pesos | safetensors (transformers), GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE basado en la arquitectura Qwen3MoeForCausalLM, con 10 expertos por capa y enrutamiento top-2. Proviene del upcycling de Qwen3-0.6B-Base, transformado en MoE y posteriormente sometido a SFT. El fine-tuning se realizó con LoRA sobre la atención (rango 32, alpha 64), LoRA sobre los 10 expertos (rango 16, alpha 32) y un router entrenable (lr 3e-5). Se entrenaron 64,5 millones de parámetros (9,2 M de atención, 55 M de expertos, 0,3 M del router) durante 996 pasos, con 34,4 millones de tokens vistos (0,64 épocas), learning rate máximo de 2e-4 con decaimiento coseno hasta 1e-5 y precisión float16 con GradScaler. La pérdida se calculó únicamente sobre las respuestas del asistente y las LoRA se fusionaron en los pesos finales.

Los datos de entrenamiento consisten en 165.169 ejemplos de 1024 tokens o menos (53,8 millones de tokens, de los cuales 37,8 millones son supervisados), procedentes de angeluriot/french_instruct (110.000), vonewman/french-instruction-dataset (30.000), AIffl/Alpaca_french_mixtral (20.000), AIffl/ultrafrench (631, repetidos 2 veces), CohereLabs/aya_dataset en francés (964, repetidos 2 veces) y HuggingFaceTB/smoltalk (14.000). No hubo RLHF ni DPO, ni evaluación de seguridad. El formato de conversación usa el token `<|endoftext|>` como terminador y un prompt de sistema por defecto en la mitad de los ejemplos: "Tu es Wikimind, un assistant IA francophone...".

## Capacidades

- Generación de texto conversacional en francés, con soporte limitado de inglés.
- Respuesta a instrucciones y preguntas de cultura general, matemáticas básicas, lógica y explicaciones.
- Generación de código a nivel básico (incluido en el diagnóstico de entrenamiento).
- Conversaciones multi-turno mediante `apply_chat_template`.
- Capacidad de seguir instrucciones y detenerse con el token de fin de secuencia.
- No dispone de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (thinking mode).
- Capacidades multilingües muy limitadas: francés prioritario, inglés parcial.

## Casos de uso

- Asistente conversacional ligero en francés: el modelo puede gestionar diálogos multi-turno con un formato de chat integrado en el tokenizer, adecuado para prototipos y aplicaciones de bajo coste.
- Despliegue en hardware de consumo: con cuantización Q4_K_M (1,9 GB) puede ejecutarse en GPUs consumer modestas o incluso en CPU mediante llama.cpp, lo que lo hace útil para demos locales.
- Experimentación con arquitecturas MoE: sirve como banco de pruebas para estudiar enrutamiento top-2, upcycling y fine-tuning con LoRA en modelos pequeños.
- Generación de texto en francés para tareas de redacción sencilla: resúmenes, respuestas breves y explicaciones, gracias a su entrenamiento en datasets instruct en francés.
- Educación y prototipado: útil para construir tutores o asistentes de práctica en francés con requisitos de cómputo mínimos.
- Investigación sobre SFT de bajo presupuesto: el modelo documenta un entrenamiento completo en una T4 durante 8 horas, replicable para estudiar técnicas de ajuste eficiente.
- Filtrado o preprocesado de texto en francés: tareas de clasificación simple o generación de etiquetas en pipelines donde el coste por token es crítico.

## Benchmarks y rendimiento

El autor solo reporta un diagnóstico interno de 10 prompts (cultura, matemáticas, lógica, instrucción, código, explicación, multi-turno, inglés y redacción) en decodificación glotona, que sirve como control de sentido, no como clasificación. La información disponible está truncada: se indica "7 /" en la columna "antes SFT" sin el resultado completo ni el valor tras el SFT. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: F16 ~6 GB; Q8_0 ~3,3 GB; Q6_K ~2,5 GB; Q4_K_M ~1,9 GB; Q3_K_M ~1,5 GB; Q2_K ~1,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones Q4; una Tesla T4 fue suficiente para el entrenamiento, por lo que la inferencia cabe en GPUs consumer como GTX 1650, RTX 3050, RTX 4060 o superiores.
- Cabe en GPU consumer: sí, especialmente con Q4_K_M o inferiores; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: transformers (safetensors), llama.cpp (GGUF), y potencialmente cualquier runtime compatible con GGUF; no se mencionan vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| wikimind-moe-3B-A0.9B-instruct | ~3B | ~0,9B | no disponible | fr, en | Apache-2.0 | safetensors, GGUF |
| Qwen3-0.6B-Base (modelo de partida) | 0,6B | 0,6B (denso) | no disponible | multilingüe | Apache-2.0 | safetensors |
| Modelos densos de ~3B (p. ej. Qwen2.5-3B) | ~3B | ~3B | no disponible | multilingüe | Apache-2.0 | safetensors, GGUF |

La comparación con alternativas densas de tamaño similar es relevante porque el MoE activa solo ~0,9B por token, lo que reduce el coste de inferencia frente a un denso de 3B, a costa de una calidad inferior por el menor entrenamiento (0,64 épocas) y el enfoque casi exclusivo en francés. No se dispone de datos de rendimiento comparativos publicados.

## Limitaciones y advertencias

- El autor advierte de que el modelo se equivoca e inventa; no añade conocimiento nuevo respecto al modelo base.
- Sesgos conocidos: no documentados, pero los datasets de entrenamiento son traducciones o salidas de otros modelos, lo que puede introducir sesgos y errores de traducción.
- Riesgo de alucinación elevado por su tamaño reducido y entrenamiento limitado (0,64 épocas).
- Contexto limitado: los ejemplos de entrenamiento son de 1024 tokens máximo; no se especifica la longitud de contexto real soportada.
- Idiomas: francés prioritario, inglés limitado; no se garantiza un rendimiento adecuado en otros idiomas.
- Sin alineación (no RLHF, no DPO) ni evaluación de seguridad; no recomendado para producción sin filtros adicionales.
- Licencia Apache-2.0 para los pesos, pero las licencias de los datasets deben verificarse antes de un uso comercial (algunos son traducciones o salidas de otros modelos).
- Calidad degradada por debajo de Q4 en cuantización GGUF; Q2_K es solo para pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tom09S/wikimind-moe-3B-A0.9B-instruct
- Modelo base: https://huggingface.co/Tom09S/wikimind-moe-3B-A0.9B
- Versiones GGUF: https://huggingface.co/Tom09S/wikimind-moe-3B-A0.9B-instruct-GGUF
- Qwen3-0.6B-Base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Dataset angeluriot/french_instruct: https://huggingface.co/datasets/angeluriot/french_instruct
- Dataset vonewman/french-instruction-dataset: https://huggingface.co/datasets/vonewman/french-instruction-dataset
- Dataset AIffl/Alpaca_french_mixtral: https://huggingface.co/datasets/AIffl/Alpaca_french_mixtral
- Dataset AIffl/ultrafrench: https://huggingface.co/datasets/AIffl/ultrafrench
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset HuggingFaceTB/smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
