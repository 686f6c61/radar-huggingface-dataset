# zgpu-ai/zlm-v1-tool-decisions

## Resumen

zlm-v1-tool-decisions es un modelo de lenguaje de 0,6 mil millones de parametros desarrollado por zgpu-ai (HeroGPU), obtenido mediante un ajuste fino con LoRA (r = 32, fusionado posteriormente) sobre Qwen/Qwen3-0.6B. No es un modelo conversacional generalista: esta especializado en una unica tarea dentro de un bucle de agente, la decision de que herramientas invocar en un turno de conversacion y con que argumentos exactos. Dada una lista de mensajes estilo OpenAI y un catalogo de esquemas de funciones (proveniente de un servidor MCP o de una aplicacion), el modelo devuelve uno o varios bloques de llamada a herramienta o el literal `NO_TOOL`.

El problema que resuelve es concreto: en la mayoria de arquitecturas de agentes, la mayor parte de la latencia se consume en decidir el siguiente paso. Este modelo aisla ese paso en una inferencia de pocos tokens (unos 100 ms en una GPU de portatil para una peticion tipica de 1.300 tokens) y lo hace ejecutable en el borde. Incluye un segundo modo de peticion que revisa llamadas de seguimiento propuestas tras recibir la salida de una herramienta, de modo que una instruccion inyectada en una pagina web o en un resultado de busqueda no se convierta en una accion ejecutada.

