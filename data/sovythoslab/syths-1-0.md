# sovythoslab/SYTHS-1.0

## Resumen

SYTHS-1.0 es un modelo de lenguaje de aproximadamente 2.213 millones de parámetros (2,2B) desarrollado por sovythoslab (proyecto Sovythos, atribuido a Mahmoud Yasser). Se trata de un ajuste fino supervisado mediante LoRA sobre el modelo base Qwen/Qwen3.5-2B, con los pesos LoRA fusionados en los pesos base y publicados como safetensors completos. El objetivo es dotar a un modelo pequeño de capacidad conversacional en árabe egipcio e inglés, un idioma y dialecto escasamente cubiertos por los modelos abiertos de gran tamaño.

El modelo hereda la arquitectura híbrida de Qwen3.5-2B (Gated DeltaNet combinado con Gated Attention) y su torre de visión, aunque el ajuste fino solo modificó las capas del modelo de lenguaje; los pesos de visión se copiaron sin cambios y no se entrenaron ni evaluaron. La ventana de contexto nativa es de 262.144 tokens, si bien el ajuste se realizó únicamente con conversaciones cortas y el comportamiento en contexto largo no se ha probado tras el fine-tuning.

Su relevancia actual radica en ser una muestra de especialización lingüística de bajo coste sobre un modelo compacto con licencia Apache-2.0, lo que permite desplegarlo en hardware de consumo. El autor lo marca explícitamente como versión preview, validada solo con un benchmark de muestra pequeña y pruebas internas informales, por lo que no debe emplearse en decisiones importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con encoder de visión (`Qwen3_5ForConditionalGeneration`), híbrida Gated DeltaNet + Gated Attention |
| Parametros totales | 2.213.241.664 (~2,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos (heredados del base; no probados tras el fine-tuning) |
| Tipos de cuantizacion | no disponible en la información proporcionada (pesos publicados en bf16 safetensors) |
| Idiomas soportados | Árabe (egipcio) e inglés entrenados; el base declara 201 idiomas y dialectos |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (sharded, bf16) |

## Arquitectura y entrenamiento

SYTHS-1.0 no modifica la arquitectura del base. Qwen3.5-2B emplea un diseño híbrido de 24 capas con dimensión oculta 2048, organizado en 6 bloques de la forma 3 × (Gated DeltaNet → FFN) seguido de 1 × (Gated Attention → FFN). La atención con compuertas usa 8 cabezas de consulta y 2 de clave-valor, con dimensión de cabeza 256 y RoPE de 64. Gated DeltaNet usa 16 cabezas para V y 16 para QK con dimensión 128. La FFN tiene tamaño intermedio 6144 y el vocabulario es de 248.320 entradas con embeddings atados a la capa de salida.

El entrenamiento consistió en un SFT con LoRA (herramientas Unsloth / TRL) con la pérdida calculada solo sobre las respuestas del asistente. Los datos son conversaciones escritas a mano en árabe egipcio e inglés, incluyendo casos de tool calling y de system prompt; no se usaron datasets raspados ni de terceros, y el conjunto de entrenamiento no está publicado. El modo thinking se mantuvo desactivado (`enable_thinking=False`) tanto en entrenamiento como en pruebas. Posteriormente el LoRA se fusionó en los pesos base bf16 mediante `merge_and_unload` y se guardó en safetensors fragmentados.

## Capacidades

- Generación de texto conversacional en árabe egipcio e inglés.
- Asistencia de escritura y explicaciones de código sencillas.
- Soporte de formato de tool calling / function calling (entrenado con casos de este tipo).
- Manejo de system prompts.
- Capacidad de razonamiento en modo thinking disponible en el base (`enable_thinking=True`), aunque el fine-tune se entrenó y probó con thinking desactivado.
- Capacidades multilingües heredadas del base (201 idiomas declarados), sin garantía de calidad fuera de árabe egipcio e inglés.
- Torre de visión presente en la arquitectura pero sin entrenar ni evaluar en este release.

## Casos de uso

- Chat conversacional en árabe egipcio: el modelo puede mantener diálogos multi-turno en dialecto egipcio, un caso poco cubierto por modelos abiertos, apoyándose en el vocabulario amplio del base.
- Asistencia de redacción bilingüe árabe-inglés: útil para traducir o adaptar textos entre ambos idiomas en contextos informales.
- Explicación de código para principiantes: puede generar explicaciones sencillas de fragmentos de código, adecuado por su tamaño compacto y su entrenamiento en inglés.
- Prototipado de agentes con tool calling: el formato de function calling entrenado permite integrarlo en flujos de llamada a herramientas en fase de experimentación.
- Investigación sobre modelos pequeños especializados: sirve como caso de estudio de fine-tuning LoRA sobre Qwen3.5-2B con datos propios y fusión de pesos.
- Despliegue en hardware de consumo: con ~2,2B parámetros puede ejecutarse en GPUs de gama media para demos y pruebas locales.
- Evaluación de formatos de system prompt: útil para comparar el comportamiento de distintos prompts de sistema en un modelo pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de SYTHS-1.0 en la información disponible. La model card reproduce las cifras oficiales de Qwen para el modelo base, que no deben atribuirse al fine-tune:

| Benchmark | Qwen3.5-2B Instruct (non-thinking) | Qwen3.5-2B Thinking |
|---|---|---|
| MMLU-Pro | 55,3 | 66,5 |
| MMLU-Redux | 69,2 | 79,6 |
| C-Eval | 65,2 | 73,2 |
| SuperGPQA | 30,4 | 37,5 |
| IFEval | 61,2 | 78,6 |
| MMMLU | 56,9 | 63,1 |
| MMLU-ProX | n/a | 52,3 |
| BFCL-V4 (tool calling) | n/a | 43,6 |
| TAU2-Bench (agente) | n/a | 48,8 |
| LongBench v2 (contexto largo) | n/a | 38,7 |

El autor indica que SYTHS-1.0 solo se comprobó con un benchmark de muestra pequeña y una prueba interna informal, sin publicar los resultados.

## Requisitos de hardware

- VRAM estimada: en bf16 los pesos ocupan aproximadamente 4,4 GB, por lo que se necesitan en torno a 6-8 GB de VRAM para inferencia con overhead de activaciones y KV cache.
- En cuantización de 8 bits se reduce a unos 2,5-3 GB; en 4 bits, a unos 1,5-2 GB (estimaciones, no confirmadas en la información disponible).
- GPUs recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPUs de consumo con 8 GB o más en bf16; con cuantización puede caber en 4-6 GB.
- Opciones de despliegue: transformers (librería declarada), vLLM y SGLang (compatibles con endpoints OpenAI, con soporte de `presence_penalty`), llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas en el repo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SYTHS-1.0 | ~2,2B | 262.144 | Apache-2.0 | Fine-tune LoRA de Qwen3.5-2B, árabe egipcio e inglés, preview |
| Qwen/Qwen3.5-2B | ~2B | 262.144 | Apache-2.0 | Modelo base; benchmarks oficiales publicados; sin especialización en árabe egipcio |
| Modelos pequeños de árabe (p. ej. variantes de ~2-3B) | ~2-3B | variable | variable | No disponible en la información proporcionada; comparación no verificada |

La comparación más directa es con su propio modelo base, del que hereda arquitectura, contexto y licencia, pero del que difiere en el ajuste lingüístico y en la falta de evaluación publicada.

## Limitaciones y advertencias

- Versión preview: validada solo con un benchmark de muestra pequeña y pruebas internas informales; no apta para decisiones importantes.
- Riesgo de alucinación inherente a un modelo de 2B, acentuado en dominios especializados.
- El ajuste se hizo con conversaciones cortas; el comportamiento en contexto largo (decenas de miles de tokens) no está probado y se espera degradación.
- Puede entrar en bucles con decodificación greedy; se recomienda muestreo con penalización (`presence_penalty` o `repetition_penalty` de 1,05 a 1,15).
- La torre de visión no se entrenó ni evaluó; no debe usarse para tareas de imagen.
- El conjunto de entrenamiento no está publicado, lo que dificulta auditar sesgos y composición de datos.
- No afiliado ni respaldado por el equipo de Qwen ni por Alibaba Cloud.
- Sin acceso a internet, sin datos en vivo y sin memoria entre conversaciones.
- No sustituye asesoramiento médico, legal o financiero profesional.
- Licencia Apache-2.0 permite uso comercial, pero el estado preview y la falta de evaluación desaconsejan producción sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sovythoslab/SYTHS-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Model card del base (referencia de especificaciones y benchmarks): https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de Unsloth (herramienta de entrenamiento citada): no disponible en la información proporcionada
- Repositorio de TRL (herramienta de entrenamiento citada): no disponible en la información proporcionada
