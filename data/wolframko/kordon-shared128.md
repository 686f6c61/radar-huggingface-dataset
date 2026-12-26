# wolframko/Kordon-Shared128

## Resumen

Kordon-Shared128 es una cabeza de etiquetado de tokens (token classification) de apenas 3,9 MB basada en BiGRU + CRF con esquema BIOES, entrenada exclusivamente sobre la salida de interacción tardía (late interaction) L2-normalizada de 128 dimensiones del encoder congelado `perplexity-ai/pplx-embed-v2-late-0.6b`. La desarrollan Roman Khomutov (Winvestor, DSTU) y Artem Parshin (DSTU) dentro de la familia Kordon, orientada a detección de PII, secretos y entidades nombradas en entornos de producción con coste mínimo.

Su aportación principal es la transferencia entre escalas en modo zero-shot: la misma cabeza de 3,9 MB entrenada sobre el encoder de 0,6B funciona directamente sobre el encoder congelado de 9B sin ningún paso de gradiente, manteniendo un 95,80 % de Macro AnyF1. Esto permite reutilizar una única cabeza ligera con encoders de distinta capacidad, eligiendo el compromiso latencia/calidad sin reentrenar.

El modelo está pensado para despliegue en CPU (AVX2, sin VRAM) y para servir como componente compartido en pipelines de privacidad y anonimización bilingües ruso/inglés. Es relevante ahora porque demuestra que detectores de PII competitivos pueden construirse con cabezas de pocos megabytes sobre embeddings congelados, reduciendo drásticamente los requisitos de infraestructura frente a modelos de clasificación de tokens de cientos de millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiGRU + CRF con esquema BIOES sobre salida de interacción tardía L2-normalizada de 128 dimensiones |
| Parametros totales | No disponible de forma explícita; peso del repositorio de 3,9 MB (cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del encoder base `pplx-embed-v2-late-0.6b` / `9b`, no especificada en la información) |
| Tipos de cuantizacion | No disponible para esta cabeza; el repositorio no declara cuantizaciones |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible explícitamente; el repositorio ocupa 0,0 GB y el modelo declara 3,9 MB de pesos |

## Arquitectura y entrenamiento

Kordon-Shared128 es una cabeza de clasificación de tokens formada por una BiGRU seguida de una capa CRF con etiquetado BIOES (73 etiquetas sobre 18 clases de PII, según la descripción del corpus asociado). La entrada no es texto bruto sino el vector de interacción tardía de 128 dimensiones, normalizado en L2, producido por el encoder congelado `perplexity-ai/pplx-embed-v2-late-0.6b`. El entrenamiento se realizó únicamente sobre esa representación del encoder de 0,6B.

El resultado destacado es la transferencia cross-scale zero-shot: la cabeza entrenada sobre el encoder de 0,6B se aplica sin ajuste alguno (0 pasos de gradiente) sobre `perplexity-ai/pplx-embed-v2-late-9b`, obteniendo 95,80 % de Macro AnyF1 frente al 96,83 % nativo sobre 0,6B. Algunas categorías semánticas mejoran al pasar al encoder mayor: eGemma Secrets sube de 96,3 a 97,6 (+1,3 pp), PERSON_FULL de 93 a 96 (+3,0 pp) y PERSON_PARTIAL de 91 a 94 (+3,0 pp). No se declara en la información disponible si hubo RLHF, DPO u otro tipo de alineación, ni el volumen exacto de tokens de entrenamiento (el corpus asociado, `wolframko/Kordon-Corpus-159K`, contiene 167.230 documentos en parquet).

## Capacidades

- Detección de información personal identificable (PII) a nivel de token con etiquetado BIOES y 18 clases de PII.
- Detección de secretos y credenciales (evaluada en el conjunto eGemma Secrets).
- Reconocimiento de entidades nombradas (NER) y clasificación de tokens en general.
- Transferencia zero-shot entre escalas de encoder (0,6B y 9B) con una sola cabeza compartida de 128 dimensiones.
- Capacidad multilingüe limitada a ruso e inglés.
- Soporte de razonamiento multi-paso o tool calling: no disponible (es un clasificador de tokens, no un modelo generativo).
- Capacidades de visión, audio o thinking mode: no disponibles.

## Casos de uso

- Anonimización de datos antes de entrenar o evaluar modelos: el detector marca spans de PII en documentos rusos e ingleses y permite enmascararlos antes de que el texto salga del entorno controlado.
- Filtrado de secretos en pipelines de CI/CD: integrado como paso previo al commit o a la publicación, detecta credenciales y claves en logs, diffs y ficheros de configuración.
- Enmascarado de PII en bases de datos de atención al cliente o soporte: procesa tickets y transcripciones en lote con un coste de cómputo mínimo al ejecutarse en CPU.
- Cumplimiento normativo (GDPR/152-FZ) en sistemas documentales: auditing de documentos que contienen nombres completos (PERSON_FULL, PERSON_PARTIAL), con umbral de detección ajustable desde la CRF.
- Redacción de registros (logs) de aplicaciones: elimina correos, teléfonos y tokens sensibles en pipeline de ingesta en streaming con latencia de milisegundos por documento.
- Preprocesado para modelos grandes: como filtro barato que decide qué documentos requieren revisión humana o un modelo de mayor capacidad, aprovechando la transferencia zero-shot al encoder de 9B cuando se necesita más precisión.
- Clasificación de tokens bilingüe RU/EN en productos multiidioma: una única cabeza sirve para ambos idiomas y para dos escalas de encoder, simplificando el despliegue.

## Benchmarks y rendimiento

Resultados declarados en la model card (formato valor / precisión / recall no especificado explícitamente; se muestran las tres cifras tal como aparecen en la tabla original):

