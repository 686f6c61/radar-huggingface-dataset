# netprojects/SenseNova-6.8-Code2Video-MLX-6bit

## Resumen

SenseNova-6.8-Code2Video-MLX-6bit es una conversion cuantizada a 6 bits del modelo sensenova/SenseNova-6.8-Code2Video, un modelo agentico de 27B parametros desarrollado por SenseTime (SenseNova) y afinado a partir de Qwen3.8-27B. El modelo original esta disenado para la creacion de video programatico: planifica una pieza audiovisual, escribe las escenas como codigo, las renderiza con las herramientas de la skill `code-video` de SenseNova, inspecciona los fotogramas generados y revisa su trabajo de forma iterativa. Esta version concreta ha sido producida por NetProjects (Internet Projects Ltd), que no tiene afiliacion con SenseTime ni con Alibaba Cloud.

La aportacion de esta ficha es la conversion a formato MLX para Apple Silicon, con el modelo de lenguaje cuantizado a 6 bits (afin, grupo 64) y la torre de vision mantenida en bf16, resultando en un repositorio de 22,8 GB. Segun las mediciones del autor, esta build reproduce el siguiente token de la version bf16 en el 96,8% de las posiciones evaluadas sobre turnos reales de agente, con una NLL practicamente identica (±0,000), lo que la convierte en la opcion recomendada para trabajo agentico en Mac.

