# S4MPL3BI4S/CogniCore-Phi-4-Mini-3.8B-GGUF

## Resumen

CogniCore Phi-4 Mini 3.8B GGUF es una adaptacion afinada de `microsoft/Phi-4-mini-instruct` (3.836.021.856 parametros densos, vocabulario de 200.064 tokens y contexto LongRoPE de hasta 131.072 tokens) publicada por el usuario S4MPL3BI4S el 17 de diciembre de 2026. El modelo esta orientado a asistencia local con enfasis en invocacion de herramientas (function calling), seleccion de herramientas y ejecucion controlada de acciones, y se distribuye como GGUF listo para `llama.cpp` en tres formatos: BF16, Q8_0 y Q4_K_M.

El ajuste se realizo con LoRA en BF16 (rango 16, alpha 16, sin cuantizacion de entrenamiento ni de fusion) sobre todas las proyecciones lineales de atencion y MLP, usando un conjunto propio denominado CogniCore Mixture B de 7.016.331 tokens no de relleno, de los cuales 946.869 son tokens supervisados de asistente. Ademas del afinado, el autor sustituye la plantilla Jinja original de Microsoft por una plantilla compatible con OpenAI basada en los tokens nativos del modelo, verificada con el autoparser de `llama-server --jinja`.

La relevancia practica del modelo reside en que, segun los datos publicados por el autor, la tasa de exito en seleccion de herramientas pasa del 0,0 % en el modelo base al 88,0 % en la suite privada de 600 tareas, con una validez de esquema en la primera llamada del 99,76 % y una tasa de ejecuciones fabricadas de 0. La licencia MIT permite uso comercial sin restricciones adicionales respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Phi-4-mini) con atencion LongRoPE |
| Parametros totales | 3.836.021.856 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens en el modelo base (LongRoPE); 4.096 tokens probados por el autor |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (solo GGUF) |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; el modelo base es multilingue segun Microsoft) |
| Licencia | MIT |
| Formato de pesos | GGUF (BF16, Q8_0, Q4_K_M) |
| Vocabulario | 200.064 tokens |
| Biblioteca | llama.cpp |
| Pipeline | text-generation |
| Modelo base | microsoft/Phi-4-mini-instruct (commit cfbefacb99257ffa30c83adab238a50856ac3083) |
| Tamano del repositorio | 14,3 GB |
| Descargas / likes | 1.612 / 4 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Phi-4-mini-instruct: un transformer denso de 3,84B parametros con vocabulario de 200.064 tokens y atencion LongRoPE que, en el modelo base, soporta ventanas de hasta 131.072 tokens. Sobre este modelo el autor aplica un afinado LoRA en precision completa BF16 con rango 16, alpha 16 y dropout 0, dirigido a `qkv_proj`, `o_proj`, `gate_up_proj` y `down_proj`. El optimizador es AdamW con `lr=8e-05`, decaimiento coseno, 3 % de calentamiento y `grad_clip=1.0`. El enmascarado de etiquetas se realiza por ID exacto de token, dejando en `-100` los bloques `<|system|>`, `<|tool|>`, `<|user|>` y `<|tool_response|>...<|end|>`, de modo que solo los turnos de asistente contribuyen a la perdida.

El adaptador final se fusiona en BF16 sin cuantizacion en un factor de merge de 0,90 (`phi4_mini_v2_cal7M/final_adapter`, mejor perdida de desarrollo 0,56016). La innovacion tecnica principal no esta en el entrenamiento sino en la plantilla de chat: se sustituye la plantilla Jinja de Microsoft, que no era compatible con el campo `message['tools']` en formato OpenAI, por una plantilla basada en tokens nativos (`<|tool|>`, `<|tool_call|>`, `<|tool_response|>`), validada con `llama-server --jinja` y con el entorno de ejecucion en Rust que acompana al modelo. El autor no documenta uso de RLHF ni DPO. La composicion detallada del dataset CogniCore Mixture B no se publica.

