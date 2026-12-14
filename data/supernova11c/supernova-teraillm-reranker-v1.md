# Supernova11c/Supernova-teraillm-reranker-v1

## Resumen

Supernova TeraLLM Reranker V1 es un modelo de reranking (text-ranking) centrado en nepalí, desarrollado por el proyecto Supernova (usuario Supernova11c). Su función es puntuar la relevancia de un documento respecto a una consulta, para insertarse como segunda etapa en pipelines de búsqueda y recuperación de información. Se publica como baseline de producción y modelo de investigación, con licencia Apache 2.0.

Arquitectura de tipo Transformer encoder con 16 capas, dimensión oculta de 1024 y cabeza de ranking con salida sigmoidea, sumando 202.593.281 parámetros y un checkpoint de aproximadamente 91,96 MB en `pytorch_model.bin`. El modelo card declara un vocabulario de 4 tokens, un dato atípico que condiciona por completo su utilidad práctica y que se detalla en las limitaciones.

Es relevante ahora por dos motivos: cubre un nicho poco atendido (recuperación de información en nepalí) y publica de forma explícita y honesta una comparación experimental con Jina Reranker V3 en la que no se declara superioridad. La ficha debe leerse como documentación de un baseline experimental, no como un modelo listo para producción a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (pair reranker), 16 capas, hidden 1024, feed-forward 4096, multi-head self-attention, dropout 0.1 |
| Parametros totales | 202.593.281 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de compatibilidad usa entradas de 128 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | nepalí (ne), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`pytorch_model.bin`), ~91,96 MB |

Cabeza de ranking: Linear 1024 → 512, activación GELU, Linear 512 → 1, activación Sigmoid. Vocabulario declarado del modelo y del tokenizer: 4 tokens. Dimensión de embedding: 1024.

## Arquitectura y entrenamiento

El modelo es un reranker de pares: recibe la concatenación de consulta y documento, la tokeniza, pasa por un embedding de dimensión 1024 y por 16 capas de encoder Transformer con atención multi-cabeza y feed-forward de 4096. La representación del token CLS se proyecta mediante una MLP de ranking (1024 → 512 → 1) con sigmoide final, produciendo una puntuación de relevancia en el rango [0, 1]. No se documenta el mecanismo exacto de interacción consulta-documento ni si emplea segment embeddings o tokens separadores.

El ajuste fino se realizó sobre 1.500 tripletas derivadas de material de recuperación: 1.000 tripletas aleatorias y 500 con negativos duros, divididas en 1.350 de entrenamiento y 150 de validación. El corpus externo confirmado es Bharat-NanoMSMARCO Nepali (`carlfeynman/Bharat_NanoMSMARCO_ne`), con 5.043 documentos, 50 consultas y 50 juicios de relevancia, bajo licencia CC-BY-4.0. No se documentan número total de tokens de entrenamiento, composición completa del dataset, ni si hubo RLHF o DPO; tampoco se detalla la inicialización de los pesos (si parte de un encoder preentrenado o de entrenamiento desde cero).

## Capacidades

- Puntuación de relevancia consulta-documento para reranking en pipelines de recuperación.
- Búsqueda y recuperación semántica en nepalí, con soporte declarado también para inglés.
- Reranking de resultados de un recuperador de primera etapa (top-K) en arquitecturas de dos fases.
- Integración en pipelines RAG como etapa de reordenación de fragmentos recuperados.
- Evaluación de relevancia en investigación de recuperación de información multilingüe.
- Salida de una puntuación escalar continua por par consulta-documento, apta para ordenación.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Búsqueda en nepalí de dos etapas: un recuperador ligero (BM25 o embeddings) devuelve los top-K documentos y el reranker reordena según relevancia; el modelo está diseñado específicamente para esta función y el idioma.
- RAG sobre documentación en nepalí: tras la recuperación de fragmentos, el reranker filtra y ordena los pasajes antes de pasarlos al generador, reduciendo contexto irrelevante en la ventana del LLM.
- Investigación en recuperación de información de bajos recursos: sirve como baseline reproducible e inmutable para comparar técnicas de minado de negativos duros y objetivos de ranking en nepalí.
- Evaluación comparativa de rerankers: su documentación incluye un protocolo de comparación con Jina Reranker V3 que puede reutilizarse como plantilla metodológica, aunque el tamaño muestral es insuficiente para conclusiones firmes.
- Búsqueda interna en catálogos o bases documentales nepalíes: el checkpoint de ~92 MB permite desplegarlo en infraestructura modesta, incluida CPU, para volúmenes de consulta bajos o prototipos.
- Filtrado de candidatos en sistemas de preguntas y respuestas: puntuar pares consulta-pasaje para descartar los de menor relevancia antes de etapas costosas de generación.
- Prototipado rápido en CPU: la latencia medida en el entorno experimental del autor fue de 2,84 s por ejemplo en CPU, adecuada para pruebas y demostraciones, no para servicio interactivo de alta concurrencia.