El interes actual radica en que permite ejecutar localmente en hardware Apple un modelo multimodal de 27B orientado a agentes de generacion de video por codigo, con soporte de tool calling en una API compatible con OpenAI y contexto largo verificado hasta 64K tokens (con rope scaling YaRN factor 2 heredado del modelo original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5, vision tower + language model), derivada de Qwen3.8-27B |
| Parametros totales | 27.356.728.560 (27,36B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 64K tokens verificados en la build 8-bit; rope scaling YaRN factor 2 heredado del modelo original |
| Tipos de cuantizacion | 6 bits (afin, grupo 64) en el language model; vision tower en bf16. Existen builds 4-bit, 8-bit y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal afinado desde Qwen3.8-27B, con una torre de vision que procesa imagenes y un modelo de lenguaje que genera texto y bloques de tool call en formato Qwen3. La pipeline declarada es image-text-to-text. El checkpoint upstream se distribuye sin cabeza de multi-token prediction (MTP), por lo que estas builds tampoco la incluyen. La configuracion original conserva rope scaling YaRN con factor 2, lo que habilita contextos largos.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La model card de esta conversion se centra en el proceso de cuantizacion y validacion, no en el entrenamiento. La innovacion tecnica destacable de esta build es la cuantizacion afin a 6 bits con grupo 64 sobre el language model manteniendo la torre de vision en bf16, con verificacion de paridad frente a bf16 tanto en next-token como en NLL sobre trayectorias reales de agente.

## Capacidades

- Generacion de texto y razonamiento agentico multi-turno orientado a la creacion de video programatico.
- Generacion de codigo para escenas, animaciones, motion design, kinetic typography y data stories.
- Planificacion de piezas audiovisuales: escenas, timing, colores y estructura.
- Inspeccion de imagenes: revision de fotogramas renderizados y propuesta de cambios de layout.
- Tool calling / function calling con bloques `<tool_call>` en formato Qwen3; expuesto como tool calls OpenAI-compatibles via `mlx_vlm.server`.
- Soporte de agentes con razonamiento multi-paso (planificar, escribir codigo, renderizar, revisar, iterar).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad especial: flujo code-to-video con la skill `code-video` de SenseNova y contexto largo verificado.

## Casos de uso

- Creacion de intros de kinetic typography: el modelo planifica escenas, timing y colores, y escribe el codigo de renderizado para una pieza corta, como en el ejemplo de la model card para la palabra ORBIT.
- Motion design automatizado: generar animaciones de marca o transiciones a partir de una descripcion en lenguaje natural, ejecutando el codigo en un sandbox y revisando los fotogramas.
- Explicadores y data stories: producir videos explicativos con graficos animados generados por codigo, aprovechando el contexto de 64K para mantener coherencia en piezas largas.
- Revision de renders: dado un fotograma exportado, el modelo analiza el layout y sugiere cambios concretos, util en un bucle de control de calidad antes de publicar.
- Agente local en Apple Silicon: desplegar `mlx_vlm.server` como endpoint OpenAI-compatible con tool calls para integrarlo en un harness de agentes que ejecute la skill `code-video`.
- Prototipado rapido de video en un MacBook: iterar sobre ideas de video sin depender de GPUs en la nube, gracias a los 22,8 GB de la build 6-bit que caben en equipos con 128 GB de memoria unificada.
- Automatizacion de pipelines creativos: integrar el modelo como paso de generacion de codigo de escenas dentro de un pipeline CI/CD que renderice y valide los videos de forma automatica.

## Benchmarks y rendimiento

Datos de validacion publicados por el autor de la conversion (MacBook Pro M5 Max de 128 GB, mlx 0.32.4, mlx-lm 0.32.2, mlx-vlm 0.7.11, 16 de noviembre de 2026). Evaluacion sobre 20 turnos de asistente de las trayectorias de produccion de SenseNova (`trajectories/all.openai.jsonl`), con plantilla de chat, esquemas de herramientas y hasta 16K tokens de contexto, 10.406 tokens puntuados:

| Build | Tamano | Mismo siguiente token que bf16 (turnos de agente) | NLL vs bf16 |
|---|---|---|---|
| 8-bit | 29,5 GB | 98,3% | −0,001 |
| 6-bit (esta build) | 22,8 GB | 96,8% | ±0,000 |
| 4-bit | 16,1 GB | 91,7% | +0,032 |
| bf16 | 54,7 GB | referencia | referencia |

Pruebas adicionales del autor:

| Prueba | Resultado |
|---|---|
| Paridad de token en 12 prompts fijos (878 posiciones) | 99,1% (8-bit), 98,7% (6-bit), 97,3% (4-bit) |
| Contexto largo (build 8-bit) | recuperacion exacta de un dato en un prompt de 65.586 tokens |
| Tool calls (build 8-bit) | un `<tool_call>` bien formado con funcion y argumentos correctos |
| Tool calls (build 6-bit) | `mlx_vlm.server` devuelve tool call OpenAI parseado (`finish_reason: tool_calls`) |
| Imagenes (4, 6 y 8-bit) | descripcion correcta de una imagen de prueba en mlx-vlm |
| Integridad de pesos | todos los ficheros del upstream coinciden con los hashes SHA-256 del Hub |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: la build 6-bit ocupa 22,8 GB en disco; se recomienda un Mac con memoria unificada holgada (el autor valido en un M5 Max de 128 GB). Para contexto largo y trabajo agentico conviene reservar memoria adicional.
- GPU: hardware Apple Silicon (M-series). No aplica a GPUs NVIDIA/AMD en esta build; para esas plataformas habria que usar el modelo original en otro formato.
- Cabe en consumer: si, en Macs con memoria unificada suficiente; la build 4-bit (16,1 GB) reduce requisitos, la 8-bit (29,5 GB) y bf16 (54,7 GB) exigen mas memoria.
- Despliegue: `mlx-vlm>=0.7.11` para generacion (`mlx_vlm.generate`) y servidor (`mlx_vlm.server`, API compatible con OpenAI con tool calls). Tags del repo mencionan tambien lm-studio, mlx-lm y mlx-vlm.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| SenseNova-6.8-Code2Video-MLX-6bit (esta ficha) | 27,36B | 64K (verificado en 8-bit) | MLX safetensors, Apple Silicon | Apache-2.0 | 22,8 GB, 96,8% paridad con bf16 en turnos de agente |
| netprojects/SenseNova-6.8-Code2Video-MLX-8bit | 27,36B | 64K verificado | MLX safetensors | Apache-2.0 | 29,5 GB, 98,3% paridad, recomendado para maxima fidelidad |
| netprojects/SenseNova-6.8-Code2Video-MLX-4bit | 27,36B | no disponible | MLX safetensors | Apache-2.0 | 16,1 GB, 91,7% paridad, deriva en turnos largos |
| sensenova/SenseNova-6.8-Code2Video (original) | 27B | rope YaRN factor 2 | safetensors (upstream) | Apache-2.0 | Modelo base; recomendado para GPUs no Apple |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una divergencia del 3,2% en el siguiente token respecto a bf16 en turnos de agente; para maxima fidelidad el autor recomienda la build 8-bit.
- La build 4-bit, aunque coherente, deriva mas de bf16 en turnos largos de agente (91,7% de paridad); no es la opcion recomendada para produccion.
- El codigo generado por el modelo debe ejecutarse en un sandbox controlado y los renders deben revisarse antes de publicarlos, segun indica el propio autor.
- No se dispone de informacion sobre sesgos conocidos ni sobre tasas de alucinacion del modelo.
- Idiomas soportados no disponibles; la model card esta en ingles y no detalla cobertura multilingue.
- El checkpoint upstream no incluye cabeza MTP, por lo que no se dispone de decodificacion especulativa nativa.
- Esta build esta limitada a Apple Silicon (MLX); para otros entornos hay que recurrir al modelo original.
- Aunque la licencia es Apache-2.0, conviene revisar los terminos del modelo base y de Qwen3.8-27B para uso comercial en produccion.
- El autor no esta afiliado a SenseTime ni a Alibaba Cloud; la responsabilidad de validacion en produccion recae en el usuario.

## Enlaces

- Repositorio Hugging Face de esta build: https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-6bit
- Modelo base: https://huggingface.co/sensenova/SenseNova-6.8-Code2Video
- Repositorio GitHub de SenseNova (skill, guias y prompts): https://github.com/OpenSenseNova/SenseNova-6.8-Code2Video
- Build 8-bit: https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-8bit
- Build 4-bit: https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-4bit
- Build bf16: https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-bf16
- Otro modelo MLX del mismo autor: https://huggingface.co/netprojects/SenseNova-Loop-9B-Preview-MLX-6bit
- Perfil del autor en Hugging Face: https://huggingface.co/netprojects
- Sitio web del autor: https://netprojects.com