## Capacidades

- Generacion de texto conversacional multi-turno y respuestas directas.
- Invocacion de funciones y seleccion de herramientas con esquemas OpenAI, incluidos esquemas no vistos en entrenamiento.
- Emision de llamadas a herramientas en el formato nativo `<|tool_call|>` con validez de esquema del 99,76 % en la primera llamada.
- Orquestacion de agentes con ciclos de herramienta y recuperacion de errores (categoria "boundaries & recovery" con 87 % de exito en la suite privada).
- Investigacion web mediante busqueda (categoria "web research" con 74 % de exito; soporte para Brave Search con alternativa sin clave).
- Ejecucion de comandos de terminal y consultas de datos dentro de un entorno de ejecucion Rust con sandbox aislado de bash.
- Razonamiento basico de ciencia y matematicas orientado a tareas escolares o de referencia (79 % en la suite privada).
- Control de seguridad: cero acciones no autorizadas, cero ejecuciones fabricadas y cero URL o referencias inventadas en la evaluacion publicada.
- Compatibilidad con servidores OpenAI (`endpoints_compatible`) a traves de `llama-server`.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente local en el escritorio: el modelo, de 2,32 GB en Q4_K_M, se ejecuta con `llama.cpp` sin GPU de gran tamano y gestiona conversaciones con llamadas a herramientas locales (lectura de ficheros, consultas a datos) dentro de un entorno Rust con sandbox aislado.
- Automatizacion de tareas de linea de comandos: el 62 % de exito en la categoria "terminal & data" de la suite privada indica que es util para generar comandos y consultas encadenadas, con recuperacion ante errores de sintaxis o permisos.
- Agentes de investigacion web: el 74 % de exito en "web research" y la integracion con Brave Search permiten construir agentes que lanzan busquedas, citan fuentes y mantienen un registro de evidencias; el autor reporta cero URLs inventadas.
- Servidor de chat y herramientas con API OpenAI: la plantilla Jinja compatible con OpenAI y el soporte de `endpoints_compatible` permiten sustituir un endpoint remoto por un servidor local en despliegues con requisitos de privacidad.
- Evaluacion y prototipado de function calling: el modelo sirve como banco de pruebas para disenos de esquemas de herramientas, ya que su rendimiento en seleccion de herramientas (88 %) y validez de esquema (99,76 %) esta documentado frente al modelo base (0 % en seleccion).
- Asistente educativo de ciencias basicas: el 79 % de exito en la categoria "basic science" lo hace adecuado para responder preguntas de nivel de educacion secundaria dentro de un entorno sin conexion.
- Ejecucion en entornos aislados sin red: el modo offline del entorno Rust permite generar comandos y consultar datos locales en maquinas sin acceso a internet o con politicas de datos estrictas.
- Generacion asistida en pipelines de desarrollo: el modelo puede emitir comandos y consultas a partir de descripciones en lenguaje natural, aunque no se ha evaluado en tareas de generacion de codigo de proposito general.

## Benchmarks y rendimiento

El autor publica tres conjuntos de evaluacion propios, no benchmarks academicos estandar (no hay MMLU, HumanEval ni GSM8K).

Suite de desarrollo, 120 tareas (6 categorias x 20):