## Benchmarks y rendimiento

El autor publica un benchmark propio de tres ejemplos, no estandarizado:

| Categoría | Supernova V1 | Jina Reranker V3 |
|---|---|---|
| Matiz histórico | PASS | PASS |
| Lógica geográfica | PASS | PASS |
| Jerga / extracción de intención | FAIL | FAIL |
| Precisión por pares | 2/3 (66,67 %) | 2/3 (66,67 %) |

| Métrica | Supernova V1 | Jina Reranker V3 |
|---|---|---|
| Margen medio positivo-negativo | +0,001901 | +0,140182 |
| Latencia total en CPU (experimental) | 8,5254 s | 88,3780 s |
| Latencia por ejemplo en CPU | 2,8418 s | 29,4593 s |

El propio autor advierte que el benchmark no establece superioridad sobre Jina Reranker V3: hay empate en precisión y el margen de ranking de Jina es sustancialmente mayor. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, BEIR, MS MARCO u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 202,6 M de parámetros, en FP32 el peso ocupa ~0,81 GB y el checkpoint publicado ~92 MB, lo que sugiere un almacenamiento compacto; la VRAM real depende del formato y del tamaño de lote.
- GPU recomendadas: no documentadas por el autor. Por tamaño, cualquier GPU con al menos 2-4 GB de VRAM libre debería alojar el modelo en FP32; no se han publicado pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: sí cabe en GPUs de consumo por tamaño de parámetros, aunque no hay validación publicada ni requisitos oficiales.
- Despliegue: la librería declarada es PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. Al ser un modelo de ranking y no generativo, los servidores de inferencia de LLM no son la vía natural; se integraría mediante un servicio propio en PyTorch.
- Latencia y throughput: el autor reporta 2,8418 s por ejemplo en CPU en su entorno experimental (tres ejemplos). No hay datos de throughput en GPU ni de latencia con lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento comparado |
|---|---|---|---|---|---|
| Supernova TeraLLM Reranker V1 | 202,6 M | no disponible | ne, en | Apache 2.0 | 2/3 en benchmark propio de 3 ejemplos; margen +0,001901 |
| Jina Reranker V3 | no disponible en la información | no disponible | multilingüe (no detallado) | no disponible en la información | 2/3 en el mismo benchmark; margen +0,140182 |
| Otros rerankers multilingües (p. ej. familia BGE reranker) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es la de Jina Reranker V3, con tres ejemplos y sin datos de parámetros ni licencia en la información proporcionada. No hay comparación con alternativas específicas para nepalí.

## Limitaciones y advertencias

- El vocabulario declarado es de 4 tokens (IDs 0 a 3), tanto en modelo como en tokenizer. Esto implica una capacidad de representación léxica prácticamente nula y limita severamente cualquier uso real sobre texto libre; es el caveat más importante antes de plantear un despliegue.
- El dataset de recuperación confirmado es muy pequeño: 5.043 documentos, 50 consultas y 50 juicios de relevancia.
- El ajuste fino se hizo con solo 1.500 tripletas (1.350 de entrenamiento, 150 de validación), insuficiente para una generalización robusta.
- El benchmark comparativo consta de tres ejemplos y no es un benchmark estandarizado; el propio autor indica que no demuestra superioridad sobre Jina Reranker V3.
- El margen medio positivo-negativo es muy pequeño (+0,001901), lo que sugiere una separación débil entre documentos relevantes e irrelevantes.
- El rendimiento puede variar notablemente según dominio y distribución de consultas; se requiere minado de negativos duros adicional y evaluación held-out más amplia.
- No se documentan sesgos conocidos, riesgos de alucinación específicos (el modelo no genera texto) ni limitaciones de contexto más allá del ejemplo de 128 tokens.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso. El dataset externo Bharat-NanoMSMARCO Nepali está bajo CC-BY-4.0, por lo que su uso derivado requiere cumplir atribución y condiciones del dataset original.
- Al ser un modelo experimental con 0 descargas y 1 like en el momento de la consulta, no hay evidencia de validación por terceros.
- El autor declara el checkpoint V1 como baseline inmutable; las mejoras se publicarán en copias de ajuste fino separadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Supernova11c/Supernova-teraillm-reranker-v1
- Dataset externo Bharat-NanoMSMARCO Nepali: https://huggingface.co/datasets/carlfeynman/Bharat_NanoMSMARCO_ne
- Dataset referenciado en los metadatos (Supernova TeraLLM): https://huggingface.co/datasets/Supernova11c/Supernova-teraillm
- Paper, blog, repositorio o demo oficiales: no disponible en la información proporcionada.
