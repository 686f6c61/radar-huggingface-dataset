# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r3

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r3` es un checkpoint de ajuste fino por preferencias (DPO con pérdida sigmoide) desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino por preferencias nativo (`s01c_language_medium`) orientado a lenguas de bajos recursos, en concreto el sundanés (`su`), aplicado a la tarea de razonamiento aritmético de GSM8K. El entrenamiento se realizó con LoRA (rango 16, alpha 32) sobre todos los módulos lineales, con 345 pares de preferencia del dataset `sanggusti/gsm8k-su-rft-pairs` y semilla 33.

El modelo resuelve un problema concreto: mejorar la precisión en aritmética de nivel escolar en sundanés sin degradar el rendimiento en inglés. Según la evaluación del autor, el checkpoint eleva la precisión en `su` del 24,41 % al 29,42 % (+5,00 puntos) y también mejora en inglés del 79,08 % al 81,20 % (+2,12 puntos), medido con el scorer `numeric_match_locale` sobre 1319 ejemplos. Es relevante como artefacto de investigación reproducible para estudiar si el DPO mejora capacidades de razonamiento en lenguas de bajos recursos o si el efecto se limita al formato de respuesta.

El tamaño de parámetros no está verificado en la información disponible; el nombre del repositorio indica un modelo base de 2B, pero no se infiere el tamaño de los pesos ni la VRAM a partir de ese dato. El repositorio ocupa 3,9 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5_text`; detalles internos no disponibles) |
| Parametros totales | No disponible (el nombre del repo sugiere base de 2B; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó `max_length` de 3072 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Sundanés (`su`) como idioma objetivo de entrenamiento; inglés evaluado como regresión |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se obtiene mediante ajuste fino por preferencias con DPO de pérdida sigmoide (`dpo_sigmoid`, `beta` = 0,1) sobre el modelo base `Qwen/Qwen3.5-2B`. El ajuste se aplica con LoRA (`lora_r` = 16, `lora_alpha` = 32, `lora_dropout` = 0,05) sobre todos los módulos lineales, incluidos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones `in_proj_*` (a, b, qkv, z) del bloque de atención. El entrenamiento usa `batch_size` efectivo de 4 (batch por dispositivo 1 con 4 pasos de acumulación), tasa de aprendizaje 5e-6 con scheduler coseno (`scheduler_num_cycles` = 0,5, `warmup_ratio` = 0,03), 3 épocas, `max_grad_norm` = 1,0, `weight_decay` = 0,0 y truncado `keep_end` con `max_length` de 3072. Se entrenó sobre las entradas (`train_on_inputs` = True).

Los datos de entrenamiento son 345 pares de preferencia del dataset `sanggusti/gsm8k-su-rft-pairs` (revisión `3dd765e0105497c49c4352713cac1dffc24f576e`), con cobertura de 0,345 sobre el conjunto. El autor no documenta el número total de tokens de entrenamiento ni la composición detallada del dataset en la información disponible. La evaluación se realiza con el scorer `numeric_match_locale`, decodificación con temperatura 0,0 y máximo de 2048 tokens, con intervalos de confianza de Wilson al 95 % y comparación frente al modelo base fijado evaluado en el mismo split.

## Capacidades

- Generación de texto conversacional (`pipeline: text-generation`, etiqueta `conversational`).
- Razonamiento aritmético de nivel escolar (GSM8K) en sundanés e inglés.
- Ajuste por preferencias orientado a mejorar la precisión numérica en lengua de bajos recursos.
- Capacidad multilingüe limitada al par sundanés-inglés evaluado; no hay datos de otros idiomas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre ajuste por preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 33, hiperparámetros documentados) para medir si DPO sigmoide mejora el razonamiento aritmético en sundanés frente al modelo base.
- Evaluación de regresión multilingüe: permite comprobar que el ajuste en `su` no degrada el rendimiento en inglés (el autor reporta +2,12 puntos en `en`), útil en pipelines de validación de modelos multilingües.
- Tutoría aritmética básica en sundanés: el modelo puede resolver problemas de suma, resta, multiplicación y división de varios pasos con respuesta numérica, adecuado para prototipos educativos en esa lengua.
- Generación de pares de preferencia sintéticos: al estar entrenado sobre pares DPO, puede usarse como generador candidato en pipelines de anotación o filtrado para ampliar datasets de `su`.
- Benchmarking de cuantización y despliegue: al ser un checkpoint pequeño (repo de 3,9 GB en safetensors), es útil para probar despliegues en `transformers`, vLLM o llama.cpp y medir latencia y precisión tras cuantizar.
- Análisis de sesgo y robustez en lenguas minoritarias: permite estudiar cómo se comporta un modelo ajustado con 345 pares en una lengua de bajos recursos y detectar fallos de formato o de idioma.

## Benchmarks y rendimiento

Evaluación del autor con scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %, n = 1319 en ambos casos. Delta = checkpoint menos base en puntos de precisión.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DPO | 0,8120 [0,790, 0,832] | 1319 | 0,7908 | +2,12 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Checkpoint DPO sigmoide nativo | 0,2942 [0,270, 0,319] | 1319 | 0,2441 | +5,00 | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parámetros no está verificado y no se infiere el tamaño de los pesos a partir de él; el repo ocupa 3,9 GB en safetensors.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; no se confirma que quepa en tarjetas consumer concretas.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles (`endpoints_compatible` en las etiquetas). No se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única referencia cuantitativa es el propio modelo base `Qwen/Qwen3.5-2B`, frente al que se reportan las deltas de la tabla de benchmarks (+5,00 puntos en `su`, +2,12 puntos en `en`). No hay comparación con otros checkpoints de la serie `s01c_language_medium` ni con modelos ajustados para sundanés.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente "Research artifact; see the study reports for scope"; no está validado para producción.
- Precisión baja en el idioma objetivo: 29,42 % en `su` sobre GSM8K, insuficiente para uso fiable en tareas aritméticas reales sin verificación.
- Riesgo de alucinación y de errores de formato: con precisión por debajo del 30 % en `su`, es esperable que el modelo produzca razonamientos plausibles pero incorrectos o respuestas en el idioma equivocado.
- Datos de entrenamiento muy reducidos: 345 pares de preferencia (cobertura 0,345), lo que limita la generalización y aumenta el riesgo de sobreajuste al formato del dataset.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` puede tener sus propias condiciones que deben revisarse.
- Idiomas: solo se evalúan `su` y `en`; no hay garantía de comportamiento en otros idiomas.
- Contexto: la longitud de contexto del modelo no está documentada; el entrenamiento usó `max_length` de 3072 tokens, pero no se confirma que sea el contexto máximo de inferencia.
- Checkpoint LoRA: el repositorio se describe como checkpoint ajustado con LoRA; debe verificarse si los pesos se publican fusionados o como adaptador antes de integrarlo en un pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
