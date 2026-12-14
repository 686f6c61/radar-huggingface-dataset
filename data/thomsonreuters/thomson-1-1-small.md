# thomsonreuters/Thomson-1.1-Small

## Resumen

Thomson-1.1-Small es un modelo de lenguaje causal denso de 27.000 millones de parámetros desarrollado por Thomson Reuters, obtenido mediante post-entrenamiento del modelo abierto Qwen3.8-27B. Está orientado a trabajo profesional de alto riesgo en los dominios legal, fiscal e investigación, y se distribuye con capacidades de entrada imagen-texto (pipeline `image-text-to-text`), aunque la model card no detalla el componente de visión. Es la segunda versión de la familia Thomson y sustituye el fundamento del modelo Small por uno más reciente y denso.

La versión 1.1 introduce tres cambios técnicos destacables: razonamiento con presupuestos explícitos (genera aproximadamente un 65 % menos de tokens que Thomson-1.0-Small en los benchmarks medidos a esfuerzo medio), esfuerzo de razonamiento seleccionable entre tres niveles (low, medium y xhigh, con medium por defecto) y un uso más eficiente de herramientas en tareas agénticas. Mantiene la ventana de contexto nativa de 262.144 tokens del modelo base.

Su relevancia actual radica en que demuestra un patrón de "modelo como fábrica": tomar un modelo abierto de última generación y aplicar post-entrenamiento especializado con datos expertos propios, DPO, RL (GSPO) y una etapa dedicada de alineación de valores, obteniendo mejoras medibles en tareas legales, fiscales, agénticas y de código frente al modelo base sin necesidad de preentrenamiento desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (derivado de Qwen3.8-27B) |
| Parametros totales | 27.356.728.560 (~27B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el autor no lista formatos cuantizados) |
| Idiomas soportados | no disponible en la model card (el benchmark de multilingüismo sugiere soporte multilingüe, sin listado explícito) |
| Licencia | polyform-strict-1-0-0 (PolyForm Strict 1.0.0) |
| Formato de pesos | safetensors (librería transformers) |

Otros datos del repositorio: tamaño del repo 54,7 GB, pipeline `image-text-to-text`, modelo base `Qwen/Qwen3.8-27B`, creado el 2026-12-14.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal denso de 27B parámetros, heredado íntegramente de Qwen3.8-27B. No hay mezcla de expertos ni mecanismos híbridos declarados. El post-entrenamiento consumió aproximadamente 10.800 horas de GPU B200, contabilizando todos los nodos de cada trabajo, incluidos los de generación y juez.

El pipeline de entrenamiento se divide en dos fases. La primera, centrada en comportamiento y habilidades, aplica optimización de preferencias (DPO) sobre datos de preferencia legales, de investigación y agénticos escritos por expertos, seguida de aprendizaje por refuerzo con GSPO sobre razonamiento legal multi-paso, seguimiento de instrucciones, investigación profunda y tareas agénticas legales. Las recompensas de RL incluyen presupuestos de longitud de razonamiento por nivel de esfuerzo, penalización por respuestas inacabadas y penalizaciones relativas al grupo por llamadas a herramientas. La segunda fase, centrada en valores, aplica alineación de valores dirigida por el equipo Thomson Reuters Labs Value y una optimización de preferencias posterior que restaura los rechazos de seguridad y preserva las capacidades generales.

La innovación técnica principal es el control explícito del esfuerzo de razonamiento (low, medium, xhigh) implementado mediante presupuestos de tokens entrenados en RL, junto con la penalización por uso ineficiente de herramientas en entornos agénticos.

## Capacidades

