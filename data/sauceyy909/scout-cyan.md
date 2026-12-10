# sauceyy909/Scout-Cyan

## Resumen

Scout Cyan es un adaptador LoRA (QLoRA de 4 bits) desarrollado por sauceyy909 sobre el modelo base google/gemma-4-12B-it, un vision-language model de 11,96 mil millones de parámetros con licencia Apache 2.0. El adaptador especializa el modelo para la lectura de diagramas de Feynman y la explicación de interacciones cuánticas (QED, QCD, electroweak y mecánica cuántica general), orientado a científicos e ingenieros del ámbito espacial. Resuelve un problema concreto: la separación explícita entre afirmaciones fundamentadas, recordadas, derivadas e inciertas mediante un pie de confianza denominado GRDU-1 que el modelo aprende a emitir al final de cada respuesta.

Técnicamente, el adaptador añade aproximadamente 65,6 millones de parámetros entrenables (0,55% del total) con rango LoRA 16 y alpha 32, manteniendo intacta la torre de visión del modelo base y su ventana de contexto nativa de 262.144 tokens. El artefacto pesa 250 MiB (262.373.216 bytes) en un único archivo safetensors, e incluye tokenizer, configuración de procesador y plantilla de chat, sin cabezas personalizadas ni tokens especiales nuevos.

Su relevancia actual reside en la combinación de especialización científica con un mecanismo de calibración de incertidumbre explícito, todo ello desplegable en una GPU de consumo de 12 GB en cuantización de 4 bits. Es un artefacto de investigación reproducible (se publican ajustes de entrenamiento, recuentos de filas, pico de VRAM, versiones de framework y sumas SHA-256) y se distribuye bajo Apache 2.0. La model card lo etiqueta como vista previa de investigación (linaje v0.2) y advierte de que no debe tratarse como una actualización evaluada con benchmarks frente a su predecesor Scout v1.0.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal (Gemma 4 12B): texto + imagen → texto |
| Parámetros totales | 11,96 mil millones (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Parámetros entrenables del adaptador | ~65,6 millones (0,55%) |
| Longitud de contexto | 262.144 tokens nativos; 32k–64k prácticos en 12 GB; hasta 131k con KV cache ajustada |
| Tipos de cuantización | QLoRA 4 bits para entrenamiento; el adaptador se distribuye en safetensors (sin cuantizar) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT, `task_type: CAUSAL_LM`) |
| Rango / alpha LoRA | r=16, alpha=32, dropout 0.0 |
| Tamaño del adaptador | 262.373.216 bytes (250 MiB) |
| Modalidades | texto + imagen → texto (el base acepta audio; el adaptador no se entrenó con audio) |
| Modelo base | google/gemma-4-12B-it (espejo de entrenamiento: unsloth/gemma-4-12b-it) |
| Librería | peft |

## Arquitectura y entrenamiento

El adaptador se construye sobre Gemma 4 12B, un transformer multimodal con torre de visión que se mantiene intacta durante el ajuste; el adaptador enseña únicamente al lado lingüístico a describir y razonar sobre lo que muestra la imagen. El entrenamiento emplea QLoRA de 4 bits con PEFT, rango 16 y alpha 32, sin dropout, sobre el espejo unsloth/gemma-4-12b-it del modelo base. El adaptador resultante añade unos 65,6 millones de parámetros entrenables, el 0,55% del total, y no introduce cabezas personalizadas ni tokens especiales nuevos.

La innovación técnica destacable es el entrenamiento para emitir el pie GRDU-1, que clasifica cada afirmación en cuatro categorías (grounded, recalled, derived, uncertain) y calcula una puntuación de confianza de eslabón más débil. El nombre Cyan corresponde a la ejecución de investigación del adaptador Scout de 600 pasos. La model card publica ajustes de entrenamiento, recuentos de filas, pico de VRAM, versiones de framework y sumas SHA-256 en `bundle_manifest.json`, lo que lo convierte en un artefacto reproducible. No se detalla en la información disponible la composición exacta del dataset ni el número de tokens de entrenamiento.

## Capacidades

