# richardyoung/Qwen3.8-27B-ARA-heretic-GGUF

## Resumen

Qwen3.8-27B-ARA-heretic-GGUF es una cuantización en formato GGUF del modelo richardyoung/Qwen3.8-27B-ARA-heretic, una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen3.8-27B de 27.000 millones de parámetros. El autor, richardyoung, publica esta versión orientada a investigación y a su uso con llama.cpp y Ollama, con cuantizaciones generadas mediante imatrix. El modelo base tiene aproximadamente 26.895.998.464 parámetros según los metadatos del Hub y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que documenta una variante sin censura de un modelo de la familia Qwen3.8, un caso de uso creciente en investigación sobre alineación, evaluación de sesgos y estudios de seguridad. El repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face antes de la descarga. El tamaño total del repositorio es de 86,5 GB, lo que refleja la presencia de múltiples cuantizaciones GGUF para distintos niveles de compresión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8), no disponible el detalle exacto |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (también safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de tratarse de un transformer de la familia Qwen3.8 con ~27B de parámetros. El modelo deriva de richardyoung/Qwen3.8-27B-ARA-heretic, que a su vez es una variante "heretic" y "abliterated" del Qwen3.8-27B original. La técnica de abliteration consiste en identificar y neutralizar las direcciones de activación asociadas al rechazo de peticiones, de modo que el modelo deja de negarse a responder ciertos contenidos. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

Las cuantizaciones GGUF se han generado con imatrix (importance matrix), una técnica que pondera la importancia de cada peso durante la cuantización para reducir la pérdida de calidad en comparación con la cuantización uniforme. El repositorio incluye referencias a dos artículos de arXiv (2611.17846 y 2612.06673), presumiblemente relacionados con el método de abliteration o de cuantización empleado, aunque no se dispone de su contenido.

## Capacidades

- Generación de texto conversacional en inglés, con soporte multi-turno (tag "conversational").
- Razonamiento y generación de código, heredados del modelo base Qwen3.8-27B.
- Capacidad de responder sin los mecanismos de rechazo habituales (abliterated), lo que permite explorar respuestas a peticiones que un modelo alineado rechazaría.
- Compatible con endpoints (tag "endpoints_compatible") y con el ecosistema llama.cpp y Ollama.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Soporte multilingüe: únicamente inglés según la etiqueta de idioma del Hub.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo responde un modelo sin mecanismos de rechazo a peticiones sensibles, comparando sus salidas con las del Qwen3.8-27B alineado para medir el efecto de la abliteration.
- Evaluación de sesgos y toxicidad: sirve como sujeto de prueba en pipelines de red-teaming y análisis de contenido generado, al eliminar la capa de rechazo que enmascara las respuestas del modelo base.
- Inferencia local con llama.cpp u Ollama: las cuantizaciones GGUF permiten ejecutar el modelo en equipos con recursos limitados, integrándolo en flujos de trabajo de desarrollo sin depender de APIs externas.
- Generación de código en entornos de investigación: el modelo puede emplearse para tareas de autocompletado y generación de código en proyectos donde se requiera control total sobre el modelo y no se dependa de servicios en la nube.
- Experimentos de cuantización: al publicarse múltiples niveles GGUF con imatrix, el repositorio es útil para comparar la degradación de calidad entre cuantizaciones sobre un mismo modelo base.
- Estudio de la técnica de abliteration: investigadores pueden reproducir y analizar cómo la eliminación de direcciones de rechazo afecta a capacidades generales como razonamiento o generación de código.
- Despliegue en endpoints compatibles: el tag "endpoints_compatible" indica que puede servirse a través de infraestructuras de inferencia estándar para experimentos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa para un modelo de ~27B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 16-18 GB de VRAM, y las de 8 bits alrededor de 28-30 GB, aunque estos valores no están confirmados en la información proporcionada.
- GPU recomendadas: no disponible. Por el tamaño del modelo, cabría esperar que las cuantizaciones más agresivas funcionen en GPUs consumer de gama alta (por ejemplo, RTX 4090 con 24 GB) y que las de mayor precisión requieran A100, H100 o múltiples GPUs, pero no hay datos confirmados.
- Cabe en consumer GPU: no disponible de forma confirmada.
- Opciones de despliegue: llama.cpp y Ollama (indicados en los tags), además de endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-ARA-heretic-GGUF | ~27B | no disponible | apache-2.0 | Gated en Hugging Face |
| Qwen3.8-27B-ARA-heretic (base) | ~27B | no disponible | apache-2.0 | No disponible en la información |
| Qwen3.8-27B (original) | ~27B | no disponible | no disponible | No disponible en la información |

No se dispone de datos de rendimiento ni de contexto para establecer comparativas cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Al tratarse de una variante abliterated, el modelo no aplica los mecanismos de rechazo del modelo base, lo que implica un riesgo elevado de generar contenido dañino, sesgado o inapropiado sin salvaguardas.
- La eliminación de direcciones de rechazo puede degradar capacidades generales del modelo (razonamiento, coherencia, instrucciones), aunque no se dispone de mediciones que lo confirmen.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño; no hay datos específicos sobre su tasa.
- Soporte de idiomas limitado al inglés según la etiqueta del Hub; el rendimiento en castellano no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero el uso de una variante sin censura en producción conlleva responsabilidades legales y éticas que deben evaluarse.
- El repositorio está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de la descarga.
- No se dispone de información sobre la longitud de contexto, lo que limita la planificación de casos de uso que requieran ventanas largas.
- El número de descargas (1) y likes (1) es muy bajo, lo que sugiere que el modelo no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen3.8-27B-ARA-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/Qwen3.8-27B-ARA-heretic
- Artículo arXiv 2611.17846: https://arxiv.org/abs/2611.17846
- Artículo arXiv 2612.06673: https://arxiv.org/abs/2612.06673
