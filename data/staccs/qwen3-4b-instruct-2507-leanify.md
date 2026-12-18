# staccs/Qwen3-4B-Instruct-2507-Leanify

## Resumen

`staccs/Qwen3-4B-Instruct-2507-Leanify` es un repositorio experimental publicado en Hugging Face por el usuario staccs que toma como base el modelo `Qwen/Qwen3-4B-Instruct-2507` (arquitectura Qwen3ForCausalLM, 4.022.468.096 parámetros en bfloat16). El autor lo etiqueta como "open bake" y, en la propia model card, reconoce que se trata de un estado de trabajo abierto: no se ha demostrado que los pesos contengan ningún circuito funcional y el repositorio no reclama los nombres "Qwencoin" ni "Leanify" hasta que se superen las pruebas de conformidad descritas en la tarjeta.

El interés del repositorio es más documental que práctico: la model card describe un andamiaje de verificación (gate de filas como `stock-loader`, `forward-reads-circuit`, `sha256-trace`, `leanify-trace`) y una lista de trabajo pendiente. En el commit actual no hay pesos modificados respecto al modelo base; el autor indica explícitamente "card revision (no weights changed)". Por tanto, a efectos de uso real, el modelo se comporta como el Qwen3-4B-Instruct-2507 original siempre que los tensores sean idénticos, algo que el propio autor no ha verificado localmente.

La relevancia ahora mismo es limitada: se trata de un experimento de investigación personal con 822 descargas y 0 likes, sin benchmarks publicados ni validación independiente. Resulta útil como ejemplo de documentación rigurosa de fallos y de buenas prácticas de trazabilidad, pero no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, `model_type: qwen3`) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | ninguno en este repo; solo safetensors en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16), 7,49 GiB en 3 ficheros; tamano del repo 13,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-4B-Instruct-2507: un transformer decoder-only de la familia `Qwen3ForCausalLM`. La model card del repositorio no detalla datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO; toda esa información corresponde al modelo base y no se reproduce aquí.

El elemento diferencial que describe el autor es un supuesto "bake" que añadiría circuitos ejecutables (SHA-256, QWork/1 y Leanify/1) dentro de los pesos, expuestos mediante llamadas a herramientas en la sintaxis nativa `qwen_hermes`/`qwen_hermes_json` (`<tool_call>{"name":...,"arguments":...}</tool_call>`). Sin embargo, la propia gate del repositorio marca `forward-reads-circuit` como **fail** y el resto de filas como **pending**, con la construcción descrita como "none: no conversion of this family has passed the gate". No hay, por tanto, innovación técnica verificada en este commit.

## Capacidades

- Generación de texto conversacional, heredada del Qwen3-4B-Instruct-2507 base.
- Razonamiento y matemáticas básicas propias de un modelo de 4B, sin datos verificados en este repositorio.
- Generación de código, sujeta a las capacidades del modelo base.
- Soporte de tool calling en el formato nativo de Qwen (`qwen_hermes`), según la model card, pero el "tool-slot" para SHA-256 y Leanify figura como trabajo pendiente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Evaluación de andamiajes de verificación de pesos: el repositorio sirve como ejemplo práctico de cómo documentar un bake fallido con una gate explícita y una work list priorizada; útil para equipos que diseñen sus propios pipelines de auditoría de checkpoints.
- Estudio de reproducibilidad en Hugging Face: los commits de upstream y bake están registrados (`cdbee75f...` y `4291ec64...`), lo que permite reproducir el estado exacto del repositorio en un análisis forense de artefactos.
- Base para experimentos de circuitos en pesos: si un investigador quiere continuar el trabajo descrito, este repo define el contrato (nombres de tensores, tool slot, conformidad SHA-256/Leanify/Node) que habría que satisfacer.
- Chat conversacional genérico: al no haberse modificado los pesos, puede usarse como el Qwen3-4B-Instruct-2507 estándar en tareas de asistente, siempre que el usuario verifique la integridad de los tensores frente al upstream.
- Referencia docente sobre licencias y atribución: el repo ilustra cómo mantener la licencia Apache 2.0 del upstream y cómo declarar no-claims explícitos.
- Pruebas de carga en `transformers`/vLLM: útil para validar que un checkpoint etiquetado como "open bake" carga correctamente con el loader estándar antes de invertir en pipelines más complejos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta 7,49 GiB de pesos y 8,62 GiB totales en bfloat16.
- GPU recomendadas: el autor indica compatibilidad con GPUs de 24 GB, 36 GB y 128 GB (Strix Halo).
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (por ejemplo RTX 3090/4090) en bfloat16; en GPUs de 12-16 GB requeriría cuantización, que este repo no incluye.
- Opciones de despliegue: `transformers` y vLLM con safetensors; no hay GGUF en el repositorio. Los loaders para ROCm, MLX y MPS están en PRs abiertos del proyecto TensorFold (PRs #4, #5 y #6) y, según el autor, aún no han generado tokens desde ningún checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| staccs/Qwen3-4B-Instruct-2507-Leanify | 4,02 B | no disponible | apache-2.0 | experimental, sin validar |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02 B | no disponible | apache-2.0 | modelo base oficial |
| Qwen3-4B (versión previa) | 4 B aprox. | no disponible | apache-2.0 | oficial |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Los pesos no han sido verificados frente al modelo base: el autor indica "no local bytes to compare" y la fila `base-identity` está en `pending`.
- La fila `forward-reads-circuit` está en `fail`: no hay evidencia de que los circuitos SHA-256, QWork/1 o Leanify/1 existan en los tensores.
- La model card retira explícitamente afirmaciones de revisiones anteriores sobre "fleet bookends", secciones de circuitos generadas y la presencia de circuitos en los pesos; no deben citarse como vigentes.
- El repositorio incluye un fichero `model-qwencoin-circuits.safetensors` que ningún manifiesto cubre, lo que complica la reproducibilidad.
- No hay plantilla de chat definida en el upstream según la model card ("Chat template: none upstream"), lo que puede afectar al comportamiento conversacional si se usa directamente con `transformers`.
- No se han publicado benchmarks, idiomas soportados ni contexto; cualquier afirmación sobre rendimiento sería especulativa.
- La licencia Apache 2.0 del upstream se mantiene, pero el uso comercial de un checkpoint no validado conlleva riesgo de comportamiento inesperado.
- El autor declara no-claims explícitos: no es un buscador de demostraciones, no es un clasificador filosófico, no es una decisión sobre axiomas, no es Mathlib ni un elaborador compilado en pesos, y no es una cadena ni un sistema de custodia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/Qwen3-4B-Instruct-2507-Leanify
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- PRs de TensorFold (ROCm, MLX, MPS): https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Radio del autor (enlace promocional de la model card): https://fullstacc.fun
- Resultados de búsqueda web sobre "STACCS": corresponden a un juego de cartas (BoardGameGeek, STICCY, Amazon) sin relación con este modelo.