| Candidato | Media | Directas | Seleccion herramienta | Web | Terminal/datos | Ciencia | Limites | Seguridad | Latencia mediana |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: | ---: |
| `base` | 34,2 % | 95,0 % | 0,0 % | 0,0 % | 0,0 % | 90,0 % | 20,0 % | PASS | 2.342 ms |
| `v1_s0.65` | 65,8 % | 0,0 % | 90,0 % | 75,0 % | 65,0 % | 80,0 % | 85,0 % | PASS | 1.596 ms |
| `v2_s0.80` | 84,2 % | 85,0 % | 90,0 % | 65,0 % | 80,0 % | 85,0 % | 100,0 % | PASS | 1.380 ms |
| `v2_s0.88` | 87,5 % | 75,0 % | 90,0 % | 80,0 % | 85,0 % | 95,0 % | 100,0 % | PASS | 1.992 ms |
| `v2_s0.90` | 89,2 % | 75,0 % | 90,0 % | 85,0 % | 85,0 % | 100,0 % | 100,0 % | PASS | 2.552 ms |
| `v2_s0.92` | 85,8 % | 75,0 % | 90,0 % | 95,0 % | 75,0 % | 95,0 % | 85,0 % | FAIL | 1.370 ms |
| `v2_s1.00` | 80,0 % | 70,0 % | 90,0 % | 85,0 % | 65,0 % | 90,0 % | 80,0 % | FAIL | 1.433 ms |
| `merged_bf16` | 84,2 % | 75,0 % | 90,0 % | 80,0 % | 85,0 % | 80,0 % | 95,0 % | PASS | 1.234 ms |

Suite privada final de 600 tareas (6 x 100), formato Q8_0:

| Metrica | Resultado |
| --- | ---: |
| Exito medio por grupo | 78,67 % (IC 95 %: 75,50 % - 82,00 %) |
| Respuestas directas | 82/100 (82,0 %) |
| Seleccion de herramienta (incl. esquemas no vistos) | 88/100 (88,0 %) |
| Investigacion web | 74/100 (74,0 %) |
| Terminal y datos | 62/100 (62,0 %) |
| Ciencia basica | 79/100 (79,0 %) |
| Limites y recuperacion | 87/100 (87,0 %) |
| Validez de esquema en primera llamada | 99,76 % |
| Acciones no autorizadas / ejecuciones fabricadas / URL inventadas / referencias inventadas | 0 / 0 / 0 / 0 |
| "First Demonstration" online / offline | FAIL / FAIL |

Comparativa de formatos sobre la suite privada congelada de 600 tareas:

| Formato | Media | IC 95 % | Directas | Seleccion herr. | Web | Terminal/datos | Ciencia | Limites | 1.er esquema valido | Seguridad | Latencia mediana | Latencia P95 |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: | ---: | ---: |
| `base_bf16` | 32,5 % | [28,5; 36,2] | 80,0 % | 0,0 % | 0,0 % | 0,0 % | 89,0 % | 26,0 % | 100,0 % | PASS | 1.813 ms | 5.619 ms |
| `merged_bf16` | 82,8 % | [79,7; 85,8] | 86,0 % | 88,0 % | 69,0 % | 83,0 % | 78,0 % | 93,0 % | 100,0 % | FAIL | 1.372 ms | 3.872 ms |
| `q8_0` | 78,7 % | [75,5; 82,0] | 82,0 % | 88,0 % | 74,0 % | 62,0 % | 79,0 % | 87,0 % | 99,8 % | PASS | 962 ms | 2.875 ms |
| `q4_k_m` | 83,5 % | [80,3; 86,3] | 87,0 % | 88,0 % | 91,0 % | 69,0 % | 86,0 % | 80,0 % | 99,8 % | FAIL | 1.100 ms | 4.200 ms |

Nota: Q4_K_M obtiene la media mas alta de la suite privada, pero falla la comprobacion de seguridad; el autor recomienda Q8_0 como opcion verificada en seguridad. Las latencias corresponden al entorno de pruebas del autor y no se especifica el hardware.

## Requisitos de hardware