- Generación de texto y razonamiento en dominios legales, fiscales y de investigación.
- Razonamiento con esfuerzo seleccionable: niveles low, medium (por defecto) y xhigh, que ajustan el equilibrio entre velocidad y profundidad.
- Razonamiento eficiente: aproximadamente un 65 % menos de tokens generados que Thomson-1.0-Small y un 7 % menos que el modelo base en los benchmarks medidos, con puntuaciones superiores en Legal IR, Legal Reasoning y Human Queries.
- Uso de herramientas (tool calling) optimizado mediante RL, premiando la selección de la herramienta correcta con argumentos correctos y en menos llamadas.
- Capacidades agénticas y razonamiento multi-paso para flujos de investigación profunda y tareas legales encadenadas.
- Procesamiento de documentos y RAG (mejora de +3,7 puntos frente al modelo base).
- Codificación (mejora de +7,8 puntos frente al modelo base).
- Multilingüismo (81,9 en el benchmark interno, el mejor de los tres modelos comparados).
- Pipeline declarado `image-text-to-text`, lo que indica capacidad de entrada de imágenes, si bien la model card no detalla el mecanismo ni el alcance de la visión.
- Alineación de valores con respuestas equilibradas y multiperspectiva en temas políticamente sensibles, manteniendo rechazos de seguridad.
- Etiquetas think para el modo de razonamiento (mencionadas implícitamente en la descripción de esfuerzo de razonamiento; la model card no detalla su sintaxis).

## Casos de uso

- Revisión y análisis de contratos: el modelo obtiene 71,8 en Contract Understanding y 89,2 en Legal Summarization, por lo que es adecuado para extraer cláusulas, resumir contratos largos y señalar riesgos, aprovechando la ventana de 262.144 tokens para documentos extensos sin troceado agresivo.
- Búsqueda legal (Legal IR): con 52,4 en Legal IR, el mejor de los tres modelos comparados, puede integrarse en sistemas de recuperación y respuesta sobre corpus jurisprudenciales y normativos, combinando recuperación documental con generación aumentada.
- Asesoramiento fiscal asistido: con 89,6 en CoCoTax, el mejor resultado de la tabla, es apto para responder consultas fiscales complejas y generar borradores de análisis, siempre con revisión humana dado el carácter de alto riesgo.
- Agentes de investigación legal: el modelo obtiene 81,1 en General Agent y fue entrenado con penalizaciones por llamadas ineficientes a herramientas, lo que lo hace adecuado para flujos multi-paso que consultan bases de datos legales, legislación y fuentes externas con tool calling.
- Automatización de atención a consultas legales de usuarios finales: con 87,5 en Human Queries (Legal), puede gestionar conversaciones multi-turno con contexto largo, aunque Thomson-1.0-Small puntúa más alto en esa métrica concreta (90,2).
- Procesamiento documental y RAG empresarial: con 78,7 en Document Processing & RAG (+3,7 sobre el base), encaja en pipelines de extracción, clasificación y resumen de documentación legal y fiscal.
- Asistencia a programación en entornos legales o fiscales: con 53,7 en Coding (+7,8 sobre el base), puede generar y revisar scripts de procesamiento de datos, automatizaciones de cumplimiento y utilidades internas.
- Razonamiento matemático aplicado a cálculo fiscal: con 92,5 en Math, es utilizable para cálculos y verificaciones numéricas en escenarios tributarios, con validación posterior.

## Benchmarks y rendimiento

Resultados publicados por el autor. Qwen3.8-27B y Thomson-1.1-Small se evalúan a esfuerzo de razonamiento medio; Thomson-1.0-Small con razonamiento activado. En negrita, el mejor valor.

| Benchmark | Qwen3.8-27B | Thomson-1.0-Small | Thomson-1.1-Small |
|---|---|---|---|
| Stanford LegalBench | **81,8** | 79,9 | 80,9 |
| Legal IR | 51,5 | 49,6 | **52,4** |
| Legal Reasoning | 69,8 | 68,2 | **71,1** |
| Legal Classification | 69,6 | **70,0** | 69,0 |
| Document Processing & RAG | 75,0 | 75,5 | **78,7** |
| Legal Summarization | 87,3 | **89,4** | 89,2 |
| Contract Understanding | **73,6** | 67,3 | 71,8 |
| Human Queries (Legal) | 84,2 | **90,2** | 87,5 |
| CoCoTax | 85,1 | 86,5 | **89,6** |
| Factuality | 54,4 | **61,1** | 56,3 |
| Long Context | 74,2 | **74,5** | 71,4 |
| Multilingualism | 79,6 | 76,6 | **81,9** |
| Instruction Following | **87,2** | 86,1 | 86,8 |
| Writing | **82,5** | 81,0 | 81,0 |
| Reasoning | **62,3** | 61,5 | 61,5 |
| General Agent | 78,7 | 77,0 | **81,1** |
| Coding | 45,9 | 37,4 | **53,7** |
| Math | 91,5 | **93,2** | 92,5 |

