# Tom09S/wikimind-4-5B-E2B-small

## Resumen

WikiMind 4 5B E2B small es un ajuste fino supervisado (SFT) sobre `unsloth/gemma-4-E2B-it`, el modelo multimodal de Google DeepMind de la familia Gemma 4. Lo desarrolla el usuario independiente Tom09S y se distribuye con licencia Apache 2.0. El modelo conserva la arquitectura original de Gemma 4 E2B (aproximadamente 5.123 millones de parámetros totales, unos 2B efectivos) y añade un entrenamiento corto con LoRA r=16 fusionado en 16 bits, orientado a mejorar el seguimiento de instrucciones, el código y el razonamiento en francés e inglés.

El problema que aborda es el de los modelos pequeños que rinden por debajo de su tamaño en tareas de instrucción y generación de código. Según la model card, el ajuste eleva HumanEval pass@1 de 0,585 a 0,677 (+0,091) y alcanza un 94 % en el benchmark interno WikiMind, con un consumo de 3,0 GB de RAM en cuantización Q4_K_M. Es relevante porque demuestra que un ajuste de muy bajo coste (147 pasos, GPU T4 en Kaggle) puede producir mejoras medibles en un modelo compacto que cabe en hardware de consumo.

El modelo está pensado para despliegue local en llama.cpp y Transformers, con soporte de decodificación especulativa mediante un drafter MTP companion. Su ventana de contexto, sus tipos de cuantización y su composición de datos de entrenamiento no están detallados en la información disponible más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4 E2B, image-text-to-text) |
| Parametros totales | 5.123.178.051 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (los ejemplos de uso emplean `-c 8192`) |
| Tipos de cuantizacion | GGUF (Q4_K_M citado; existen cuantizaciones en el repo GGUF del autor) |
| Idiomas soportados | francés, inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-4-E2B-it`, un transformer denso de la familia Gemma 4 con capacidades image-text-to-text. Sobre esa base se aplicó un LoRA de rango 16 sobre las capas de atención y los MLP de la parte de texto, que posteriormente se fusionó en 16 bits. El entrenamiento consistió en 3 épocas y 147 pasos con una tasa de aprendizaje de 2e-4, ejecutado en una GPU T4 de Kaggle. El conjunto de datos combina 515 ejemplos escritos a mano en francés e inglés (con y sin prompt de sistema, multi-turno y preguntas trampa) y 265 ejemplos de replay generados por el propio modelo de partida para mitigar el olvido catastrófico.

La innovación destacable no está en la arquitectura, sino en el ecosistema de despliegue: el autor publica un drafter MTP (multi-token prediction) companion, con pesos de Google DeepMind no reentrenados, que permite decodificación especulativa en llama.cpp. Según la model card, en un prompt de código se aceptan aproximadamente el 73 % de los tokens propuestos, manteniendo la salida idéntica a la del modelo solo. El ajuste se realizó en modo sin reflexión (no thinking), con la plantilla de chat de Gemma 4.

## Capacidades

- Generación de texto conversacional en francés e inglés, con soporte de plantilla de chat de Gemma 4.
- Generación de código: Python y otros lenguajes, con mejora medida en HumanEval pass@1 (0,585 a 0,677).
- Razonamiento matemático y lógico: 100 % en las categorías de matemáticas y lógica del benchmark interno WikiMind.
- Manejo de contexto largo: 100 % en la categoría de contexto largo del benchmark interno.
- Procesamiento image-text-to-text heredado del modelo base Gemma 4 E2B (la model card no detalla el alcance de esta capacidad tras el ajuste).
- Seguimiento de instrucciones y preguntas trampa, reforzado por los ejemplos de entrenamiento.
- Decodificación especulativa mediante drafter MTP para acelerar la generación.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso agéntico en la información disponible.

## Casos de uso

- Asistente de código en local: el modelo puede generar funciones y scripts (por ejemplo, números primos hasta n) en un portátil con 3 GB de RAM en Q4_K_M, lo que lo hace adecuado para entornos sin GPU dedicada o con privacidad estricta.
- Autocompletado y revisión en pipelines de CI/CD: con HumanEval pass@1 de 0,677 y lectura de prompt a 404 tokens/s, puede integrarse como paso de generación de tests o parches en un runner con llama.cpp.
- Chatbot de atención al cliente en francés: los ejemplos multi-turno y con prompt de sistema del entrenamiento lo orientan a conversaciones guiadas; su bajo consumo permite desplegarlo en una instancia pequeña.
- Procesamiento de documentos con contexto largo: la categoría de contexto largo al 100 % en el benchmark interno sugiere uso para resumen o extracción sobre entradas extensas, siempre que se configure una ventana adecuada (los ejemplos usan 8192).
- Generación de contenido y redacción asistida en francés: con un 83 % en redacción y un 92 % en francés en el benchmark interno, encaja en borradores y reescritura, no en publicación sin revisión.
- Educación y tutoría de matemáticas y lógica: los resultados del 100 % en ambas categorías lo hacen apto para ejercicios guiados y explicaciones paso a paso en entornos de bajo recursos.
- Prototipado rápido con decodificación especulativa: el drafter MTP permite acelerar la inferencia en demos y pruebas de concepto sin cambiar la salida del modelo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| WikiMind benchmark (global) | 94 % | Benchmark interno del autor, GGUF, una sola ejecución |
| WikiMind: matemáticas | 100 % | Categoría interna |
| WikiMind: lógica | 100 % | Categoría interna |
| WikiMind: contexto largo | 100 % | Categoría interna |
| WikiMind: cultura | 93 % | Categoría interna |
| WikiMind: código | 93 % | Categoría interna |
| WikiMind: instrucciones | 92 % | Categoría interna |
| WikiMind: francés | 92 % | Categoría interna |
| WikiMind: redacción | 83 % | Categoría interna |
| HumanEval pass@1 | 0,677 | Medido sobre el modelo LoRA antes de fusionar, no sobre los pesos fusionados ni los GGUF |
| HumanEval pass@1 (base) | 0,585 | Modelo de partida |
| Velocidad de generación | 20,2 tokens/s | Modelo denso, en Q4_K_M |
| Velocidad de lectura de prompt | 404 tokens/s | Casi el doble que el siguiente de la gama |
| RAM en pico | 3,0 GB | Q4_K_M |
| Aceptación del drafter MTP | ~73 % | En prompt de código |

Los datos de la gama WikiMind comparan modelos MoE con 34 a 52 tokens/s de generación; este modelo denso genera más lento pero lee prompts más rápido y consume menos de la mitad de RAM. El propio autor advierte que las medidas son de muestra pequeña, en greedy y de una sola ejecución.

## Requisitos de hardware

- VRAM/RAM estimada: 3,0 GB en pico con cuantización Q4_K_M; el repo principal en safetensors ocupa 10,3 GB (pesos en 16 bits).
- GPU recomendadas: no se especifican; el entrenamiento se hizo en una T4 de Kaggle, lo que sugiere que la inferencia es viable en GPUs de gama media y baja.
- GPU de consumo: cabe en tarjetas con 4 GB o más de VRAM en Q4_K_M; en CPU es viable con 3 GB de RAM libre.
- Opciones de despliegue: llama.cpp (`llama-server`), Transformers con `AutoModelForCausalLM` en bfloat16, y el drafter MTP para decodificación especulativa con `--spec-type draft-mtp --spec-draft-n-max 3`.
- Latencia y throughput: 20,2 tokens/s de generación y 404 tokens/s de lectura de prompt en Q4_K_M, según el autor; el drafter acelera la generación manteniendo la salida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WikiMind 4 5B E2B small | 5,12B totales (~2B efectivos) | no disponible | HumanEval 0,677; WikiMind 94 % | Apache 2.0 | Hugging Face |
| Gemma 4 E2B it (base) | ~5B totales (~2B efectivos) | no disponible | HumanEval 0,585 | Gemma (no confirmada en la información) | Hugging Face vía unsloth |
| Modelos MoE de la gama WikiMind | no disponible | no disponible | 34-52 tokens/s; puntuación inferior a 94 % | no disponible | Hugging Face (gama del autor) |

La comparación con modelos de otros autores no está disponible en la información proporcionada. La única referencia cuantitativa es el modelo base y los modelos MoE de la propia gama WikiMind, que generan más rápido pero obtienen puntuaciones inferiores en el benchmark interno (el siguiente mejor está en 65 %).

## Limitaciones y advertencias

- Las mediciones proceden de muestras pequeñas, en modo greedy y de una sola ejecución; no deben generalizarse.
- La mejora de HumanEval se midió sobre el modelo LoRA antes de la fusión, no sobre los pesos fusionados ni sobre los GGUF publicados.
- Como todo modelo pequeño, puede equivocarse, inventar hechos y fallar en el seguimiento de instrucciones.
- El entrenamiento se limita a 515 ejemplos manuales y 265 de replay, lo que reduce la cobertura de dominios y estilos.
- Idiomas soportados: francés e inglés; no se documenta rendimiento en castellano ni en otros idiomas.
- La capacidad multimodal image-text-to-text se hereda del modelo base, pero la model card no detalla su calidad tras el ajuste.
- No se documenta soporte de tool calling ni de flujos agénticos; conviene verificarlo antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene sus propias condiciones que deben revisarse.
- El uso del drafter MTP requiere una versión reciente de llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tom09S/wikimind-4-5B-E2B-small
- Cuantizaciones GGUF: https://huggingface.co/Tom09S/wikimind-4-5B-E2B-small-GGUF
- Drafter MTP: https://huggingface.co/Tom09S/wikimind-4-5B-E2B-small-assistant
- Drafter GGUF: https://huggingface.co/Tom09S/wikimind-4-5B-E2B-small-assistant-GGUF
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it
