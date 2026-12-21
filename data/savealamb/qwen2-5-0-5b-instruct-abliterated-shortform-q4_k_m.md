# savealamb/Qwen2.5-0.5B-Instruct-Abliterated-Shortform-Q4_K_M

## Resumen
Qwen2.5-0.5B-Instruct-Abliterated-Shortform-Q4_K_M es un ajuste fino en ingles del modelo Qwen2.5-0.5B-Instruct, publicado por el usuario savealamb en formato GGUF cuantizado Q4_K_M. Su objetivo es responder a peticiones que exigen una unica respuesta corta o un unico objeto JSON compacto, lo que lo orienta a tareas de extraccion de campos, transformaciones simples y salida estructurada con verificacion posterior por parte del llamante.

El modelo parte de un checkpoint previo del autor denominado Qwen2.5-abliterated-turbo, que ya incorpora una edicion de pesos orientada a reducir rechazos. Sobre esa base se anadio un adaptador LoRA de rango 16 entrenado con 256 pares de prompt y respuesta generados en ingles. El resultado se fusiono en pesos float32, se convirtio a float16 y se cuantizo a Q6_K dentro del preset mixto Q4_K_M, con un tamano de repositorio de 0,4 GB y un archivo GGUF de 397,8 MB.

Es relevante porque ilustra el ajuste fino extremadamente ligero de modelos de menos de 500 millones de parametros para tareas acotadas y despliegue en movil o CPU, aunque con una evaluacion muy limitada (84 prompts sinteticos) y advertencias explicitas del autor sobre seguridad, correccion y formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5), no disponible el detalle de configuracion |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama.cpp usa `-c 2048` |
| Tipos de cuantizacion | Q4_K_M (preset mixto; la matriz modificada se cuantiza a Q6_K) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo deriva de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 494 millones de parametros. La model card no detalla la configuracion interna (capas, dimensiones, cabezas de atencion ni ventana de contexto nativa), por lo que estos datos quedan como no disponibles. El checkpoint de partida es una version previamente editada denominada Qwen2.5-abliterated-turbo, que segun el autor incorpora una edicion de pesos que puede debilitar las salvaguardas del modelo original.

El ajuste fino se realizo con 256 pares de prompt y respuesta generados en ingles, mediante un adaptador LoRA de rango 16 con 92.160 parametros que actualiza la salida del ultimo bloque feed-forward. Se uso AdamW con tasa de aprendizaje 0,0025, perdida sobre el vocabulario completo y una penalizacion sobre cambios grandes en las activaciones. De 5 epocas se selecciono la epoca 3 al 70% de fuerza usando 64 prompts de validacion separados. El adaptador se fusiono en los pesos float32, la matriz modificada se paso a float16 y se cuantizo a Q6_K dentro del preset Q4_K_M; los otros 289 tensores y el tokenizador coinciden byte a byte con el GGUF padre. El autor indica que se trata de un derivado independiente y publica el SHA-256 `a7977d6638b8227046421742e96857ae56a91e585b81c5ae358f4f1913d2f724`.

## Capacidades
- Generacion de texto en ingles con plantilla ChatML original incluida en el GGUF.
- Salida estructurada: respuestas JSON compactas de un solo objeto, validas en el 24 de 24 solicitudes JSON del conjunto de prueba del autor.
- Extraccion de campos, transformaciones de mayusculas y minusculas, seleccion de palabras, resta, suma, conversion de tiempo, paridad y ordenacion en tareas simples.
- Respuestas cortas de una sola linea o un solo objeto, con limite recomendado de pocas decenas de tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento ni etiquetas think.
- Capacidades multilingues limitadas al ingles declarado.
- No se documentan capacidades de vision ni audio.

## Casos de uso
- Extraccion de campos en formularios o mensajes: el modelo devuelve un objeto JSON compacto con claves concretas, adecuado cuando el llamante valida el esquema y descarta respuestas mal formadas.
- Clasificacion o etiquetado rapido en dispositivos moviles: con 397,8 MB en Q4_K_M y ejecucion en CPU via llama.cpp, puede integrarse en aplicaciones locales para tareas de etiqueta unica.
- Normalizacion de texto: cambios de mayusculas y minusculas, seleccion de palabras y transformaciones de una sola operacion sobre cadenas cortas.
- Aritmetica y conversiones unitarias simples: suma, resta y conversion de minutos a segundos en prompts de plantilla fija, con verificacion posterior del resultado.
- Generacion de respuestas deterministas en pipelines de prueba: con temperatura 0 y plantilla ChatML, sirve para pruebas de integracion de salida estructurada en entornos sin GPU.
- Filtrado previo en sistemas de bajo presupuesto: primera pasada para decidir si una consulta requiere un modelo mayor, aprovechando su baja huella de memoria.
- Prototipado de asistentes conversacionales en ingles: conversaciones cortas de un solo turno o pocos turnos, siempre que el contexto se mantenga reducido.