Eficiencia: el autor indica que Thomson-1.1-Small genera aproximadamente un 65 % menos de tokens que Thomson-1.0-Small (unas 3 veces menos) y un 7 % menos que el modelo base en los benchmarks medidos a esfuerzo medio, con puntuaciones superiores en Legal IR, Legal Reasoning y Human Queries. No se publican cifras absolutas de tokens por benchmark en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: no disponible de forma explícita en la información proporcionada. Como referencia por tamaño de pesos (27B parámetros, repo de 54,7 GB en BF16), el despliegue en precisión completa requiere del orden de 55 GB o más de memoria, lo que obliga a GPU de clase centro de datos o a cuantización.
- GPU recomendadas: no especificadas por el autor. El entrenamiento se realizó en B200 (10.800 GPU-horas). Para inferencia en BF16 se necesitan GPUs con 80 GB o más (A100 80GB, H100, B200) o configuraciones multi-GPU.
- Cabe en GPU de consumo: no disponible; no se han publicado pesos cuantizados ni estimaciones de VRAM para cuantizaciones (GGUF, AWQ, GPTQ) en la información proporcionada.
- Opciones de despliegue: la librería declarada es transformers; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| Thomson-1.1-Small | 27B denso | 262.144 tokens | PolyForm Strict 1.0.0 | Hugging Face (thomsonreuters) | CoCoTax 89,6; Legal IR 52,4; Coding 53,7; General Agent 81,1 |
| Qwen3.8-27B (modelo base) | 27B denso | 262.144 tokens | no disponible en la información proporcionada | Hugging Face (Qwen) | Stanford LegalBench 81,8; Instruction Following 87,2; Writing 82,5; Reasoning 62,3 |
| Thomson-1.0-Small | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face (thomsonreuters) | Human Queries (Legal) 90,2; Factuality 61,1; Long Context 74,5; Math 93,2 |

Nota: la comparativa se limita a los tres modelos presentes en los datos proporcionados; no se dispone de información sobre otros modelos de la misma categoría.

## Limitaciones y advertencias

- Licencia PolyForm Strict 1.0.0: es una licencia restrictiva que no permite uso comercial sin autorización expresa del titular; cualquier despliegue en producción debe revisarse legalmente antes de su adopción.
- El modelo está orientado a trabajo profesional de alto riesgo (legal y fiscal); sus salidas no constituyen asesoramiento profesional y requieren supervisión humana.
- Riesgo de alucinación: la puntuación de Factuality es 56,3, inferior a la de Thomson-1.0-Small (61,1) y solo ligeramente superior a la del modelo base (54,4), lo que indica una fiabilidad factual moderada.
- Long Context: 71,4, por debajo del modelo base (74,2) y de Thomson-1.0-Small (74,5), por lo que el rendimiento en contextos muy largos puede degradarse respecto a alternativas.
- Contract Understanding (71,8) y Legal Classification (69,0) quedan por debajo del modelo base y de Thomson-1.0-Small respectivamente; no es el mejor modelo en todas las tareas legales.
- Idiomas soportados no listados explícitamente en la model card; el benchmark de multilingüismo (81,9) sugiere cobertura amplia, pero no se detallan los idiomas concretos.
- Capacidad de visión declarada por el pipeline `image-text-to-text`, pero sin documentación sobre su alcance, calidad o limitaciones.
- No se han publicado pesos cuantizados ni guías de despliegue en la información disponible, lo que dificulta la inferencia en hardware de consumo.
- El modelo incluye una etapa de alineación de valores con rechazos de seguridad; en temas sensibles puede declinar responder o adoptar un tono deliberadamente equilibrado que no se ajuste a todos los casos de uso.
- Repositorio recién creado (2026-12-14) con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thomsonreuters/Thomson-1.1-Small
- Licencia PolyForm Strict 1.0.0: https://polyformproject.org/licenses/strict/1.0.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
