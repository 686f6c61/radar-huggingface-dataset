# ryannguyenx-26/securedoc-vn-legal-qwen3.5-4b-gguf

## Resumen

SecureDoc AI — Vietnamese Legal Qwen3.5-4B EXTREME V3 es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario ryannguyenx-26, orientado a tareas legales en vietnamita. El modelo se entrena sobre 7.347 ejemplos legales curados procedentes de fuentes como MOJ 589 Audited, duyet/vietnamese-legal-instruct (vbpl.vn), thangvip/vietnamese-legal-qa (2024-2025) y NamSyntax/Vietnamese-Legal-QA-RAG, con un 0 % de leyes derogadas y un 0 % de fuga de evaluación.

La relevancia de este modelo radica en su especialización vertical: frente al modelo base, mejora sustancialmente en pruebas de estrés legal (de 2/12 a 10/12) y mantiene salidas JSON estrictas validadas con Pydantic v2, lo que lo hace útil para pipelines documentales. Sin embargo, el propio autor reporta una caída notable en el benchmark oficial VLSP 2025 Legal MCQ (de 125/146 en el base a 51/146 en el ajustado), lo que indica un compromiso entre especialización y rendimiento general.

Se distribuye en formato GGUF cuantizado, con opciones Q6_K (~3,6 GB) y Q5_K_M (~3,2 GB), pensadas para ejecutarse íntegramente en GPU en tarjetas consumer como la RTX 4050 de 6 GB de VRAM mediante Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.326.350.848 (~4,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q6_K (~3,6 GB), Q5_K_M (~3,2 GB) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 10,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante RSLoRA en precisión de 16 bits con rango r=64, aplicando enmascaramiento de pérdida únicamente en el turno del asistente (Assistant-Only Loss Masking) y NEFTune durante el entrenamiento supervisado. Posteriormente se aplica GRPO (RLVR) con una función de recompensa fija de seis componentes sobre el conjunto de 7.347 ejemplos legales vietnamitas curados.

El conjunto de datos combina MOJ 589 Audited, duyet/vietnamese-legal-instruct con fuente vbpl.vn, thangvip/vietnamese-legal-qa (2024-2025) y NamSyntax/Vietnamese-Legal-QA-RAG. El autor declara un 0 % de leyes derogadas y un 0 % de fuga de evaluación. No se especifica el número total de tokens de entrenamiento ni la composición detallada por fuente más allá de la enumeración anterior.

## Capacidades

- Generación de texto en vietnamita con enfoque en dominio legal.
- Salidas JSON estrictas validadas con Pydantic v2 (el autor reporta 2/2 en la prueba Dual Strict Pydantic v2 JSON).
- Razonamiento legal en casos de estrés (10/12 en la prueba de 12 casos duros).
- Capacidad conversacional (el repositorio está marcado como "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se documentan capacidades de tool calling, agentes, visión ni audio.
- No se documenta explícitamente un modo de razonamiento extendido, aunque la model card menciona etiquetas think en el contexto de la limpieza de salidas.

## Casos de uso

- Asistencia en consultas legales vietnamitas: el modelo responde preguntas sobre normativa vietnamita gracias al ajuste sobre fuentes como vbpl.vn y MOJ 589 Audited, lo que reduce el riesgo de citar legislación derogada (0 % de leyes derogadas en el conjunto de entrenamiento).
- Extracción estructurada de información legal: la validación con Pydantic v2 (2/2 en la prueba) lo hace adecuado para generar JSON estrictos en pipelines de extracción de cláusulas, partes o fechas de documentos legales.
- Clasificación y resumen de documentos jurídicos: puede procesar texto legal en vietnamita y devolver resúmenes o categorías, integrándose en flujos de gestión documental.
- Sistemas RAG sobre corpus legales: el modelo se entrenó con datos de Vietnamese-Legal-QA-RAG, por lo que encaja como generador en arquitecturas de recuperación aumentada sobre normativa.
- Procesamiento por lotes en hardware modesto: al ejecutarse en GGUF Q5_K_M o Q6_K en una RTX 4050 de 6 GB con Ollama, permite desplegar un asistente legal local sin infraestructura en la nube.
- Filtrado y control de calidad de textos legales: su capacidad de salida JSON estricta facilita la validación automática de campos obligatorios en formularios o expedientes.
- Evaluación de casos límite en dominio legal: la mejora de 2/12 a 10/12 en la prueba de estrés lo hace útil para prototipos de razonamiento legal, aunque con cautela por la caída en VLSP 2025.

## Benchmarks y rendimiento

| Modelo | 12-Case Hard Stress | Dual Strict Pydantic v2 JSON | Clean VN (0 % CJK/think) | Official VLSP 2025 Legal MCQ (146 Qs) |
|---|---|---|---|---|
| Base Qwen/Qwen3.5-4B | 2/12 (17 %) | 2/2 | 100 % | 125/146 |
| SecureDoc EXTREME V3 | 10/12 (83 %) | 2/2 | 100 % | 51/146 |

Los datos proceden de la model card del autor. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,6 GB con Q6_K y ~3,2 GB con Q5_K_M, según el autor.
- GPU recomendadas: el autor indica ejecución 100 % en GPU en una RTX 4050 de 6 GB de VRAM.
- Cabe en GPU consumer: sí, en tarjetas con al menos 6 GB de VRAM (RTX 4050 y superiores).
- Opciones de despliegue: Ollama (comandos documentados para Q6_K y Q5_K_M); el tag "endpoints_compatible" sugiere compatibilidad con endpoints, aunque no se detallan otros servidores como vLLM, llama.cpp o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SecureDoc EXTREME V3 (este) | ~4,3 B | no disponible | 10/12 stress, 2/2 JSON, 51/146 VLSP 2025 | no disponible | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4,3 B | no disponible | 2/12 stress, 2/2 JSON, 125/146 VLSP 2025 | no disponible | Hugging Face |
| Otros modelos legales vietnamitas | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa disponible en la información proporcionada es frente al modelo base Qwen/Qwen3.5-4B. No se dispone de datos de otros modelos legales vietnamitas comparables.

## Limitaciones y advertencias

- Caída significativa en el benchmark oficial VLSP 2025 Legal MCQ: de 125/146 en el base a 51/146 en el ajustado, lo que sugiere pérdida de rendimiento general en preguntas legales de formato múltiple.
- Especialización estrecha: el entrenamiento se limita a vietnamita y dominio legal; no se garantiza buen rendimiento en otros idiomas o dominios.
- Riesgo de alucinación: como todo modelo generativo, puede producir citas o normativa inexacta; el autor no documenta mecanismos de verificación en inferencia.
- Licencia no disponible: no se especifican restricciones de uso comercial, por lo que debe verificarse antes de producción.
- Longitud de contexto no disponible: no se puede planificar el uso con documentos extensos sin confirmar la ventana real.
- Sesgos: no se documentan análisis de sesgos; el corpus proviene de fuentes oficiales vietnamitas, lo que puede reflejar sesgos normativos del contexto legal de Vietnam.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.
- Los datos de benchmarks son autoinformados por el autor en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/ryannguyenx-26/securedoc-vn-legal-qwen3.5-4b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
