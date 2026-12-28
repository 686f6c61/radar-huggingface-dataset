# ridloabelian/nusacode-qwen3-8b-gguf

## Resumen

NusaCode-8B v1.0 (GGUF) es la distribución cuantizada en formato GGUF del modelo NusaCode-8B v1.0, desarrollado por Ridlo Abelian como parte del conjunto NusaStack v2.4 y los benchmarks NusaBench 1.0. Se construye sobre Qwen/Qwen3-8B mediante un ajuste LoRA (ridloabelian/nusacode-qwen3-8b-lora) orientado a tareas de dominio indonesio: text-to-SQL, cumplimiento de la ley UU PDP, integración con sistemas Coretax, QRIS y SatuSehat. El modelo resuelve el problema de adaptar un modelo generalista de 8B parámetros a un contexto regulatorio y administrativo indonesio sin reentrenamiento completo, manteniendo el rendimiento en inglés.

La relevancia inmediata del modelo reside en su disponibilidad en un único archivo GGUF Q4_K_M de 4,68 GB, ejecutable localmente con Ollama o llama.cpp, y en las métricas declaradas por el autor sobre el conjunto de evaluación "unseen" (n = 360), donde el pass rate verificado por ejecución pasa del 26,11% al 48,89% y la precisión de ejecución SQLite en base de datos temporal en vivo (n = 60) pasa del 18,33% al 58,33%. La pureza de las etiquetas think en indonesio pasa del 0,00% al 100,00% según la model card. El repositorio registra 776 descargas y no tiene likes en el momento de la consulta.

La arquitectura subyacente es la de Qwen3-8B (transformer denso, sin mezcla de expertos), con soporte de etiquetas think y marcado como quantized respecto al modelo base. La ficha se apoya exclusivamente en la información de la model card y de la ficha de Hugging Face; los datos no disponibles se indican como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la de Qwen/Qwen3-8B) |
| Parametros totales | 8B (según nombre del modelo y base Qwen3-8B); recuento no verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (merged standalone) y LoRA adapter F16 |
| Idiomas soportados | indonesio (id) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido con llama.cpp b13097) |
| Tamano del repo | 5,2 GB |
| Tamano de artefactos | Q4_K_M: 4,68 GB; LoRA F16: 166,5 MB |
| Libreria | gguf |
| Pipeline | text-generation |
| Base | Qwen/Qwen3-8B y ridloabelian/nusacode-qwen3-8b-lora |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-8B, un transformer denso de 8.000 millones de parámetros con soporte nativo de modo de razonamiento mediante etiquetas think. Sobre este checkpoint se aplicó un ajuste LoRA (ridloabelian/nusacode-qwen3-8b-lora) y posteriormente se exportaron los pesos cuantizados con llama.cpp release b13097 en dos variantes: un archivo merged Q4_K_M y un adaptador LoRA en F16. No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas adicionales más allá de la cuantización y del ajuste LoRA.

La model card menciona una evaluación "unseen" (n = 360) y una prueba de ejecución SQLite en vivo sobre base de datos temporal (n = 60), lo que sugiere que parte del entrenamiento o de la evaluación se centró en generación de SQL ejecutable y en el comportamiento de las etiquetas think en indonesio. Los datos concretos sobre el proceso de entrenamiento no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en indonesio e inglés.
- Text-to-SQL orientado a dominios administrativos indonesios (el tag específico es text-to-sql).
- Razonamiento estructurado con etiquetas think, con una pureza declarada del 100,00% en indonesio según la model card.
- Conocimiento declarado (por tags) de Coretax, QRIS, SatuSehat y UU PDP.
- Ejección de código en pipelines de compilación y pruebas: la model card reporta un pass rate verificado por ejecución del 48,89% sobre el conjunto unseen.
- Soporte de ejecución local con Ollama y llama.cpp.
- Soporte de tool calling: no disponible (no consta en la información proporcionada).
- Capacidades multilingües adicionales al indonesio e inglés: no disponibles.
- Capacidades de visión y audio: no disponibles.

## Casos de uso

