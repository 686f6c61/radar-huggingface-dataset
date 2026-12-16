# Suvir-Misra/Nyaya-Trinity-V8-Arbiter-Fused

## Resumen

Nyaya-Trinity-V8-Arbiter-Fused es un modelo derivado de `arcee-ai/Trinity-Nano-Base` (arquitectura `AfmoeForCausalLM`, del tipo mixture-of-experts) publicado por el usuario Suvir-Misra. Consiste en una fusión en 4 bits para MLX que integra un experto adicional denominado `expert43_arbiter` (arbitro legal final) junto con `expert42_critique` (experto de crítica de borradores) y un almacén de 2.407 resúmenes de sentencias del Tribunal Supremo de la India (`sc_case_store`). El objetivo declarado es el razonamiento jurídico sobre derecho indio, con énfasis en tareas de cribado lógico y verificación de coherencia contrafactual.

El modelo se distribuye como un repositorio de 3,5 GB en formato safetensors con cuantización de 4 bits, etiquetado para la librería MLX (entorno de Apple Silicon) y con código personalizado (`custom_code`). La licencia declarada es Apache 2.0. No se han publicado datos sobre número de parámetros totales ni activos, longitud de contexto o idiomas soportados más allá de las etiquetas del repositorio.

Su relevancia es acotada: se trata de un experimento de fusión de expertos sobre un modelo base pequeño, con métricas internas declaradas por el autor (no verificadas de forma independiente) y sin descargas ni valoraciones en el momento de la consulta. Resulta útil como referencia para quien investigue técnicas de fusión de expertos en arquitecturas MoE aplicadas a dominios legales, pero no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AfmoeForCausalLM (mixture-of-experts, según el modelo base `arcee-ai/Trinity-Nano-Base`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4 bits) |

## Arquitectura y entrenamiento

El modelo parte de `arcee-ai/Trinity-Nano-Base`, un transformer de tipo mixture-of-experts identificado en el repositorio como `AfmoeForCausalLM`. Sobre esa base, el autor ha realizado una fusión en 4 bits para el runtime MLX que incorpora un experto adicional (`expert43_arbiter`, descrito como árbitro legal final) y un experto de crítica (`expert42_critique`), además de empaquetar un almacén de 2.407 resúmenes de sentencias del Tribunal Supremo de la India (`sc_case_store`). El repositorio incluye código personalizado (`custom_code`), lo que implica que la carga del modelo requiere confiar en la implementación proporcionada por el autor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. Tampoco se documentan innovaciones técnicas concretas más allá de la propia fusión de expertos y el uso de cuantización de 4 bits para MLX. El autor declara métricas de evaluación en la model card, pero no se describe la metodología de entrenamiento ni el procedimiento de fusión.

## Capacidades

- Razonamiento jurídico sobre derecho indio, orientado a tareas de cribado lógico y verificación de coherencia en casos legales.
- Arbitraje final de respuestas legales mediante el experto `expert43_arbiter`.
- Crítica de borradores mediante el experto `expert42_critique`, con detección de validez, errores y alcance según las métricas declaradas por el autor.
- Consistencia contrafactual de tres vías, evaluada por el autor con 12/12 grupos consistentes.
- Recuperación de resúmenes de sentencias del Tribunal Supremo de la India a través del almacén `sc_case_store` (2.407 entradas).
- Soporte de pipeline integrado (`v8/run.py`) que combina árbitro y crítico.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles; las etiquetas del repositorio no especifican idiomas.

## Casos de uso

