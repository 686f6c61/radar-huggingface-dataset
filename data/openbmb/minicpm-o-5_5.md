# openbmb/MiniCPM-o-5_5

## Resumen

MiniCPM-o 5.5 es un modelo omni-modal de arquitectura MoE desarrollado por OpenBMB (grupo de investigacion asociado a la Universidad de Tsinghua y a ModelBest). El modelo se presenta como el primer agente omni-modal nativo de duplex completo (full-duplex): procesa audio, video y texto de forma simultanea y puede hablar, razonar y ejecutar llamadas a herramientas mientras la conversacion sigue en curso, sin turnos estrictos de peticion-respuesta.

La arquitectura declarada es 35B-A3B, es decir, aproximadamente 35.900 millones de parametros totales con unos 3.000 millones activos por token. Los metadatos del Hub registran 35.944.829.138 parametros de pesos completos y un tamano de repositorio de 73,2 GB. El modelo esta pensado para despliegue en dispositivos moviles mediante optimizaciones propias (LES 2.0), que segun el autor reducen el uso de memoria de 42,4 GiB a 7,58 GiB y la latencia P95 de decision por frame de 2,28 s a 0,88 s.

Su relevancia actual reside en que combina tres cosas poco habituales en modelos abiertos: modalidad completa (voz, vision, texto), duplex completo con interleaving temporal de habla, razonamiento y tool calling, y una licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), variante 35B-A3B, con modulos de vision y audio; codigo personalizado (`custom_code`) |
| Parametros totales | 35.944.829.138 (aproximadamente 35B) |
| Parametros activos | aproximadamente 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el repo incluye pesos en `safetensors` y exportaciones `onnx` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, onnx |

## Arquitectura y entrenamiento

El modelo sigue un esquema MoE con aproximadamente 35B de parametros totales y unos 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. Sobre esa base se anaden modulos de comprension visual y de audio, y el conjunto se entrenado para operar en modo duplex completo: el flujo de entrada (audio y video continuos) y el de salida (habla, texto, llamadas a herramientas) se intercalan mediante multiplexacion por division temporal, mecanismo que el autor denomina OmniAgent-Flow y que extiende un esquema previo llamado Omni-Flow.

La innovacion tecnica destacada es LES 2.0 (lookahead expert scheduling), que aplica planificacion anticipada de expertos no solo a la fase de decodificacion sino tambien a la de prefill. Esto permite mantener la interactividad en tiempo real con una huella de memoria mucho menor. El modelo tambien incorpora un modo de razonamiento (etiquetas think) que puede ejecutarse en paralelo a la conversacion, y una capa de personalizacion llamada DuFlex que permite definir que sigue el agente en una camara o pantalla compartida, cuando invoca herramientas y si responde en voz alta o mediante resaltados y tarjetas en pantalla.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento explicito mediante etiquetas think.
- Comprension visual (vision-language): el autor indica que iguala en comprension vision-lenguaje y razonamiento linguistico a MiniCPM-V 4.7 35B-A3B.
- Comprension de audio y generacion de habla, con interaccion en tiempo real.
- Duplex completo nativo: escucha y vision continua mientras habla y actua, sin turnos cerrados.
- Llamadas a funciones y herramientas (function calling) integradas en el flujo duplex, con capacidad de empezar a actuar mientras el usuario aun habla y de adaptarse a cambios de intencion con herramientas en ejecucion.
- Razonamiento multi-paso y comportamiento de agente, con soporte para conectar harnesses de agentes como Codex o Claude Code en segundo plano (via CPM-o Desktop).
- Personalizacion del comportamiento duplex mediante DuFlex: seguimiento selectivo de camara o pantalla, invocacion de herramientas y respuesta vocal o silenciosa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia en tiempo real por voz y video: el modelo mantiene una conversacion duplex completa mientras observa la camara, de modo que puede interrumpir, corregir o actuar sin esperar a que el usuario termine de hablar. Es adecuado porque el interleaving temporal de habla, razonamiento y tool calls esta integrado en el propio modelo.
- Colaboracion con pantalla compartida: con DuFlex el desarrollador define que regiones o elementos sigue el agente en una pantalla compartida y cuando debe presentar resultados mediante resaltados o tarjetas, sin construir infraestructura propia de coordinacion entre conversacion y tareas de fondo.
- Visitas guiadas en directo: el agente sigue el entorno por camara, responde por voz y lanza herramientas de consulta (mapas, horarios, fichas) mientras el usuario se desplaza, aprovechando la latencia P95 de 0,88 s por frame declarada por el autor.
- Ensenanza interactiva: el modelo puede escuchar al alumno, ver el material que muestra y razonar en paralelo antes de responder, lo que permite feedback inmediato sin cortar la explicacion.
- Asistencia de escritorio con tareas en segundo plano: mediante CPM-o Desktop se conectan harnesses de agentes (Codex, Claude Code) que ejecutan tareas complejas en background sin interrumpir la interaccion en tiempo real con el usuario.
- Atencion al cliente multimodal: gestion de conversaciones por voz con soporte de imagenes o video del cliente y llamadas a herramientas internas (consultas de pedido, estado de cuenta) durante la propia llamada.
- Despliegue en movil o dispositivo embebido: con las optimizaciones LES 2.0 el modelo cabe en 7,58 GiB de memoria segun el autor, lo que habilita asistentes locales con audio y vision sin depender de la nube.
- Evaluacion de accesibilidad: descripcion en voz de lo que ve la camara mientras el usuario interactua, con la posibilidad de silenciar la respuesta vocal y mostrar resultados en pantalla.

