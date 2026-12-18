# wolframko/Kordon-Shared128

## Resumen

Kordon-Shared128 es una cabeza de clasificación de tokens (BiGRU + CRF con esquema BIOES) de 3,9 MB entrenada por Roman Khomutov (Winvestor) y Artem Parshin (DSTU) como parte de la familia de modelos Kordon para detección de PII y secretos. La cabeza opera exclusivamente sobre la salida de interacción tardía normalizada L2 de 128 dimensiones del encoder congelado `perplexity-ai/pplx-embed-v2-late-0.6b`, lo que permite reutilizarla sin reentrenamiento sobre el encoder mayor `pplx-embed-v2-late-9b`.

Su relevancia radica en la transferencia cross-scale zero-shot: la misma cabeza de 3,9 MB obtiene 96,83 % Macro AnyF1 sobre el encoder de 0,6B y 95,80 % sobre el de 9B con cero pasos de gradiente, lo que demuestra que las representaciones de interacción tardía de ambos encoders comparten un espacio utilizable por un clasificador muy pequeño. Está orientada a despliegues de privacidad con huella mínima de memoria y soporte bilingüe ruso/inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiGRU + CRF con etiquetado BIOES sobre embeddings de interacción tardía (128-d, L2-normalizados) |
| Parametros totales | No disponible (cabeza de 3,9 MB; el encoder base no se incluye en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del encoder `pplx-embed-v2-late-0.6b`) |
| Tipos de cuantizacion | No disponible para la cabeza; el modelo base soporta cuantización (referencias a Q4/Q8 en la familia) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (tamaño del repo: 0,0 GB según Hugging Face; la cabeza ocupa 3,9 MB) |

## Arquitectura y entrenamiento

La cabeza es un clasificador de secuencias BiGRU seguido de una capa CRF con esquema BIOES, que consume únicamente la representación de interacción tardía de 128 dimensiones (normalizada L2) producida por el encoder congelado `perplexity-ai/pplx-embed-v2-late-0.6b`. El entrenamiento se realizó sobre el corpus `wolframko/Kordon-Corpus-159K` (167.230 documentos bilingües RU/EN con 18 clases de PII y 73 etiquetas BIOES, según la descripción de la familia).

La innovación principal es la transferencia zero-shot entre escalas: al compartir el espacio de embeddings de interacción tardía entre el encoder de 0,6B y el de 9B, la misma cabeza entrenada solo con el de 0,6B funciona sobre el de 9B sin ningún paso de gradiente adicional, con mejoras en categorías semánticas como eGemma Secrets (96,3 % → 97,6 %) y PERSON_FULL (93 % → 96 %). No se mencionan detalles sobre RLHF/DPO ni sobre el proceso de curación del corpus más allá de la referencia al dataset.

## Capacidades

- Detección de PII (información personal identificable) a nivel de token con etiquetado BIOES.
- Detección de secretos (credenciales, claves) en texto, evaluada en el conjunto eGemma Secrets.
- Reconocimiento de entidades nombradas (NER) bilingüe ruso/inglés.
- Transferencia zero-shot cross-scale: la misma cabeza sirve para encoders de 0,6B y 9B.
- Clasificación de tokens con restricciones de secuencia mediante CRF.
- No se mencionan capacidades de generación de texto, tool calling, agentes, visión ni audio: es un modelo exclusivamente discriminativo de etiquetado de tokens.

## Casos de uso

- Redacción de PII en pipelines de datos: el modelo etiqueta nombres, identificadores y secretos en documentos RU/EN antes de almacenarlos o enviarlos a terceros, con una cabeza de solo 3,9 MB que puede ejecutarse junto a cualquier encoder compatible.
- Cumplimiento normativo y auditoría de logs: integrado como paso de preprocesado en sistemas de registro para marcar datos personales en tiempo real sin requerir GPU dedicada.
- Detección de fugas de credenciales en repositorios y tickets: el conjunto eGemma Secrets y el etiquetado BIOES permiten localizar claves y tokens en texto libre bilingüe.
- Migración entre encoders sin reentrenamiento: equipos que ya usan `pplx-embed-v2-late-0.6b` pueden cambiar a `pplx-embed-v2-late-9b` manteniendo la misma cabeza y sin reanotar datos, gracias a la transferencia zero-shot.
- Anonimización previa a modelos de lenguaje: como filtro de entrada en pipelines de LLM para eliminar PII antes de enviar prompts a APIs externas.
- Clasificación de entidades en atención al cliente: extracción de nombres y datos de contacto en conversaciones multi-turno RU/EN con un coste de memoria mínimo.

## Benchmarks y rendimiento

