# steampunque/Qwen3.8-27B-MP-GGUF

## Resumen

`steampunque/Qwen3.8-27B-MP-GGUF` es una cuantizacion GGUF de precision mixta del modelo base `Qwen/Qwen3.8-27B`, publicada por el usuario steampunque. El modelo original es un transformer denso de 27.320.697.856 parametros (unos 27,3 B) con capacidad de vision, segun la model card, y el autor lo describe como un "vision capable dense RL model" que puede procesarse junto con sus capas de proyector multimedia para entradas de imagen y texto.

El aporte de esta ficha es la cuantizacion: un esquema híbrido por capas (denominado Q4_E_H) que combina niveles Q5_K, Q4_K y Q6_K segun la capa, con embeddings en Q4_K y tensor de salida en Q6_K, buscando un tamaño cercano a Q4_K_M (16,8e9 bytes de pesos) sin degradar el rendimiento. El autor reporta una perplejidad (PPL) de 7,3 frente a 7,2 del Q4_K_M estandar, y afirma una tasa de acierto del 100 % en un conjunto curado de prompts de razonamiento con muestreo greedy determinista.

Es relevante ahora porque permite ejecutar un modelo de 27 B en configuraciones multi-GPU de consumo (el autor publica mediciones en 2x y 3x RTX 4070) con decodificacion especulativa mediante la capa MTP integrada, alcanzando entre 25 y 61 tokens por segundo segun la configuracion. La licencia es Apache 2.0, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (incluye capas SSM segun la definicion de capas del cuant) y capa MTP (multi-token prediction) |
| Parametros totales | 27.320.697.856 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; las pruebas del autor manejan ventanas de 71k a 200k+ tokens en KV cache |
| Tipos de cuantizacion | GGUF de precision mixta Q4_E_H: Q5_K, Q4_K y Q6_K por capa; embeddings Q4_K; tensor de salida Q6_K; KV cache F16 o Q8_0 en las pruebas |
| Idiomas soportados | No disponibles (el autor sugiere que el modelo podria estar entrenado con mas peso en ingles, sin confirmarlo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 34,3 GB, incluye archivo mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de unos 27,3 B de parametros. La definicion de capas del cuant incluye tipos `attn` (Q, K, V, O) y `ssm`, lo que indica un esquema de atencion hibrida con componentes de espacio de estados, ademas de los bloques FFN (gate, up, down). El autor menciona un esquema de atencion que requiere que el contexto se cargue con capacidad de rollback para una especulacion eficiente, lo que incrementa los requisitos de VRAM pero permite restaurar el estado a un punto anterior cuando los tokens especulados no coinciden.

La cuantizacion Q4_E_H asigna niveles distintos por capa: las capas 0 y 1 en Q5_K (6668 y 6665), las capas 2 y 3 en Q4_K (6555), y a partir de la capa 4 se alternan Q4_K con configuraciones 4444, 5554, 5444, 5454 y 5555, con las capas 59 a 63 subiendo a Q5_K y Q6_K (la capa 63 en Q6_K 8666) y la capa 64 en Q4_K 6554. La capa 64 corresponde a la capa `nextn` MTP, que permite decodificacion especulativa con bloques de borrador fijos (ND) sin necesidad de un modelo draft separado. El autor indica que la version actualizada el 22/08/2026 fija un minimo de Q4_K por capa para reducir la perdida de entropia.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO, mas alla de la referencia del autor a que es un "dense RL model". El autor observa una disminucion significativa de la PPL respecto a las series Qwen 3.5/3.6, lo que sugiere un entrenamiento mas intensivo en ingles o un preentrenamiento mas fuerte sobre wikitext.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento y resolucion de problemas, con pruebas del autor sobre prompts de razonamiento y HumanEval.
- Generacion de codigo, evaluada con el conjunto HumanEval del autor.
- Capacidad de vision: el modelo base procesa imagenes y texto mediante capas de proyector multimedia; el archivo mmproj esta disponible en el repositorio.
- Decodificacion especulativa mediante capa MTP embebida, con precision de borrador reportada entre 0,48 y 0,81 segun el tamano de bloque ND.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones multi-GPU de consumo: con 2x o 3x RTX 4070 el modelo Q4_E_H alcanza entre 25 y 61 tokens/s de generacion y 500-650 tokens/s de prefill, lo que permite usarlo como asistente local interactivo sin depender de la nube.
- Analisis de imagenes y documentos con texto: cargando el archivo mmproj junto con los pesos, el modelo acepta entradas multimodales y genera descripciones, respuestas sobre capturas o extraccion de informacion de imagenes.
- Generacion de codigo asistida: el modelo se ha evaluado sobre HumanEval y puede integrarse en editores o pipelines de revision de codigo, con la ventaja de ejecutarse en hardware propio y licencia Apache 2.0.
- Razonamiento de contexto largo: las pruebas del autor manejan ventanas de 71k a 200k+ tokens con KV cache en F16 o Q8_0, adecuado para resumen de documentos extensos o analisis de repositorios completos.
- Despliegue en servidores con vLLM o llama.cpp: al ser un GGUF con soporte de MTP y etiqueta de compatibilidad con endpoints, puede servirse como API compatible con OpenAI en infraestructura propia.
- Prototipado de agentes con decodificacion especulativa: la capa MTP integrada permite acelerar la generacion sin desplegar un modelo borrador adicional, util en bucles de agente con muchas llamadas cortas.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye prompts de prueba publicos (goldcoin, humaneval) y tablas de rendimiento, lo que facilita reproducir y comparar el efecto de la cuantizacion en un entorno propio.

## Benchmarks y rendimiento

El autor publica una comparacion de perplejidad entre cuantizaciones:

| Cuantizacion | Tamano | PPL | Comentario |
|---|---|---|---|
| Q4_K_M | 16,8e9 | 7,2 | Q4_K_M con embedding y salida por defecto mas capa MTP (~0,3 B) |
| Q4_E_H | 16,8e9 | 7,3 | Cuantizacion hibrida con embedding Q4_K, salida Q6_K y capa MTP (~0,3 B) |

Rendimiento medido en 2x RTX 4070 (1 RPC), sin mmproj cargado:

| Cuantizacion | QKV | NKV | ND | gen tps | Precision de borrador | pp tps | Comentario |
|---|---|---|---|---|---|---|---|
| Q4_E_H | F16 | 92k+ | 0 | 25 | - | 650 | Sin capa MTP ni contexto, goldcoin |
| Q4_E_H | F16 | 71k+ | 1 | 38 | 0,81 | - | - |
| Q4_E_H | F16 | - | 2 | 47 | 0,75 | - | - |
| Q4_E_H | F16 | - | 3 | 47 | 0,52 | - | - |
| Q4_E_H | F16 | - | 4 | 47 | 0,48 | - | - |
| Q4_E_H | F16 | - | 4 | 61 | 0,72 | - | humaneval |
| Q4_E_H | Q8_0 | 150k+ | 0 | 25 | - | - | Sin capa MTP ni contexto, goldcoin |
| Q4_E_H | Q8_0 | 101k | 2 | 49 | - | - | - |

Rendimiento medido en 3x RTX 4070 (2 RPC), sin mmproj cargado:

| Cuantizacion | QKV | NKV | ND | gen tps | Precision de borrador | pp tps | Comentario |
|---|---|---|---|---|---|---|---|
| Q4_E_H | F16 | 200k+ | 0 | 24 | - | 500 | goldcoin |
| Q4_E_H | F16 | - | 1 | 36 | - | - | - |
| Q4_E_H | F16 | - | 2 | 44 | 0,75 | - | - |
| Q4_E_H | F16 | - | 0 | 24 | - | - | humaneval |
| Q4_E_H | F16 | - | 1 | 38 | - | - | - |
| Q4_E_H | F16 | - | 2 | 46 | - | - | - |
| Q4_E_H | F16 | 190k+ | 3 | 50 | - | - | Rollback del objetivo ND=4 max |
| Q4_E_H | F16 | - | 4 | 56 | - | - | - |

El autor reporta tambien una tasa de acierto del 100 % en un conjunto curado de prompts de razonamiento con muestreo greedy determinista, sin bucles de repeticion. No se publican resultados de MMLU, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 34,3 GB, de los cuales los pesos cuantizados Q4_E_H son aproximadamente 16,8e9 bytes (~16,8 GB). A eso hay que sumar la KV cache (las pruebas usan 71k a 200k+ tokens, con QKV en F16 o Q8_0) y, si se usa vision, el proyector multimedia. El rollback de contexto para especulacion incrementa la VRAM necesaria.
- GPU recomendadas: el autor ha probado con 2x y 3x RTX 4070 (16 GB cada una) mediante RPC, lo que suma 32 GB y 48 GB respectivamente. No se reportan pruebas en A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumo: si, en configuraciones multi-GPU de gama消费 como 2x o 3x RTX 4070. En una sola GPU de 24 GB el margen para KV cache y contexto largo seria reducido.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para GGUF; el Hub marca `endpoints_compatible`, lo que sugiere compatibilidad con servidores de inferencia tipo TGI o vLLM, aunque no se detallan en la model card.
- Latencia y throughput: 25-61 tokens/s de generacion y 500-650 tokens/s de prefill en 2x-3x RTX 4070 segun el bloque de especulacion ND y el tamano de contexto. La precision de borrador con MTP oscila entre 0,48 y 0,81.
- Nota: si no se usa la capa MTP, el cargador emite avisos sobre tensores no utilizados en la capa 64, pero el modelo funciona correctamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| steampunque/Qwen3.8-27B-MP-GGUF (Q4_E_H) | 27,3 B | No disponible (pruebas hasta 200k+ en KV cache) | PPL 7,3; 25-61 tps en 2x-3x RTX 4070 | Apache 2.0 | GGUF en Hugging Face, 2275 descargas |
| Qwen/Qwen3.8-27B (base) | 27,3 B | No disponible | Referencia del cuant | Apache 2.0 | Pesos originales en Hugging Face |
| Q4_K_M estandar de Qwen3.8-27B | 27,3 B | No disponible | PPL 7,2; tamano 16,8e9 | Apache 2.0 | Cuantizacion generica |
| Series Qwen 3.5/3.6 | No disponible | No disponible | PPL significativamente mayor segun el autor | No disponible | No disponible |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de modelos de otros fabricantes con los que contrastar.

## Limitaciones y advertencias

- La cuantizacion Q4_E_H tiene una PPL ligeramente superior (7,3) a la del Q4_K_M estandar (7,2), por lo que no hay ganancia medible en perplejidad; la ventaja declarada es el equilibrio entre tamano y rendimiento en pruebas de razonamiento.
- El esquema de atencion del modelo requiere cargar el contexto con capacidad de rollback para especulacion eficiente, lo que aumenta la VRAM necesaria; sin ese mecanismo la especulacion no rinde igual.
- La decodificacion especulativa convencional (modelo borrador separado) no se recomienda por ineficiencia de memoria y posibles desajustes de vocabulario; se recomienda usar la capa MTP integrada.
- Si no se utiliza la capa MTP, aparecen avisos de tensores no usados en la capa 64; no es un error, pero puede confundir en logs de produccion.
- El autor sugiere que el modelo podria tener un entrenamiento mas intensivo en ingles, lo que podria afectar el rendimiento en otros idiomas; no hay datos confirmados de soporte multilingue.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus pesos originales deben cumplir tambien la licencia de Qwen/Qwen3.8-27B.
- Las mediciones de rendimiento son del autor en configuraciones multi-GPU de consumo con RPC; el rendimiento en otros entornos puede variar.
- El repositorio se actualizo el 22/08/2026 para fijar un minimo de Q4_K por capa; versiones anteriores del cuant pueden tener peor rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/steampunque/Qwen3.8-27B-MP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Prompt de prueba goldcoin: https://huggingface.co/datasets/steampunque/benchlm/blob/main/goldcoin.txt
- Prompt de prueba HumanEval: https://huggingface.co/datasets/steampunque/benchlm/blob/main/humaneval.txt
