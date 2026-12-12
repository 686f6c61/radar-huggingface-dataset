# youshinh/syki-decision

## Resumen

syki-decision es un modelo de enrutamiento de decisiones (decision router) de un solo token desarrollado por youshinh, pensado para funcionar como clasificador de intenciones y comandos dentro de la aplicacion de escritorio syki. En lugar de generar texto libre, el modelo lee una peticion del usuario junto con contexto ligero de interfaz (si hay texto seleccionado, fichero activo, estado del panel lateral y correcciones recientes del usuario) y emite un unico token de eleccion dentro del rango `0-9` y `A-F`, es decir, hasta 16 opciones dinamicas. Esta especializacion tan estrecha es precisamente su valor: sustituye a un LLM generativo en la fase de enrutamiento, con una latencia en CPU de decenas de milisegundos y sin salir del dispositivo.

La version `v2` deriva de Qwen/Qwen3-0.6B (licencia Apache 2.0): se recorta el vocabulario a 24.576 tokens con cierre estricto de merges BPE, se poda por sensibilidad de capas de 28 a 16 capas (276,86 M de parametros) y se destila el conocimiento del profesor de 28 capas sobre 17.246 ejemplos de enrutamiento en japones e ingles. El resultado se cuantiza a `Q4_K_M` con imatrix, quedando en 163,88 MiB. La version anterior `v1.2`, de 116,05 M de parametros, partia de google/functiongemma-270m-it.

El modelo cubre tres tareas listas para usar: enrutamiento de intenciones de escritorio en 8 vias, clasificacion de seguridad de comandos CLI en 3 vias (seguro / confirmar / bloquear) y clasificacion zero-shot personalizada con hasta 16 elecciones. Es relevante para quien necesite un componente de decision determinista, offline y barato en CPU, integrable via llama.cpp o un endpoint compatible con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen3-0.6B (podado a 16 capas, vocabulario de 24.576 tokens) |
| Parametros totales | 276,86 M (v2); 116,05 M (v1.2, safetensors) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (valor de `-c` usado en el ejemplo de despliegue) |
| Tipos de cuantizacion | Q4_K_M (con imatrix) |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso obtenido por destilacion y poda a partir de Qwen3-0.6B. El proceso de construccion descrito en la model card incluye tres pasos: recorte del vocabulario a 24.576 tokens manteniendo la clausura estricta de merges BPE, poda por sensibilidad de capas de 28 a 16 capas (quedando en 276,86 M de parametros) y destilacion de conocimiento del profesor de 28 capas sobre un conjunto de 17.246 ejemplos de enrutamiento en japones e ingles. Posteriormente se cuantiza a `Q4_K_M` aplicando imatrix. La version `v1.2` se baso en FunctionGemma 270M, con 116,05 M de parametros.

La innovacion principal no esta en la arquitectura sino en el regimen de inferencia: el modelo esta disenado para emitir exactamente un token de eleccion con `max_tokens: 1` y `temperature: 0.0`, y se recomienda restringir la salida con una gramatica GBNF de un token (por ejemplo, `root ::= [0-3]`) para garantizar que la respuesta caiga dentro del conjunto de opciones validas. El prompt sigue una estructura fija con bloques `[CHOICES]`, `[UI]`, `[SEL]`, `[H]` y `[Q]` que acota el espacio de decision y evita la generacion libre. No se detalla en la informacion disponible si hubo RLHF o DPO.

## Capacidades

- Clasificacion de intenciones de escritorio en 8 vias: `ask_ai`, `edit_note`, `diagram`, `search_semantic`, `search_grep`, `send_agent`, `run_cli` e `infographic`.
- Clasificacion de seguridad de comandos CLI en 3 vias: seguro, confirmar y bloquear.
- Clasificacion zero-shot personalizada con hasta 16 elecciones dinamicas (`0-9` y `A-F`), definidas mediante descripciones en el bloque `[CHOICES]`.
- Enrutamiento consciente de contexto de interfaz: interpreta si hay seleccion de texto, fichero activo, estado del panel lateral y presencia de agente.
- Aprendizaje de correcciones: el bloque `[H]` permite incorporar correcciones recientes del usuario para ajustar fronteras de clasificacion.
- Deteccion de acciones con efectos secundarios (`send_agent`, `run_cli`) con recall del 100% en el conjunto interno.
- Soporte bilingue japones-ingles.
- Salida determinista de un solo token, apta para function calling y enrutamiento en pipelines.
- Inferencia 100% local y offline en CPU.

## Casos de uso

