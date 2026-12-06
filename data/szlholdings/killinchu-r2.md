# SZLHOLDINGS/killinchu-r2

## Resumen

killinchu-r2 (nombre de visualización "Llamk'aq", del quechua *llamk'ay*, 'trabajar') es un adaptador LoRA de tipo PEFT desarrollado por SZL Holdings sobre el modelo base `unsloth/Qwen3.5-0.8B`. No es un modelo completo, sino un ajuste fino de bajo rango que modifica únicamente las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) del transformer subyacente. Su propósito declarado es servir como "vertical de finca" (estate-vertical) dentro de una arquitectura interna denominada a11oy-estate, orientada a tareas de agente con un patrón de diseño "fail-closed" y "attention-only" (denominado *chaski*), que restringe la capacidad del modelo de generar cargas útiles autónomas.

El adaptador se entrenó con QLoRA y rsLoRA (rank 8, alpha 16) sobre un conjunto de datos propio, `SZLHOLDINGS/szl-1-doctrine-sft`, de tan solo 59 filas y 120 pasos de entrenamiento, con una pérdida final de 1,6929. Estas cifras, extraídas del recibo de entrenamiento incluido en el repositorio, indican un ajuste muy ligero y de alcance limitado, no un modelo de propósito general. La model card insiste explícitamente en que el entrenamiento no constituye aprobación de despliegue y que el modelo no está desplegado.

La relevancia de esta ficha es más metodológica que de rendimiento: el repositorio documenta de forma inusualmente rigurosa sus recibos de entrenamiento (esquema `szl.training_receipt.v2`, estado MEASURED) y su evaluación de humo, lo que permite auditar qué se hizo y qué no. Sin embargo, no se publican resultados de benchmarks, ni especificaciones del modelo base, ni datos sobre idiomas o capacidades reales del adaptador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (rsLoRA) sobre transformer decoder-only (base Qwen3.5-0.8B); adaptador PEFT |
| Parámetros totales | No disponible (adaptador LoRA rank 8; el base declara 0,8B en el nombre del repo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el entrenamiento fue QLoRA; no se documentan formatos de inferencia) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `adapter_config.json`); PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-0.8B` (revisión `2fc06364715b967f1860aea9cf38778875588b17`) mediante rsLoRA con rango 8 y alpha 16, dirigido exclusivamente a las proyecciones de atención `q_proj`, `k_proj`, `v_proj` y `o_proj`. El entrenamiento se realizó con Unsloth (QLoRA) y semilla 20260721, sobre el dataset `SZLHOLDINGS/szl-1-doctrine-sft` (revisión `903c5e9dd8c4c88b86cbeb8ea38ae36dfa42c7fb`) más "turnos verticales gobernados". El recibo registra 59 filas, 120 pasos y una pérdida de entrenamiento de 1,6929, con estado MEASURED.

La innovación declarada no es arquitectónica sino de control: el "corte" OSINT de clase courier con patrón *chaski* limita el adaptador a atención, de modo que el runner no pueda redactar cargas útiles por sí mismo. Se trata de una restricción de diseño de seguridad del pipeline, no de una capacidad del modelo. No se documentan número de tokens de entrenamiento, composición del dataset, ni fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional (pipeline declarado: `text-generation`), limitada al dominio del dataset de ajuste.
- Ajuste orientado a "vertical de finca" dentro del ecosistema a11oy-estate de SZL Holdings.
- Patrón fail-closed y attention-only (*chaski*): el adaptador está diseñado para no generar cargas útiles de forma autónoma.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el diseño *chaski* sugiere lo contrario.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación de pipelines de ajuste fino: el repositorio sirve como ejemplo reproducible de un ciclo QLoRA + rsLoRA con recibos auditables (esquema `szl.training_receipt.v2`), útil para equipos que quieran replicar la trazabilidad de un entrenamiento.
- Auditoría de seguridad de adaptadores: el patrón *chaski* (attention-only, fail-closed) puede estudiarse como plantilla para restringir la generación autónoma de contenido en agentes.
- Prototipado de asistentes de dominio cerrado: al estar ajustado sobre 59 filas de doctrina propia, puede emplearse para validar un formato de respuesta interno antes de escalar a un modelo mayor.
- Investigación sobre ajuste de bajo rango: con rank 8 y 120 pasos, es un caso de estudio de los límites de un adaptador mínimo sobre un base de 0,8B.
- Integración en entornos de pruebas con `transformers` + `peft`: el quickstart de la model card permite cargarlo junto al base para pruebas de humo controladas.
- Docencia y formación interna: sirve para ilustrar el flujo completo de Unsloth, PEFT y publicación en el Hub con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye únicamente una evaluación de humo (`evaluations/smoke-eval-r1.json`) con estado MEASURED y "sin puntuaciones declaradas", por lo que no es posible presentar cifras de MMLU, HumanEval, GSM8K ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el base declarado es de 0,8B, lo que en la práctica lo sitúa en el rango de pocos GB en FP16, pero no se documenta.
- GPU recomendadas: no disponibles en la información proporcionada.
- ¿Cabe en GPU de consumo? No confirmado; por el tamaño del base (0,8B) es plausible, pero no se aporta dato verificable.
- Opciones de despliegue: `transformers` + `peft` según el quickstart de la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni especificaciones del base que permitan una comparación rigurosa con alternativas de la misma categoría.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| killinchu-r2 (adaptador) | No disponible (base 0,8B) | No disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador se entrenó con solo 59 filas y 120 pasos; su capacidad de generalización es muy limitada y no debe evaluarse como un modelo de propósito general.
- La model card declara explícitamente que el entrenamiento no es aprobación de despliegue y que el modelo no está desplegado; el despliegue está condicionado a revisión del propietario y a una evaluación sustantiva.
- No se publican benchmarks ni puntuaciones de la evaluación de humo, por lo que no hay evidencia de rendimiento medible.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación.
- El repositorio tiene 0,0 GB de tamaño declarado y 90 descargas, con 0 likes; la adopción externa es prácticamente nula.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (`unsloth/Qwen3.5-0.8B`) puede tener sus propias condiciones que deben verificarse por separado.
- El diseño *chaski* (attention-only) restringe deliberadamente la autonomía del modelo; no es adecuado para tareas que requieran generación libre de cargas útiles.
- La fecha de creación del repositorio (2026-11-26) y la referencia a un modelo base "Qwen3.5-0.8B" no son verificables con la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/killinchu-r2
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/killinchu-r2/blob/3825a37d53c6bc3f5d9fdeed8234f52c240d7edc/adapter-unsloth/training_receipt.json
- Evaluación de humo: https://huggingface.co/SZLHOLDINGS/killinchu-r2/blob/3825a37d53c6bc3f5d9fdeed8234f52c240d7edc/evaluations/smoke-eval-r1.json
- Repositorio GitHub: https://github.com/szl-holdings/killinchu
- Registro de activos: https://github.com/szl-holdings/szl-asset-registry
