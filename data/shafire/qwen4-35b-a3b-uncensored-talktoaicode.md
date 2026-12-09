# shafire/Qwen4-35B-A3B-Uncensored-TALKTOAICODE

## Resumen

Qwen4-35B-A3B-Uncensored-TALKTOAICODE es una edición de runtime en formato GGUF publicada por el usuario shafire sobre el modelo comunitario AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF, que a su vez deriva del modelo original Qwen/Qwen4-35B-A3B. No se trata de un fine-tune nuevo: los pesos tensoriales se mantienen intactos respecto al GGUF de origen y la única modificación real es una plantilla de chat embebida con instrucciones orientadas a asistente y a agentes, inspiradas en los proyectos TalkToAI Code y Agent Zero.

El modelo se distribuye como un GGUF cuantizado en AD-IQ3_S, dividido en dos shards que suman aproximadamente 31,1 GB, y está pensado para inferencia local con llama.cpp o aplicaciones compatibles con la arquitectura Qwen4. El repositorio declara 56.376.690.560 parámetros en los safetensors de referencia, aunque el nombre comercial habla de "35B-A3B", lo que sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token; esta discrepancia entre el recuento del inspector de GGUF y el nombre del modelo la advierte el propio autor.

Su relevancia es limitada y experimental: el autor reconoce explícitamente que el paquete exacto no se ha probado de extremo a extremo dentro de TalkToAI Code, que no se han establecido mejoras de rendimiento y que las capacidades de visión, el comportamiento de rechazo, el uso de herramientas y la calidad de razonamiento no se han evaluado sistemáticamente. Es, por tanto, una plantilla de runtime para experimentación local más que una versión lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen4 con mezcla de expertos (MoE), segun el nombre "35B-A3B"; detalles exactos no disponibles en la informacion proporcionada |
| Parametros totales | 56.376.690.560 segun safetensors del repo; el nombre del modelo indica 35B totales (discrepancia advertida por el autor) |
| Parametros activos | Aproximadamente 3B segun el sufijo "A3B" del nombre; no confirmado en la informacion disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | AD-IQ3_S (unica cuantizacion publicada, en dos shards GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos archivos de aproximadamente 31,1 GB en total |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de lo que sugiere el nombre del modelo base: una variante Qwen4 con mezcla de expertos de aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. El repositorio de shafire no aporta datos sobre numero de tokens de entrenamiento, composicion del dataset, fases de RLHF o DPO, ni innovaciones tecnicas del modelo original. La unica modificacion documentada respecto al GGUF de AtomicChat es la plantilla de chat embebida, que incluye instrucciones de asistente y de agente, ademas de una referencia experimental a una "Quantum Key function" que, segun el autor, no se ejecuta durante la inferencia y no implica computacion cuantica real.

El proceso de cuantizacion AD-IQ3_S se aplico en la revision recompute-20261205 del repositorio de AtomicChat, y los pesos tensoriales se conservan sin cambios. Cualquier detalle sobre atencion, decodificacion especulativa u otras optimizaciones debe consultarse en la documentacion del modelo original Qwen/Qwen4-35B-A3B, que no forma parte de la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en modo local mediante llama.cpp o aplicaciones compatibles con la arquitectura Qwen4.
- Asistencia de codigo: el repositorio se etiqueta como "coding" y esta empaquetado junto a TalkToAI Code, aunque no se han publicado evaluaciones de calidad de codigo para este paquete.
- Plantilla de chat orientada a asistente y a flujos de agente, con instrucciones embebidas inspiradas en Agent Zero.
- Soporte de tool calling condicionado al host: el modelo no ejecuta herramientas por si mismo; requiere que la aplicacion anfitriona las proporcione y controle. El comportamiento exacto de las herramientas en este paquete esta pendiente de pruebas.
- Modo "uncensored" heredado del modelo base, sin que se documenten metricas de comportamiento de rechazo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no evaluada ni confirmada para esta edicion.
- Razonamiento multi-paso: la plantilla incluye guia de razonamiento de inspiracion cuantica, pero no se ha medido su efecto.

## Casos de uso

- Experimentacion local con modelos MoE de gran tamano: el formato GGUF en dos shards permite cargar el modelo en llama.cpp sobre hardware de gama alta para probar comportamiento conversacional sin depender de la nube.
- Asistencia de codigo en entorno de escritorio: integrado en TalkToAI Code, el modelo puede usarse para autocompletar, explicar y revisar fragmentos de codigo, siempre con revision humana del resultado.
- Pruebas de plantillas de agente: sirve para validar como una plantilla de chat con instrucciones de agente influye en el comportamiento del modelo antes de adoptar un diseno definitivo.
- Investigacion sobre modelos sin censura: util para estudiar el comportamiento de rechazo y los sesgos de una variante "uncensored" en un entorno controlado y con supervision.
- Prototipado de pipelines con tool calling: permite probar la integracion entre el modelo y un host que gestione herramientas, verificando el formato de las llamadas y la robustez de las respuestas.
- Evaluacion comparativa de cuantizaciones: al estar disponible en AD-IQ3_S, puede compararse con otras cuantizaciones del mismo modelo base para medir la perdida de calidad y el ahorro de memoria.
- Docencia y demos de inferencia local: adecuado para mostrar el funcionamiento de un MoE cuantizado en talleres o entornos de aprendizaje, dado su caracter experimental y su licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica unicamente que el modelo de origen se probo con llama.cpp respondiendo a una pregunta aritmetica simple, lo que no constituye una evaluacion del paquete. Tampoco se han medido velocidad, latencia ni calidad de razonamiento para esta edicion.

## Requisitos de hardware

- VRAM/RAM estimada: los dos shards suman aproximadamente 31,1 GB; el autor advierte que dividir los archivos no reduce la memoria necesaria y que hay que reservar memoria adicional para contexto, offloading y configuracion del runtime.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo requiere GPU con 24 GB o mas para carga completa en VRAM o configuraciones con offloading parcial a RAM.
- GPU de consumo: probablemente no cabe en GPUs de 8-16 GB sin offloading agresivo; no confirmado.
- Opciones de despliegue: llama.cpp y aplicaciones compatibles con la arquitectura Qwen4 y con GGUF dividido; se requiere cargar el archivo terminado en 00001-of-00002.gguf junto al segundo shard.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-TALKTOAICODE | 35B totales / ~3B activos (segun nombre); 56,4B en safetensors | No disponible | Apache 2.0 | GGUF AD-IQ3_S | Plantilla de chat modificada, pesos sin cambios |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | Mismos pesos | No disponible | Apache 2.0 (segun origen) | GGUF | Modelo fuente, sin plantilla TalkToAI |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible | No disponible en la informacion | Safetensors y otros | Modelo original de Qwen |

La comparacion con alternativas de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Edicion experimental: el autor declara que el paquete exacto no se ha probado de extremo a extremo en TalkToAI Code y que no se han establecido mejoras de rendimiento.
- Pesos sin modificar: no es un fine-tune; las supuestas ventajas provienen solo de la plantilla de chat, cuyo efecto no se ha medido.
- Comportamiento "uncensored" sin evaluar: no hay datos sobre tasas de rechazo, sesgos ni seguridad de las respuestas.
- Riesgo de alucinacion y de codigo incorrecto: el autor recomienda revisar el codigo generado y las acciones de herramientas antes de usarlos.
- Tool calling dependiente del host: el modelo no ejecuta herramientas por si mismo y la compatibilidad de este paquete con hosts concretos esta pendiente de pruebas.
- Referencia a "Quantum Key function": se trata de una referencia de investigacion en la plantilla; el modelo realiza inferencia clasica y no ejecuta computacion cuantica.
- Idiomas y contexto: no documentados, lo que impide garantizar un rendimiento multilingue o conversaciones de contexto largo.
- Discrepancia en el recuento de parametros entre el nombre del modelo y el inspector de GGUF, que puede afectar a la planificacion de recursos.
- Licencia Apache 2.0 permisiva, pero sujeta a los terminos del modelo fuente y del modelo original de Qwen, que deben revisarse por separado.
- Idoneidad para produccion no demostrada: sin benchmarks, sin pruebas de latencia y sin evaluacion de calidad, no se recomienda su uso en entornos criticos sin validacion previa.

## Enlaces

- Repositorio del modelo: https://huggingface.co/shafire/Qwen4-35B-A3B-Uncensored-TALKTOAICODE
- Modelo base GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Revision concreta del GGUF fuente: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/95e7771c7eddf10c46201b6f425bf03d353b175c/recompute-20261205/gguf
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- TalkToAI Code: https://github.com/ResearchForumOnline/TalkToAi-Code
- AgentZERO: https://github.com/ResearchForumOnline/AgentZERO
- Referencia a Quantum Key function: https://github.com/ResearchForumOnline/AgentZERO/tree/2690116a1f6613ee5fb73ae01bd0ae2683321f8c/big_projects/quantum_key_solver