- Enrutamiento de intenciones en asistentes de escritorio: el modelo decide en unos 37 ms (P50 en CPU) si una peticion debe responder una pregunta, editar una nota, generar un diagrama Mermaid, buscar o despachar un agente, lo que permite construir un despachador de acciones sin coste de LLM generativo.
- Puerta de seguridad para comandos CLI: clasifica cada comando de shell en seguro, confirmar o bloquear antes de ejecutarlo, con recall del 100% sobre acciones de alto impacto en el conjunto interno, lo que reduce el riesgo de ejecuciones destructivas en herramientas de agente.
- Clasificacion de tickets o mensajes de soporte: usando la tarea zero-shot con hasta 16 categorias (facturacion, reembolso, bug, peticion de funcionalidad, etc.), se puede etiquetar la entrada del usuario en el borde, sin enviar datos a la nube.
- Moderacion y filtrado previo en pipelines de agentes: actua como primer filtro que decide si una peticion requiere una accion con efectos secundarios, evitando llamadas costosas a modelos mayores cuando la intencion es trivial.
- Asistentes de productividad offline: en aplicaciones de notas o edicion, el modelo interpreta la seleccion de texto y el estado del editor para decidir entre reescribir, resumir, traducir o buscar por significado, manteniendo todos los datos en el dispositivo.
- Enrutamiento en sistemas multi-herramienta con function calling: al emitir un token de eleccion mapeable a una funcion, se integra como capa de seleccion de herramienta en arquitecturas compatibles con la API de OpenAI (`/v1/completions`), con latencia muy baja y sin GPU.
- Despliegue en entornos con restricciones de privacidad: gracias a su tamano (163,88 MiB) y a su ejecucion en CPU con unos 100 MB de RAM, puede embeberse en aplicaciones de escritorio o dispositivos sin conexion.

## Benchmarks y rendimiento

Los datos disponibles provienen de la suite interna de 600 items del autor, no de benchmarks academicos estandar.

| Metrica | v2 (Q4_K_M, 16L) | v1.2 (Q4_K_M) |
|---|---|---|
| Tamano del modelo | 163,88 MiB (171.840.224 B) | 81,66 MiB (85.622.720 B) |
| Latencia CPU P50 (`-ngl 0 -t 6`) | 37,01 ms | 59,41 ms |
| Latencia CPU P95 | 63,76 ms | 72,66 ms |
| Suite interna de 600 items | 97,17% (583/600) | 87,50% (525/600) |
| Zero-shot | 100/100 | no disponible |
| Seguridad de comandos | 60/60 | no disponible |
| Hard15 | 15/15 | no disponible |
| Recall de efectos secundarios | 100,0% (72/72) | 100,0% (72/72) |
| FPR de efectos secundarios | 0,00% | 0,00% |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo esta pensado para CPU con `-ngl 0`. Uso de RAM aproximado de 100 MB segun la model card.
- GPU recomendadas: no aplica; cualquier GPU puede ejecutarlo pero no aporta ventaja significativa dado el tamano.
- Cabe en cualquier GPU consumer, e incluso en CPU sin aceleracion; no necesita A100 ni H100.
- Opciones de despliegue: llama.cpp (`llama-server`), con endpoint compatible con la API de OpenAI (`/v1/completions`). No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia: P50 de 37,01 ms y P95 de 63,76 ms en CPU en Windows con `llama.cpp b12818`, `-ngl 0 -t 6`.
- Throughput: no disponible.
- Configuracion de referencia: `llama-server -m syki-decision-v2-16l-Q4_K_M.gguf --host 127.0.0.1 --port 8083 -ngl 0 -t 6 -np 1 -c 2048`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| syki-decision v2 | 276,86 M | 2.048 | Router de 1 token, CPU | Apache 2.0 | GGUF en HF |
| syki-decision v1.2 | 116,05 M | no disponible | Router de 1 token, CPU | Apache 2.0 | GGUF en HF |
| Qwen3-0.6B (base) | 0,6 B | no disponible | LLM generativo general | Apache 2.0 | HF |
| FunctionGemma 270M IT (base de v1.2) | 270 M | no disponible | Function calling | no disponible | HF |

La comparativa relevante es frente a sus modelos base: syki-decision sacrifica generacion de texto general a cambio de una latencia mucho menor y una salida restringida a un token. No se dispone de datos de benchmarks comparativos con otros routers especializados en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: no es un LLM generativo; solo emite un token de eleccion y no sirve para generar texto, codigo o razonamiento abierto.
- Idiomas limitados a japones e ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Contexto maximo de 2.048 tokens en la configuracion de referencia; prompts largos pueden truncarse.
- Los benchmarks son una suite interna del autor (600 items), no evaluaciones academicas independientes; pueden no generalizar a dominios distintos.
- Riesgo de alucinacion acotado por la restriccion a un token, pero las fronteras de clasificacion pueden desviarse si las descripciones de `[CHOICES]` son ambiguas; se recomienda usar gramaticas GBNF para forzar salidas validas.
- Requiere respetar el formato de prompt estructurado (`[CHOICES]`, `[UI]`, `[Q]`, `[OUT]`); un prompt libre degrada el comportamiento.
- La deteccion de acciones con efectos secundarios es critica: aunque el recall reportado es del 100% en el conjunto interno, en produccion conviene mantener una confirmacion humana para `run_cli` y `send_agent`.
- Licencia Apache 2.0 permite uso comercial, pero se debe verificar el cumplimiento de las licencias de los modelos base (Qwen3-0.6B y FunctionGemma 270M IT).
- No se detallan sesgos conocidos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youshinh/syki-decision
- README en japones: https://huggingface.co/youshinh/syki-decision/blob/main/README.ja.md
- Demo en vivo: https://huggingface.co/spaces/youshinh/syki-decision-demo
- Repositorio GitHub: https://github.com/youshinh/syki
- Video de presentacion (EN): https://youtu.be/EKQ3n2gvK8s
- Video de presentacion (JA): https://youtu.be/Oflt-sd5Lps
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base FunctionGemma 270M IT: https://huggingface.co/google/functiongemma-270m-it
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
