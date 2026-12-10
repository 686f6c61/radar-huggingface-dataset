# SZLHOLDINGS/WILLAY

## Resumen

WILLAY es un adaptador LoRA publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Se distribuye como un repositorio PEFT (librería `peft`, formato safetensors) y está pensado para generación de texto. El adaptador añade 494.032.768 parámetros entrenables sobre el modelo base de 0,5 mil millones de parámetros, lo que lo convierte en un ajuste fino ligero y de bajo coste computacional, orientado a entornos con recursos limitados.

El modelo se presenta dentro de un ecosistema de tarjetas propio del autor (formato `szl-card/v1`, estilo "holo-v2") con nomenclatura en quechua: "Willay" significa "informar, anunciar, reportar". La model card es explícita sobre el estado de la evidencia: no hay benchmarks estándar ejecutados, no hay recibo de evaluación, el repositorio de GitHub asociado figura como GAP y el estado del borrador es "HUB_PR_UNMERGED". Es decir, se trata de una iteración temprana y de un artefacto de investigación más que de un modelo listo para producción.

Su relevancia es limitada pero concreta: sirve como ejemplo de adaptador LoRA pequeño sobre un modelo instruct de 0,5B, útil para experimentación de ajuste fino, prototipado rápido en hardware de consumo y estudio de metodologías de documentación de modelos con trazabilidad de evidencia. No debe confundirse con un modelo de propósito general competitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 (según safetensors del adaptador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-0.5B-Instruct, no confirmada en la card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización dependería del base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, librería `peft`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se carga sobre Qwen/Qwen2.5-0.5B-Instruct mediante `PeftModel.from_pretrained`. El modelo base es un transformer decoder-only de la familia Qwen2.5 en su variante instruct de 0,5 mil millones de parámetros. El adaptador añade matrices de bajo rango en las capas del base, lo que permite ajustar el comportamiento sin reentrenar el modelo completo y mantiene el despliegue ligero.

La información sobre el entrenamiento es prácticamente inexistente. La model card declara explícitamente `TRAIN: UNKNOWN`, `EVAL: UNKNOWN`, `HELD-OUT: UNKNOWN` y `STD BENCH: NOT_RUN`. No se especifican número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas. El repositorio de GitHub referenciado (`szl-holdings/szl-forge`) figura como `REPO_NAMED_NO_COMMIT`, es decir, nombrado pero sin commit verificable. Tampoco hay recibos firmados: los ficheros `RESURRECTION_RECEIPT.json` y `model_receipt.json` aparecen como no firmados. Cualquier afirmación sobre el proceso de entrenamiento sería especulativa.

## Capacidades

- Generación de texto en inglés y otros idiomas, heredada del modelo base Qwen2.5-0.5B-Instruct (los idiomas concretos no se detallan en la card).
- Razonamiento básico y respuesta a instrucciones, gracias a la variante instruct del base.
- Generación de código y matemáticas elementales, limitada por el tamaño del modelo base (0,5B).
- Soporte de tool calling / function calling: no confirmado en la card; el base Qwen2.5-Instruct lo soporta, pero el adaptador no lo documenta.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Experimentación con ajuste fino LoRA: el adaptador sirve como ejemplo práctico de cómo cargar y evaluar un LoRA sobre Qwen2.5-0.5B-Instruct, útil para investigadores que quieran replicar el flujo con `peft`.
- Prototipado en hardware de consumo: al partir de un base de 0,5B, el conjunto cabe en GPUs modestas (incluso en CPU con cuantización del base), lo que permite iterar rápidamente en local.
- Generación de texto de bajo coste: para tareas de completado, resumen o reformulación donde no se requiere alta precisión y el coste por token es crítico.
- Docencia y demostraciones: modelo pequeño y ligero para enseñar conceptos de PEFT, LoRA y despliegue de adaptadores.
- Pruebas de pipelines de inferencia: validar integraciones con `transformers` + `peft` antes de escalar a modelos mayores.
- Investigación sobre trazabilidad de modelos: la model card documenta explícitamente el estado de la evidencia (TRAIN/EVAL/HELD-OUT UNKNOWN), lo que lo convierte en un caso de estudio sobre documentación rigurosa de artefactos.
- Clasificación o etiquetado ligero de texto: con ajuste adicional, podría adaptarse a tareas de clasificación simple, aunque no está documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explícitamente `NOT RUN` para MMLU-Pro, GPQA-Diamond, GSM8K, MATH-500, IFEval, BBH, ARC-C, TruthfulQA, SimpleQA y AbstentionBench.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen2.5-0.5B-Instruct en fp16 ocupa aproximadamente 1 GB; el adaptador LoRA añade un overhead mínimo (unos pocos cientos de MB según rango y capas). En 8 bits, el conjunto puede caber en menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente. Funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 sin problema; también en GPUs integradas o CPU con cuantización del base.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en muchas integradas.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la card), llama.cpp/Ollama (requiere fusionar el adaptador con el base y cuantizar), vLLM (soporta LoRA con `--enable-lora`), TGI (soporte de adaptadores PEFT).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del base (0,5B), se espera throughput alto y latencia baja en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| WILLAY (este) | 494M (adaptador sobre 0,5B) | no disponible | Apache 2.0 | safetensors (LoRA) | NOT RUN |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32K (según documentación oficial de Qwen) | Apache 2.0 | safetensors, GGUF | Resultados publicados por Qwen |
| SmolLM2-360M-Instruct | 360M | 8K (aprox.) | Apache 2.0 | safetensors, GGUF | Resultados publicados por Hugging Face |
| TinyLlama-1.1B-Chat | 1,1B | 2K | Apache 2.0 | safetensors, GGUF | Resultados publicados |