## Benchmarks y rendimiento

La model card incluye graficas y tablas en imagen (radar de duplex, radar simplex y cuatro tablas de resultados por modalidad: vision-lenguaje, lenguaje, omni-modal y audio/habla). Los valores numericos no estan disponibles en texto en la informacion proporcionada.

Lo que si se afirma de forma explicita en la model card:

| Afirmacion | Detalle |
|---|---|
| Omni-StreamingEval | Record open-source; supera a Doubao-Seed-Realtime-1.0 y GPT-Live-1 |
| FDB v1.5 | Record open-source; supera a Doubao-Seed-Realtime-1.0 y GPT-Live-1 |
| Modelos sub-100B | Lidera en comprension de audio y omni-modal |
| Vision-lenguaje y razonamiento linguistico | Iguala a MiniCPM-V 4.7 35B-A3B |
| Memoria en dispositivo | Reduccion del 82 %: de 42,4 GiB a 7,58 GiB |
| Latencia P95 por frame | De 2,28 s a 0,88 s |

No se han publicado en la informacion disponible valores numericos de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en formato texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. Con 35,9B de parametros totales y unos 3B activos, el peso en precision completa ronda los 70 GB (el repo ocupa 73,2 GB); en cuantizacion de 8 bits se situaria en torno a 36 GB y en 4 bits alrededor de 18-20 GB, estimaciones orientativas no confirmadas por el autor.
- El autor declara un modo de despliegue en dispositivo con 7,58 GiB de memoria tras aplicar LES 2.0, lo que sugiere viabilidad en hardware de gama movil o embebida con cuantizacion agresiva.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por volumen de pesos, un despliegue en precision alta requiere aceleradores de clase A100/H100 de 80 GB; en cuantizacion baja podria abordarse con GPUs consumer de 24 GB, aunque no hay confirmacion del autor.
- Opciones de despliegue: el modelo se distribuye para `transformers` con `custom_code`, e incluye exportaciones `onnx`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: el unico dato publicado es la latencia P95 de decision por frame de 0,88 s en el escenario de dispositivo movil con LES 2.0. No hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 | 35B totales / ~3B activos (MoE) | no disponible | Omni-modal duplex completo con tool calling | Apache 2.0 | Hugging Face (openbmb/MiniCPM-o-5_5) |
| Doubao-Seed-Realtime-1.0 | no disponible | no disponible | Tiempo real (referencia citada por el autor) | no disponible | Servicio propietario |
| GPT-Live-1 | no disponible | no disponible | Tiempo real (referencia citada por el autor) | no disponible | Servicio propietario |
| MiniCPM-V 4.7 35B-A3B | 35B totales / ~3B activos | no disponible | Vision-lenguaje | no disponible en la informacion | Familia MiniCPM de OpenBMB |

El autor situa a MiniCPM-o 5.5 por delante de Doubao-Seed-Realtime-1.0 y GPT-Live-1 en Omni-StreamingEval y FDB v1.5, y a la par de MiniCPM-V 4.7 35B-A3B en vision-lenguaje y razonamiento linguistico. No se dispone de tablas numericas comparativas en texto.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de tasas de alucinacion; al ser un modelo con modo de razonamiento y llamadas a herramientas, el riesgo depende en gran medida del diseno del flujo de agente.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada, por lo que no se puede garantizar cobertura multilingue ni ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin restricciones de campo de uso; conviene revisar las condiciones de los componentes de terceros que acompanan al modelo (modulos de audio y vision) antes de productivizar.
- Requiere `custom_code` en `transformers`: la carga del modelo depende de codigo personalizado del repositorio, lo que implica ejecutar codigo remoto y fijar versiones de la libreria en produccion.
- El modo duplex completo exige infraestructura de streaming de audio y video en tiempo real; la latencia de 0,88 s P95 corresponde al escenario movil optimizado con LES 2.0 y no necesariamente a un despliegue servidor generico.
- El repo pesa 73,2 GB, lo que complica el despliegue en entornos con almacenamiento o ancho de banda limitados.
- Las cifras de rendimiento declaradas proceden del propio autor y se presentan como imagenes; no se han podido verificar valores numericos independientes en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM-o
- Documentacion DuFlex: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- CPM-o Desktop: https://github.com/OpenBMB/CPM-o-Desktop
- Blog de OpenBMB: https://openbmb.cn/en/blog
- Playground (global): https://platform.modelbest.ai/playground/duplex
- Playground (CN): https://platform.modelbest.cn/playground/duplex
- Guia de API (global): https://platform.modelbest.ai/console/docs/api/o5_5
- Guia de API (CN): https://platform.modelbest.cn/console/docs/api/o5_5
- arXiv 2604.27393: https://arxiv.org/abs/2604.27393
- arXiv 2408.01800: https://arxiv.org/abs/2408.01800
