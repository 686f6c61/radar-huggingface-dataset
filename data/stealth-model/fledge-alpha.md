# stealth-model/fledge-alpha

## Resumen

Fledge Alpha es un modelo de lenguaje multimodal con razonamiento y contexto largo publicado por Stealth Models bajo licencia CC BY 4.0. La model card lo identifica como una versión temprana de Inkling 2 Small, desarrollado por Thinking Machines y revelado el 5 de noviembre de 2026, cuya versión acabada se publicó posteriormente (el 12 de noviembre de 2026 salieron los pesos de Inkling 2 Small). El repositorio de Hugging Face bajo el identificador `stealth-model/fledge-alpha` no contiene pesos: su tamaño es de 0,0 GB y el contenido se limita a material de evaluación, imágenes de paneles y enlaces externos.

El modelo acepta texto e imágenes como entrada, admite llamadas a herramientas y declara una ventana de contexto de 1.048.576 tokens. Según las pruebas de Stealth Models, la velocidad observada ronda los 63 tokens por segundo. La versión acabada, Inkling 2 Small, tiene 594.000 millones de parámetros totales con 17.000 millones activos, lo que la sitúa en la categoría de modelos MoE de gran escala que requieren infraestructura de servidor.

La relevancia de este repositorio es principalmente forense y documental: Stealth Models lo utiliza para trazar la identidad del modelo anónimo que apareció en OpenCode el 1 de octubre de 2026 mediante el cotejo de recuentos de tokens sobre 24 textos cortos, técnica que confirmó la correspondencia con el tokenizador de Inkling 2 Small el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la versión acabada, Inkling 2 Small, es un modelo MoE con 594B totales y 17B activos) |
| Parametros totales | no disponible para Fledge Alpha; 594.000 millones en Inkling 2 Small |
| Parametros activos | no disponible para Fledge Alpha; 17.000 millones en Inkling 2 Small |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible en el repositorio; existen GGUF de la versión acabada (desde 172 GB) |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 (el repositorio); la versión acabada Inkling 2 Small se distribuye bajo Apache 2.0 |
| Formato de pesos | no disponible (el repositorio no contiene pesos; los pesos originales de Inkling 2 Small se publican en safetensors y en GGUF) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de Fledge Alpha. La model card indica que se trata de una versión temprana de Inkling 2 Small, un modelo desarrollado por Thinking Machines descrito como multimodal (texto e imagen), con capacidades de razonamiento, soporte de llamadas a herramientas y una ventana de contexto de 1.048.576 tokens. La versión acabada se presenta como un modelo de mezcla de expertos de 594.000 millones de parámetros totales y 17.000 millones activos.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del corpus, el uso de RLHF o DPO, ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. La model card menciona una observación empírica de Stealth Models: una de sus peticiones devolvió dos recuentos de tokens distintos, lo que sugiere la posible existencia de un enrutador por detrás, aunque la propia entidad lo describe como una incógnita sin resolver.

## Capacidades

- Generación de texto y razonamiento en modo explícito (la model card menciona etiquetas think para el razonamiento).
- Comprensión de imágenes como entrada, junto con texto (multimodalidad de entrada).
- Llamadas a herramientas (tool calling) confirmadas en la ficha de hechos del autor.
- Contexto largo de 1.048.576 tokens, apto para documentos extensos o conversaciones de muchos turnos.
- Capacidades de razonamiento multi-paso y agentes: no disponibles como afirmación explícita; el soporte de tool calling es el único indicio documentado.
- Capacidades multilingües: no disponibles; el repositorio no declara idiomas.
- Capacidad especial destacada en las evaluaciones: mejor desempeño en tareas con personajes que en tareas de reflexiones (según StealthMark).

## Casos de uso

- Análisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede ingerir contratos, expedientes o bases de código completas en una sola pasada sin troceado, lo que simplifica pipelines de resumen y extracción de entidades.
- Atención al cliente multi-turno: la ventana de contexto larga permite mantener historiales de conversación muy extensos y combinar texto e imágenes (por ejemplo, capturas de errores) en la misma sesión.
- Agentes con herramientas: el soporte de tool calling permite integrar el modelo en flujos que consultan APIs, bases de datos o sistemas de ficheros, siempre que se implemente la orquestación en el cliente.
- Evaluación forense de identidad de modelos: el caso documentado por Stealth Models (cotejo de recuentos de tokens sobre 24 textos) muestra un uso concreto para atribuir modelos anónimos a un tokenizador conocido.
- Análisis de imágenes con contexto textual largo: la entrada multimodal combinada con contexto extenso resulta adecuada para revisar capturas, documentación escaneada y logs en una misma consulta.
- Investigación sobre razonamiento: las etiquetas think permiten estudiar trazas de razonamiento en tareas de dificultad media, aunque la model card no detalla el formato exacto de esas trazas.
- Prototipado con servicio gestionado: la versión acabada está disponible en Together a 0,30 USD por millón de tokens de entrada y 1,00 USD por millón de salida, lo que permite probar el modelo sin adquirir hardware.

## Benchmarks y rendimiento

Los únicos resultados publicados corresponden a StealthMark 1.10.3, aplicados a la versión temprana (Fledge Alpha), no a Inkling 2 Small ya publicado:

