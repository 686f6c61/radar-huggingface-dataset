# willyb23/GLM-5.4-NVFP4-FP8-Dense

## Resumen

GLM-5.4-NVFP4-FP8-Dense es una receta de despliegue publicada por el usuario willyb23 sobre el modelo base zai-org/GLM-5.4, un modelo de 754.000 millones de parametros de tipo Mixture of Experts (MoE). La publicacion no contiene pesos propios: combina los pesos cuantizados en NVFP4 de RadixArk/GLM-5.4-NVFP4 con un conjunto de seis parches en Python, un Dockerfile, configuracion de vLLM y scripts de arranque que permiten ejecutar el modelo completo en GPU con los expertos a 4 bits y las capas densas a 8 bits.

El objetivo es servir un agente de programacion de un modelo de 754B a unos 31 tokens por segundo en un cluster heterogeneo compuesto por cuatro DGX Spark y dos tarjetas RTX PRO 6000 Blackwell, con todos los expertos en memoria de GPU sin podar, paginar ni descargar a CPU. El autor reporta 198 aciertos de 200 preguntas en GSM8K, identico a la referencia en 16 bits, y soporte funcional de tool calling, modo de razonamiento con `reasoning_effort` (low, high, max), CUDA graphs y decodificacion especulativa mediante el drafter DFlash2.

Su relevancia ahora es practica: resuelve que la imagen oficial de vLLM para GLM-5.4 no arranca sobre las arquitecturas `sm_121` (DGX Spark, GB10) y `sm_120` (RTX PRO 6000 Blackwell), y lo hace sin renunciar a precision en los expertos ni a capacidades de agente. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de GLM-5.4; detalle interno no disponible |
| Parametros totales | 754B (en el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | No especificada; el autor prueba prompts de hasta 128.500 tokens (104.000 y 128.500 tokens procesados en 62 s y 77 s respectivamente hasta el primer token) |
| Tipos de cuantizacion | Expertos en NVFP4 (4 bits); capas densas en FP8 (8 bits); matrices no convertidas permanecen en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos base en formato del checkpoint RadixArk/GLM-5.4-NVFP4 (formato exacto no disponible); drafter DFlash2 de 3,8 GB; plantilla de chat `chat_template.jinja` de zai-org/GLM-5.4 |

## Arquitectura y entrenamiento

El modelo subyacente GLM-5.4 es una arquitectura Mixture of Experts de 754B parametros. La variante publicada no modifica el modelo original: aplica cuantizacion NVFP4 a los pesos de los expertos (build de RadixArk) y, en tiempo de carga, convierte a FP8 las matrices densas que el checkpoint deja en 16 bits, concretamente la salida de atencion, los expertos compartidos y los MLP de las tres primeras capas, usando una escala por canal de salida, el mismo esquema que la version FP8 oficial de Z.ai. Esta conversion es opcional mediante la bloque `quantization-config` de `config.yaml`.

No se describe en la informacion disponible el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) ni innovaciones de arquitectura internas. Si se documenta la capa de inferencia: decodificacion especulativa con el drafter DFlash2 de Inferact (3,8 GB) y la capa draft nativa de GLM-5.4, CUDA graphs, atencion con kernel FlashInfer sobre cache de atencion de 8 bits (con opciones `exact` en float32 y `compare` para registrar diferencias), y ejecucion distribuida con paralelismo por tensor a traves de seis ranks en cuatro nodos DGX Spark (GB10, ARM64) mas un nodo con dos RTX PRO 6000 Blackwell comunicadas por PCIe y red RoCE entre nodos. El autor indica que el drafter no altera el texto generado, porque cada borrador se verifica con GLM-5.4.

## Capacidades

