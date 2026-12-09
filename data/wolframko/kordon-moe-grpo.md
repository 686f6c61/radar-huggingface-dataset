# wolframko/Kordon-MoE-GRPO

## Resumen

Kordon-MoE-GRPO es un modelo de detección de información personal identificable (PII) y secretos, desarrollado por Roman Khomutov dentro de la infraestructura de IA de producción de Winvestor. Se trata de un modelo de arquitectura `OpenAIPrivacyFilter` con mezcla de expertos (MoE) dispersa, con aproximadamente 1.400 millones de parámetros totales y unos 50 millones de parámetros activos por token, afinado a partir de `openai/privacy-filter`. Su tarea es la clasificación de tokens (token-classification) para etiquetar entidades PII y secretos en documentos en ruso e inglés.

El modelo se entrena en dos etapas: primero una destilación alineada a nivel de carácter desde un ensamble profesor de 9B (Kordon-3Ens) y después un aprendizaje por refuerzo GRPO a nivel de documento (G=16 trayectorias, β_KL=0.04) que optimiza la recuperación de entidades sin fugas y la precisión en documentos limpios. El resultado es un modelo pensado para inferencia en CPU sin VRAM, con un binario Q4_0 de 1.016 MiB que procesa documentos de 256 a 512 tokens en 139-289 ms sobre 20 hilos de CPU.

Su relevancia radica en que ofrece una alternativa de bajísimo coste computacional a los LLM de gran tamaño para tareas de anonimización y cumplimiento de privacidad, con métricas competitivas (97,03% Macro AnyF1 en cuatro holdouts y 0,0% de falsos positivos en documentos limpios) y una reducción de 10 a 18 veces en falsos positivos huérfanos frente a baselines open source en un benchmark empresarial de 500 documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa sobre arquitectura `OpenAIPrivacyFilter` (transformer con mezcla de expertos) |
| Parametros totales | 1.399.512.505 (~1,4B) |
| Parametros activos | ~50M por token |
| Longitud de contexto | no disponible (evaluado con documentos de 256-512 tokens) |
| Tipos de cuantizacion | Q4_0 (binario CPU `opfbin`); checkpoint completo en safetensors (precisión original) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint HF) y `opfbin` Q4_0 (binario CPU listo para ejecutar) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos dispersa sobre la base `OpenAIPrivacyFilter`, con aproximadamente 1.400 millones de parámetros totales pero solo unos 50 millones activos por token, lo que reduce drásticamente el coste de cómputo en inferencia. La cabeza de salida es de clasificación de tokens con etiquetado BIOES (73 etiquetas BIOES sobre 18 clases de PII), y el checkpoint incluye ficheros de sesgos y calibración de Viterbi (`viterbi_biases.json`, `viterbi_calibration.json`) para decodificación estructurada de secuencias.

El entrenamiento se estructura en dos etapas. La primera es una destilación alineada a nivel de carácter desde un ensamble profesor de tres arquitecturas de 9B (Kordon-3Ens), usando el corpus bilingüe RU/EN `wolframko/Kordon-Corpus-159K` (167.230 documentos, con protocolo estricto de cero fugas). La segunda etapa aplica GRPO (Group Relative Policy Optimization) a nivel de documento, con G=16 trayectorias y β_KL=0.04, optimizando simultáneamente la recuperación de entidades sin fugas y la precisión en documentos limpios (zero-FP). El repositorio incluye además un motor de inferencia en C++ con AVX2 (`engine/opf_engine.cpp`) y un empaquetador (`engine/pack_model.py`) para ejecución en CPU.

## Capacidades

- Detección y clasificación de PII en texto: 18 clases de entidades y 73 etiquetas BIOES.
- Detección de secretos (secrets-detection) además de PII convencional.
- Reconocimiento de entidades nombradas (NER) orientado a privacidad.
- Procesamiento bilingüe ruso-inglés.
- Inferencia en CPU sin VRAM (0 VRAM) mediante binario Q4_0 y motor AVX2.
- Decodificación estructurada con Viterbi sobre sesgos calibrados.
- Modo de precisión ajustada (`v5_precision`) orientado a minimizar falsos positivos huérfanos.
- Procesamiento de documentos de longitud media (256-512 tokens) con latencias de 139-289 ms en 20 hilos de CPU.

## Casos de uso

- Anonimización de documentos antes de almacenamiento o compartición: el modelo etiqueta entidades PII (nombres, direcciones, identificadores) en documentos RU/EN para su enmascaramiento previo a persistencia, con 0,0% de falsos positivos en documentos limpios según la model card.
- Cumplimiento normativo de privacidad en pipelines de datos: integrado como paso de token-classification en ETL para detectar y marcar PII antes de que los datos entren en lagos de datos o sistemas analíticos, aprovechando la licencia Apache 2.0 para uso comercial.
- Detección de secretos en repositorios y logs: el tag `secrets-detection` y el holdout eGemma Secrets (98,0% AnyF1) lo hacen adecuado para escanear código y registros en busca de claves y credenciales filtradas.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con un binario Q4_0 de 1.016 MiB y 0 VRAM, es viable en servidores de bajo coste o en el borde, con latencias de 139-289 ms por documento de 256-512 tokens.
- Filtrado previo a LLM en pipelines RAG: usar el modelo como primera barrera para redactar PII de los documentos antes de enviarlos a un LLM de gran tamaño, reduciendo riesgo de fuga y coste.
- Moderación y auditoría de conversaciones: clasificación de tokens en diálogos multi-turno para detectar datos personales compartidos por usuarios en sistemas de atención al cliente en ruso e inglés.
- Preprocesamiento para entrenamiento de modelos: generación de etiquetas PII de alta precisión (96,4% de precisión de consenso en el checkpoint `v5_precision`) para curar datasets de entrenamiento sin fugas.