Resultados publicados en la model card (formato: AnyF1 / FPR / FNR, según la tabla del autor):

| Encoder congelado | Pasos de gradiente | CastelStudio RU | eGemma Secrets | Hivetrace | RedMadRobot | Macro AnyF1 |
|---|---:|---|---|---|---|---:|
| `pplx-embed-v2-late-0.6b` | Nativo | 99,8 / 0,9 / 2,5 | 96,3 / 3,5 / 1,3 | 96,0 / 6,9 / 4,8 | 95,2 / 4,8 / 12,3 | 96,83 % |
| `pplx-embed-v2-late-9b` | 0 (zero-shot) | 98,9 / 6,8 / 12,5 | 97,6 / 2,8 / 1,3 | 94,0 / 11,3 / 3,4 | 92,7 / 10,7 / 15,1 | 95,80 % |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, que no aplican a un modelo de etiquetado de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: la cabeza ocupa 3,9 MB; el consumo real lo determina el encoder congelado (`pplx-embed-v2-late-0.6b` o `pplx-embed-v2-late-9b`), cuyo requisito no se detalla en la información disponible.
- GPU recomendadas: no disponible para la cabeza; el modelo está diseñado para compartir GPU con el encoder o ejecutarse en CPU junto a él.
- Cabeza en consumer GPU: sí, 3,9 MB cabe en cualquier GPU; el encoder base condiciona el requisito total.
- Opciones de despliegue: no se especifican en la información disponible (la familia menciona despliegue en CPU con kernels AVX2 para otros modelos, pero no para esta cabeza).
- Latencia y throughput: no disponible para Kordon-Shared128; la familia reporta 26,8–59,7 ms en CPU AVX2 para `Kordon-Probe-12M`, como referencia.

## Comparativa con modelos similares

| Modelo | Arquitectura / rol | Huella | Macro AnyF1 | Modo de servicio |
|---|---|---:|---:|---|
| Kordon-Shared128 | Cabeza BiGRU+CRF sobre 128-d late-interaction | 3,9 MB | 96,83 % (0,6B) / 95,80 % (9B zero-shot) | Cabeza compartida cross-scale 0,6B/9B |
| Kordon-Probe-12M | `pplx-0.6b` congelado + BiGRU+CRF de 2 capas | 12,5 MB cabeza / 372 MiB CPU Q4 | 97,80 % (BF16) / 97,55 % (CPU Q4) | GPU compartida / CPU AVX2 sin VRAM |
| Kordon-0.6B-Full | Qwen3.5 Hybrid de 12 capas con FT completo + CRF | 239M activos / 480 MiB Q8 | 97,70 % (BF16) / 97,28 % (CPU Q8) | GPU / CPU rápida |
| Kordon-MoE-GRPO | MoE disperso de 50M activos + GRPO a nivel de documento | 1.016 MiB CPU Q4_0 | 97,03 % solo / 97,10 % híbrido | CPU sin VRAM |

## Limitaciones y advertencias

- Solo cubre ruso e inglés; no hay evidencia de rendimiento en otros idiomas.
- El rendimiento en el encoder de 9B es zero-shot: aunque la media es alta, el FNR en RedMadRobot sube a 15,1 y el FPR en Hivetrace a 11,3, peores que en el encoder nativo de 0,6B.
- El modelo es una cabeza de clasificación: no genera texto ni razona; cualquier uso generativo requiere un modelo adicional.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí hay riesgo de falsos positivos y negativos en la detección de PII y secretos, con impacto directo en privacidad.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; verificar obligaciones de la licencia del encoder base (`perplexity-ai/pplx-embed-v2-late-*`).
- El repositorio figura con 0,0 GB y 0 descargas: no hay evidencia de uso en producción ni de mantenimiento continuado.
- La información sobre cuantización, formato de pesos y contexto del encoder no está disponible en la ficha del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/Kordon-Shared128
- Dataset: https://huggingface.co/datasets/wolframko/Kordon-Corpus-159K
- Paper técnico: https://huggingface.co/wolframko/Kordon-Probe-12M/blob/main/paper/kordon_paper.pdf
- Kordon-Probe-12M: https://huggingface.co/wolframko/Kordon-Probe-12M
- Kordon-0.6B-Full: https://huggingface.co/wolframko/Kordon-0.6B-Full
- Kordon-MoE-GRPO: https://huggingface.co/wolframko/Kordon-MoE-GRPO
- Kordon-Teacher-9B: https://huggingface.co/wolframko/Kordon-Teacher-9B
- Kordon-Teacher-BGE: https://huggingface.co/wolframko/Kordon-Teacher-BGE
- Perfil del coautor: https://huggingface.co/apararti
- Winvestor: https://winvestor.ru/
