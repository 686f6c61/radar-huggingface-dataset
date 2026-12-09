# wolframko/Kordon-Shared128

## Resumen

Kordon-Shared128 es un clasificador de tokens para deteccion de informacion personal identificable (PII) y secretos, desarrollado por Roman Khomutov en el contexto de la infraestructura de IA en produccion de Winvestor. Se trata de una cabeza BiGRU con capa CRF y esquema BIOES de tan solo 3.9 MB, entrenada exclusivamente sobre la salida de interaccion tardia (late interaction) de 128 dimensiones, normalizada en L2, del encoder congelado `perplexity-ai/pplx-embed-v2-late-0.6b`. El modelo resuelve la deteccion de entidades sensibles en texto bilingue ruso/ingles sin necesidad de reentrenar el encoder subyacente.

Su relevancia reside en la demostracion de transferencia zero-shot a nivel de token entre escalas: la misma cabeza de 3.9 MB, entrenada solo con el encoder de 0.6B, se aplica directamente sobre el encoder congelado de 9B sin ningun paso de gradiente, alcanzando un 95.80% de Macro AnyF1 frente al 96.83% nativo sobre 0.6B. Este resultado sugiere que la representacion de 128 dimensiones compartida entre ambos encoders preserva la informacion necesaria para la tarea, lo que abre la puerta a cabezas ligeras reutilizables entre distintos tamanos de modelo base.

El modelo forma parte de la familia Kordon, que incluye variantes como Kordon-Probe-12M, Kordon-0.6B-Full, Kordon-MoE-GRPO y los modelos teacher de 9B y BGE, todas orientadas a deteccion de PII con bajos requisitos de computo en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiGRU + CRF con esquema BIOES, sobre embeddings de interaccion tardia de 128 dimensiones |
| Parametros totales | Cabeza de 3.9 MB (parametros exactos no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para esta variante (la familia menciona Q4 y Q8 en otros modelos) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio figura con 0.0 GB, sin pesos publicados en el momento de la consulta) |

## Arquitectura y entrenamiento

La arquitectura combina un encoder congelado de interaccion tardia (`perplexity-ai/pplx-embed-v2-late-0.6b`) que produce representaciones de 128 dimensiones normalizadas en L2, sobre las que se aplica una cabeza BiGRU seguida de una capa CRF con etiquetado BIOES. La cabeza se entrena exclusivamente sobre estas representaciones de 128 dimensiones, sin modificar el encoder, lo que reduce el coste de entrenamiento y permite reutilizar la misma cabeza con otros encoders de la misma familia que compartan el espacio de embedding.

El entrenamiento utiliza el corpus `wolframko/Kordon-Corpus-159K`, un conjunto bilingue ruso/ingles de 167.230 documentos en Parquet con 18 clases de PII y 73 etiquetas BIOES, curado con un protocolo estricto de cero filtraciones. La innovacion principal es la transferencia zero-shot cross-scale: la cabeza entrenada con el encoder de 0.6B se evalua directamente sobre el encoder de 9B congelado, sin pasos de gradiente, y las categorias semanticas mejoran en algunos casos (eGemma Secrets de 96.3% a 97.6%, PERSON_FULL de 93% a 96%, PERSON_PARTIAL de 91% a 94%). No se documentan fases de RLHF ni DPO para esta variante concreta.

## Capacidades

- Deteccion de PII y secretos a nivel de token en textos en ruso e ingles.
- Clasificacion de entidades con 18 clases de PII y 73 etiquetas BIOES.
- Transferencia zero-shot entre encoders de distinta escala (0.6B a 9B) sin reentrenamiento.
- Etiquetado de entidades nombradas (NER) orientado a privacidad.
- Capacidad de operar con una cabeza de muy bajo peso (3.9 MB) sobre un encoder compartido.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling ni agentes; es un modelo exclusivamente de clasificacion de tokens.

## Casos de uso

- Redaccion de PII en pipelines de datos: el modelo detecta nombres, identificadores y secretos en textos rusos e ingleses antes de almacenar o compartir documentos, con una cabeza de 3.9 MB que puede desplegarse junto al encoder ya existente.
- Cumplimiento normativo en atencion al cliente: permite enmascarar datos personales en transcripciones y tickets multi-turno antes de enviarlos a sistemas externos o de registrarlos.
- Deteccion de secretos en repositorios y logs: al clasificar tokens sensibles (claves, credenciales, identificadores), se integra en pipelines de CI/CD para bloquear fugas accidentales.
- Transferencia a encoders de mayor escala: equipos que ya sirven el encoder de 9B pueden reutilizar la misma cabeza sin reentrenar, reduciendo el coste de adopcion en infraestructuras existentes.
- Anonimizacion de corpus de investigacion: util para preparar datasets bilingues ruso/ingles que deban publicarse sin datos personales.
- Moderacion y auditoria de contenido: clasificacion de entidades sensibles en grandes volumenes de texto con una huella de almacenamiento minima.
- Despliegue en entornos con recursos limitados: la cabeza ligera permite ejecutar la deteccion sobre un encoder compartido en GPU o CPU sin anadir carga significativa.