- Generacion de texto en modo razonamiento: el modelo siempre razona y soporta `reasoning_effort` con valores `low`, `high` y `max`.
- Tool calling y function calling operativos dentro del motor vLLM, con API compatible OpenAI en `/v1` y nombre de modelo `glm-5.4`.
- Uso como agente de programacion multi-paso: lectura de codigo, correccion de bugs mediante tool calls, ejecucion de tests y finalizacion de la tarea; el autor reporta 26 rondas pasadas.
- Razonamiento matematico: 198 de 200 aciertos en GSM8K con temperatura 0 y `reasoning_effort` bajo.
- Decodificacion especulativa acelerada (DFlash2 y capa draft propia) con verificacion por el modelo principal.
- Servicio multi-agente concurrente: hasta 8 agentes simultaneos, cada uno con su propio proyecto de 38.000 tokens de contexto.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Agente de programacion autonomo en produccion: el modelo lee el codigo de un proyecto de 38.000 tokens, localiza bugs, aplica parches mediante tool calls, ejecuta la suite de tests y cierra la tarea en unos 26 s por ronda con un agente y 31 tokens por segundo, gracias a soporte de tool calling y reasoning_effort ajustable en vLLM.
- Atencion a desarrolladores con repositorios grandes: los prompts de 104.000 y 128.500 tokens se procesan con primer token en 62 s y 77 s respectivamente, lo que permite pasar archivos completos o diffs extensos sin trocear el contexto.
- Revision de codigo automatizada en pipelines de integracion continua: el endpoint OpenAI de vLLM se puede consumir desde un job de CI que invoque al modelo para analizar un diff, sugerir correcciones y devolver un informe; la cuantizacion NVFP4/FP8 mantiene el coste de memoria lo bastante contenido para despliegues en hardware Blackwell.
- Razonamiento matematico y resolucion de problemas con verificacion: con 198 de 200 aciertos en GSM8K y modo de razonamiento configurable, es adecuado para tareas que exigen cadenas de razonamiento largas con fiabilidad verificada frente a un modelo de 16 bits.
- Generacion de documentacion tecnica y borradores: con rendimiento de 19 tokens por segundo en prosa y API estandar, sirve para redaccion asistida de documentacion de codigo, manuales o informes tecnicos en lotes no interactivos.
- Despliegue en infraestructura heterogenea on-premise: la receta esta pensada para clusters con DGX Spark (GB10) y RTX PRO 6000 Blackwell, donde la imagen oficial de vLLM no arranca; permite servir un modelo de 754B en nodos que no tienen GPUs de centro de datos tradicionales.
- Servicio concurrente para varios equipos internos: hasta 8 agentes simultaneos con 7,3 tokens por segundo cada uno y 95 s por ronda, lo que hace viable un pool compartido de agentes de programacion con aislamiento por proyecto.
- Evaluacion experimental de cuantizacion NVFP4/FP8 en Blackwel: la receta incluye modos `exact` y `compare` para medir el impacto de la atencion en 8 bits frente a calculo en float32, util para estudios de precision en modelos grandes.

## Benchmarks y rendimiento

Resultados medidos por el autor el 2026-12-24 con los parches y ajustes de la receta:

| Metrica | Valor |
|---|---|
| Generacion en tarea de codigo (1 agente) | 31 tokens/s mientras escribe; primer token del siguiente paso en 0,9 s |
| Generacion de ensayo (1 peticion) | 19 tokens/s |
| GSM8K, primeras 200 preguntas, temperatura 0 | 198/200 correctas |
| GSM8K referencia (atencion exacta, matrices en 16 bits, sin drafts ni CUDA graphs) | 198/200 correctas |
| Latencias de primer token (prompts de 5.900 / 23.700 / 104.000 / 128.500 tokens) | 5,6 s / 15 s / 62 s / 77 s |
| Agentes concurrentes (1 / 4 / 8), tokens/s por agente | 31 / 12 / 7,3 |
| Agentes concurrentes (1 / 4 / 8), primer token del siguiente paso | 0,9 s / 1,5 s / 2,0 s |
| Agentes concurrentes (1 / 4 / 8), duracion de una ronda | 26 s / 54 s / 95 s |
| Progresion de una peticion (tokens/s) | 3,1 atencion exacta; 7,0 kernel rapido; 9,1 con CUDA graphs; 15,1 con capa draft del modelo; 16,9 con DFlash2; 19,2 con matrices densas en 8 bits |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible. El autor advierte que 200 preguntas solo discriminan diferencias de unos tres puntos o mas.

## Requisitos de hardware

