# opinion-ai/MINA-SUT-Bilge

## Resumen

MINA-SUT-Bilge es un modelo de embeddings en turco especializado en recuperación de información (retrieval) sobre normativa sanitaria: empareja preguntas formuladas en lenguaje cotidiano con el artículo de la SUT (normativa turca de reembolso sanitario), la disposición legal o el código de procedimiento que las responde. Lo desarrolla Opinion AI mediante ajuste fino (fine-tuning) completo sobre el modelo abierto Bilge-embedding-1B de TÜBİTAK BİLGEM.

El problema que aborda es la brecha léxica entre el lenguaje de hospitales y aseguradoras y el lenguaje formal de la normativa. El modelo genera vectores de 2.048 dimensiones con instrucciones diferenciadas para consulta y documento, y se evaluó sobre un corpus de 62.062 registros con 240 preguntas, obteniendo un R@5 global de 0,658 frente a 0,533 de BAAI/bge-m3 y 0,521 de Bilge-embedding-1B en la evaluación del propio autor.

Es relevante porque, en el dominio de procedimientos y tarifas, la mejora es sustancial (0,633 frente a 0,333 de bge-m3), un área donde los modelos multilingües generalistas fallan. No obstante, es una versión de investigación, no responde preguntas (solo recupera pasajes) y el modelo base tiene una licencia de comunidad con condiciones propias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia llama), encoder para generación de embeddings |
| Parámetros totales | 1.268.058.112 (~1,27 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (entrenado con `max_length=512`; textos más largos deben trocearse) |
| Tipos de cuantización | no disponible en la model card; pesos en safetensors aptos para cuantización con llama.cpp/TGI |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (TÜBİTAK BİLGE Community License 1.0), con "other" en metadatos |
| Formato de pesos | safetensors; tamaño del repo 2,5 GB |

Dimensiones del vector: 2.048. Requiere `trust_remote_code=True` por usar código personalizado del modelo base.

## Arquitectura y entrenamiento

Modelo derivado de Bilge-embedding-1B (arquitectura tipo llama, 1,27 B de parámetros) mediante fine-tuning completo con aprendizaje contrastivo (pérdida InfoNCE) en una única época. El pipeline es `sentence-similarity`: encoder que produce embeddings normalizados por pooling medio ponderado con la máscara de atención, usando prefijos de instrucción distintos para consulta y documento.

Datos de entrenamiento: 17.369 pares pregunta-texto, con distribución por dominio: normativa 7.795, procedimientos y tarifas 5.861, nombres de fármacos 1.958 y SUT 1.755. Las fuentes son textos y listas oficiales públicas; 6.186 de las preguntas se generaron con inteligencia artificial y el resto se extrajeron como citas directas de los textos. No se usaron datos personales de pacientes, médicos o asegurados. En la evaluación, los textos objetivo se excluyeron del entrenamiento.

## Capacidades

- Generación de embeddings de 2.048 dimensiones para búsqueda semántica y similitud de frases.
- Recuperación de pasajes en contextos especializados: normativa sanitaria turca, artículos SUT, disposiciones legales, procedimientos, tarifas y nombres de medicamentos.
- Soporte de instrucciones diferenciadas para consulta y documento (`encode_query` / `encode_document` en sentence-transformers).
- Integración con text-embeddings-inference y endpoints compatibles.
- Multilingüe: no; trabaja únicamente en turco.
- Sin tool calling, agentes, visión, audio ni modo de razonamiento: es un encoder de búsqueda, no un generador de texto.

## Casos de uso

- Búsqueda de normativa en hospitales: un sistema de mesa de ayuda permite a personal administrativo formular preguntas en lenguaje natural ("¿se puede recetar un fármaco a un paciente con informe caducado?") y recuperar el artículo SUT relevante entre decenas de miles de registros.
- Aseguradoras de salud: validación semántica de solicitudes contrastándolas con procedimientos y tarifas; el modelo eleva la recuperación en este dominio a un R@5 de 0,633 frente a 0,333 de bge-m3, lo que reduce revisiones manuales.
- Asistentes RAG internos: capa de recuperación previa a un modelo generativo, de modo que este responda citando la disposición recuperada en lugar de improvisar.
- Auditoría pública: localización rápida de disposiciones para equipos de inspección sin conocimiento exacto de la terminología legal.
- Búsqueda de procedimientos y tarifas: enlazar códigos de procedimiento con descripciones informales de los trámites mediante similitud vectorial.
- Catálogos de fármacos (limitado): apoyo a la búsqueda por nombre o descripción, si bien el propio autor reconoce que todos los modelos evaluados rinden flojo aquí (R@5 de 0,350).
- Clasificación y agrupación de consultas repetitivas: el vector de consulta permite agrupar preguntas equivalentes para analítica de tickets.

## Benchmarks y rendimiento

Evaluación del propio autor: 240 preguntas, 62.062 registros, métrica R@5 (fuente correcta entre los 5 primeros resultados) y MRR@10. 60 preguntas por dominio.

| Dominio | BAAI/bge-m3 | Bilge-embedding-1B | MINA-SUT-Bilge |
|---|---|---|---|
| Artículos SUT | 0,800 | 0,800 | 0,850 |
| Normativa | 0,683 | 0,683 | 0,800 |
| Procedimientos y tarifas | 0,333 | 0,267 | 0,633 |
| Nombres de fármacos | 0,317 | 0,333 | 0,350 |
| Total R@5 | 0,533 | 0,521 | 0,658 |
| Total MRR@10 | 0,442 | 0,437 | 0,562 |

Advertencias del autor: las preguntas se generaron con IA y, salvo el enfoque, con el mismo modelo que produjo las preguntas de entrenamiento; la muestra es pequeña; la medición es propia y no independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 2,6-3 GB de pesos, más memoria de activaciones; el repositorio ocupa 2,5 GB.
- GPU recomendadas: cabe con holgura en cualquier GPU de consumo con 6 GB o más (RTX 3060, RTX 4070, RTX 4090). Para alto throughput, A100 o H100.
- Despliegue: `transformers 4.57.1` en los ficheros de configuración; el autor probó con `torch 2.13.0` y `transformers 5.17.0` en GPU; sentence-transformers 5.0.0 en configuración (no probado por el autor); compatible con text-embeddings-inference y endpoints compatibles. Alternativas: vLLM, TGI o llama.cpp para cuantizar.
- Latencia y throughput: no disponibles; el tamaño del repo y la longitud máxima de 512 tokens sugieren inferencia rápida en GPU de consumo.
- Hay que establecer `trust_remote_code=True` en todos los entornos de despliegue.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | R@5 total (mismo test) | Licencia |
|---|---|---|---|---|---|
| MINA-SUT-Bilge | ~1,27 B | 512 tokens | turco | 0,658 | bilge-community-1.0 |
| Bilge-embedding-1B | ~1,27 B | 512 tokens (según uso) | turco | 0,521 | Bilge Community 1.0 |
| BAAI/bge-m3 | no disponible en la model card | no disponible | multilingüe (incl. turco) | 0,533 | MIT (según el proyecto; no verificado aquí) |

Bilge-embedding-1B es la base, con menor rendimiento en los mismos dominios. BAAI/bge-m3 es más general y multilingüe, pero rinde peor en procedimientos y tarifas. No se han incluido otros modelos comparables porque la model card no aporta datos sobre ellos.

## Limitaciones y advertencias

- Versión de investigación: solo recupera texto, no responde preguntas ni toma decisiones.
- Contexto máximo de 512 tokens; los documentos largos deben dividirse en fragmentos.
- Animal del benchmark: pequeño (60 preguntas por dominio), generado con IA y medido por el propio autor; las cifras pueden degradarse con preguntas reales de usuarios.
- Los vectores con los que se compara y los almacenados en una base vectorial deben generarse con este modelo; no son compatibles con lotes precalculados de BAAI/bge-m3.
- Requiere código remoto (`trust_remote_code=True`), lo que implica ejecutar código del repositorio en producción.
- Licencia de comunidad con condiciones particulares: verificar términos antes de uso comercial en la URL de la licencia.
- El modelo no es una versión oficial de Bilge; no está aprobado, probado ni respaldado por TÜBİTAK ni por TÜBİTAK BİLGEM.
- No es un vectorizador multilingüe; solo turco.
- No apto por sí solo para decisiones médicas, legales o financieras; hay que validar la vigencia de la normativa recuperada en el Boletín Oficial turco.
- Riesgo de sesgo en las fuentes: el corpus proviene exclusivamente de textos oficiales, lo que puede reflejar la formulación administrativa oficial.
- Los datos de farmacia rinden bajo (R@5 de 0,350) en todos los modelos, así que los resultados por nombre de fármaco deben tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opinion-ai/MINA-SUT-Bilge
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia: https://bilge.gov.tr/license
- Opinion AI: https://opinionmina.com
- Contacto: info@opinionmina.com
