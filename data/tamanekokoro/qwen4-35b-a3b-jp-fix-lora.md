# tamanekokoro/Qwen4-35B-A3B-JP-Fix-LoRA

## Resumen

Qwen4-35B-A3B-JP-Fix-LoRA es un adaptador LoRA de tipo PEFT desarrollado por el usuario tamanekokoro (cuenta de GitHub: Tamanekokko) para corregir problemas de pureza lingüística en las respuestas en japonés del modelo base Qwen/Qwen4-35B-A3B. El adaptador reduce de forma sustancial la mezcla de chino simplificado y coreano (hangul) en la prosa japonesa, así como la inserción innecesaria de palabras en inglés dentro del texto en japonés (code-switching inglés-japonés). No redistribuye el modelo base ni una versión cuantizada completa, sino que se publica como un LoRA puro de aproximadamente 185,5 MB aplicable sobre cualquier formato o cuantización (GGUF, FP8, AWQ, MLX, etc.).

El adaptador tiene rango r=32 y lora_alpha=64 (escala 2.0), con 502 tensores que cubren 251 módulos de Hugging Face (221 tensores GGUF). Interviene sobre las 30 capas GDN, las 10 capas QSA, las 40 capas de expertos compartidos y la cabeza de salida (lm_head), dejando intactos los embeddings, los 256 expertos enrutados, PLE, visión, MTP y las LayerNorms. Está pensado para entornos de inferencia en japonés donde la fidelidad del idioma de salida es crítica, y su relevancia radica en que ofrece una única fuente de distribución de LoRA compatible con múltiples backends sin necesidad de manejar el modelo BF16 completo (unos 113 GB).

El entrenamiento combina una primera fase de SFT con pérdida de verosimilitud selectiva (unlikelihood) sobre hangul, caracteres simplificados no CP932 y cirílico, seguida de una fase de DPO on-policy con normalización de longitud. La licencia es Apache 2.0, idéntica a la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer híbrido Qwen4-35B-A3B (capas GDN, QSA y MoE con expertos compartidos) |
| Parametros totales | No disponible (adaptador de ~185,5 MB; el modelo base tiene 35B en total según su denominación) |
| Parametros activos | No disponible (el modelo base es MoE con 256 expertos enrutados, tamaño activo no especificado en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador es compatible con GGUF (Q8_0 verificado end-to-end; k-quant e i-quant solo con tests unitarios sintéticos), FP8, AWQ y MLX según el autor (no verificados en su entorno) |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, F32, 502 tensores); aplicable a GGUF mediante script de conversión |
| Rango LoRA | r=32, lora_alpha=64 (escala 2.0) |
| Modulos objetivo | 251 módulos HF / 221 tensores GGUF: 30 capas GDN, 10 capas QSA, 40 capas de expertos compartidos, lm_head |
| Modulos no modificados | token_embd, 256 expertos enrutados, PLE, Vision, MTP, LayerNorms |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de arquitectura híbrida que combina capas GDN (atención lineal con estado), capas QSA (atención con cabezas) y un bloque MoE con 256 expertos enrutados más expertos compartidos. El LoRA incide únicamente en las proyecciones de atención lineal (in_proj_qkv, in_proj_z, out_proj), las proyecciones q/k/v/o de las capas QSA, las proyecciones gate/up/down de los expertos compartidos y la cabeza de salida. La conversión a GGUF requiere una permutación específica de 32 cabezas en las capas GDN, de orden (16,2,128) a (2,16,128), documentada en el fichero gguf_mapping.json.