- Lectura de diagramas de Feynman: identificación del proceso, partículas entrantes y salientes, vértices, acoplamientos y estructura de orden principal.
- Explicación de interacciones cuánticas en QED, QCD, electroweak y mecánica cuántica general.
- Separación de afirmaciones: distingue física establecida, afirmaciones dependientes del modelo y especulación.
- Emisión del pie GRDU-1 de calibración de confianza al final de cada respuesta, con puntuación de eslabón más débil.
- Razonamiento multimodal: texto e imagen de entrada, texto de salida.
- Contexto largo: mapas conceptuales, comparación fuente por fuente de acuerdos y tensiones, y contabilidad de citas `[S#]` sobre entradas extensas.
- Generación de texto conversacional y respuesta a preguntas de física.
- Base para ajustar un adaptador de física propio (pesos Apache 2.0 y receta documentada).
- No entrenado para audio, aunque el modelo base lo acepte.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Lectura asistida de diagramas de Feynman: el modelo recibe la imagen del diagrama y devuelve la identificación del proceso, las partículas y los vértices con su estructura de orden principal, apropiado por la torre de visión intacta y el ajuste específico en física de partículas.
- Estudio de física cuántica con separación de certeza: al terminar cada respuesta con el pie GRDU-1, el investigador sabe qué afirmaciones están fundamentadas en el texto o imagen aportados y cuáles son recordadas o derivadas, lo que resulta útil para revisar material docente.
- Análisis de artículos largos: con la ventana de 262.144 tokens (32k–64k cómodos en 12 GB) puede procesar papers y notas de clase completos y construir mapas conceptuales con contabilidad de citas `[S#]`.
- Comparación de fuentes: sobre entradas largas, el modelo puede señalar acuerdos y tensiones entre fuentes, apoyándose en el contexto extendido y en la separación grounded/recalled.
- Docencia y divulgación técnica: genera explicaciones de QED, QCD y electroweak dirigidas a ingenieros y científicos espaciales, con un registro adaptado y con indicación de incertidumbre.
- Prototipado en GPU de consumo: al ser un adaptador de 250 MiB sobre un base de 12B en 4 bits, cabe en una tarjeta de 12 GB (la model card cita la RTX 5070), lo que permite desplegar un asistente de física en estaciones de trabajo modestas.
- Punto de partida para adaptadores propios: la licencia Apache 2.0, el formato PEFT limpio y la receta documentada permiten reutilizarlo como base para especializaciones adicionales en física.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que debe consultarse la sección de estado de evaluación antes de tratar el modelo como una actualización evaluada frente a Scout v1.0.0.

## Requisitos de hardware

- VRAM estimada: el adaptador requiere un modelo base de 12B; en cuantización de 4 bits cabe en una GPU de 12 GB según la model card, con contexto práctico de 32k–64k y hasta 131k con KV cache ajustada.
- GPU recomendadas: RTX 5070 (citada explícitamente por el autor) y, en general, tarjetas de consumo con 12 GB o más; para contexto completo de 262k se necesitará hardware de mayor capacidad (no se especifica).
- Cabe en GPU de consumo: sí, en 4 bits y 12 GB, según la model card.
- Opciones de despliegue: Transformers + PEFT (receta oficial con `transformers>=5.17`, `peft>=0.22`, `torch>=2.6` y accelerate); no se documentan otras opciones como vLLM, llama.cpp o Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scout Cyan | 12B base + 65,6M adaptador | 262.144 tokens | Física cuántica y diagramas de Feynman con pie GRDU-1 | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Scout v1.0.0 | 12B base + adaptador | no disponible | Física cuántica | Apache 2.0 | Hugging Face (predecesor del mismo autor) |
| google/gemma-4-12B-it | 11,96B | 262.144 tokens | Modelo general multimodal | Apache 2.0 | Hugging Face (modelo base) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Scout Cyan con alternativas de la misma categoría.

## Limitaciones y advertencias

- El pie GRDU-1 es una autoevaluación, no una prueba: un pie con apariencia de confianza puede ser erróneo; debe usarse como ayuda de lectura para saber dónde verificar primero.
- Riesgo de alucinación inherente al modelo base, especialmente en afirmaciones marcadas como recalled o derived.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- No entrenado con audio, aunque el modelo base lo acepte.
- La model card lo etiqueta como vista previa de investigación (v0.2) y advierte de que no debe tratarse como una actualización evaluada con benchmarks frente a Scout v1.0.0.
- El contexto práctico en GPU de consumo se reduce a 32k–64k, muy por debajo de los 262k nativos.
- Licencia Apache 2.0 para el adaptador y el modelo base, lo que permite uso comercial; conviene verificar los términos del modelo base google/gemma-4-12B-it.
- No se documentan sesgos conocidos específicos en la información disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/sauceyy909/Scout-Cyan
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Espejo de entrenamiento: https://huggingface.co/unsloth/gemma-4-12b-it
- Predecesor Scout v1.0.0: https://huggingface.co/sauceyy909/Scout