## Benchmarks y rendimiento

Resultados publicados en la model card (checkpoint Q4_0 en CPU, formato `AnyF1 / FPR / ?` según la tabla original; se reproduce la tabla tal cual):

| Checkpoint (Q4_0 CPU) | CastelStudio RU | eGemma Secrets | Hivetrace | RedMadRobot | Macro AnyF1 | Enterprise OrphFP (500 docs) |
|---|---|---|---|---|---|---|
| `openai/privacy-filter` | 96,0 / 5,5 / 52,5 | — | 94,5 / 8,4 / 5,3 | 78,7 / 34,4 / 22,1 | — | 522 |
| `Kordon-MoE-GRPO v5` (`v5_precision/`) | 99,2 / 4,5 / 7,5 | 96,6 / 4,2 / 1,3 | 98,5 / 1,7 / 1,3 | 93,3 / 5,7 / 17,6 | 96,90% (97,00 +R) | 31 (96,4% prec) |
| `Kordon-MoE-GRPO v5.1` (por defecto) | 99,2 / 3,2 / 0,0 | 98,0 / 2,1 / 0,0 | 97,8 / 3,0 / 1,9 | 93,1 / 7,5 / 16,5 | 97,03% (97,10 +R) | 56 (80,3% rec, 86,6% F1) |

Datos adicionales de la model card: 97,03% Macro AnyF1 en solitario y 97,10% con híbrido de regex sobre cuatro holdouts públicos; 0,0% CleanFPR en CastelStudio RU y eGemma Secrets; reducción de falsos positivos huérfanos de 10 a 18 veces frente a baselines open source (31-56 frente a 522-552). El checkpoint `v5_precision` alcanza 96,4% de precisión de consenso y 31 falsos positivos huérfanos, superando a un LLM de 35B en GPU (96,3% / 37 FPs) sin usar VRAM.

## Requisitos de hardware

- VRAM estimada: 0 GB en modo CPU Q4_0 (binario `opfbin` de 1.016 MiB); el checkpoint safetensors completo requiere memoria proporcional a ~1,4B parámetros si se carga en GPU.
- GPU recomendadas: no aplica para el modo CPU; para el checkpoint completo en BF16 sería necesaria una GPU con al menos ~3 GB de VRAM (estimación a partir del tamaño de parámetros, no confirmada en la model card).
- Cabe en CPU consumer: sí, mediante el motor AVX2 incluido; no requiere GPU.
- Opciones de despliegue: motor propio `engine/opf_engine.cpp` (AVX2, C++), binario Q4_0 `opfbin`; el checkpoint safetensors es compatible con Hugging Face `transformers` para token-classification.
- Latencia y throughput: 139-289 ms para documentos de 256-512 tokens en 20 hilos de CPU (model card); el modelo hermano Kordon-0.6B-Full reporta 22,3 ms a 32 hilos y 2.023 tok/s, pero no se dispone de throughput exacto de este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro AnyF1 (4 holdouts) | Licencia | Despliegue |
|---|---|---|---|---|---|
| Kordon-MoE-GRPO | ~1,4B totales / ~50M activos | no disponible | 97,03% solo / 97,10% híbrido | Apache 2.0 | CPU 0 VRAM (Q4_0) |
| `openai/privacy-filter` (base) | no disponible | no disponible | inferior en los holdouts publicados (p. ej. 78,7 en RedMadRobot) | no disponible | GPU/CPU |
| Kordon-Probe-12M | 12,5 MB cabeza / 372 MiB Q4 | no disponible | 97,80% (BF16) / 97,55% (CPU Q4) | no disponible | CPU AVX2 / GPU compartida |
| Kordon-0.6B-Full | 239M activos / 366-480 MiB | no disponible | 97,70% (BF16) / 97,28% (CPU Q8) | no disponible | CPU / GPU |

## Limitaciones y advertencias

- Solo soporta ruso e inglés; el rendimiento en otros idiomas no está documentado.
- La longitud de contexto no se especifica en la información disponible; las evaluaciones se limitan a documentos de 256-512 tokens.
- Riesgo de alucinación y de falsos positivos/negativos inherente a la clasificación de tokens; la model card reporta 16,5-17,6 de FPR en RedMadRobot según checkpoint, lo que indica sensibilidad al dominio.
- El checkpoint por defecto (`v5.1`) prioriza recall (80,3%) sobre precisión en el benchmark empresarial; para entornos con alta exigencia de precisión debe usarse `v5_precision`.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías explícitas sobre el rendimiento en dominios no evaluados.
- El modelo depende de un motor de inferencia propio en C++ (AVX2) para el modo CPU; la portabilidad a otras arquitecturas de CPU no está garantizada.
- La fecha de creación indicada (2026-12-09) y el contexto temporal de la model card deben tratarse con cautela; los datos proceden exclusivamente de la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/Kordon-MoE-GRPO
- Modelo base: https://huggingface.co/openai/privacy-filter
- Dataset Kordon-Corpus-159K: https://huggingface.co/datasets/wolframko/Kordon-Corpus-159K
- Kordon-Probe-12M (paper técnico): https://huggingface.co/wolframko/Kordon-Probe-12M
- Paper: https://huggingface.co/wolframko/Kordon-Probe-12M/blob/main/paper/kordon_paper.pdf
- Kordon-0.6B-Full: https://huggingface.co/wolframko/Kordon-0.6B-Full
- Kordon-Shared128: https://huggingface.co/wolframko/Kordon-Shared128
- Kordon-Teacher-9B: https://huggingface.co/wolframko/Kordon-Teacher-9B
- Kordon-Teacher-BGE: https://huggingface.co/wolframko/Kordon-Teacher-BGE
- Winvestor: https://winvestor.ru/