El entrenamiento se estructuró en dos fases. La primera, SFT de razonamiento en japonés con pérdida de unlikelihood selectiva durante 4 épocas sobre 253 muestras, alineó el proceso de pensamiento al japonés preservando muestras técnicas, de código, multiturno y anclas en inglés (20 ejemplos); la pérdida de unlikelihood se aplicó solo a hangul, caracteres simplificados no CP932 y cirílico, sin prohibir nunca tokens en inglés. La segunda fase consistió en un DPO on-policy con normalización de longitud durante 1 época sobre 92 pares, usando como rechazadas las propias salidas del modelo con mezcla de inglés o razonamiento en inglés, con regularización NLL, mantenimiento del unlikelihood y una guarda contra el deterioro de la pérdida de validación (val-CE). Los datos de destilación empleados no se publican por contener salidas de modelos externos.

## Capacidades

- Generación de texto y razonamiento en japonés con prosa libre de mezcla de chino simplificado y hangul (18/18 respuestas técnicas limpias en la evaluación del autor).
- Razonamiento en japonés: 15 de 17 preguntas con proceso de pensamiento en japonés en el benchmark técnico, y 12 de 13 (92%) en el benchmark de mezcla de inglés.
- Reducción drástica de code-switching inglés-japonés: de 115 a 90 palabras inglesas no permitidas en el benchmark técnico, y de 54 a 4 en el benchmark específico de mezcla.
- Preservación de anclas en inglés: 3 de 3 casos mantienen el inglés cuando se solicita explícitamente.
- Soporte de modo no razonamiento (reasoning_effort="off") verificado en un caso por benchmark.
- Capacidad de código y contenido técnico en japonés (benchmark de 20 preguntas técnicas y de código).
- Compatibilidad con tool calling, visión y otras capacidades del modelo base no verificada por el autor.

## Casos de uso

- Atención al cliente en japonés: el adaptador elimina la aparición de caracteres chinos simplificados y hangul en respuestas de soporte, lo que evita confusión en usuarios japoneses y reduce el riesgo de respuestas incoherentes en conversaciones multiturno.
- Documentación técnica y manuales en japonés: permite generar guías y referencias de API en japonés con terminología técnica correcta, manteniendo los términos en inglés solo donde es necesario (anclas en inglés preservadas).
- Localización de productos para el mercado japonés: aplicable a pipelines de traducción y redacción donde la pureza del japonés es un requisito de calidad, con la ventaja de que el LoRA se puede aplicar sobre GGUF cuantizado sin necesidad del modelo BF16 completo.
- Asistentes de código con interfaz en japonés: el modelo mantiene la capacidad de generar código y explicaciones técnicas en japonés sin mezclar idiomas en la prosa, adecuado para entornos de desarrollo con equipos japoneses.
- Despliegue en hardware de consumo: al aplicarse sobre GGUF Q8_0 (unos 57 GB) o cuantizaciones menores mediante el script apply_lora_to_gguf.py, permite servir el modelo en estaciones de trabajo con VRAM limitada sin reentrenar el modelo base.
- Investigación en fidelidad lingüística: sirve como referencia para estudiar técnicas de unlikelihood selectiva y DPO on-policy aplicadas a la pureza de script en modelos multilingües, con un benchmark propio reproducible.
- Integración en agentes y herramientas: al no modificar los expertos enrutados ni el tokenizer, el adaptador puede combinarse con flujos de tool calling del modelo base (aunque esta combinación no ha sido verificada por el autor).

## Benchmarks y rendimiento

Evaluación del autor sobre un benchmark propio de desarrollo, sin solapamiento con los datos de entrenamiento, con temperatura 0,6 y top_p 0,95, sobre GGUF Q8_0:

| Métrica | Baseline | v2 (LoRA intermedio) | v3.1 (publicado) |
|---|---:|---:|---:|
| Benchmark técnico (20 preguntas), prosa japonesa sin chino ni coreano | 12/18 (7 simplificados, 2 hangul) | 18/18 (0/0) | 18/18 (0/0) |
| Benchmark técnico, bucles de repetición | 0/20 | 2/20 | 0/20 |
| Benchmark técnico, palabras inglesas no permitidas en prosa | 115 | 178 | 90 |
| Benchmark técnico, razonamiento en japonés | 1/17 | 0/17 | 15/17 |
| Benchmark técnico, anclas en inglés mantenidas | 2/2 | 2/2 | 2/2 |
| Benchmark de mezcla de inglés (15 preguntas), preguntas sin mezcla | no medido | 4/14 (54 palabras) | 11/14 (4 palabras) |
| Benchmark de mezcla de inglés, razonamiento en japonés | no medido | 0/13 (0%) | 12/13 (92%) |
| Benchmark de mezcla de inglés, anclas en inglés mantenidas | no medido | 1/1 | 1/1 |
| Benchmark de mezcla de inglés, tiempo total | no medido | 153,9 s | 89,9 s |

