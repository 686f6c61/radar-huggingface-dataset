# redcastleproducts/crosslabel

## Resumen

RedCastle Crosslabel es un detector de alucinaciones a nivel de token desarrollado por Red Castle. Su función es marcar los fragmentos (spans de caracteres) de una respuesta generada que no están respaldados por las fuentes proporcionadas, devolviendo offsets en puntos de código Unicode, UTF-16 y UTF-8. Está pensado para integrarse en pipelines RAG y en flujos de verificación de respuestas de LLM.

La versión actual, v1.1, unifica en un solo checkpoint las tareas de preguntas y respuestas (QA), resúmenes (Summary), data-to-text (Data2txt) y tareas desconocidas. Se apoya en el encoder jhu-clsp/ettin-encoder-1b, con cerca de 4,1 GB de pesos, una longitud máxima de 4.096 tokens y ejecución por defecto en CPU. La versión anterior (v1) mantiene checkpoints separados `general/` y `summary/` construidos sobre ettin-encoder-400m, de unos 1,48 GB cada uno.

Su relevancia radica en que ofrece detección de alucinaciones con licencia Apache-2.0, sin depender de GPU y con métricas publicadas sobre el benchmark RAGTruth (F1 de ejemplo 82,35 / F1 de span de caracteres 62,20 en v1.1 con tipo de tarea). Requiere `transformers` 5.0 o superior para la v1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (token classification), backbone jhu-clsp/ettin-encoder-1b en v1.1; ettin-encoder-400m en v1 |
| Parametros totales | No disponible de forma explícita; checkpoint v1.1 de ~4,1 GB en `safetensors` (fp16/fp32 no especificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de inferencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (código y checkpoints); backbones MIT |
| Formato de pesos | `safetensors` (`model.safetensors`, `config.json`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

Crosslabel es un modelo de clasificación de tokens construido sobre un encoder transformer (ettin-encoder-1b en v1.1; ettin-encoder-400m en v1). Hereda el enfoque de LettuceDetect (Kovács y Recski, 2025, MIT), que formula la detección de alucinaciones como etiquetado a nivel de token sobre la respuesta condicionada al contexto de las fuentes. La salida son spans con offsets en puntos de código (`start`/`end`), UTF-16 (`start_utf16`/`end_utf16`) y UTF-8 (`start_utf8`/`end_utf8`), todos semiabiertos, y un campo `"offset_unit": "codepoint"` en el JSON de detección.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni el uso de técnicas de alineación como RLHF o DPO. La evaluación se realiza sobre el conjunto de test oficial de RAGTruth (2.700 respuestas, 900 por tarea), con el protocolo de F1 por ejemplo y F1 por span de caracteres de LettuceDetect. Los resultados de v1 se midieron una vez en una GPU NVIDIA A100 en fp16.

## Capacidades

- Detección de alucinaciones a nivel de token en respuestas generadas por LLM, devolviendo spans de caracteres no respaldados por las fuentes.
- Soporte de varias tareas en un mismo checkpoint (v1.1): QA, Summary, Data2txt y tareas desconocidas o no especificadas.
- Offsets multiunidad: puntos de código Unicode (índices de `str` en Python), UTF-16 (para `String.slice` de JavaScript) y bytes UTF-8, todos semiabiertos.
- Inferencia en CPU por defecto, con longitud máxima de 4.096 tokens.
- Integración como modelo de `token-classification` en Hugging Face y a través de la librería y CLI `crosslabel` (paquete Python).
- Herramienta complementaria `crosslabel-graph-check` para ejecutar Crosslabel junto a una lectura de Microsoft Graph y un resumen de LLM, generando un registro lateral de revisión sin modificar el resumen.
- Idioma: inglés.

## Casos de uso

- Verificación de respuestas en pipelines RAG: tras generar una respuesta a partir de documentos recuperados, Crosslabel marca los fragmentos no soportados por las fuentes, permitiendo filtrar o señalar contenido antes de mostrarlo al usuario.
- Control de calidad en sistemas de QA documental: con el tipo de tarea `QA` proporcionado, detecta spans alucinados en respuestas con F1 de ejemplo 73,39 y F1 de span 66,54 sobre RAGTruth.
- Generación de resúmenes con trazabilidad: en la tarea `Summary`, marca fragmentos del resumen no respaldados por el texto original, útil para flujos editoriales o de informes internos (aunque es la tarea más débil del modelo, 66,67 / 48,25).
- Data-to-text verificado: en la tarea `Data2txt`, comprueba que la descripción generada a partir de datos estructurados no añade contenido no soportado (90,41 / 64,00 con tipo de tarea).
- Auditoría de resúmenes de correo o documentos corporativos: mediante `crosslabel-graph-check` con Microsoft Graph, se ejecuta Crosslabel junto a un resumen de LLM y se registra un side record para revisión posterior, sin alterar el resumen.
- Integración en CI/CD de evaluación de LLM: como paso de validación automática en pipelines de evaluación de respuestas generadas, verificando grounding textual frente a las fuentes.
- Revisión asistida en entornos de bajo recurso: al ejecutarse en CPU con 4.096 tokens de ventana, puede desplegarse en servidores sin GPU para comprobaciones por lotes.

## Benchmarks y rendimiento

Resultados oficiales en el test set de RAGTruth (2.700 respuestas, 900 por tarea), con el protocolo de F1 por ejemplo / F1 por span de caracteres de LettuceDetect. Cada celda muestra F1 de alucinación a nivel de ejemplo / F1 de span de caracteres.

| Modelo | Overall | QA | Summary | Data2txt |
|---|---|---|---|---|
| RedCastle Crosslabel v1 | 78,76 / 59,24 | 67,68 / 65,05 | 60,87 / 44,88 | 88,66 / 59,48 |
| Crosslabel v1.1, tipo de tarea dados | 82,35 / 62,20 | 73,39 / 66,54 | 66,67 / 48,25 | 90,41 / 64,00 |
| Crosslabel v1.1, sin tipo de tarea | 82,35 / 60,18 | 73,39 / 66,54 | 66,67 / 48,25 | 90,41 / 59,27 |
| LettuceDetect-large (publicado) | 79,22 / 58,93 | no disponible | no disponible | no disponible |

Notas del autor: v1.1 supera a v1 en las tres tareas de RAGTruth cuando se proporciona el tipo de tarea; sin tipo de tarea, el F1 exact-words de Data2txt (59,27) queda ligeramente por debajo del de v1 (59,48). El conjunto de test se puntuó varias veces durante el desarrollo, por lo que las diferencias pequeñas deben interpretarse con cautela. No se redistribuyen los textos de RAGTruth.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint v1.1 ocupa ~4,1 GB en disco y v1 ~1,48 GB por checkpoint.
- Inferencia en CPU por defecto, con longitud máxima de 4.096 tokens, lo que permite despliegue sin GPU.
- GPU recomendadas: no se especifican; los resultados de v1 se midieron en una NVIDIA A100 en fp16.
- Compatibilidad con GPU consumer: no disponible en la información proporcionada.
- Opciones de despliegue: librería y CLI `crosslabel` (paquete Python), carga directa como modelo `token-classification` de Hugging Face con `transformers` 5.0 o superior para v1.1. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Tarea | Contexto | Licencia | Rendimiento RAGTruth (ejemplo / span) | Disponibilidad |
|---|---|---|---|---|---|---|
| Crosslabel v1.1 | ettin-encoder-1b | Detección de alucinaciones multi-tarea | 4.096 tokens | Apache-2.0 | 82,35 / 62,20 | Hugging Face + GitHub |
| Crosslabel v1 | ettin-encoder-400m | QA, Data2txt, Summary (checkpoints separados) | 4.096 tokens | Apache-2.0 | 78,76 / 59,24 | Hugging Face + GitHub |
| LettuceDetect-large | no disponible | Detección de alucinaciones | no disponible | MIT | 79,22 / 58,93 | GitHub (KRLabsOrg/LettuceDetect) |

## Limitaciones y advertencias

- No es un verificador de hechos: compara la respuesta únicamente con las fuentes suministradas.
- Comprueba grounding textual cercano, no aritmética ni inferencia multivuelta.
- No es token-perfect: los spans pueden incluir algunas palabras vecinas sí soportadas.
- Los resúmenes son la tarea más débil de v1.1 (66,67 / 48,25).
- No debe usarse como única comprobación en ámbitos médicos, legales, financieros u otros críticos para la seguridad.
- Solo soporta inglés.
- La inferencia v1.1 requiere `transformers` 5.0 o superior.
- Los resultados se han medido varias veces sobre el test set durante el desarrollo, por lo que diferencias pequeñas entre variantes no son concluyentes.
- Licencia Apache-2.0 permite uso comercial; los backbones son MIT. El kit listo para ejecutar de pago es opcional y no restringe el uso del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/redcastleproducts/crosslabel
- Repositorio GitHub: https://github.com/redcastleproducts/crosslabel
- Model card v1.1: https://github.com/redcastleproducts/crosslabel/blob/main/docs/v1.1-model-card.md
- Model card general: https://github.com/redcastleproducts/crosslabel/blob/main/docs/general-model-card.md
- Model card summary: https://github.com/redcastleproducts/crosslabel/blob/main/docs/summary-model-card.md
- Sección de span offsets: https://github.com/redcastleproducts/crosslabel#span-offsets
- Herramienta complementaria: https://github.com/redcastleproducts/crosslabel-graph-check
- Backbone v1.1: https://huggingface.co/jhu-clsp/ettin-encoder-1b
- Backbone v1: https://huggingface.co/jhu-clsp/ettin-encoder-400m
- Método LettuceDetect: https://github.com/KRLabsOrg/LettuceDetect
- Benchmark RAGTruth: https://github.com/ParticleMedia/RAGTruth
- Kit opcional: https://redcastleproducts.gumroad.com/l/ioccdd