## Benchmarks y rendimiento

Resultados de evaluacion sobre cuatro conjuntos de retencion (holdouts), con formato F1 / FPR / FNR:

| Encoder congelado | Pasos de gradiente | CastelStudio RU | eGemma Secrets | Hivetrace | RedMadRobot | Macro AnyF1 |
|---|---:|---|---|---|---|---:|
| `pplx-embed-v2-late-0.6b` | Nativo | 99.8 / 0.9 / 2.5 | 96.3 / 3.5 / 1.3 | 96.0 / 6.9 / 4.8 | 95.2 / 4.8 / 12.3 | 96.83% |
| `pplx-embed-v2-late-9b` | 0 (zero-shot) | 98.9 / 6.8 / 12.5 | 97.6 / 2.8 / 1.3 | 94.0 / 11.3 / 3.4 | 92.7 / 10.7 / 15.1 | 95.80% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- La cabeza pesa 3.9 MB, por lo que su VRAM adicional es practicamente despreciable.
- El coste real de inferencia lo determina el encoder congelado: `pplx-embed-v2-late-0.6b` o `pplx-embed-v2-late-9b`.
- GPU recomendadas: no disponibles de forma especifica para esta variante; la familia menciona despliegue en GPU compartida y CPU con AVX2 para modelos relacionados.
- Cabe en GPU de consumo si el encoder de 0.6B se ejecuta en cuantizacion adecuada; el encoder de 9B requiere mayor capacidad, no detallada.
- Opciones de despliegue: no se documentan frameworks concretos (vLLM, llama.cpp, Ollama, TGI) para esta variante.
- Latencia y throughput: no disponibles para esta variante; otros modelos de la familia reportan cifras de 22.3 ms y 2.023 tok/s en CPU, pero no son extrapolables.

## Comparativa con modelos similares

| Modelo | Arquitectura / rol | Huella | Macro AnyF1 | Modo de servicio |
|---|---|---|---|---|
| Kordon-Shared128 | Cabeza BiGRU+CRF sobre late-interaction 128-d | 3.9 MB | 96.83% (0.6B) / 95.80% (9B zero-shot) | Cabeza compartida entre escalas |
| Kordon-Probe-12M | Encoder 0.6B congelado + BiGRU+CRF de 2 capas | 12.5 MB cabeza / 372 MiB CPU Q4 | 97.80% (BF16) / 97.55% (CPU Q4) | GPU compartida / CPU AVX2 |
| Kordon-0.6B-Full | Qwen3.5 Hybrid de 12 capas + CRF | 239M act. / 480 MiB Q8 / 366 MiB Q4 | 97.70% (BF16) / 97.28% (CPU Q8) | GPU / CPU rapida |
| Kordon-MoE-GRPO | MoE disperso de 50M activos + GRPO a nivel de documento | 1.016 MiB CPU Q4_0 | 97.03% solo / 97.10% hibrido | CPU sin VRAM |

Kordon-Shared128 destaca por su huella minima y su capacidad de transferencia entre escalas, a costa de un Macro AnyF1 ligeramente inferior al de las variantes Probe y Full dentro de la misma familia.

## Limitaciones y advertencias

- El modelo solo cubre ruso e ingles; no se documenta soporte para otros idiomas.
- Es un clasificador de tokens, no un modelo generativo: no puede usarse para generacion, razonamiento ni tool calling.
- El rendimiento zero-shot sobre el encoder de 9B presenta mayor FNR en algunos conjuntos (CastelStudio RU 12.5, RedMadRobot 15.1), lo que implica riesgo de falsos negativos en produccion.
- El repositorio figura con 0.0 GB y sin descargas ni likes en el momento de la consulta, por lo que la disponibilidad de pesos no esta confirmada.
- No se documentan sesgos especificos ni tasas de alucinacion (no aplica al ser clasificacion), pero la calidad depende del corpus Kordon-Corpus-159K y de su curacion.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los encoders base (`perplexity-ai/pplx-embed-v2-late-0.6b` y `-9b`) antes de desplegar en produccion.
- No se dispone de informacion sobre longitud de contexto ni sobre cuantizaciones soportadas para esta variante concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/Kordon-Shared128
- Paper tecnico: https://huggingface.co/wolframko/Kordon-Probe-12M/blob/main/paper/kordon_paper.pdf
- Dataset Kordon-Corpus-159K: https://huggingface.co/datasets/wolframko/Kordon-Corpus-159K
- Kordon-Probe-12M: https://huggingface.co/wolframko/Kordon-Probe-12M
- Kordon-0.6B-Full: https://huggingface.co/wolframko/Kordon-0.6B-Full
- Kordon-MoE-GRPO: https://huggingface.co/wolframko/Kordon-MoE-GRPO
- Kordon-Teacher-9B: https://huggingface.co/wolframko/Kordon-Teacher-9B
- Kordon-Teacher-BGE: https://huggingface.co/wolframko/Kordon-Teacher-BGE
- Winvestor: https://winvestor.ru/
- Encoder base 0.6B: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b
- Encoder base 9B: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-9b
