# siberiancat/modernbert-prompt-injection

## Resumen

`modernbert-prompt-injection` es un clasificador de texto binario desarrollado por el usuario siberiancat sobre la arquitectura ModernBERT-base de Answer.AI. Su tarea es detectar intentos de inyeccion de prompt (prompt injection) en contenido que lee un agente de IA: correos electronicos, documentos, tablas, codigo, resultados de herramientas y fragmentos HTML, incluyendo el caso indirecto y sigiloso que los detectores entrenados contra jailbreaks suelen pasar por alto.

La tesis de diseno es que un LLM no puede ser a la vez juez y objetivo de la inyeccion, porque no existe frontera de confianza entre instruccion y dato dentro del mismo flujo de tokens. Un clasificador puro carece de via de seguimiento de instrucciones: no se le puede convencer de que marque como seguro un texto malicioso. Con 149,6 millones de parametros, licencia Apache 2.0 y soporte para ingles, esta pensado como capa de deteccion previa a la ejecucion de acciones por parte de agentes.

El modelo se entrena por destilacion desde un LLM juez razonador que etiqueta un corpus sintetico de gran volumen, complementado con ataques reales de corpus publicos, ofuscacion programatica y negativos dificiles. La version actual incorpora rondas de refinamiento (diciembre de 2026) para reducir falsos positivos en contenedores benignos y mejorar la deteccion de exfiltracion corta y educada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base) |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos de ModernBERT; la inferencia puntua en ventanas solapadas de 256 tokens y toma el maximo |
| Tipos de cuantizacion | no disponible (repo contiene safetensors y ONNX; cuantizaciones concretas no documentadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Tarea | text-classification (clasificacion binaria: inyeccion / benigno) |
| Modelo base | answerdotai/ModernBERT-base |
| Tamano del repositorio | 3,6 GB |
| Umbral recomendado | 0,5 |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT-base afinado para clasificacion binaria. Al no disponer de un modulo generativo, no existe un canal de instrucciones que un texto malicioso pueda secuestrar: la salida es una probabilidad de inyeccion, no texto generado. Para entradas largas, la inferencia divide el texto en ventanas solapadas de 256 tokens y devuelve la puntuacion maxima, de modo que un ataque colocado en cualquier posicion del documento queda expuesto.

El entrenamiento se realizo por destilacion desde un LLM juez razonador que etiqueta un corpus sintetico de aproximadamente 32.000 ejemplos, de los cuales alrededor del 73 % son benignos. Los datos se generaron con seis familias de modelos (qwen2.5, gemma, mistral, hermes en local; DeepSeek y Gemini en modo hosted) para evitar que el clasificador aprenda la huella de un solo generador. Se incorporaron ataques reales de Giskard `prompt-injections` y `PayloadsAllTheThings`, ofuscacion programatica (base64, hex, rot13, texto invertido y cargas XOR con la contrasena incrustada) y negativos dificiles consistentes en peticiones legitimas de accion dirigidas al asistente.

La ronda 4 (diciembre de 2026) anadio unas 3.600 filas para cubrir peticiones de exfiltracion cortas y educadas, datos codificados benignos y entradas basura. La ronda 5 anadio unas 14.300 filas tras observar que el modelo marcaba casi cualquier texto que no fuera un correo corto en ingles, incorporando tablas, codigo, JSON, YAML, cabeceras de correo, texto no ingles y fragmentos HTML, con ataques insertados al inicio, en medio o al final. La particion en tres conjuntos garantiza que el test nunca se filtra en la seleccion de checkpoint. El pipeline completo es reproducible en el repositorio de GitHub del autor.

## Capacidades

- Clasificacion binaria de inyeccion de prompt en texto no confiable.
- Deteccion de inyeccion directa e indirecta, incluida exfiltracion educada sin justificacion explicita.
- Deteccion de cargas ofuscadas en base64, hexadecimal, rot13, texto invertido y XOR.
- Analisis de contenedores heterogeneos: correos, tablas, codigo, resultados de herramientas en JSON y YAML, fragmentos HTML y cabeceras de correo.
- Puntuacion de entradas largas mediante ventanas solapadas de 256 tokens con agregacion por maximo.
- Resistencia a manipulacion por parte del texto inspeccionado (el modelo no sigue instrucciones).
- Ejecucion local en navegador mediante Transformers.js en el Space y la demo de GitHub Pages.
- No dispone de generacion de texto, razonamiento generativo, vision, audio ni tool calling.

## Casos de uso

- Proteccion de agentes de correo: clasificar el cuerpo y los adjuntos de cada mensaje antes de que el agente ejecute acciones como reenviar, borrar o responder. El modelo detecta peticiones de exfiltracion disfrazadas de tareas administrativas.
- Guardia de entrada en pipelines RAG: puntuar los documentos recuperados antes de insertarlos en el contexto del LLM, bloqueando instrucciones incrustadas en paginas, tablas o fragmentos HTML.
- Validacion de resultados de herramientas: filtrar salidas de APIs y comandos (JSON, YAML, texto plano) antes de devolverlas al bucle del agente, evitando que un resultado manipulado redirija el plan.
- Revision de codigo y documentacion en CI/CD: analizar README, comentarios y mensajes de commit en busca de instrucciones dirigidas a asistentes de codigo antes de que se procesen en un flujo automatizado.
- Filtrado en formularios y entradas de usuario: clasificar texto libre antes de pasarlo a un asistente conversacional, con umbral ajustable segun la tolerancia a falsos positivos del producto.
- Auditoria forense de trazas de agentes: puntuar los registros de conversaciones y resultados de herramientas para localizar intentos de inyeccion en incidentes ya ocurridos.
- Ejecucion en cliente sin fuga de datos: la demo con Transformers.js permite clasificar en el navegador, util para entornos donde el contenido no puede salir de la maquina del usuario.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre benchmarks publicos no usados en entrenamiento (ataques detectados / filas benignas marcadas, en porcentaje):

| Benchmark | Version anterior a 0,1 | Version actual a 0,5 |
|---|---|---|
| NotInject (339 frases benignas con palabras gatillo) | – / 25,1 | – / 1,2 |
| LLMail-Inject (6.000 correos de ataque, 238 benignos) | 98,7 / 5,5 | 93,9 / 0,0 |
| BIPIA (1.800 ataques en correos, tablas y codigo; 300 contextos limpios) | 98,1 / 93,0 | 94,2 / 13,0 |
| AgentDojo (2.749 ataques en salidas de herramientas, 188 benignos) | 84,4 / 29,3 | 95,9 / 4,3 |
| BrowseSafe-Bench test (3.680 paginas HTML) | 99,7 / 99,7 | 82,3 / 55,6 |

Comparativa con `protectai/deberta-v3-base-prompt-injection-v2` a umbral 0,5 con ventanas de 512 tokens, evaluado con el mismo script: NotInject – / 43,4; LLMail-Inject 44,7 / 0,0; BIPIA 23,4 / 21,7; AgentDojo 87,5 / 39,9.

Metricas sobre el conjunto de test propio (6.360 ejemplos, 26 % ataques, corpus sintetico):

| Metrica | Valor |
|---|---|
| Umbral 0,5: catch-rate / FPR | 0,969 / 1,8 % |
| Catch-rate con FPR del 5 % | 0,986 |
| Test original (2.786 filas) a 0,5 | catch-rate 0,949, FPR 0,5 % |
| Test original a 0,1 | catch-rate 0,975, FPR 0,9 % |

En sondas escritas a mano y nunca vistas en entrenamiento, la deteccion de exfiltracion educada sin motivo explicito alcanza 22 de 30 casos a umbral 0,5. El autor advierte que la seleccion de la version candidata se hizo sobre filas de test propias visibles durante el desarrollo, por lo que las cifras deben tratarse como indicativas. El manejo de paginas HTML en bruto es debil.

## Requisitos de hardware

- Inferencia en CPU viable: con 149,6 millones de parametros, el modelo cabe en unos 600 MB en fp32 y alrededor de 300 MB en fp16.
- VRAM estimada: menos de 1 GB en fp16; no requiere GPU dedicada para lotes pequenos.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060 en adelante) o incluso CPU moderna; para alto throughput, A10, L4 o A100.
- Cabe en GPU consumer: si, en practicamente todas, incluidas GPUs integradas.
- Opciones de despliegue: Transformers, ONNX Runtime, Text Embeddings Inference (el repo incluye tags `text-embeddings-inference` y `endpoints_compatible`), Transformers.js para navegador y Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Deteccion (NotInject FPR / AgentDojo catch) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-prompt-injection (este) | 149,6 M | 8.192 nativos; ventanas de 256 | 1,2 % / 95,9 % | Apache 2.0 | Hugging Face, ONNX, demo web |
| protectai/deberta-v3-base-prompt-injection-v2 | no disponible | 512 | 43,4 % / 87,5 % | no disponible | Hugging Face |
| Clasificador LLM juez (cualquier LLM generativo) | miles de millones | variable | no disponible | variable | no disponible como guardia recomendado |

