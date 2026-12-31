# vanshnawander/Dream-v0-Base-7B-SinkAware-30

## Resumen

Dream-v0-Base-7B-SinkAware-30 es una versión podada del modelo de difusión para texto Dream-v0-Base-7B, publicada por el usuario vanshnawander en Hugging Face. Se trata de un checkpoint derivado mediante poda estructurada con un objetivo del 30 % y un patrón de retención 3:10, aplicada sobre la revisión 6572adb5535263e4d1a337b56942ba48b6dee2a9 del modelo base de Dream-org.

El modelo conserva 7.615.616.512 parámetros de peso según los metadatos del Hub (el mismo orden de magnitud que el modelo base, dado que la poda estructurada por patrones mantiene las dimensiones de la matriz y enmascara pesos en lugar de recortar el tenso). El repositorio ocupa 15,3 GB, lo que corresponde a pesos en BF16 sin cuantizar.

Su relevancia es experimental: constituye un artefacto de investigación sobre el impacto de la poda *sink-aware* en modelos de difusión de texto, con una evaluación parcial de benchmarks (ARC, BoolQ, PIQA, OpenBookQA, Winogrande, tinyGSM8k y perplejidad en C4 y WikiText-2) pero sin evaluación completa y sin licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión estructurada para texto (según tags del autor; arquitectura base Dream) con poda estructurada 3:10 al 30 % |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados sin cuantizar, repositorio de 15,3 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Dream-org/Dream-v0-Base-7B, un modelo de generación de texto por difusión estructurada (a diferencia de los transformers autorregresivos clásicos, genera texto mediante un proceso iterativo de eliminación de ruido sobre tokens). Sobre ese checkpoint se ha aplicado una poda estructurada con patrón 3:10 y un objetivo del 30 %, realizada con un criterio *sink-aware* orientado a preservar los tokens «sink» del mecanismo de atención, que en modelos de difusión y transformers suelen concentrar una parte desproporcionada de la atención y son críticos para la estabilidad del proceso.

La poda se aplica mediante máscaras sobre los pesos existentes; el checkpoint resultante mantiene 7.615.616.512 parámetros en el tenso, aunque un 30 % de las entradas quedarían enmascaradas según el patrón 3:10. Las estadísticas de poda están en `pruning_statistics.json`. No se ha realizado ningún reentrenamiento ni ajuste posterior a la poda, y el autor indica explícitamente que los pesos y el tokenizador se guardaron y verificaron con un forward pass tras la recarga. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset, RLHF o DPO, al tratarse de un derivado de un modelo base preexistente.

## Capacidades

- Generación de texto mediante difusión estructurada (eliminación iterativa de ruido sobre tokens) según la arquitectura base Dream.
- Evaluación en tareas de elección múltiple tipo benchmark (ARC, BoolQ, OpenBookQA, PIQA, Winogrande) y de razonamiento aritmético (tinyGSM8k).
- Generación de texto con pasos de denoising configurables (512 pasos y 512 tokens en las evaluaciones documentadas de HumanEval y tinyGSM8k).
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multietapa: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están documentados.
- Capacidades de visión, audio o modo «thinking»: no disponibles.

## Casos de uso

- Investigación sobre poda de modelos de difusión de texto: permite medir el efecto de la poda 3:10 *sink-aware* frente al modelo base comparando perplejidad en C4 y WikiText-2 y accuracy en ARC, PIQA o BoolQ.
- Estudios de eficiencia de inferencia: al reducir la densidad de pesos manteniendo dimensiones, sirve para comparar latencia y coste de memoria con implementaciones de atención que aprovechen el patrón de poda.
- Evaluación de metodologías *sink-aware*: el patrón preserva tokens sink, por lo que es útil para comparar técnicas de pruning que priorizan su conservación frente a criterios de magnitud estándar.
- Prototipado de generación de texto no autorregresiva: útil para experimentar con decodificación por difusión (canvas de 512 tokens, 512 pasos de denoising) en entornos de laboratorio.
- Benchmarking de robustez a la poda en tareas aritméticas: tinyGSM8k en modo 5-shot permite medir degradación de precisión en razonamiento matemático tras podar.
- Reproducción de experimentos: las revisiones de pesos están fijadas y los JSON de evaluación están en el repo, lo que permite reproducir la evaluación con BF16, semilla 42, MC=128 y batch size 32.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint `9d1f90cf393b` con ajustes BF16, semilla 42, MC=128, batch size 32. HumanEval y tinyGSM8k generan 512 tokens con 512 pasos de denoising (en LLaDA, un único bloque de 512 tokens). GSM8K y tinyGSM8k usan 5-shot integrado; el resto es zero-shot. La evaluación completa no está terminada: la ausencia de un benchmark indica que está pendiente, no que puntúe cero.

