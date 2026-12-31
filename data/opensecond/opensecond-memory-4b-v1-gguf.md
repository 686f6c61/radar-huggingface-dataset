# opensecond/opensecond-memory-4b-v1-GGUF

## Resumen

OpenSecond Cognitive Memory 4B es un modelo de 4.022 millones de parametros afinado a partir de Qwen/Qwen3-4B-Instruct-2507 y publicado por opensecond. Su proposito no es la generacion de texto general, sino actuar como motor de memoria cognitiva para agentes: extrae eventos estructurados de conversaciones, los consolida en una tarjeta de memoria observacional y decide en tiempo de lectura si hace falta recuperar informacion adicional. Sustituye pipelines de memoria basados en regex y palabras clave especificas de cada idioma por un unico modelo multilingue (ingles, arabe y codigo).

El modelo se distribuye en formato GGUF con cuantizacion Q4_K_M (2.33 GiB, 4.95 BPW) y un imatrix calibrado en ingles, arabe y codigo. Se entreno con QLoRA de 4 bits mediante SFT y despues con GRPO orientado a resultados (esquema Mem-alpha de cuatro terminos) sobre datos sinteticos multi-sesion sin contaminacion con benchmarks publicos de memoria (44 % ingles, 28 % codigo, 28 % arabe y code-switching). Incluye gramaticas GBNF opcionales para forzar la salida de las tareas `[OBSERVE]` y `[RECALL_GATE]` en llama.cpp.

