# ovi-distill/olmo-local-model-copies

## Resumen

`olmo-local-model-copies` es un repositorio de artefactos de investigación del proyecto ovi-distill, centrado en la destilación on-policy de modelos de lenguaje (comparando el método OVI denso frente a GKD y otras líneas base). No se trata de un modelo entrenado para uso productivo, sino de una colección de copias locales de los modelos que los experimentos emplearon como estudiantes o profesores, subidas para permitir la reevaluación de los resultados.

El repositorio agrupa varios checkpoints de la familia OLMo del Allen Institute for AI, algunos reempaquetados (por ejemplo, pesos solo de texto de un modelo multimodal con una plantilla de chat fija) y otros ajustados finamente dentro del propio proyecto. La procedencia de cada carpeta se documenta en el fichero DECISIONS.md del proyecto. Las carpetas con sufijo `-smoke` corresponden a pruebas cortas de pipeline, no a modelos finales.

Los modelos incluidos son `olmo-2-0425-1b-sft-v100278`, `olmo-2-1124-7b-sft-v100278` y `olmo-3-7b-instruct`. El tamaño del repositorio es de 32,2 GB y la licencia es Apache 2.0, heredada de la liberación original de OLMo por el Allen Institute for AI. No hay información sobre idiomas soportados ni sobre el pipeline de la librería.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo); detalles por checkpoint no disponibles |
| Parametros totales | 1B (`olmo-2-0425-1b-sft-v100278`) y 7B (`olmo-2-1124-7b-sft-v100278`, `olmo-3-7b-instruct`) |
| Parametros activos | no disponible (no se indica que sean MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Los checkpoints pertenecen a la familia OLMo, basada en transformers decoder-only. El repositorio no documenta la arquitectura interna de cada checkpoint más allá de su procedencia: `olmo-2-0425-1b-sft-v100278` y `olmo-2-1124-7b-sft-v100278` son ajustes supervisados (SFT) realizados en el proyecto, mientras que `olmo-3-7b-instruct` es un modelo instructivo de la familia OLMo 3. Algunas carpetas son reempaquetados de modelos originales, incluyendo pesos solo de texto de un modelo multimodal y una plantilla de chat fija.

El propósito del proyecto es la investigación en destilación on-policy: comparar el método OVI denso con GKD y otras líneas base. Estos checkpoints actúan como estudiantes o profesores en dichos experimentos. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, ni sobre el uso de RLHF/DPO en estos artefactos concretos.

## Capacidades

- Generación de texto en modelos de 1B y 7B de la familia OLMo.
- Ajuste instructivo en el caso de `olmo-3-7b-instruct`.
- Ajuste supervisado (SFT) en los checkpoints `-sft-v100278`.
- Uso como estudiantes o profesores en pipelines de destilación on-policy (objetivo principal del repositorio).
- Plantilla de chat fija en los modelos reempaquetados.
- Capacidades multimodales: no disponibles en estos pesos (se indica que son pesos solo de texto de un modelo multimodal).
- Tool calling, agentes, thinking mode, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Reevaluación de experimentos de destilación: el repositorio permite reproducir las evaluaciones de OVI frente a GKD usando exactamente los mismos checkpoints de estudiante y profesor.
- Investigación en destilación on-policy: los checkpoints de 1B y 7B sirven como pares estudiante-profesor para estudiar la transferencia de conocimiento a distintas escalas.
- Reproducibilidad de resultados: al conservar las copias locales exactas, se elimina la variabilidad introducida por actualizaciones de los modelos upstream.
- Pruebas de pipeline: las carpetas `-smoke` permiten validar rápidamente la infraestructura de entrenamiento y evaluación antes de lanzar experimentos completos.
- Estudio de ajuste supervisado: los checkpoints `-sft-v100278` permiten analizar el efecto del SFT previo a la destilación.
- Base para experimentos académicos: al estar bajo Apache 2.0, pueden reutilizarse en trabajos de investigación sobre compresión y transferencia de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa, un modelo de 7B en precisión completa requiere del orden de decenas de GB, y el de 1B bastante menos, pero el repositorio (32,2 GB) contiene varios checkpoints y no un único modelo.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; dependería de la cuantización, que no se documenta.
- Opciones de despliegue: al usar la librería transformers y pesos safetensors, es compatible con el ecosistema transformers; no se confirman integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| olmo-local-model-copies (este repo) | 1B y 7B | no disponible | Apache 2.0 | Hugging Face |
| OLMo 2 (upstream, AI2) | 1B y 7B | no disponible | Apache 2.0 | Hugging Face |
| OLMo 3 (upstream, AI2) | 7B | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia OLMo de la que derivan los checkpoints; no se dispone de datos de rendimiento para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- El propio autor indica que son artefactos de investigación y que no están ajustados para ningún uso.
- No son modelos de producción: no se han evaluado para tareas reales ni se documentan capacidades de seguridad.
- Los checkpoints `-smoke` son pruebas cortas de pipeline, no modelos utilizables.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de artefactos de investigación no se recomienda su despliegue en producción.
- El repositorio mezcla modelos reempaquetados y ajustes propios; la procedencia exacta debe consultarse en DECISIONS.md.
- No se especifican longitudes de contexto ni cuantizaciones, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/ovi-distill/olmo-local-model-copies
- Proyecto ovi-distill (referencia al fichero DECISIONS.md mencionada en la model card): no disponible como enlace directo
- OLMo (Allen Institute for AI): no disponible en la información proporcionada