La comparativa es orientativa: WILLAY no publica métricas propias, por lo que no puede compararse en rendimiento con alternativas. Su ventaja es el tamaño reducido del adaptador y su integración con el ecosistema PEFT; su desventaja es la ausencia total de evidencia de evaluación.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; hereda los sesgos del base Qwen2.5-0.5B-Instruct, que no están auditados en esta ficha.
- Riesgo de alucinación: alto, como en cualquier modelo de 0,5B; sin evaluación de TruthfulQA ni SimpleQA no puede cuantificarse.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas no están confirmados en la card; se asumen los del base, pero sin verificación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del base (también Apache 2.0) y la ausencia de NOTICE adicional (la card indica "none found").
- Caveat importante para producción: la model card declara `TRAIN: UNKNOWN`, `EVAL: UNKNOWN`, `HELD-OUT: UNKNOWN`, `STD BENCH: NOT_RUN`, `GITHUB: GAP` y `draft_state: HUB_PR_UNMERGED`. No hay recibos firmados ni evaluación reproducible. No se recomienda su uso en producción sin una evaluación independiente previa.
- El repositorio figura como privado en la lectura en vivo de la card, aunque es accesible vía Hugging Face; verificar visibilidad antes de depender de él.
- El adaptador no documenta soporte de tool calling ni de agentes; no asumir estas capacidades sin pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/WILLAY
- Revisión fijada en la card: https://huggingface.co/SZLHOLDINGS/WILLAY/tree/805e7ea48f50494ce9e66cbe067361f018e52389
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Recibo `RESURRECTION_RECEIPT.json`: https://huggingface.co/SZLHOLDINGS/WILLAY/blob/805e7ea48f50494ce9e66cbe067361f018e52389/RESURRECTION_RECEIPT.json
- Recibo `model_receipt.json`: https://huggingface.co/SZLHOLDINGS/WILLAY/blob/805e7ea48f50494ce9e66cbe067361f018e52389/model_receipt.json
- Repositorio GitHub referenciado (sin commit verificable): `szl-holdings/szl-forge` (REPO_NAMED_NO_COMMIT)