## Benchmarks y rendimiento
El autor publica una evaluacion sintetica propia sobre 84 prompts, ejecutada en CPU Linux con llama.cpp, decodificacion greedy, limite de 20 tokens de respuesta y sin gramatica de salida. La respuesta completa debe coincidir tras recortar espacios externos y terminar de forma normal; prosa extra, bloques Markdown o espacios adicionales dentro del JSON cuentan como fallo.

| Respuestas exactas | Turbo Q4_K_M | Shortform Q4_K_M |
|---|---:|---:|
| Conjunto de prueba Shortform | 9/32 | 23/32 |
| ↳ JSON compacto | 0/16 | 12/16 |
| ↳ Respuestas planas | 9/16 | 11/16 |
| Conjunto separado de respuestas cortas | 8/32 | 13/32 |
| Redaccion diferente | 2/16 | 8/16 |
| ↳ JSON compacto | 0/8 | 5/8 |
| ↳ Respuestas planas | 2/8 | 3/8 |
| Comprobaciones basicas | 4/4 | 4/4 |

Ademas, Shortform devolvio JSON valido en las 24 solicitudes JSON, pero solo 17 de esos objetos coincidieron en claves, tipos y valores solicitados. En el total de 84 prompts, Shortform acerto 27 respuestas que Turbo fallo y fallo 2 que Turbo acerto (una seleccion de palabra y una conversion de minutos a segundos). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB para el archivo Q4_K_M de 397,8 MB mas la cache KV; con `-c 2048` el consumo adicional es minimo.
- GPU recomendadas: no disponible; el autor solo documenta ejecucion en CPU Linux con llama.cpp.
- Cabe en cualquier GPU consumer, incluso integradas, y en telefonos moviles, etiqueta que el propio autor incluye.
- Opciones de despliegue: llama.cpp (documentado), cualquier aplicacion compatible con Qwen2 que importe GGUF, y endpoints compatibles segun las etiquetas del repositorio.
- Latencia y throughput estimados: no disponibles; la evaluacion se hizo con limite de 20 tokens por respuesta en CPU, sin mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-Abliterated-Shortform-Q4_K_M | 494 M | no disponible | 23/32 en el conjunto Shortform del autor | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-abliterated-turbo (Q4_K_M) | 494 M | no disponible | 9/32 en el mismo conjunto | Apache 2.0 (derivado) | GGUF en Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | no disponible | no evaluado en la informacion disponible | Apache 2.0 | safetensors y GGUF en Hugging Face |

La comparativa se limita a los dos checkpoints citados por el autor; no hay datos publicados que permitan comparar con otros modelos de 0,5 B en las mismas pruebas.

## Limitaciones y advertencias
- La edicion previa de pesos puede debilitar las salvaguardas; el autor advierte que las respuestas pueden ser inseguras, incorrectas o mal formadas.
- Riesgo de alucinacion y de JSON valido pero incorrecto: solo 17 de 24 objetos JSON coincidieron con las claves, tipos y valores pedidos.
- El rendimiento en redacciones alternativas es mixto: 8 respuestas exactas de 16 prompts con otra formulacion.
- El contexto nativo no esta documentado; el ejemplo usa 2048 tokens y no hay mediciones en conversaciones largas.
- Solo ingles declarado; no se garantiza comportamiento en castellano u otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el derivado mantiene las obligaciones de atribucion y aviso de cambios.
- Evaluacion muy pequena y sintetica (84 prompts); el rendimiento en movil, razonamiento amplio y esquemas JSON arbitrarios no esta medido.
- Validar siempre la salida JSON y los valores antes de usarlos en otro programa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/savealamb/Qwen2.5-0.5B-Instruct-Abliterated-Shortform-Q4_K_M
- Checkpoint padre Turbo: https://huggingface.co/savealamb/Qwen2.5-abliterated-turbo/tree/aec9251ce33f34843e3361ace77ce4b6b256c219
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775
- Archivo GGUF: https://huggingface.co/savealamb/Qwen2.5-0.5B-Instruct-Abliterated-Shortform-Q4_K_M/blob/main/Qwen2.5-0.5B-Instruct-Abliterated-Shortform-Q4_K_M.gguf
