# OpenSciKit/acad-detect-0.5b-bilingual

## Resumen

AcadDetect-0.5B es un detector de texto académico generado por IA para inglés y chino, desarrollado por OpenSciKit. Se distribuye como un adaptador LoRA de PEFT (16 de rango, alpha 32, 8,80 millones de parámetros entrenables, unos 17 MB de tamaño) montado sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, de modo que la inferencia completa ronda 1 GB de VRAM en FP16. Resuelve una tarea concreta: clasificar párrafos o documentos académicos para estimar si proceden de generación íntegra por un LLM o de una edición superficial ("copy-editing") asistida por IA.

Su interés actual radica en dos decisiones de diseño. Primero, se entrena con una función de pérdida de clasificación binaria directa sobre logits —BCEWithLogitsLoss aplicada a la diferencia logit('1') − logit('0')— en lugar de un cabezal generativo o de prompting, lo que reduce el coste a un modelo de 0,5 mil millones de parámetros. Segundo, la evaluación se hace sobre corpus estrictamente disjuntos por documento y con longitud alineada, además de una prueba ciega contra generadores no vistos y una cohorte de artículos de física de acceso abierto, lo que aporta cifras de AUROC por artículo (0,93) y de falsos positivos (0,0 % en 114 tesis chinas pre-2023).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA de PEFT; tarea de clasificación binaria sobre logits de los tokens '1' y '0' |
| Parámetros totales | Modelo base ~0,5 B; adaptador LoRA con 8,80 M de parámetros entrenables |
| Parámetros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible en la información proporcionada (depende del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantización | El adaptador se publica en FP16; las cuantizaciones del base (GGUF, AWQ, etc.) no están especificadas por el autor |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Declaude Project License 1.2 (DPL 1.2, LicenseRef-Declaude-1.2), con esquema de liberación; el base Qwen/Qwen2.5-0.5B-Instruct sigue en Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base no se redistribuye |
| Pipeline | text-classification |
| Tamaño del repositorio | 0,0 GB declarado en el Hub; adaptador ~17 MB según la model card |

## Arquitectura y entrenamiento

El modelo reutiliza un decoder-only transformer Qwen2.5-0.5B-Instruct congelado y añade un adaptador LoRA (rango 16, alpha 32) de 8,80 millones de parámetros entrenables. La cabeza efectiva no es generativa: se calcula directamente la diferencia entre los logits de los tokens '1' y '0' y se optimiza con BCEWithLogitsLoss sobre esa cantidad, una formulación ("Direct Binary-Logit-BCE") que evita la ambigüedad de pedir al modelo que emita texto libre de etiqueta y permite una probabilidad calibrada de texto generado por IA.

Los datos de entrenamiento son corpus académicos bilingües (inglés y chino) con separación estricta por documento entre particiones y alineación de longitud, e incluyen tanto muestras generadas íntegramente por IA como casos de edición quirúrgica sutil mediante IA. La evaluación documentada abarca pruebas ciegas sobre 8 artículos no vistos en inglés, una prueba cruzada con un generador no visto, 114 tesis chinas anteriores a 2023 (escritas antes de la era LLM, para medir fugas) y una auditoría de 30 artículos de física de acceso abierto (2020–2026) sin entrenamiento objetivo con ellos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificación binaria de texto académico: distingue prosa generada por IA de prosa humana en inglés y chino.
- Detección específica de generación independiente por un LLM, con TPR del 100,0 % a umbral 0,5 en generación íntegra en inglés.
- Detección de edición superficial asistida por IA sobre borradores humanos ("surgical copy-editing"), con AUROC de 0,7172 por párrafo en inglés.
- Generalización a generadores no vistos: AUROC de 0,7978 en la prueba cruzada, con 0,9689 en la dimensión de generación.
- Análisis de falsos positivos en prosa humana: 0,0 % de FPR en 114 tesis chinas pre-2023.
- Auditoría a nivel de artículo en cohortes longitudinales de artículos científicos (AUROC por artículo 0,93).
- Otras capacidades propias de un LLM generativo (tool calling, razonamiento multi-paso, visión, audio) no están documentadas en la información disponible; el adaptador está orientado a clasificación.

## Casos de uso

- Autocomprobación previa a la entrega de manuscritos: el investigador pasa fragmentos de su propio texto por el modelo de forma privada y totalmente offline (unos 1 GB de VRAM) para estimar la probabilidad de que la prosa parezca generada por IA antes de enviarla a revisión.
- Auditoría longitudinal de cohortes académicas: aplicar el modelo a lotes de artículos publicados durante varios años y calcular AUROC por artículo —como en la auditoría de 30 artículos de física (AUROC 0,93)— para detectar desplazamientos estadísticos en la proporción de texto asistido por IA.
- Triaje editorial y revisiones: filtrar en un primer paso los párrafos o subsecciones con alta probabilidad de IA y dirigir la revisión humana solo a los candidatos, usando la puntuación continua más que una decisión binaria.
- Detección multilingüe en repositorios de tesis y procedimientos académicos: clasificar documentos en inglés y chino con el mismo pipeline para instituciones con ambos idiomas.
- Investigación en detección de texto generado: comparar el rendimiento frente a una línea base de embeddings con SVM lineal (0,7452 global frente a 0,8533 del LoRA en la prueba ciega en inglés).
- Análisis de edición superficial ("polish"): identificar trabajos humanos con un nivel bajo pero no nulo de intervención LLM usando el segmento de copy-editing, con la advertencia de que su AUROC por párrafo es de 0,7172.
- Integración en pipelines de revisión: el repositorio de código incluye CLI, Gradio WebUI y receta de entrenamiento, lo que permite ejecutar el modelo en un entorno aislado sin llamadas a servicios externos.
- Monitorización interna de integridad académica: procesar en privado manuscritos internos de una organización con un CLI en local, sin enviar contenido a la nube.

## Benchmarks y rendimiento

| Benchmark | Frozen 0.5B + Joint Linear SVM | AcadDetect-0.5B LoRA |
|---|---:|---:|
| EN Blind Test — Overall (8 artículos no vistos) | 0,7452 | 0,8533 |
| ↳ EN Independent AI Generation | 0,9082 | 0,9893 (TPR 100,0 % @ 0,5) |
| ↳ EN Subtle Surgical AI Copy-Editing | 0,5821 | 0,7172 |
| EN Cross-Generator Blind Test (LLM no visto) | 0,7156 | 0,7978 (Gen 0,9689 / Polish 0,6267) |
| ZH Pre-2023 Dissertations vs AI (Zero-Leak) | 0,9834 (FPR 6,1 %) | 0,9993 (0,0 % FPR, 0/114) |
| Open-Access Physics Cohort Audit (30 artículos, 2020–2026, sin entrenamiento objetivo) | Article AUROC 0,70 | Article AUROC 0,93 (p = 0,0013) |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible, al tratarse de una tarea de clasificación.

## Requisitos de hardware

- VRAM estimada: alrededor de 1 GB en FP16 para el modelo base más el adaptador; el adaptador en sí ocupa unos 17 MB.
- GPU: cabe en cualquier GPU consumer (RTX 3060 12 GB, RTX 4060, RTX 4090) y también en entornos como colab o portátiles con GPU integrada de 4 GB; en CPU puede ejecutarse aunque con mayor latencia.
- Despliegue: el código del repositorio permite ejecución local con CLI y Gradio WebUI; el formato es PEFT/LoRA sobre Qwen2.5-0.5B-Instruct, por lo que es compatible con transformers y puede exportarse a GGUF para llama.cpp u Ollama (no documentado por el autor en la información disponible).
- Latencia y throughput estimados: no disponible en la información proporcionada. El diseño "100 % offline" y el tamaño reducido permiten inferencia en local sin llamadas a servicios externos.
- La librería declarada en el Hub es peft.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AcadDetect-0.5B (este modelo) | Base 0,5 B + LoRA 8,80 M | No disponible | Detección de IA en texto académico EN/ZH | DPL 1.2 (adaptador) / Apache 2.0 (base) | Hub de Hugging Face y GitHub (OpenSciKit) |
| Qwen/Qwen2.5-0.5B-Instruct (modelo base) | 0,5 B | No disponible | Modelo generativo general | Apache 2.0 | Hub de Hugging Face |
| Frozen 0.5B + Joint Linear SVM (línea base del autor) | 0,5 B congelado + SVM | No disponible | Clasificación binaria | No disponible | Reproducible en el repositorio del autor |

No hay en la información disponible comparaciones con detectores externos de texto IA (por ejemplo, clasificadores basados en GPTZero, RoBERTa o Binoculars), por lo que no se pueden ofrecer cifras de esos modelos.

## Limitaciones y advertencias

- No es una herramienta de prueba de mala conducta: los detectores de texto IA son probabilísticos y no sirven como evidencia única de misconduct.
- En párrafos humanos en inglés con pulido sutil por IA, el AUROC por párrafo es de 0,7172 y hay falsos positivos (~19 % a P ≥ 0,5) sobre prosa humana inglesa no vista; no se debe usar la puntuación de un solo párrafo como prueba.
- Solo se documenta soporte de inglés y chino; el rendimiento en otros idiomas no está disponible.
- Riesgo de alucinación: el adaptador reorienta el base a una tarea de clasificación, de modo que su comportamiento como modelo generativo general no está documentado.
- Licencia DPL 1.2: licencia source-available con esquema de liberación; excluye a Anthropic y partes afiliadas/excluidas y herramientas (Claude, Claude Code) en todo el proyecto; se requiere aceptar los términos para uso, modificación y despliegue comercial.
- El base Qwen2.5-0.5B-Instruct no se redistribuye y mantiene licencia Apache 2.0, por lo que el uso redistribuido debe cumplir ambas.
- Advertencia de longitud y contexto: no se documenta la ventana máxima usada en entrenamiento ni efectos de truncado en documentos largos.
- Recomendación de uso: comprobaciones privadas previas a envío y análisis macro de cohortes longitudinales.

## Enlaces

- Hugging Face: https://huggingface.co/OpenSciKit/acad-detect-0.5b-bilingual
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Código, CLI, Gradio WebUI y receta de entrenamiento: https://github.com/openscikit/acad-detect-bilingual
- Licencia DPL 1.2 (archivo LICENSE en el repositorio del modelo)
- Esquema de liberación (RELEASE-SCHEDULE.md en el repositorio del modelo)
