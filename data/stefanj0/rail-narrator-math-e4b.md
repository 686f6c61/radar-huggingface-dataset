# stefanj0/rail-narrator-math-e4b

## Resumen

rail-narrator-math-e4b es un adaptador LoRA (r16, alpha 32) entrenado sobre el modelo multimodal google/gemma-4-E4B-it para convertir notación matemática en narración hablada inteligible. Lo desarrolla el autor independiente stefanj0 como componente del proyecto de código abierto rail-narrator, un lector de documentos PDF que lee en voz alta artículos académicos, matemáticas incluidas. El adaptador resuelve un problema concreto: la capa de texto extraída de PDFs suele corromper las fórmulas, de modo que un motor de texto a voz convencional produce ruido ilegible; este LoRA reescribe cada pasaje matemático como las frases llanas que diría un narrador humano.

El adaptador afecta únicamente al decodificador de texto (34.881.536 parámetros entrenables), dejando intacta la torre de visión del modelo base, por lo que el proyector multimodal original sigue siendo válido. Se distribuye como pesos PEFT en safetensors (repo de 0,3 GB) bajo licencia Apache 2.0, y existen versiones fusionadas en GGUF (Q8_0 y Q4_K_M) en un repositorio separado. Esta es la ronda 6 del entrenamiento, calibrada para el prompt `math-interpret/8` de rail-narrator v0.1.18.

Su relevancia es de nicho pero clara: demuestra que un ajuste fino pequeño y bien dirigido sobre un modelo de 4B puede resolver una tarea de accesibilidad concreta con calidad cercana a la de un profesor de mayor tamaño (DeepSeek), manteniendo el coste de inferencia de un modelo que cabe en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r16, alpha 32) sobre decodificador de texto de Gemma-4-E4B-it; torre de visión congelada |
| Parametros totales | No disponible (modelo base google/gemma-4-E4B-it; adaptador: 34.881.536 parametros entrenables) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (GGUF fusionado, con importance matrix) |
| Idiomas soportados | No disponible (el prompt de sistema y los ejemplos estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT); GGUF (Q8_0, Q4_K_M) en repo separado |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado exclusivamente al decodificador de texto de Gemma-4-E4B-it, sobre la revisión base `ee0ef6023621cff504d758262d4e04895a5af4a2`. No se toca la torre de visión, de modo que el proyector multimodal original permanece válido y el modelo sigue aceptando recortes de página como imágenes junto al texto. El entrenamiento se realizó para el prompt `math-interpret/8` de rail-narrator v0.1.18, que define un rol de narrador para un oyente casual: omitir índices que solo cuentan, nombrar cada símbolo una sola vez junto a su significado y limitar la respuesta a una duración no muy superior a la de leer la notación.

Los datos de entrenamiento consisten en pasajes matemáticos emparejados con narraciones generadas por un profesor (DeepSeek), evaluados sobre 298 pasajes retenidos y 3.304 pasajes para la validación del formato. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información no está disponible en la model card. La innovación técnica destacable es el uso de un profesor de mayor tamaño para destilar el estilo de narración y la evaluación con jueces ciegos sobre pasajes retenidos, además de la cuantización Q4_K_M con importance matrix sin pérdida medible de calidad.

## Capacidades

- Narración hablada de matemáticas: convierte ecuaciones, símbolos y pasajes con notación en frases llanas sin símbolos, griegas, guiones bajos, circunflejos ni LaTeX.
- Comprensión multimodal: acepta recortes de página como imágenes junto a la capa de texto (habitualmente corrupta) y el texto circundante.
- Interpretación semántica de expresiones: describe qué cantidad se define, de qué depende, qué condición exige o qué se promedia, en lugar de leer símbolo a símbolo.
- Gestión de nombres de símbolos: distingue subíndices que forman parte del nombre (L sub c frente a L sub r) de índices que solo cuentan (sub t, sub i), que omite o expresa en palabras.
- Control de longitud: calibrado para que la respuesta no supere en más de la mitad la duración de leer la notación original.
- Formato de salida validado: el comprobador de la aplicación acepta la primera respuesta en el 97,2 % de los pasajes retenidos.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Lectura accesible de artículos académicos: integrado en rail-narrator, el adaptador permite que un lector de PDFs lea en voz alta papers con ecuaciones, sustituyendo la notación corrupta por frases comprensibles para personas con discapacidad visual o para escucha en movilidad.
- Audiolibros técnicos y material docente: convierte apuntes y libros de matemáticas, estadística o econometría en narraciones escuchables sin perder el significado de las fórmulas.
- Revisión de documentos científicos en movilidad: un investigador puede escuchar un paper mientras camina y captar qué define cada ecuación, apoyándose en la página para la notación exacta cuando la mire.
- Preprocesado para motores de texto a voz: actúa como capa intermedia que transforma LaTeX o capas de texto corruptas en texto plano pronunciable antes de pasarlo a un TTS, evitando que el motor lea símbolos.
- Generación de descripciones alternativas para figuras y ecuaciones: útil en pipelines de accesibilidad web que necesitan texto alternativo semántico para contenido matemático.
- Evaluación y destilación de narradores: sirve como referencia para comparar la calidad de narración matemática de modelos mayores (el profesor DeepSeek se equivoca en el 2-4 % de los pasajes) frente a un modelo de 4B desplegable en local.
- Herramientas de estudio para estudiantes: narración de pasos intermedios de derivaciones y definiciones en aplicaciones de repaso, con la ventaja de ejecutarse en hardware modesto.