Es relevante ahora porque propone una interfaz unica de tres tareas (escritura, consolidacion y puerta de recuperacion) ejecutable en local con unos 3.2 GiB de VRAM a 8K de contexto, con evaluaciones held-out que reportan mejoras frente a una pila heuristica de seis modulos en BEAM-100K y LongMemEval-S.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Instruct-2507), con etiquetas think |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8192 tokens recomendados en el ejemplo de despliegue con llama-server |
| Tipos de cuantizacion | Q4_K_M (4.95 BPW, con imatrix EN/AR/Code); no se publican otras variantes en el repositorio |
| Idiomas soportados | Ingles y arabe (incluye code-switching arabe-ingles y codigo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del transformer decoder-only Qwen3-4B-Instruct-2507, por lo que hereda su arquitectura y su licencia Apache 2.0. El entrenamiento se realizo en dos fases: primero un SFT con QLoRA de 4 bits y despues un RL con GRPO guiado por resultados, segun el esquema descrito como Mem-alpha de cuatro terminos. El objetivo del RL es penalizar errores epistemicos concretos: confundir una sugerencia del asistente con un hecho confirmado del usuario, perder una actualizacion de estado o una contradiccion, o inventar datos durante la abstención.

Los datos de entrenamiento son sinteticos y multi-sesion, sin solapamiento con benchmarks publicos de memoria, con una composicion declarada de 44 % ingles, 28 % codigo e ingenieria y 28 % arabe y code-switching arabe-ingles. El autor reporta ademas un imatrix bilingue y de codigo para la cuantizacion Q4_K_M.

La innovacion principal es la interfaz unificada de tres tareas seleccionables mediante prefijos canonicos de prompt de sistema:

- `[OBSERVE]` (escritura/consolidacion, fuera de la ruta caliente): extrae eventos JSON atomicos con correferencia resuelta y doble fecha (bitemporal) con seis tipos epistemicos: `USER_FACT`, `USER_GOAL`, `USER_RULE`, `STATE_UPDATE` (con campo `supersedes`), `CONTRADICTION` (conserva ambos lados literalmente) y `ASSISTANT_SUGGESTION`.
- `[REFLECT]` (consolidacion en tiempo de reposo): sintetiza las observaciones en una tarjeta de memoria observacional acotada de cuatro secciones (linea temporal atomica cronologica, hechos/metas/reglas confirmados, actualizaciones y supersesiones, contradicciones y negaciones sin resolver), etiquetada con `[USER_FACT]`, `[USER_GOAL]`, `[USER_RULE]`, `[ASSISTANT_UNCONFIRMED]` y `[CONTRADICTION_UNRESOLVED]`.
- `[RECALL_GATE]` (ruta caliente de lectura): emite una linea JSON compacta del tipo `{"need_card":true,"need_hops":1,"mode":"contradiction","q2":"..."}` con cinco modos (`direct`, `multi_session`, `temporal`, `contradiction`, `abstain_check`).

El repositorio incluye dos gramaticas GBNF (`observe.gbnf` y `recall_gate.gbnf`) para restringir sintacticamente la salida en llama.cpp.

## Capacidades

- Extraccion estructurada de memoria en JSON a partir de dialogos en ingles, arabe o codigo, con resolucion de correferencias y fechas bitemporales.
- Clasificacion epistemica explicita en seis tipos, distinguiendo hechos confirmados, metas, reglas, actualizaciones de estado, contradicciones y sugerencias no confirmadas del asistente.
- Consolidacion de sesiones en tarjetas de memoria observacional acotadas de cuatro secciones.
- Enrutamiento de recuperacion en tiempo de lectura con cinco modos y decision booleana de si se necesita la tarjeta de memoria (`need_card`) y cuantos saltos (`need_hops`).
- Soporte de abstención explicita mediante el modo `abstain_check`, disenado para evitar alucinaciones cuando la informacion no consta.
- Multilinguismo limitado a ingles y arabe, con soporte de code-switching arabe-ingles y contenido de codigo.
- Salida conforme a gramaticas GBNF para las tareas `[OBSERVE]` y `[RECALL_GATE]`.
- Integracion con el framework opensecond-memory y compatibilidad con endpoints de llama.cpp (tag `endpoints_compatible`).
- No dispone de vision, audio ni capacidades multimodales. No hay evidencia en la informacion disponible de soporte general de tool calling, aunque la salida JSON estructurada puede encadenarse a herramientas.

## Casos de uso

- Memoria de agente a largo plazo en local: ejecutando `[OBSERVE]` de forma asincrona sobre cada turno de conversacion se extraen eventos atomicos que despues consolida `[REFLECT]`, lo que permite mantener historia de usuario entre sesiones sin depender de regex por idioma.
- Asistentes de atencion al cliente multi-sesion: `[RECALL_GATE]` decide en la ruta caliente si hace falta recuperar la tarjeta de memoria y en que modo (`multi_session`, `temporal`, `contradiction`), con una precision reportada del 98 % en enrutamiento de cinco modos sobre N=50.
- Deteccion de contradicciones y actualizaciones de estado: el tipo `STATE_UPDATE` con campo `supersedes` y el tipo `CONTRADICTION` permiten auditar cambios de datos del usuario (versiones, metricas, fechas) en registros de ingenieria o soporte.
- Agentes de codigo con memoria de proyecto: el modelo esta entrenado con un 28 % de datos de codigo e ingenieria y soporta code-switching arabe-ingles, por lo que puede registrar decisiones tecnicas y cambios de configuracion a lo largo de varias sesiones.
- Sistemas en arabe que requieren memoria conversacional: la evaluacion held-out reporta 20/20 en QA de tarjeta bilingue en arabe en cinco categorias y 10/10 en trampas de abstrccion, lo que lo hace apto para despliegues en arabe donde antes se usaban heurísticas en ingles.
- Despliegue en equipos de desarrollo con GPU de consumo: el Q4_K_M ocupa 2.33 GiB y consume unos 3.2 GiB de VRAM a 8K de contexto, por lo que cabe en GPUs como la RTX 4070 usada en la evaluacion del autor.
- Filtro previo de abstención en un RAG: el modo `abstain_check` de `[RECALL_GATE]` puede usarse como compuerta antes de generar una respuesta, con el objetivo declarado de reducir alucinaciones por invencion de memoria.

## Benchmarks y rendimiento

Datos publicados por el autor en el README (evaluacion held-out en EN + arabe + codigo, N=110, RTX 4070):

| Evaluacion | Tamano | Resultado |
|---|---|---|
| `[RECALL_GATE]` JSON valido (nativo y GBNF) | N=50 | 100.0 % |
| `[RECALL_GATE]` precision de `need_card` | N=50 | 100.0 % |
| `[RECALL_GATE]` precision de enrutamiento en 5 modos (EN/AR/Code) | N=50 | 98.0 % (49/50) |
| `[RECALL_GATE]` latencia p50 / min | N=50 | 219.6 ms / 169.6 ms |
| `[OBSERVE]` F1 de etiquetas epistemicas criticas | N=40 | 86.4 % |
| `[OBSERVE]` validez en arabe | N=40 | 100.0 % |
| `[OBSERVE]` tasa de parseo de chunks | 100K+ historias | 226/226 (100.0 %) |
| QA solo con tarjeta, bilingue, sin fallback L0 | N=50 | 20/20 en arabe (5 categorias); 10/10 en trampas de abstrccion |

Comparacion A/B ciega frente a una pila heuristica de seis modulos deterministas en ingles (mismo limite de contexto de 24K caracteres):

| Conjunto | Pila heuristica | OpenSecond Memory 4B | Diferencia |
|---|---|---|---|
| Verifiable-Gold (N=34) | 47.1 % | 55.9 % | +8.8 pts (W/L = 5/2) |
| BEAM-100K (28 verifiable-gold) | 46.4 % | 53.6 % | +7.1 pts (W/L = 4/2) |
| LongMemEval-S (multi-session, N=6) | 50.0 % | 66.7 % | +16.7 pts (W/L = 1/0) |

En BEAM-100K el autor indica que iguala al profesor cloud de referencia (53.6 %) con una fidelidad de abstrccion tres veces mayor (75 % frente a 25 %). No hay resultados de benchmarks generales tipo MMLU, HumanEval o GSM8K en la informacion disponible, y las muestras son pequenas (N entre 6 y 110).

## Requisitos de hardware

- VRAM estimada: unos 3.2 GiB a 8K de contexto con Q4_K_M, `-ngl 99`, `-fa on` y cache KV cuantizada en q8_0 (datos del autor en CUDA y Apple Silicon). El archivo pesa 2.33 GiB.
- GPU recomendadas: RTX 4070 o superior como referencia de evaluacion; cualquier GPU con 4-6 GiB de VRAM libre sirve para el Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4 GiB disponibles (por ejemplo RTX 3060, RTX 4060, RTX 4070), y en Apple Silicon con memoria unificada.
- Opciones de despliegue: `llama-server` de llama.cpp (comando de ejemplo en la model card), Ollama (`ollama run hf.co/opensecond/opensecond-memory-4b-v1-GGUF:Q4_K_M`) y el framework `opensecond-memory` (`--pipeline sota --memory-model-url http://127.0.0.1:18997`). Incluye gramaticas GBNF para llama.cpp y tag `endpoints_compatible`.
- Latencia: p50 de 219.6 ms y minimo de 169.6 ms para `[RECALL_GATE]` en RTX 4070 (N=50). El autor apunta la ruta caliente sub-100 ms como objetivo de v2.
- Throughput: no disponible.

## Comparativa con modelos similares

La comparativa se plantea con modelos del mismo tamano o de la misma tarea. Solo hay datos en la model card para la pila heuristica y para el profesor cloud no identificado; el resto de datos de esta tabla son model cards publicas de Hugging Face, no incluidos en la informacion de la busqueda.

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| OpenSecond Memory 4B v1 | 4.022 M | 8K (recomendado) | Memoria cognitiva de 3 tareas sobre Qwen3-4B | Apache 2.0 |
| Qwen3-4B-Instruct-2507 (modelo base) | ~4B | Contexto nativo de Qwen3, no disponible en la informacion | LLM generalista | Apache 2.0 |
| Pila heuristica multi-modulo del autor (Persona, Episodic, BiTemporalTimeline, CategoryLedger, Consolidator regex, Verifier) | No aplica | 24K caracteres en la prueba A/B | Reglas deterministas en ingles | No disponible |

- Frente al modelo base, este fine-tune intercambia capacidad generalista por una interfaz de memoria estructurada con salida JSON y gramaticas GBNF; no sustituye al modelo base para generacion libre.
- Frente a la pila heuristica, mejora entre 7.1 y 16.7 puntos en BEAM-100K y LongMemEval-S segun el autor, con mayor fidelidad de abstrccion (75 % frente a 25 %) y cobertura de arabe y codigo.
- Frente al profesor cloud no identificado, iguala 53.6 % en BEAM-100K con 3.2 GiB de VRAM local.
- Otros modelos de memoria comparables: no disponible.

## Limitaciones y advertencias

- Ventana de contexto corta: 8K recomendados; el autor indica que para historias de 100K+ tokens y mas de 20 sesiones hay que ejecutar `[OBSERVE]` por chunks de unos 3.8K caracteres con compactacion de bloques de codigo y ensamblar L1/L2 de forma jerarquica, en lugar de pasar 200+ eventos a un unico `[REFLECT]`.
- Precision bitemporal: la distincion entre `effective_date` y `session_date` en registros de ingenieria densos es un objetivo pendiente para v2.
- Latencia de la ruta caliente: p50 de 219.6 ms, por encima del objetivo sub-100 ms declarado para v2; puede ser insuficiente para aplicaciones interactivas estrictas.
- Evaluaciones con muestras pequenas (N=6 en LongMemEval-S, N=34 a N=110 en el resto) y ejecutadas por el autor sin replicacion externa; los datos de entrenamiento son sinteticos, por lo que el sesgo hacia patrones sinteticos no esta medido.
- Idiomas: solo ingles y arabe declarados, mas codigo; no hay soporte de castellano ni de otros idiomas, y el modelo de base es Qwen3-4B, con los sesgos y riesgos de alucinacion de cualquier transformer de 4B.
- Riesgo de alucinacion en memoria: mitigado por los tipos `ASSISTANT_SUGGESTION` y `CONTRADICTION` y por el modo `abstain_check`, pero con F1 de 86.4 % en etiquetas epistemicas criticas implica un 13.6 % de errores potenciales en la clasificacion de hechos frente a sugerencias.
- Arquitectura de despliegue: las tareas `[OBSERVE]` y `[REFLECT]` deben ejecutarse fuera de la ruta caliente (asincronamente); usarlas de forma sincrona introduce latencia no medida.
- Licencia Apache 2.0, heredada del modelo base: permite uso comercial con las obligaciones habituales (incluir aviso de licencia y atribucion).
- Estado del repositorio: 0 descargas y 0 likes a fecha de la ficha, sin validacion de la comunidad; la salida nativa del modelo puede no ser JSON valido si no se usa GBNF, aunque el autor reporta 100 % de validez en `[RECALL_GATE]`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/opensecond/opensecond-memory-4b-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework de memoria: https://github.com/opensecond/memory