| Benchmark | Métrica | Valor |
|---|---|---|
| ppl:c4 | perplexity | 19,947682 |
| ppl:wikitext2 | perplexity | 14,653513 |
| arc_challenge | acc | 0,528157 |
| arc_challenge | acc_norm | 0,568259 |
| arc_easy | acc | 0,811869 |
| arc_easy | acc_norm | 0,816919 |
| boolq | acc | 0,849235 |
| openbookqa | acc | 0,284000 |
| openbookqa | acc_norm | 0,392000 |
| piqa | acc | 0,732862 |
| piqa | acc_norm | 0,736670 |
| tinyGSM8k | exact_match, strict-match | 0,695359 |
| tinyGSM8k | exact_match, flexible-extract | 0,695359 |
| winogrande | acc | 0,655091 |

No hay datos publicados en la información disponible sobre MMLU, HumanEval resolutivo con pass@k ni comparación con el checkpoint sin podar.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 15,3 GB en BF16 (7,6 B parámetros a 2 bytes), por lo que la inferencia en BF16 requiere aproximadamente 16 GB de memoria de pesos más overhead de activaciones y KV cache; en FP16/INT8 se reduciría a la mitad y en INT4 a unos 4-6 GB, aunque el modelo no publica variantes cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX 3090/4090 (24 GB) para BF16 con margen limitado; no cabe en GPUs de 16 GB sin cuantizar.
- Consumer GPU: solo encaja sin cuantizar en tarjetas de 24 GB o más (RTX 3090, RTX 4090); en tarjetas de 16 GB habría que recurrir a cuantización no publicada.
- Opciones de despliegue: carga mediante `transformers.AutoModel.from_pretrained(repo_id, trust_remote_code=True)`, más las herramientas compatibles con la arquitectura Dream (no disponible confirmación de soporte en vLLM, llama.cpp, Ollama o TGI para este checkpoint).
- Latencia y throughput: dependen fuertemente de los pasos de denoising (512 pasos y 512 tokens en las configuraciones evaluadas), lo que implica una generación prohibitivamente lenta frente a transformers autorregresivos; no se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Estado / evaluación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Base-7B (base) | ~7,6 B | no disponible | modelo base, con evals publicadas por Dream-org | no disponible en esta ficha | Hugging Face (Dream-org) |
| Dream-v0-Base-7B-SinkAware-30 | 7.615.616.512 | no disponible | evaluación parcial (ARC, BoolQ, PIQA, OBQA, Winogrande, tinyGSM8k, ppl C4/WikiText-2); HumanEval pendiente | no disponible | Hugging Face (8 descargas, 0 likes) |
| LLaDA (mencionado en la evaluación) | no disponible | 512-token block (según setting de eval) | usado como referencia de configuración de generación | no disponible | no disponible |

Los resultados de este checkpoint no se comparan en la información disponible con el modelo base sin podar ni con alternativas de difusión de texto equivalentes; no hay un recorte de MMLU, HumanEval ni GSM8K completo para establecer la brecha de rendimiento introducida por la poda.

## Limitaciones y advertencias

- Licencia no declarada: no consta permiso de uso comercial y debe asumirse restricción hasta verificar los términos del modelo base Dream-org/Dream-v0-Base-7B.
- No se ha ejecutado una evaluación completa de benchmarks ni HumanEval; el propio autor indica que «benchmark evaluation has not been run» en la fase de construcción y que los datos de la tabla son una evaluación parcial posterior, con provenance pinned.
- El checkpoint es un derivado con poda estructurada 3:10 al 30 % sin reentrenamiento; es esperable degradación en la calidad de generación, pero no está cuantificada frente al base.
- La generación por difusión requiere cientos de pasos de denoising (512 en las configuraciones evaluadas), lo que implica latencia alta y necesidad de ajustar el número de pasos según calidad y coste.
- Riesgo de alucinación elevado: es un modelo base (sin alineamiento RLHF/DPO documentado) y no se documentan salvaguardas.
- Idiomas, longitud de contexto y sesgos no están documentados; no es seguro asumir multilingüismo ni ventanas largas.
- Se requiere `trust_remote_code=True`, lo que ejecuta código personalizado del repositorio y supone un riesgo de seguridad si el artefacto no se audita.
- El repositorio tiene niveles residuales de adopción (8 descargas, 0 likes) y no hay evidencia de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Base-7B-SinkAware-30
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Base-7B
- Estadísticas de poda: `pruning_statistics.json` (en el repositorio del modelo)
- JSONs de evaluación: `eval/9d1f90cf393b34fc40280a47a3ea056cf9bc69ce/fcd7a3a2c0cc/` (ppl_c4.json, ppl_wikitext2.json, task_arc_challenge.json, task_arc_easy.json, task_boolq.json, task_openbookqa.json, task_piqa.json, task_tinyGSM8k.json, task_winogrande.json)
- Paper, blog o demo: no disponible en la información proporcionada.