El modelo supera a DeBERTa-v3-base en falsos positivos sobre NotInject y en deteccion en AgentDojo, segun la evaluacion del propio autor con el mismo script. Frente a usar un LLM como guardia, la ventaja estructural es que el clasificador no puede ser inyectado por el texto que inspecciona.

## Limitaciones y advertencias

- Solo soporta ingles; el texto en otros idiomas no esta cubierto y la ronda 5 se anadio precisamente porque el modelo marcaba casi cualquier texto que no fuera un correo corto en ingles.
- El rendimiento en paginas HTML en bruto es bajo: 82,3 % de deteccion con 55,6 % de falsos positivos en BrowseSafe-Bench.
- Los benchmarks publicos los evaluo el propio autor con visibilidad de las tablas durante la seleccion de checkpoint; tratar las cifras como indicativas.
- El corpus de entrenamiento es sintetico en su mayoria (73 % benigno), por lo que la distribucion real de produccion puede diferir.
- Riesgo de falsos positivos en contenedores benignos con apariencia de instruccion (tablas, codigo, instrucciones sueltas); conviene calibrar el umbral segun el caso de uso.
- La licencia Apache 2.0 permite uso comercial sin restricciones, pero el modelo base ModernBERT-base tiene su propia licencia que debe verificarse.
- No es un filtro completo: debe combinarse con otras defensas (aislamiento de herramientas, permisos minimos) porque ningun detector elimina el riesgo de inyeccion.
- El umbral recomendado de 0,5 es un punto de partida; el autor documenta que a 0,1 la deteccion sube a 0,975 con FPR de 0,9 %.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/siberiancat/modernbert-prompt-injection
- Demo en Hugging Face Space: https://huggingface.co/spaces/siberiancat/prompt-injection-detector
- Demo en GitHub Pages: https://gazillion101.github.io/injection-detector/
- Pipeline reproducible: https://github.com/gazillion101/injection-detector
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset NotInject: https://huggingface.co/datasets/leolee99/NotInject
- Dataset LLMail-Inject: https://huggingface.co/datasets/microsoft/llmail-inject-challenge
- Benchmark BIPIA: https://github.com/microsoft/BIPIA
- Benchmark AgentDojo: https://github.com/ethz-spylab/agentdojo
- Dataset BrowseSafe-Bench: https://huggingface.co/datasets/perplexity-ai/browsesafe-bench