| Benchmark | Resultado |
|---|---|
| StealthMark (puntuación global) | 33,0 |
| General Intelligence | 25,1 |
| Visual Intelligence | 42,9 |
| Raccoon | 63,4 |
| Selfie | 61,1 |
| Beach | 43,4 |
| Ground Truth | 36,8 |
| Mona Lisa | 28,3 |
| Newton's Mirror | 16,4 |
| Foresight, Latch, Last Hour, Stitchlight | no evaluados |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Tampoco hay datos de latencia ni de throughput más allá de la cifra aproximada de 63 tokens por segundo registrada por Stealth Models en sus pruebas.

## Requisitos de hardware

- Fledge Alpha no tiene pesos publicados en este repositorio (0,0 GB), por lo que no es posible ejecutarlo localmente a partir de él.
- Para la versión acabada (Inkling 2 Small, 594B totales y 17B activos), los pesos originales requieren al menos 500 GB de VRAM.
- Los ficheros GGUF de Unsloth para Inkling 2 Small empiezan en 172 GB; memoria RAM y VRAM juntas deben cubrir esa cifra, por lo que no cabe en un Strix Halo de 128 GB.
- Para GPU de consumo, la alternativa indicada es Inkling 2 Mini en GGUF, que llega a caber en una tarjeta de 16 GB.
- Opciones de despliegue conocidas para la versión acabada: pesos originales en Hugging Face, GGUF de Unsloth y servicio gestionado en Together. No se documentan vLLM, llama.cpp, Ollama ni TGI para Fledge Alpha.
- Latencia y throughput: aproximadamente 63 tokens por segundo según las pruebas de Stealth Models; no hay más mediciones disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fledge Alpha (Stealth Models / Thinking Machines) | no disponible (versión temprana) | 1.048.576 tokens | CC BY 4.0 | Solo material de evaluación en HF; sin pesos |
| Inkling 2 Small (Thinking Machines) | 594B totales / 17B activos | no disponible en esta ficha | Apache 2.0 | Pesos originales en HF, GGUF de Unsloth, Together (0,30 / 1,00 USD por millón de tokens) |
| Inkling 2 Mini (Thinking Machines) | no disponible | no disponible | no disponible | GGUF de Unsloth; cabe en GPU de 16 GB |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría, por lo que no es posible establecer una comparación de rendimiento numérica. Tampoco se conocen modelos directamente comparables en el repositorio de Fledge Alpha más allá de las dos variantes familiares mencionadas.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no puede desplegarse ni evaluarse localmente a partir de `stealth-model/fledge-alpha`.
- Los resultados de StealthMark corresponden a la versión temprana y no deben extrapolarse a Inkling 2 Small publicado.
- La identidad completa del modelo no está cerrada desde el punto de vista de Stealth Models: queda sin explicar el tercer recuento de tokens distinto y la posible existencia de un enrutador.
- El rendimiento es notablemente inferior en tareas de reflexión (Newton's Mirror: 16,4) frente a tareas con personajes (Raccoon: 63,4), lo que indica una debilidad concreta en razonamiento visual por espejos o reflexiones.
- No hay información sobre sesgos, riesgos de alucinación ni idiomas soportados; debe asumirse que no existen garantías de calidad multilingüe.
- La licencia CC BY 4.0 afecta al material del repositorio (texto e imágenes de la model card), no a unos pesos que no existen aquí; la versión acabada usa Apache 2.0 y conviene verificar sus condiciones antes de uso comercial.
- Los requisitos de hardware de la versión acabada (mínimo 500 GB de VRAM o 172 GB en GGUF) excluyen su ejecución en equipos de consumo; declarar este límite antes de planificar cualquier despliegue.
- El coste en Together (0,30 USD/1M entrada, 1,00 USD/1M salida) debe tenerse en cuenta en el dimensionamiento operativo.
- No se han publicado pesos, datos de entrenamiento ni documentación técnica detallada; cualquier afirmación sobre la arquitectura de Fledge Alpha quedaría sin respaldo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stealth-model/fledge-alpha
- Guía de Fledge Alpha en Stealth Models: https://stealthmodels.com/fledge-alpha
- Ficha de Fledge Alpha en Stealth Models con la sección de identidad: https://stealthmodels.com/fledge-alpha?hf_fledge#identity
- Ficha de acceso, coste y despliegue: https://stealthmodels.com/fledge-alpha?hf_fledge#access
- Resultados completos de Fledge Alpha: https://stealthmodels.com/benchmarks/models/fledge-alpha
- StealthMark: https://stealthmark.ai/
- Benchmark Newton's Mirror: https://stealthmark.ai/benchmarks/newtons-mirror
- Ficha de Fledge Alpha en StealthMark: https://stealthmark.ai/models/fledge-alpha
- Leaderboard de StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
- Pesos originales de Inkling 2 Small: https://huggingface.co/thinkingmachines/Inkling-2-Small
- GGUF de Inkling 2 Small (Unsloth): https://huggingface.co/unsloth/Inkling-2-Small-GGUF
- GGUF de Inkling 2 Mini (Unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Imagen social-card: https://stealthmodels.com/fledge-alpha/assets/social-card.png
- Paneles del repositorio: https://huggingface.co/stealth-model/fledge-alpha/resolve/main/panels/hero.webp