- Cribado lógico de casos legales: el modelo puede utilizarse para filtrar supuestos jurídicos según reglas lógicas predefinidas, aprovechando las métricas declaradas de 36/36 en el conjunto `cpc_13_foreign`.
- Verificación de coherencia contrafactual: útil para comprobar si una conclusión legal se mantiene al modificar premisas, gracias a los 12/12 grupos consistentes declarados por el autor.
- Crítica automatizada de borradores jurídicos: el experto `expert42_critique` permite señalar errores de validez, alcance o fundamento en textos legales preliminares antes de su revisión humana.
- Recuperación de jurisprudencia: el almacén `sc_case_store` con 2.407 resúmenes de sentencias del Tribunal Supremo de la India sirve como base para consultas sobre precedentes.
- Investigación en fusión de expertos: el repositorio es un caso práctico de cómo fusionar expertos especializados en un modelo MoE base y cuantizarlo a 4 bits para MLX.
- Experimentación en entornos Apple Silicon: al estar empaquetado para MLX, permite probar pipelines legales en equipos con chips de Apple sin necesidad de GPU dedicada.
- Evaluación comparativa de técnicas de arbitraje y crítica: el pipeline `v8/run.py` puede servir como referencia para diseñar sistemas de verificación en dos etapas (crítico y árbitro).

## Benchmarks y rendimiento

Los siguientes resultados han sido declarados por el autor en la model card y no han sido verificados de forma independiente:

| Benchmark | Resultado |
|---|---|
| Cribado lógico `cpc_13_foreign` (held-out) | 36/36 (100,0 %) |
| Grupos de consistencia contrafactual de tres vías | 12/12 (100,0 %), frente a 0/12 en V6 |
| Benchmark simbólico/lógico V6/V8 de 90 ítems | 80/90 (88,9 %) en el punto de control CF; pico de 81/90 (90,0 %) |
| Crítica de borradores (`expert42_critique`, `cpc_13_foreign` held-out) | 51/54 (94,4 %): 18/18 válidos, 18/18 errores, 15/18 alcance |
| Pipeline integrado V8 (`v8/run.py`) | 6/6 (100,0 %) de acuerdo del árbitro en casos emparejados `cgst_17_5_a`, `contract_23_unlawful` y `cpc_13_foreign` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 3,5 GB en disco con cuantización de 4 bits, pero el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible. El modelo está empaquetado para MLX, lo que implica ejecución en Apple Silicon (chips M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante memoria unificada.
- Compatibilidad con GPU consumer: no confirmada. Al ser un formato MLX, no es directamente ejecutable en GPUs NVIDIA o AMD sin conversión previa a otro formato.
- Opciones de despliegue: MLX (librería declarada en el repositorio). No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nyaya-Trinity-V8-Arbiter-Fused | no disponible | no disponible | Métricas internas del autor (ver sección de benchmarks) | Apache 2.0 | MLX, 4 bits, safetensors |
| arcee-ai/Trinity-Nano-Base (modelo base) | no disponible | no disponible | no disponible | no disponible | safetensors |
| Alternativas de razonamiento legal en abierto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría (razonamiento legal en abierto o fusiones MoE especializadas). El único comparable directo identificable es el modelo base `arcee-ai/Trinity-Nano-Base`, del que no se han proporcionado especificaciones detalladas en la información disponible.

## Limitaciones y advertencias

- Métricas no verificadas: todos los resultados de benchmarks proceden de la model card del autor y no cuentan con validación independiente.
- Sesgos conocidos: no documentados. Al estar orientado al derecho indio, es previsible un sesgo hacia el marco jurídico de la India, aunque no se cuantifica.
- Riesgo de alucinación: no evaluado en la información disponible. En dominios legales, la ausencia de verificación independiente es un riesgo relevante.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados, lo que impide garantizar su comportamiento en castellano u otros idiomas distintos del inglés o el hindi.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio incluye `custom_code`, por lo que la carga del modelo requiere confiar en la implementación del autor.
- Dependencia de MLX: el formato está orientado a Apple Silicon; su uso en infraestructura con GPU NVIDIA requiere conversión y validación adicionales.
- Madurez del proyecto: 0 descargas y 0 valoraciones en el momento de la consulta, sin pipeline declarado, lo que sugiere un estado experimental.
- El almacén `sc_case_store` contiene 2.407 resúmenes de sentencias; su cobertura y actualización no están documentadas.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integración en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/Suvir-Misra/Nyaya-Trinity-V8-Arbiter-Fused
- Modelo base: https://huggingface.co/arcee-ai/Trinity-Nano-Base
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