Las 4 palabras inglesas residuales en v3.1 son Zombie, Attention, deque y producer. El benchmark de mezcla de inglés no se midió en el baseline. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, MBPP) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa unos 185,5 MB en safetensors F32 y requiere un pico de RAM de aproximadamente 850 MB durante la aplicación sobre GGUF.
- Para cargar y fusionar con Transformers/PEFT se necesita el modelo base en BF16, lo que exige más de 113 GB de RAM o VRAM.
- Para aplicar sobre GGUF no se necesita el modelo BF16: basta con el GGUF de origen (Q8_0 de unos 57 GB) y el script apply_lora_to_gguf.py.
- GPU recomendadas: no especificadas en la información; el modelo base de 35B en Q8_0 requiere GPUs de clase A100/H100 o varias RTX 4090 para inferencia completa.
- Cabe en GPU de consumo solo con cuantizaciones agresivas del modelo base (no verificadas por el autor para este LoRA).
- Opciones de despliegue verificadas: llama.cpp/GGUF (Q8_0 end-to-end). vLLM, SGLang, MLX, FP8 y AWQ tras la fusión son procedimientos teóricos estándar no verificados en el entorno del autor.
- Latencia y throughput: el benchmark de mezcla de inglés pasó de 153,9 s a 89,9 s en total entre v2 y v3.1 sobre Q8_0; no hay más datos de rendimiento.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros adaptadores LoRA de corrección lingüística para japonés ni con modelos base alternativos de la misma categoría.

## Limitaciones y advertencias

- La pérdida de unlikelihood sobre hangul, chino simplificado no CP932 y cirílico puede degradar la calidad de traducción y generación en coreano, chino y ruso, así como la salida de kanji antiguos, variantes y algunos nombres propios fuera de CP932.
- Solo se ha verificado inferencia end-to-end sobre GGUF Q8_0; las rutas k-quant e i-quant se han probado únicamente con tests unitarios sobre GGUF sintéticos, sin validar la calidad real.
- La fusión con vLLM, SGLang, MLX, FP8 y AWQ no ha sido verificada por el autor.
- No se han evaluado benchmarks de capacidad general (HumanEval, MBPP, MMLU), visión, tool calling ni el modo no razonamiento en su totalidad.
- El dataset de destilación no es público, lo que limita la reproducibilidad del entrenamiento.
- Riesgo de alucinación y sesgos del modelo base no cuantificado en la información disponible.
- Uso comercial permitido por la licencia Apache 2.0, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El adaptador no modifica los 256 expertos enrutados, por lo que su efecto se limita a las capas de atención, expertos compartidos y cabeza de salida.

## Enlaces

- Hugging Face: https://huggingface.co/tamanekokoro/Qwen4-35B-A3B-JP-Fix-LoRA
- Repositorio GitHub del proyecto: https://github.com/Tamanekokko/qwen4-jp-fix
- Script de aplicación a GGUF: https://github.com/Tamanekokko/qwen4-jp-fix/blob/main/scripts/apply_lora_to_gguf.py
- Guía para agentes y flujos de verificación: https://github.com/Tamanekokko/qwen4-jp-fix/blob/main/AGENTS.md
- Tabla de correspondencia de tensores: https://huggingface.co/tamanekokoro/Qwen4-35B-A3B-JP-Fix-LoRA/blob/main/gguf_mapping.json
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