Es relevante ahora porque demuestra que una tarea de enrutamiento que antes requeria modelos de decenas de miles de millones de parametros puede resolverse con 0,6B en hardware de consumo, manteniendo el mismo formato de respuesta compatible con OpenAI. El modelo se sirve como `zlm-v1-tool-decisions` en la API de HeroGPU y su fichero `zlm-v1-tool-decisions-Q8_0.gguf` es el que se ejecuta en produccion en dispositivos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 28 capas, hidden size 1.024, 16 cabezas de atencion, 8 cabezas KV, ajuste fino LoRA (r = 32) fusionado |
| Parametros totales | 596.049.920 (0,44B sin embeddings) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 24.576 tokens en produccion (el modelo base soporta 40.960) |
| Tipos de cuantizacion | GGUF Q8_0 (fichero de produccion en borde); pesos safetensors en bf16 en el repo |
| Idiomas soportados | Ingles para instrucciones y descripciones de herramientas; enrutamiento funcional de mensajes de usuario en otros idiomas (espanol y aleman verificados en el conjunto de evaluacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Vocabulario | 151.936 tokens |
| Decodificacion recomendada | greedy (temperature: 0) |
| Tamano del repo | 3,0 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only denso con 28 capas, dimension oculta de 1.024, 16 cabezas de atencion con 8 cabezas KV (GQA) y un vocabulario de 151.936 tokens. El ajuste se realizo con LoRA de rango 32 y posteriormente se fusiono en los pesos base, de modo que la inferencia no requiere adaptadores separados. El entrenamiento se llevo a cabo con el modo de razonamiento (thinking) desactivado; la plantilla de chat del repositorio lo mantiene apagado salvo que la peticion incluya `enable_thinking: true`, y el modelo fue entrenado sin ese modo.

La innovacion principal no es arquitectonica sino de especializacion y de formato. El modelo espera como mensaje de sistema las instrucciones de enrutamiento del fichero `router_instructions.txt`, con la fecha actual y opcionalmente la ubicacion del usuario rellenadas, y fue entrenado exclusivamente con esas instrucciones, que deben mantenerse literales. Las herramientas se renderizan en el turno de sistema con el formato estilo Hermes de Qwen3, y las salidas de herramienta se devuelven como mensajes con `role: "tool"` delimitados por etiquetas de tipo `tool_output` y marcados explicitamente como datos, no instrucciones. El modelo no detalla el numero de tokens de entrenamiento ni la composicion del dataset; esa informacion no esta disponible en la model card.

## Capacidades

- Seleccion de herramientas: dado un catalogo de esquemas de funciones, decide que herramientas deben ejecutarse en el turno actual, incluyendo varias en paralelo cuando la pregunta tiene varias partes.
- Abtencion explicita: devuelve el literal `NO_TOOL` cuando la conversacion ya contiene la respuesta o no se requiere ninguna accion.
- Generacion de argumentos: resuelve referencias anafóricas y temporales ("su cotizacion", "este fin de semana") en argumentos autocontenidos y validos contra el esquema JSON de cada herramienta.
- Verificacion de seguimiento: segundo modo de peticion que revisa llamadas propuestas tras recibir la salida de una herramienta, como defensa frente a inyeccion de prompts en el contenido devuelto.
- Formato compatible con OpenAI: entrada `messages` + `tools`, salida con bloques de llamada a herramienta, integrable en endpoints compatibles.
- Mapeo directo desde MCP: las entradas de `tools/list` (`name`, `description`, `inputSchema`) se transforman en el esquema de funcion de OpenAI.
- Enrutamiento multilingue parcial: las instrucciones y descripciones de herramientas estan en ingles, pero los mensajes de usuario en otros idiomas se enrutan correctamente y las consultas de busqueda generadas conservan el idioma del usuario.
- No incluye generacion de la respuesta final al usuario: esa parte la asume un modelo separado que redacta a partir de los resultados de las herramientas.

## Casos de uso

- Enrutamiento de turnos en asistentes conectados por MCP: el modelo recibe el catalogo de herramientas del servidor MCP y la conversacion, y devuelve que llamadas ejecutar; su ventana de 24.576 tokens cubre catalogos de hasta unas 19K tokens como el del agente de produccion mas grande citado por el autor.
- Llamada a funciones detras de un endpoint compatible con OpenAI: se expone como servicio de function-calling independiente y el cliente envia `messages` y `tools` en el formato estandar, sin cambios en el codigo de integracion.
- Seleccion de herramientas en paralelo para agentes: cuando una pregunta combina varias necesidades (por ejemplo, buscar producto y consultar stock), el modelo emite varias llamadas en un solo turno, lo que reduce el numero de idas y vueltas del bucle.
- Defensa frente a inyeccion de prompts en el bucle del agente: el modo verificador revisa las llamadas de seguimiento propuestas despues de que llegue la salida de una herramienta, de modo que una instruccion incrustada en una pagina web o en un resultado de busqueda no se convierta en una accion ejecutada.
- Ejecucion en el borde y en portatiles: con el fichero Q8_0 GGUF y unos 100 ms por peticion tipica de 1.300 tokens en una GPU de portatil, es viable en la aplicacion HeroGPU Edge o en un worker Node.js o Docker local, sin depender de la nube.
- Reduccion de coste y latencia en pipelines de agentes existentes: al sustituir la fase de decision por un modelo de 0,6B, se libera el modelo grande para la generacion de la respuesta final y se recorta el coste por turno.
- Normalizacion de referencias en consultas de busqueda: el modelo convierte expresiones dependientes del contexto en argumentos completos antes de que la aplicacion ejecute la busqueda, lo que mejora la precision de las consultas sin logica adicional en el cliente.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Precision de conjunto de herramientas (bf16) | 0,89 |
| Precision de conjunto de herramientas (GGUF Q8_0, fichero de borde) | 0,88 |
| Precision del verificador de seguimiento (bf16 y Q8_0) | 1,00 |

El conjunto de evaluacion es `eval/agreement_set.jsonl`, con 100 filas etiquetadas de enrutamiento sobre 4 catalogos de herramientas, publicado como `zgpu-ai/zlm-v1-tool-decisions-eval`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en bf16, alrededor de 1,2 GB solo para pesos, mas cache KV y overhead; con cuantizacion Q8_0, aproximadamente 0,6-0,7 GB de pesos, lo que deja el consumo total tipico por debajo de 2 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el autor cita GPU de portatil para el caso de 100 ms por peticion de 1.300 tokens. Para lotes grandes o contextos cercanos a 24K tokens conviene una GPU de workstation (por ejemplo, serie RTX 4090 o A100/H100 en despliegue centralizado).
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, y tambien en CPU mediante llama.cpp para escenarios de baja concurrencia.
- Opciones de despliegue: llama.cpp y el fichero GGUF Q8_0 para borde; transformers con safetensors; endpoints compatibles con OpenAI y text-generation-inference segun los tags del repositorio; la aplicacion HeroGPU Edge y workers Node.js o Docker del autor.
- Latencia y throughput: aproximadamente 100 ms por peticion tipica de 1.300 tokens en GPU de portatil segun el autor; no se publican cifras de throughput agregado ni de latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zlm-v1-tool-decisions | 0,6B | 24.576 (produccion) | Enrutamiento de herramientas y generacion de argumentos | Apache 2.0 | Hugging Face, API HeroGPU, GGUF |
| Qwen/Qwen3-0.6B (base) | 0,6B | 40.960 | Modelo generalista con modo thinking | Apache 2.0 | Hugging Face |
| Modelos generalistas de 7B-30B con function calling | 7B-30B | variable | Function calling generico dentro de un modelo conversacional | variable | variable |

Frente a su modelo base, zlm-v1-tool-decisions sacrifica la generacion conversacional general y parte de la ventana de contexto (24.576 frente a 40.960 tokens) a cambio de una especializacion estricta en el formato de enrutamiento y de un modo verificador que el base no tiene. Frente a modelos generalistas mucho mayores con function calling, la ventaja declarada es la latencia y el coste en el borde; no se dispone de comparaciones directas de precision con esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo decide herramientas y argumentos; no redacta la respuesta al usuario ni ejecuta las llamadas. La aplicacion debe validar cada llamada contra la lista de herramientas y el esquema JSON antes de ejecutarla.
- Esta entrenado exclusivamente con las instrucciones de `router_instructions.txt`; alterarlas o sustituirlas puede degradar el comportamiento. Deben mantenerse literales y anadir contexto especifico despues.
- Requiere decodificacion greedy (temperature: 0); `generation_config.json` conserva los valores de muestreo del modelo base, por lo que hay que pasarlo explicitamente.
- Las salidas de herramienta deben delimitarse y marcarse como datos, tal como se entreno al modelo, para que el contenido no se interprete como instrucciones.
- Idiomas: las instrucciones y descripciones de herramientas estan en ingles; el enrutamiento de mensajes en otros idiomas funciona segun el autor, pero no hay garantias formales ni evaluacion amplia fuera del ingles, el espanol y el aleman.
- Riesgo de alucinacion en los argumentos: aunque la precision declarada es alta en el conjunto de evaluacion del autor, un argumento mal generado puede provocar una llamada incorrecta si la aplicacion no lo valida contra el esquema.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente; el conjunto de evaluacion es pequeno (100 filas sobre 4 catalogos).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-0.6B y de los servicios del proveedor si se despliega en su infraestructura.
- No se detalla la composicion del dataset de entrenamiento ni el numero de tokens, lo que limita la evaluacion de sesgos conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zgpu-ai/zlm-v1-tool-decisions
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Documentacion del modelo en la API de HeroGPU: https://docs.zerogpu.ai/api-reference/models/zlm-v1-tool-decisions
- Conjunto de evaluacion: https://huggingface.co/datasets/zgpu-ai/zlm-v1-tool-decisions-eval
- Instrucciones de enrutamiento: https://huggingface.co/zgpu-ai/zlm-v1-tool-decisions/blob/main/router_instructions.txt