## Benchmarks y rendimiento

Datos de la model card, sobre 298 pasajes retenidos y jueces ciegos:

| Metrica | Gemma-4-E4B-it sin ajustar | Ronda 5 (`/7`) | Ronda 6 (esta version) | DeepSeek (profesor) |
|---|---|---|---|---|
| Lectura erronea | 19% | 6% | 9% | 4% |
| Omisiones | 30% | 4% | 16% | 18% |
| Naturalidad (1-3) | 2,30 | 2,22 | 2,58 | 2,77 |
| Demasiado larga | 6% | 12% | 4% | 3% |

| Metrica adicional | Sin ajustar | Esta version |
|---|---|---|
| El validador de la app acepta la primera respuesta | 82,3% (300 pasajes) | 97,2% (3.304 pasajes) |
| Perdida en pasajes retenidos | No disponible | 0,396 |
| Lectura erronea en Q4_K_M | 19% | 9% |

La diferencia de errores entre la ronda 6 y la ronda 5 no es significativa con este tamaño de muestra (p = 0,07); frente al profesor, p = 0,011. La cuantización a Q4_K_M con importance matrix no mostró pérdida medible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo base de 4B, la inferencia requiere cargar el modelo base completo más el adaptador.
- GPU recomendadas: no especificadas en la model card; por el tamaño del modelo base, es plausible su ejecución en GPU de consumo, pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada; la existencia de GGUF Q4_K_M sugiere despliegue en CPU o GPU modestas mediante llama.cpp, sin cifras oficiales.
- Opciones de despliegue: PEFT con la librería de transformers para los pesos safetensors; llama.cpp u Ollama para los GGUF fusionados del repositorio `stefanj0/rail-narrator-math-e4b-GGUF`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rail-narrator-math-e4b (ronda 6) | Adaptador de 34,9 M sobre Gemma-4-E4B-it | No disponible | Narracion de matematicas | Apache 2.0 | Hugging Face (PEFT y GGUF) |
| rail-narrator-math-e4b ronda 5 (`v7-round5`) | Adaptador sobre Gemma-4-E4B-it | No disponible | Narracion de matematicas (prompt `/7`) | Apache 2.0 | Hugging Face (tag `v7-round5`) |
| DeepSeek (profesor) | No disponible | No disponible | Generacion de narraciones de referencia | No disponible | No disponible |
| Gemma-4-E4B-it sin ajustar | 4B (aproximado, no confirmado) | No disponible | Modelo multimodal general | No disponible | Hugging Face (google/gemma-4-E4B-it) |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría (adaptadores de narración matemática) en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere cargar google/gemma-4-E4B-it y aplicar los pesos PEFT; no funciona de forma aislada.
- Especializado en una única tarea y prompt: está calibrado para `math-interpret/8`; usarlo con otras instrucciones o para tareas generales degradará la calidad.
- Tasa de error del 9 % en lecturas: los errores típicos incluyen tratar un índice que forma parte del nombre como si solo contara, describir una matriz por su forma perdiendo sus entradas o parafrasear con un significado inventado.
- Omisiones del 16 %: puede dejar fuera información presente en el pasaje.
- Riesgo de alucinación semántica: al interpretar en lugar de leer, puede atribuir un significado incorrecto a una expresión ambigua.
- Idiomas: no se documentan; el prompt de sistema y los ejemplos están en inglés, por lo que el rendimiento en castellano no está verificado.
- Sesgos: no documentados en la model card.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-E4B-it, que pueden imponer restricciones adicionales.
- La ronda 5 es más precisa (6 % de errores frente al 9 %) si la exactitud prima sobre la naturalidad de la narración.
- El tamaño de muestra (298 pasajes) limita la significación estadística de algunas comparaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stefanj0/rail-narrator-math-e4b
- GGUF fusionados (Q8_0 y Q4_K_M): https://huggingface.co/stefanj0/rail-narrator-math-e4b-GGUF
- Proyecto rail-narrator: https://sjvrensburg.github.io/rail-narrator/
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