- Automatización de consultas SQL sobre bases de datos de facturación y tributación indonesia: el modelo puede traducir preguntas en lenguaje natural a SQL ejecutable, con un pass rate verificado por ejecución del 48,89% en la evaluación declarada por el autor.
- Atención al cliente en indonesio para servicios financieros y administrativos: el modelo puede gestionar conversaciones multi-turno en indonesio, con control de las etiquetas think declarado al 100,00% de pureza.
- Asistencia en cumplimiento normativo UU PDP: el modelo puede responder sobre obligaciones de protección de datos personales de la ley indonesia, un dominio para el que se ha realizado ajuste específico.
- Integración con Coretax para cálculo y explicación de obligaciones tributarias: el modelo puede asistir en la generación de respuestas y consultas relacionadas con el sistema tributario indonesio.
- Integración con SatuSehat para consultas sobre registros sanitarios: el modelo puede generar consultas y resúmenes en el dominio sanitario indonesio.
- Generación de documentación y asistencia de código en inglés e indonesio para equipos de desarrollo locales: el modelo hereda las capacidades de generación de código de Qwen3-8B y las adapta al contexto indonesio.
- Despliegue en entornos con recursos limitados: con un GGUF Q4_K_M de 4,68 GB, el modelo puede ejecutarse en GPU de consumo y en CPU mediante Ollama, lo que facilita su uso en entornos sin acceso a infraestructura en nube.

## Benchmarks y rendimiento

| Evaluación | Base | NusaCode-8B |
|---|---|---|
| Execution-Verified Pass Rate (unseen, n = 360) | 26,11% | 48,89% |
| Live Temp-DB SQLite Exec Acc (n = 60) | 18,33% | 58,33% |
| Indonesian think Purity | 0,00% | 100,00% |

Los datos anteriores son los declarados por el autor en la model card y corresponden a la comparación entre el modelo base y la versión ajustada. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el archivo Q4_K_M ocupa 4,68 GB, por lo que el uso de memoria en cuantización Q4_K_M será superior a esa cifra.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada; el tamaño del archivo Q4_K_M (4,68 GB) es compatible con GPU de consumo con al menos 6-8 GB de VRAM, pero este dato no está verificado en la model card.
- Opciones de despliegue: Ollama (comando incluido en la model card: `ollama run hf.co/ridloabelian/nusacode-qwen3-8b-gguf:Q4_K_M`) y llama.cpp (release b13097 usada para la conversión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaCode-8B v1.0 (GGUF) | 8B | no disponible | Pass rate 48,89% (unseen, n = 360); SQLite exec 58,33% (n = 60) | Apache 2.0 | Hugging Face, Ollama, llama.cpp |
| Qwen/Qwen3-8B (base) | 8B | no disponible | Pass rate 26,11% (unseen, n = 360); SQLite exec 18,33% (n = 60) | Apache 2.0 | Hugging Face |
| ridloabelian/nusacode-qwen3-8b-lora (LoRA) | Adaptador sobre 8B | no disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de comparativas con otros modelos de tamaño similar ajustados para indonesio.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; el tamaño de pesos no debe inferirse del recuento declarado.
- La longitud de contexto no está especificada en la model card; esto limita la evaluación de casos de uso que requieran ventanas largas.
- Los benchmarks publicados (n = 360 y n = 60) son de tamaño reducido y provienen del propio autor; no hay validación externa ni resultados en benchmarks estándar (MMLU, HumanEval, GSM8K).
- El ajuste se centra en dominios administrativos y regulatorios indonesios (Coretax, QRIS, SatuSehat, UU PDP); el rendimiento fuera de estos dominios no está documentado.
- El modelo está orientado a indonesio e inglés; no hay información sobre otros idiomas.
- El uso comercial está permitido por la licencia Apache 2.0, sin restricciones adicionales conocidas.
- El riesgo de alucinación en dominios legales y tributarios es relevante: aunque el modelo esté ajustado para UU PDP o Coretax, las respuestas deberían verificarse contra fuentes oficiales.
- Los datos de sesgo no están disponibles.
- La versión GGUF cuantizada a Q4_K_M puede degradar el rendimiento respecto a los pesos en precisión completa; no hay comparativa publicada de calidad Q4_K_M frente a F16.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/nusacode-qwen3-8b-gguf
- Paper técnico (arXiv 2612.31735): https://arxiv.org/abs/2612.31735
- DOI: https://doi.org/10.48550/arXiv.2612.31735
- Perfil Google Scholar del autor: https://scholar.google.com/citations?user=wuQPeqoAAAAJ
- Perfil ORCID del autor: https://orcid.org/0009-0004-6302-5608
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador LoRA base: https://huggingface.co/ridloabelian/nusacode-qwen3-8b-lora
- Quickstart Ollama: `ollama run hf.co/ridloabelian/nusacode-qwen3-8b-gguf:Q4_K_M`
