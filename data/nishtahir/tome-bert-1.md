# nishtahir/tome-bert-1

## Resumen

tome-bert-1 es un encoder especializado derivado de ModernBERT-base, desarrollado por el usuario nishtahir, que transforma cartas de Magic: The Gathering en representaciones vectoriales densas. El modelo resuelve un problema concreto del ecosistema de Commander: medir simultáneamente la similitud funcional entre cartas (mismo rol en un mazo) y la sinergia real de juego (cartas que aparecen juntas en mazos reales). Para ello emplea una arquitectura de doble cabeza sobre un backbone compartido.

La innovación principal es la separación de dos espacios de embedding: uno de 768 dimensiones orientado a la función de la carta (extraído de rankings funcionales graduados) y otro de 256 dimensiones orientado a la co-ocurrencia en mazos de Commander mediante NPMI. Esto permite que dos cartas como Lightning Bolt y Shock sean cercanas en el espacio de similitud funcional, mientras que el espacio de sinergia capture asociaciones empíricas de construcción de mazos.

El modelo cuenta con 163.989.760 parámetros, procesa únicamente texto de carta en inglés y se distribuye bajo licencia MIT. Es relevante para desarrolladores de herramientas de deckbuilding, recomendadores de cartas y análisis de metajuego que necesiten embeddings semánticos específicos del dominio en lugar de embeddings genéricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder (transformer) con doble cabeza: backbone compartido + cabeza de similitud (768 dim) + cabeza de sinergia (2 capas transformer, 256 dim) |
| Parametros totales | 163.989.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, cuantizacion no documentada) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de un checkpoint SimCSE no supervisado de answerdotai/ModernBERT-base y se entrena en dos etapas secuenciales. En la primera se entrena el backbone compartido junto con la cabeza de similitud de 768 dimensiones, usando rankings funcionales graduados de cartas con pérdidas de retrieval listwise y ranking pairwise. En la segunda etapa se congelan el backbone y la cabeza de similitud, y se entrena una cabeza de sinergia de 256 dimensiones compuesta por 2 capas transformer sobre pares de co-ocurrencia en mazos de Commander, empleando NPMI (normalized pointwise mutual information) como señal de asociación.

El preprocesado de entrada sustituye el nombre de la carta por el carácter `~` (mediante `card_text.py`), de modo que el modelo lee exclusivamente la mecánica de la carta y no memoriza nombres. La entrada acepta los campos de Scryfall `name`, `mana_cost`, `type_line`, `oracle_text`, `power` y `toughness`, y para cartas de doble cara se pasa `card_faces`. El modelo expone el método `embed_both`, que devuelve dos vectores de longitud unitaria por carta. No se documentan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá de los rankings funcionales y los pares de co-ocurrencia de Commander.

## Capacidades

- Extracción de features: genera embeddings de 768 dimensiones (similitud funcional) y 256 dimensiones (sinergia) para cada carta.
- Similitud semántica de cartas: agrupa cartas con el mismo rol de mazo (removal, ramp, draw, etc.).
- Modelado de sinergia: aproxima la probabilidad de que dos cartas se jueguen juntas en mazos de Commander reales.
- Procesamiento de cartas de doble cara mediante el campo `card_faces`.
- Normalización de nombres de carta a `~` para centrarse en la mecánica.
- Salida de vectores de longitud unitaria, listos para producto escalar como medida de similitud.
- No soporta tool calling, agentes, generación de texto ni razonamiento multi-paso: es un modelo de feature-extraction puro.
- Capacidad monolingüe (inglés).

## Casos de uso

- Recomendador de cartas para deckbuilding: dado un comandante o una carta semilla, calcular la similitud en el espacio de sinergia contra el pool de cartas para sugerir inclusiones que aparecen juntas en mazos reales.
- Detección de roles funcionales: usar el espacio de similitud de 768 dimensiones para clasificar cartas por rol (removal, ramp, card draw) y validar la curva y composición de un mazo.
- Análisis de sinergia de pareja: calcular el producto escalar de sinergia entre dos cartas para cuantificar su afinidad y priorizar combinaciones en herramientas de construcción asistida.
- Búsqueda semántica de cartas: indexar el pool completo de Scryfall con los embeddings y ofrecer búsqueda por lenguaje natural o por carta de referencia, superando la búsqueda por texto literal.
- Detección de duplicados funcionales: identificar cartas redundantes en un mazo comparando sus embeddings de similitud, útil para herramientas de optimización de listas.
- Análisis de metajuego: agrupar y clusterizar cartas por sinergia para estudiar arquetipos emergentes en datos de mazos de Commander.
- Filtrado en pipelines de generación de mazos: integrar el modelo como etapa de scoring en un generador automático de mazos, puntuando candidatas por sinergia con el comandante y el resto de la lista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en fp32 para los pesos (163,99 M de parámetros); en fp16 alrededor de 0,35 GB. El consumo real depende del tamaño de batch y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para batches pequeños; A100, H100 o RTX 4090 no son necesarias para este tamaño de modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el código personalizado); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser un encoder de feature-extraction estos motores de generación no son el objetivo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tome-bert-1 | 163,99 M | no disponible | Embeddings de cartas MTG (doble cabeza) | MIT | Hugging Face |
| answerdotai/ModernBERT-base | no disponible en la informacion | no disponible | Encoder generalista | Apache 2.0 (modelo base) | Hugging Face |
| Modelos de sentence-transformers genéricos (p. ej. all-MiniLM) | variable | variable | Sentence similarity general | variable | Hugging Face |

La comparación directa con alternativas específicas de dominio para Magic: The Gathering no está disponible en la información proporcionada. Frente a un encoder genérico, tome-bert-1 aporta dos espacios de embedding calibrados con señal del dominio (rankings funcionales y co-ocurrencia en Commander), lo que no puede replicarse con un sentence-transformer generalista sin fine-tuning adicional.

## Limitaciones y advertencias

- El modelo solo lee texto de carta; no consulta precios ni legalidad de formato.
- Entrenado exclusivamente en inglés; el texto de carta en otros idiomas no está soportado de forma fiable.
- No es un modelo generativo: no produce texto, solo embeddings; no sirve para chat, agentes ni razonamiento.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene auditar el código antes de desplegarlo en producción.
- La cabeza de sinergia se entrena sobre co-ocurrencia en mazos de Commander, por lo que su señal puede reflejar sesgos de la comunidad y no necesariamente sinergia mecánica óptima.
- Riesgo de que cartas con texto muy similar pero roles distintos queden próximas en el espacio de similitud; la evaluación debe hacerse por tarea.
- Licencia MIT permite uso comercial, pero el contenido de las cartas y marcas de Magic: The Gathering son propiedad de Wizards of the Coast; el modelo es contenido no oficial y no está afiliado ni respaldado por WotC.
- No se documentan la longitud de contexto ni el comportamiento con entradas largas (cartas con texto extenso o múltiples caras).
- Sin benchmarks publicados: el rendimiento real en retrieval o recomendación no está validado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nishtahir/tome-bert-1
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Scryfall (fuente de datos de cartas): https://scryfall.com
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios o demos adicionales.