| Encoder congelado | Pasos de gradiente en destino | CastelStudio RU | eGemma Secrets | Hivetrace | RedMadRobot | Macro AnyF1 |
|---|---:|---|---|---|---|---:|
| `pplx-embed-v2-late-0.6b` | Nativo | 99,8 / 0,9 / 2,5 | 96,3 / 3,5 / 1,3 | 96,0 / 6,9 / 4,8 | 95,2 / 4,8 / 12,3 | 96,83 % |
| `pplx-embed-v2-late-9b` | 0 (zero-shot) | 98,9 / 6,8 / 12,5 | 97,6 / 2,8 / 1,3 | 94,0 / 11,3 / 3,4 | 92,7 / 10,7 / 15,1 | 95,80 % |

No se han publicado resultados de MMLU, HumanEval o GSM8K, ya que no es un modelo generativo. No se han publicado otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la cabeza pesa 3,9 MB y se ejecuta sobre el encoder congelado, por lo que la VRAM depende enteramente de `pplx-embed-v2-late-0.6b` o `9b`.
- GPU recomendadas: no disponibles en la información; la familia Kordon indica modos de servicio en GPU compartida y en CPU AVX2 sin VRAM para modelos hermanos.
- Cabe en GPU de consumo: sí, la cabeza (3,9 MB) cabe en cualquier GPU de consumo; el requisito real viene del encoder base.
- Opciones de despliegue: no se listan explícitamente para esta variante (la familia Kordon menciona servicio en CPU con AVX2 y GPU compartida; no se confirman vLLM, llama.cpp ni Ollama).
- Latencia y throughput estimados: no disponibles para Kordon-Shared128 (otros modelos de la familia reportan 10–60 ms por documento en CPU, pero no deben extrapolarse a este modelo).

## Comparativa con modelos similares

| Modelo | Arquitectura / rol | Huella | Macro AnyF1 (4 holdouts) | Modo de servicio | Licencia |
|---|---|---:|---:|---|---|
| Kordon-Shared128 | Cabeza BiGRU+CRF sobre late-interaction 128-d congelada | 3,9 MB (cabeza) | 96,83 % (0,6B) / 95,80 % (9B zero-shot) | Cabeza compartida 0,6B/9B | Apache-2.0 |
| Kordon-Probe-12M | `pplx-0.6b` congelado + BiGRU+CRF de 2 capas | 12,5 MB cabeza / 372 MiB CPU Q4 | 97,80 % (BF16) / 97,55 % (CPU Q4) | GPU compartida / CPU AVX2 0-VRAM | no disponible en la información |
| Kordon-0.6B-Full | Qwen3.5 Hybrid de 12 capas con FT completo + CRF | 239M activos / 480 MiB Q8 / 366 MiB Q4 | 97,70 % (BF16) / 97,28 % (CPU Q8) | GPU / CPU rápida (22,3 ms a 32h, 2.023 tok/s) | no disponible en la información |
| Kordon-MoE-GRPO | MoE disperso de 50M activos + GRPO a nivel de documento | 1.016 MiB CPU Q4_0 | 97,03 % solo / 97,10 % híbrido | CPU 0-VRAM | no disponible en la información |

Kordon-Shared128 es la variante más pequeña de la familia y la única con transferencia zero-shot declarada entre escalas de encoder; Kordon-Probe-12M y Kordon-0.6B-Full ofrecen mayor Macro AnyF1 a cambio de mayor huella.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información; el entrenamiento se limita a corpus ruso e inglés, por lo que el rendimiento fuera de esos idiomas no está garantizado.
- Riesgo de alucinación: no aplica en el sentido generativo (es un clasificador de tokens), pero sí existe riesgo de falsos positivos y falsos negativos; la tabla de evaluación reporta precisiones/recalls dispares por conjunto (por ejemplo, Hivetrace 6,9 / 4,8 sobre 0,6B y 11,3 / 3,4 sobre 9B).
- Limitaciones de contexto o idioma: solo ruso e inglés; la longitud de contexto efectiva depende del encoder base y no se especifica.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la sección 4(d) obliga a conservar `LICENSE` y `NOTICE` en redistribuciones y derivados; se solicita atribución a Roman Khomutov y Artem Parshin y enlace al repositorio.
- Caveats para producción: el modelo depende de un encoder congelado concreto (versiones `pplx-embed-v2-late-0.6b`/`9b`); cambiar de encoder o de versión invalida las garantías de transferencia. No se detallan cuantizaciones soportadas ni formatos de pesos, lo que puede complicar la integración con servidores de inferencia estándar. El repositorio no declara parámetros totales ni longitud de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/wolframko/Kordon-Shared128
- Colección Kordon: https://huggingface.co/collections/wolframko/kordon-6b1957975888c954eca76f64
- Dataset Kordon-Corpus-159K: https://huggingface.co/datasets/wolframko/Kordon-Corpus-159K
- Modelo hermano Kordon-Probe-12M: https://huggingface.co/wolframko/Kordon-Probe-12M
- Modelo hermano Kordon-0.6B-Full: https://huggingface.co/wolframko/Kordon-0.6B-Full
- Modelo hermano Kordon-MoE-GRPO: https://huggingface.co/wolframko/Kordon-MoE-GRPO
- Modelo hermano Kordon-Teacher-9B: https://huggingface.co/wolframko/Kordon-Teacher-9B
- Modelo hermano Kordon-Teacher-BGE: https://huggingface.co/wolframko/Kordon-Teacher-BGE
- Paper técnico: https://huggingface.co/wolframko/Kordon-Probe-12M/blob/main/paper/kordon_paper.pdf
- Autor Roman Khomutov: https://huggingface.co/wolframko
- Autor Artem Parshin: https://huggingface.co/apararti
- Winvestor: https://winvestor.ru/
