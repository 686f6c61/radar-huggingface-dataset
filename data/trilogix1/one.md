# Trilogix1/ONE

## Resumen

O.N.E (Organized Network Entity) es un prototipo de arquitectura cognitiva simbólica desarrollado por Klaudi Bregu bajo el seudónimo Trilogix1. A diferencia de los modelos de lenguaje convencionales, no se trata de un transformer ni de un modelo neuronal denso: el conocimiento se almacena como un grafo explícito de relaciones tipadas (`concepto --relación--> concepto`) y el lenguaje se produce seleccionando y componiendo relaciones almacenadas, no prediciendo continuaciones probables. El repositorio ocupa 0,3 GB y se distribuye con la etiqueta de pipeline `graph-ml`.

El sistema se presenta como un primer prototipo funcional (versión 0.2.0) implementado únicamente con la biblioteca estándar de Python 3.14. Su propuesta central es que unos pocos kilobytes de información (el alfabeto más un diccionario de conceptos) bastan para iniciar un bucle de adquisición de conocimiento en tiempo de ejecución, sin reentrenamiento. Incorpora capas explícitas para percepción, razonamiento multi-salto, señales afectivas de control, sentidos virtuales y un mecanismo de deliberación que puede responder, preguntar o rechazar según la estructura de conocimiento disponible.

La relevancia del proyecto es conceptual más que práctica: explora si una arquitectura simbólica con activación dispersa puede ofrecer transparencia total (cada elemento almacenado es inspeccionable) y groundedness estructural (el sistema no puede emitir una frase fluida en lugar de un hecho ausente). No obstante, el propio autor reconoce que no demuestra todavía manejo gramatical maduro, enlace semántico ni predicción distribucional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Simbólico-asociativa; grafo de relaciones tipadas con pipeline de capas L00–L99 |
| Parámetros totales | no disponible (no es un modelo neuronal con parámetros) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no aplica (sistema simbólico, sin pesos numéricos) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | no aplica; persistencia binaria propia (capa L99) |
| Versión | 0.2.0 |
| Stack | Python 3.14, solo biblioteca estándar |
| Tamaño del repositorio | 0,3 GB |
| Dataset asociado | Trilogix1/English_structured |

## Arquitectura y entrenamiento

O.N.E no se entrena mediante descenso de gradiente. Su "entrenamiento" consiste en la inserción, corrección y degradación de hechos en un grafo en tiempo de ejecución (capa L91, learning). La arquitectura ejecuta un flujo de trabajo ordenado y fijo de capas, cada una de las cuales lee o extiende el contexto de trabajo sin inventar contenido: identidad (L00), percepción y tokenización (L10), parser de intención y tripletas (L11), canales de entrada C0–C6 (L20), control de calidad de fuente (L21), contexto de trabajo (L30), razonamiento multi-salto (L40), recuperación simbólica directa (L50), ponderación condicionada por propósito (L55), selección top-k direccional (L58), nodo self (L70), appraisal afectivo (L71), alineación de propósito (L72), deliberación respuesta/pregunta/rechazo (L80), coste de acción (L81), sentidos virtuales (L82), generación de frases (L85), traza episódica (L90), aprendizaje (L91), recompensa (L92), memoria acotada (L95), auto-evolución opcional (L96) y persistencia binaria (L99).

Las tres propiedades que el autor destaca son: activación dispersa (la memoria puede crecer a millones de conceptos pero cada respuesta activa solo un concepto objetivo, su vecindario directo y un conjunto acotado de candidatos); groundedness estructural (el sistema responde, pregunta o rechaza según los hechos seleccionados, sin relleno estadístico); y adquisición online (los hechos se insertan y corrigen en tiempo de ejecución sin reentrenar). La memoria se separa por vida útil, función y mutabilidad, con memoria a corto plazo por turno (contexto de trabajo, conjunto de candidatos, canales, energía) y un grafo persistente que constituye la memoria a largo plazo.

## Capacidades

