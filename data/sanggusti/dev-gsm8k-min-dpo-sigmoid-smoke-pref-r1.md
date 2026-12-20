# sanggusti/dev-gsm8k-min-dpo-sigmoid-smoke-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-dpo-sigmoid-smoke-pref-r1` es un checkpoint de investigación publicado por el usuario `sanggusti`, consistente en un adaptador LoRA de ajuste por preferencias (DPO con función sigmoide, según el nombre del run) sobre el modelo base `Qwen/Qwen3.5-2B`. El entrenamiento se realizó en el idioma `min` (minangkabau, lengua regional de Indonesia) y forma parte de un estudio de "native preference tuning" en fase de desarrollo, fuera del registro oficial de experimentos del autor.

Se trata de un run de tipo smoke/pilot: no se documentan los datos de entrenamiento, no hay evaluaciones registradas y el propio autor lo etiqueta como no evaluado. Su interés es metodológico (explorar DPO sobre lenguas de bajos recursos con un modelo de 2B), no como modelo listo para producción. El repositorio ocupa 3,9 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3.5-2B; el tag `qwen3_5_text` sugiere arquitectura Qwen 3.5 de texto) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el adaptador no documenta cuantizaciones publicadas) |
| Idiomas soportados | `min` (minangkabau) como idioma de entrenamiento; capacidades multilingües heredadas del modelo base no documentadas |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA aplicado sobre `Qwen/Qwen3.5-2B`. La configuración del adaptador registrada en la model card es: `lora_r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05`, con módulos objetivo `in_proj_z`, `o_proj`, `down_proj`, `in_proj_a`, `out_proj`, `v_proj`, `k_proj`, `in_proj_qkv`, `in_proj_b`, `up_proj`, `q_proj` y `gate_proj`. La presencia de módulos como `in_proj_qkv`, `in_proj_z`, `in_proj_a` y `in_proj_b` indica que el modelo base incorpora capas de atención con proyecciones específicas (compatibles con atención lineal o híbrida), aunque la model card no detalla la arquitectura interna.

El método de ajuste es DPO con variante sigmoide (deducido del nombre del run: `min-dpo-sigmoid-smoke-pref-r1`) y se enmarca en un estudio de ajuste por preferencias nativo. No se registran los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases previas de SFT o RLHF. Tampoco se documentan innovaciones técnicas adicionales más allá del propio adaptador. El checkpoint está marcado como run de desarrollo (smoke/pilot) y no está evaluado.

## Capacidades

- Generación de texto conversacional (`text-generation`, tag `conversational`).
- Ajuste por preferencias orientado a respuestas preferidas en el idioma `min` (minangkabau), según la etiqueta `low-resource` e `indonesian-languages`.
- Capacidades heredadas del modelo base Qwen/Qwen3.5-2B (razonamiento, código, matemáticas, tool calling) no verificadas ni documentadas en este checkpoint.
- Soporte de tool calling / function calling: no disponible en la documentación del checkpoint.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo se declara `min`; el resto no está documentado.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de partida para reproducir o comparar experimentos de DPO sigmoide sobre minangkabau con un modelo base de 2B, dentro de un entorno de laboratorio.
- Estudio de adaptadores LoRA sobre Qwen 3.5: permite analizar el efecto de `lora_r=16` y `lora_alpha=32` sobre módulos de atención y MLP concretos, sin necesidad de reentrenar el modelo completo.
- Generación de texto en minangkabau para prototipos lingüísticos: útil para probar respuestas conversacionales en `min` en entornos de investigación, siempre que se valide la calidad manualmente al no haber evaluaciones.
- Base para ablaciones de hiperparámetros: al estar documentada la configuración del adaptador, se puede reutilizar como referencia en barridos comparativos de DPO (sigmoide frente a otras variantes).
- Evaluación de metodologías de preferencia en modelos pequeños: con 2B de base, es adecuado para experimentos de bajo coste en una sola GPU consumer.
- Punto de partida para fine-tuning posterior: el adaptador puede combinarse con el modelo base y extenderse con más datos de `min` o de otras lenguas regionales indonesias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el checkpoint no está evaluado ("Unevaluated: no sweep exports reference this checkpoint").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 3,9 GB, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponibles. Al tratarse de un adaptador sobre un modelo base de 2B, en principio podría ejecutarse en GPUs consumer (por ejemplo, RTX 3060/4060/4090) con cuantización adecuada del modelo base, pero esto no está documentado ni verificado.
- Cabe en GPU consumer: no confirmado; depende del modelo base Qwen/Qwen3.5-2B y de la cuantización elegida, datos no disponibles en la ficha.
- Opciones de despliegue: `transformers` (librería declarada); el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmarks ni de modelos comparables en la información disponible; la única referencia es el modelo base `Qwen/Qwen3.5-2B`, sobre el que se aplica el adaptador.

## Limitaciones y advertencias

- Checkpoint de desarrollo (smoke/pilot): el propio autor advierte de que los hiperparámetros más allá de la configuración del adaptador no están registrados en el repositorio.
- No evaluado: no existen exportaciones de evaluación que referencien este checkpoint.
- Datos de entrenamiento no registrados: no se puede auditar la composición del dataset ni el número de tokens.
- Sesgos conocidos: no documentados; al entrenarse en `min` con datos no especificados, pueden aparecer sesgos propios del corpus y del modelo base.
- Riesgo de alucinación: no cuantificado; al no haber evaluación, no se puede estimar.
- Limitaciones de contexto e idioma: la longitud de contexto del modelo base no está documentada en esta ficha; solo se declara `min` como idioma de entrenamiento.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el uso comercial de un checkpoint no evaluado y de desarrollo no está recomendado sin validación previa.
- Caveat de producción: no usar en producción sin evaluación exhaustiva, verificación de calidad en `min` y revisión de la procedencia de los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-sigmoid-smoke-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