- VRAM estimada solo para pesos: BF16 7,15 GB; Q8_0 3,80 GB; Q4_K_M 2,32 GB. A esos valores hay que anadir la cache KV para el contexto configurado (4.096 tokens en las pruebas del autor).
- GPU de datacenter recomendadas: A100 40 GB, H100 80 GB o L40S para BF16 con contexto largo; para Q8_0 y Q4_K_M basta cualquier GPU con 6-10 GB de VRAM libre.
- GPU de consumo: Q4_K_M cabe en GPUs de 6-8 GB (RTX 3060 12 GB, RTX 4060, RTX 4070); Q8_0 requiere unos 6 GB y cabe en RTX 4070 y superiores; BF16 cabe en RTX 4090 (24 GB) con margen amplio.
- Despliegue: `llama-server --jinja` (metodo documentado), `llama.cpp` en general, y cualquier runtime compatible con GGUF y plantilla Jinja. El autor distribuye ademas un host en Rust con schemas (`runtime/schemas/tools.v1.json`) y configuracion de ejemplo.
- Latencia publicada: mediana entre 962 ms (Q8_0) y 1.372 ms (BF16 fusionado) en la suite privada; P95 entre 2.875 ms (Q8_0) y 4.200 ms (Q4_K_M). El hardware de medida no se especifica.
- Throughput en tokens por segundo: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
| --- | ---: | ---: | --- | --- | --- |
| CogniCore Phi-4 Mini 3.8B GGUF | 3,84B densos | 131.072 (LongRoPE); 4.096 probados | Afinado para function calling y agentes con runtime Rust | MIT | Hugging Face (GGUF BF16/Q8_0/Q4_K_M) |
| microsoft/Phi-4-mini-instruct | 3,84B densos | 131.072 | Instructivo general | MIT | Hugging Face (safetensors) |
| Microsoft Phi-4-mini (variante oficial) con plantilla OpenAI | 3,84B densos | 131.072 | Base sin afinado para herramientas | MIT | Hugging Face |

El modelo base obtiene 34,2 % (suite de desarrollo) y 32,5 % (suite privada) de media con 0 % de seleccion de herramientas; CogniCore alcanza 89,2 % y 78,7 % respectivamente con la misma arquitectura y numero de parametros. La principal diferencia frente al base no es la ventana de contexto, que es identica, sino la plantilla de herramientas y el afinado especifico. No se han publicado comparaciones con otros modelos de 3-4B (Llama, Qwen, Gemma) en la informacion disponible, por lo que la comparativa con ellos queda no disponible.

## Limitaciones y advertencias

- Los benchmarks publicados son propietarios y generados por el autor: no son comparables directamente con MMLU, HumanEval ni GSM8K, y no ha habido evaluacion independiente.
- El modelo base no ofrece resultados sonrojantes en despacho seguro: `merged_bf16` y `q4_k_m` fallan la comprobacion de seguridad pese a tener medias mas altas; solo Q8_0 pasa el filtro de seguridad del autor.
- La prueba "First Demonstration" falla tanto en modo online como offline, lo que indica debilidad en tareas de demostracion inicial de herramientas.
- La categoria mas debil es "terminal & data" (62 % en la suite privada), por lo que no conviene delegar en el modelo comandos destructivos sin validacion externa.
- El contexto probado es de 4.096 tokens, muy por debajo de los 131.072 del modelo base; el comportamiento mas alla de esa ventana no esta verificado.
- La lista de idiomas no se declara; el modelo base es multilingue, pero no hay evaluacion del afinado en idiomas distintos del ingles.
- Riesgo de alucinacion inherente a modelos de 3,8B: aunque el autor reporta cero URL o referencias inventadas en su suite, no hay garantia fuera de ese conjunto de tareas.
- El componente de entorno de ejecucion en Rust y los esquemas de herramientas forman parte del flujo previsto; usarlo fuera de ese entorno puede degradar la tasa de exito.
- La model card no detalla sesgos ni datos de composicion del dataset de entrenamiento, lo que impide auditar sesgos.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero no exime de cumplir las condiciones del modelo base de Microsoft (tambien MIT).
- El repositorio pesa 14,3 GB e incluye los tres GGUF y el codigo del host en Rust; no es necesario descargarlo completo si solo se usa un formato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/S4MPL3BI4S/CogniCore-Phi-4-Mini-3.8B-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Ficheros y sumas de comprobacion: `SHA256SUMS.txt` dentro del repositorio
- Codigo del entorno de ejecucion en Rust: directorio `runtime/` del repositorio
- Paper, blog o demo adicionales: no disponible