- Almacenamiento y consulta de conocimiento como tripletas `concepto --relación--> concepto` (por ejemplo, `dog is_a mammal`, `dog does bark`).
- Razonamiento multi-salto sobre relaciones almacenadas (capa L40).
- Composición de respuestas a partir de hechos seleccionados, no de predicción de tokens.
- Deliberación con cuatro salidas posibles: responder, respuesta blanda, preguntar o rechazar por contradicción (L80).
- Aprendizaje interactivo en tiempo de ejecución: inserción, corrección y degradación de hechos sin reentrenamiento.
- Señales afectivas y de control (appraisal, L71) y coste de acción (energía, L81) como mecanismos de decisión.
- Sentidos virtuales (L82) y trazas episódicas de saliencia (L90).
- Persistencia binaria del estado (L99) y capacidad opcional de auto-evolución (L96).
- Capacidades multilingües: no disponible; el modelo declara únicamente inglés.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible como capacidad formal; el bucle de interacción y aprendizaje es el mecanismo más cercano.
- Visión, audio, modo thinking: no disponible.

## Casos de uso

- Base de conocimiento inspeccionable para dominios acotados: se pueden cargar relaciones de un dominio concreto (por ejemplo, taxonomías de productos o terminología médica) y consultarlas con trazabilidad completa, ya que cada hecho almacenado es auditable.
- Sistemas de tutoría con adquisición incremental: el bucle de aprendizaje en tiempo de ejecución permite añadir conceptos y correcciones durante una sesión educativa sin reentrenar el sistema.
- Asistentes que admiten ignorancia: en escenarios donde es preferible preguntar o rechazar antes que alucinar (atención al cliente sensible, cumplimiento normativo), la capa de deliberación L80 ofrece ese comportamiento de forma estructural.
- Prototipado de investigación en arquitecturas cognitivas: el pipeline de capas es configurable (se pueden listar, desactivar y reactivar capas individuales), lo que lo convierte en un instrumento experimental para estudiar razonamiento simbólico y control afectivo.
- Gestión de memoria a largo plazo con coste acotado: la activación dispersa y la memoria acotada (L95) permiten crecer en vocabulario y relaciones manteniendo un coste de consulta limitado, adecuado para entornos con recursos restringidos.
- Enseñanza de fundamentos de IA simbólica: al depender solo de la biblioteca estándar de Python y ser completamente transparente, sirve como material didáctico para ilustrar grafos de conocimiento, recuperación simbólica y deliberación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; es un sistema simbólico en Python sin pesos neuronales en GPU.
- GPU recomendadas: no aplica; la ejecución es en CPU con la biblioteca estándar de Python 3.14.
- Cabe en cualquier equipo capaz de ejecutar Python 3.14; el repositorio ocupa 0,3 GB, mayoritariamente datos asociados.
- Opciones de despliegue: ejecución directa del motor Python; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a esta arquitectura.
- Latencia y throughput: no disponible; dependen del tamaño del grafo y del número de saltos de razonamiento, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| O.N.E (Trilogix1) | Simbólico-asociativo, grafo de relaciones | no aplica | no disponible | no disponible | Hugging Face, 0 descargas, 0 likes |
| Modelos de lenguaje transformer (categoría general) | Neuronal denso o MoE | millones a cientos de miles de millones | miles a millones de tokens | variable | amplia |
| Sistemas RAG sobre grafos de conocimiento | Recuperación + generación | depende del LLM subyacente | depende del LLM | variable | amplia |

No se dispone de modelos comparables directos de la misma categoría (arquitecturas cognitivas simbólicas con activación dispersa y adquisición online) en la información proporcionada. La comparación con transformers o con envoltorios RAG es solo categórica: O.N.E no predice tokens ni recupera fragmentos de documentos, sino que compone respuestas desde relaciones del grafo.

## Limitaciones y advertencias

- El propio autor indica que es un primer prototipo y que no demuestra manejo gramatical maduro, enlace semántico (frente al léxico) ni predicción distribucional.
- Solo soporta inglés; no hay soporte multilingüe declarado.
- La licencia no está disponible, por lo que el uso comercial queda sin marco legal claro y requiere contactar con el autor.
- El modelo tiene 0 descargas y 0 likes en Hugging Face y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni validación externa.
- Las señales afectivas son valores de control, no estados sentidos; el autor rechaza explícitamente la etiqueta de "modelo de consciencia".
- El conocimiento depende enteramente de los hechos insertados: si falta un hecho, el sistema preguntará o rechazará, pero no puede generalizar más allá de la estructura almacenada.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas.
- El pipeline de capas es fijo y ordenado; la calidad de la deliberación depende de la calidad de las tripletas y de las fuentes introducidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trilogix1/ONE
- Dataset asociado: https://huggingface.co/datasets/Trilogix1/English_structured