- VRAM total: los pesos de la ruta base ocupan 466 GB (checkpoint RadixArk/GLM-5.4-NVFP4), distribuidos en seis ranks; las etapas documentadas incluyen 64 GiB por GPU en la etapa 0 y etapas adicionales cuya tabla aparece truncada en la model card.
- Hardware objetivo: cuatro DGX Spark (GB10, ARM64) y un nodo con dos RTX PRO 6000 Blackwell (`sm_120`), unidos por red RoCE con RDMA. Las Spark inician un guardian que detiene el motor antes de agotar memoria, porque comparten memoria entre CPU y GPU.
- No cabe en una GPU de consumo: con 466 GB de pesos repartidos entre seis aceleradores, no es desplegable en RTX 4090 ni tarjetas equivalentes de 24 GB.
- Software: vLLM con parches propios sobre la imagen de GLM-5.4; Dockerfile incluido; API OpenAI en `/v1`; plantilla de chat `chat_template.jinja`.
- Arranque y latencia: el servidor responde entre 4 y 6 minutos despues de iniciar los ranks, mas el tiempo de disco para cargar los pesos en la primera ejecucion. Primer token de 0,9 s en tarea de codigo con un agente.
- Ajustes recomendados: `temperature 1.0` y `top_p 0.95`; `ATTENTION=flashinfer` para el kernel de atencion rapido en estas tarjetas; `iommu=pt` en la linea de arranque del kernel en hosts AMD para la comunicacion PCIe entre las dos RTX PRO 6000.
- Orden de arranque: ranks 5, 4, 2 y 3, 1 y 0, siendo el rank 0 (Spark A) el que sirve la API; la parada se hace con `docker rm -f glm54` en cada maquina.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| GLM-5.4-NVFP4-FP8-Dense (esta receta) | 754B (base) | Expertos NVFP4, densas FP8 | No especificada; probado hasta 128.500 tokens | Apache 2.0 | Publicado; 0 descargas, 0 likes |
| RadixArk/GLM-5.4-NVFP4 | Mismo modelo base | Expertos NVFP4; densas en 16 bits | no disponible | no disponible | Checkpoint fuente de los pesos |
| zai-org/GLM-5.4 | 754B (base) | Original (precision de checkpoint) | no disponible | no disponible | Modelo base oficial |
| zai-org/GLM-5.4 (version FP8 de Z.ai) | Mismo modelo base | FP8 por canal de salida en matrices densas | no disponible | no disponible | Referencia citada por el autor por su esquema de cuantizacion |

No se dispone de datos de modelos comparables de otros fabricantes (tamano, contexto, rendimiento) en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- La publicacion es una receta, no un conjunto de pesos autonomo: requiere descargar el checkpoint de 466 GB de RadixArk y el drafter de 3,8 GB de Inferact, con revisiones concretas fijadas por hash.
- Depende de parches Python no integrados en vLLM; actualizaciones de vLLM o de la imagen de GLM-5.4 pueden romperlos.
- Requiere hardware muy especifico (cuatro DGX Spark y dos RTX PRO 6000 Blackwell con red RoCE y RDMA); fuera de esa configuracion el procedimiento no esta validado.
- Riesgo de alucinacion: no se ha evaluado ni documentado en la informacion disponible; cabe asumirlo como en cualquier modelo de lenguaje, agravado por el uso como agente con ejecucion de tool calls.
- Dos concesiones a la precision: atencion con kernel FlashInfer sobre cache de 8 bits y conversion a 8 bits de matrices densas en carga. Ambas son reversibles (`ATTENTION=exact` y eliminacion del bloque de cuantizacion), pero la latencia o la memoria empeoran. El autor solo valida la precision con GSM8K (200 preguntas), insuficiente para detectar degradaciones finas.
- Sesgos conocidos e idiomas soportados: no disponibles.
- Seguridad: el autor recomienda una red RoCE dedicada entre las maquinas y generar una clave API con `openssl rand -hex 32` guardada con permisos `0600`; el endpoint debe exponerse solo en esa red.
- En hosts AMD puede ser necesario `iommu=pt` para la comunicacion PCIe entre las dos RTX PRO 6000; sin ello el motor puede no arrancar o degradar el rendimiento.
- En las DGX Spark, CPU y GPU comparten memoria; existe un guardian que detiene el motor antes de agotarla, pero cargas adicionales no previstas pueden provocar fallos.
- La licencia Apache 2.0 cubre la receta; el autor no documenta verificaciones sobre las licencias del checkpoint de RadixArk, del drafter de Inferact ni de la plantilla de zai-org.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willyb23/GLM-5.4-NVFP4-FP8-Dense
- Modelo base GLM-5.4: https://huggingface.co/zai-org/GLM-5.4
- Pesos cuantizados RadixArk/GLM-5.4-NVFP4: https://huggingface.co/RadixArk/GLM-5.4-NVFP4
- Drafter DFlash2: https://huggingface.co/Inferact/GLM-5.4-DFlash2
- Plantilla de chat de zai-org/GLM-5.4: https://huggingface.co/zai-org/GLM-5.4 (archivo `chat_template.jinja`)
- Repositorios, papers o demos adicionales: no disponibles en la informacion proporcionada.
