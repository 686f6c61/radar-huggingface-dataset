# strangelab/pplx-decider-flash-v1.3-IQ4_XS-GGUF

## Resumen

`strangelab/pplx-decider-flash-v1.3-IQ4_XS-GGUF` es una cuantizacion en formato GGUF (IQ4_XS) del modelo `perplexity-ai/pplx-decider-flash-v1.3`, publicada por el usuario strangelab el 14 de diciembre de 2026. El modelo base pertenece a la familia de "decider models" de Perplexity: no es un generador de texto libre, sino un clasificador de intenciones y tomador de decisiones binarias o multiclase pensado para enrutar peticiones dentro de pipelines de agentes.

La relevancia de esta version cuantizada radica en su relacion tamano/precision: con 4.841.450.496 parametros en pesos completos, el archivo IQ4_XS ocupa 2.906.068.096 bytes (unos 2,7 GiB), frente a los 3.816.314.208 bytes de la variante Q4_K_M y los 5.157.833.856 bytes de la Q8_0. Segun los datos del autor, la cuantizacion IQ4_XS obtiene la misma tasa de acierto que Q4_K_M y Q8_0 en los conjuntos evaluados (298 de 320 en Banking77), lo que la convierte en la opcion mas eficiente en memoria de las tres.

El modelo esta orientado a tareas de clasificacion y enrutado en ingles, con soporte declarado para entrada multimodal (clasificacion de capturas de pantalla) y etiquetas de sistema tipo "systemone". Su licencia Apache 2.0 y su compatibilidad con llama.cpp lo hacen directamente desplegable en entornos locales y de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de decision y clasificacion de intenciones; la model card no detalla la arquitectura interna) |
| Parametros totales | 4.841.450.496 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (esta publicacion); el autor compara tambien Q4_K_M y Q8_0 del mismo modelo base |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La informacion publicada no describe la arquitectura interna del modelo base `perplexity-ai/pplx-decider-flash-v1.3`: la model card solo identifica el pipeline como `text-classification`, lo etiqueta como "decider", "decision-model", "systemone", "intent-classification" y "routing", y menciona capacidad multimodal para clasificacion de capturas de pantalla. No se detallan el numero de capas, el mecanismo de atencion ni si emplea tecnicas como decodificacion especulativa o atencion lineal.

Tampoco se especifican el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo unico documentado es el proceso de cuantizacion posterior: el autor genera variantes IQ4_XS, Q4_K_M y Q8_0 y las evalua con llama.cpp b13171 (y Verdict 0.17.0 para la Q8_0) en hardware Apple M4. Las metricas declaradas son de acuerdo entre cuantizaciones (320 de 320 coincidencias entre IQ4_XS y Q4_K_M, y 320 de 320 entre IQ4_XS y la Q8_0), lo que sugiere que la cuantizacion a 4 bits no degrada las decisiones del modelo original en los conjuntos probados.

## Capacidades

- Clasificacion de intenciones en ingles sobre conjuntos de dominio cerrado (evaluado en Banking77 con ocho intenciones de tarjeta y en CLINC150 con tareas y peticiones de calendario).
- Toma de decisiones multiclase con salida de confianza: los benchmarks reportan perdida de Brier multiclase, lo que indica que el modelo expone probabilidades por clase y no solo una etiqueta.
- Enrutado de peticiones entre modelos: los datos de "transfer tickets" y "task and calendar requests" muestran un patron de uso en dos etapas (un modelo pequeno "Kev" responde primero y el Decider interviene por debajo de un umbral de 0,80).
- Clasificacion multimodal declarada en las etiquetas, especificamente clasificacion de capturas de pantalla ("screenshot-classification").
- Clasificacion de sentimiento o puntuacion ordinal: evaluado en SST5 con error absoluto medio sobre 100 resenas y acierto binario sobre 80 resenas no neutras.
- Modo conversacional segun las etiquetas del Hub y compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- No se documenta generacion de texto libre, razonamiento de multiples pasos, tool calling ni capacidades de codigo o matematicas.

## Casos de uso

- Enrutado de peticiones en un asistente bancario: el modelo clasifica solicitudes de clientes entre un conjunto cerrado de intenciones (bloqueo de tarjeta, disputa de cargo, cambio de limite) y decide a que flujo o microservicio derivar cada mensaje. Los 298 aciertos sobre 320 en Banking77 con IQ4_XS respaldan esta aplicacion.
- Filtro previo antes de un modelo grande: combinado con un clasificador ligero, el Decider solo se invoca cuando la confianza del modelo pequeno cae por debajo de 0,80, reduciendo el coste computacional (en los datos del autor, el enrutado Kev+IQ4_XS procesa 320 peticiones en 121,32 s frente a 164,3 s en modo directo).
- Clasificacion de tickets de soporte: asignacion de categorias de transferencia o incidencia a partir del texto del ticket, con la opcion de dejar pasar peticiones dudosas (147 de 320 omitidas en el conjunto de transfer tickets).
- Analisis de sentimiento en resenas: puntuacion ordinal de opiniones de producto o servicio con un error medio absoluto de 0,568 sobre 100 resenas, util para paneles de reputacion o alertas tempranas.
- Clasificacion de capturas de pantalla en herramientas de automatizacion: segun las etiquetas del modelo, puede etiquetar imagenes de interfaz para decidir la siguiente accion en un flujo automatizado.
- Despliegue en local o en el borde: con 2,7 GiB de pesos IQ4_XS y llama.cpp, cabe en portatiles y mini-PC, lo que permite ejecutar el clasificador sin salida a la nube en entornos con requisitos de privacidad.
- Validacion de intenciones en asistentes de voz o chat: deteccion de la tarea del usuario (CLINC150, 237 aciertos sobre 240) como paso previo a la seleccion de una accion o herramienta.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card. Todos los valores figuran con `verified: false`, es decir, no verificados de forma independiente.

### Banking77 (ocho intenciones de tarjeta, 320 peticiones, M4, llama.cpp b13171 o Verdict 0.17.0 para Q8)

| Modelo / cuantizacion | Tamano (bytes) | Aciertos / 320 | Brier medio | Mediana (ms) |
|---|---|---|---|---|
| Decider IQ4_XS | 2.906.068.096 | 298 | 0,11922 | 522,16 |
| Decider Q4_K_M | 3.816.314.208 | 298 | 0,11876 | 547,09 |
| Verdict Decider Q8_0 | 5.157.833.856 | 298 | 0,11914 | 504,33 |
| Kev Q4_K_M (modelo pequeno) | 529.597.984 | 284 | 0,18138 | 93,08 |

Acuerdo entre cuantizaciones: IQ4_XS coincide con Q4_K_M en 320 de 320 casos y con Verdict Q8_0 en 320 de 320.

### SST5 (filas 41 a 60 por etiqueta, M4)

| Modelo / cuantizacion | Error absoluto medio (100 resenas) | Aciertos / 80 resenas no neutras |
|---|---|---|
| Decider IQ4_XS | 0,56835 | 77 |
| Decider Q4_K_M | 0,568 | 77 |
| Verdict Decider Q8_0 | 0,56897 | 77 |
| Kev Q4_K_M | 0,68691 | 71 |

### Banking77, transfer tickets (ocho categorias, 320 peticiones, llama.cpp b13171 en M4)

| Estrategia | Aciertos / 320 | Tiempo total (s) | P95 (ms) |
|---|---|---|---|
| IQ4_XS directo | 271 | 164,3 | 585,77 |
| Kev y luego IQ4_XS por debajo de 0,80 | 271 | 121,32 | 669,24 |
| Kev en solitario | 256 | 31,46 | 121,63 |
| fxoz Q4_K_M (referencia) | 272 | No disponible | No disponible |

Requisiciones omitidas por IQ4_XS: 147 de 320. Acuerdo entre evaluacion escalonada y directa: 320 de 320.

### CLINC150, tareas y peticiones de calendario (ocho categorias, 240 peticiones)

| Estrategia | Aciertos / 240 | Tiempo total (s) | P95 (ms) |
|---|---|---|---|
| IQ4_XS directo | 237 | 110,32 | 491,33 |
| Kev y luego IQ4_XS por debajo de 0,80 | 237 | 118,65 | 576,4 |
| Kev en solitario | 181 | 19,94 | No disponible |

Requisiciones omitidas por IQ4_XS: 24 de 240. Acuerdo entre evaluacion escalonada y directa: 240 de 240.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 2,7 GiB de pesos con IQ4_XS, mas el overhead de la ventana de contexto y del runtime de llama.cpp; se recomienda reservar entre 3,5 y 4,5 GiB en total.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede cargar el modelo completo en GPU; las GPU de datacenter (A100, H100, L40S) lo ejecutan con holgura y dejan espacio para batching.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta con 6 GB o mas. Tambien funciona en CPU y en Apple Silicon; los benchmarks del autor se obtuvieron en un Apple M4.
- Opciones de despliegue: llama.cpp (entorno de referencia de los benchmarks), servidor de llama.cpp, Ollama y cualquier runtime con soporte GGUF. El Hub marca el repositorio como `endpoints_compatible`.
- Latencia y throughput: en Apple M4, mediana de 522,16 ms por peticion en IQ4_XS (P95 de 585,77 ms en transfer tickets y 491,33 ms en CLINC150). El modelo pequeno Kev Q4_K_M alcanza medianas de 93,08 ms. No se han publicado mediciones en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pplx-decider-flash-v1.3 IQ4_XS (esta publicacion) | 4.841.450.496 | No disponible | 298/320 en Banking77; 237/240 en CLINC150 | Apache 2.0 | GGUF en Hugging Face |
| pplx-decider-flash-v1.3 Q4_K_M | 4.841.450.496 (mismo base) | No disponible | 298/320 en Banking77 | Apache 2.0 | GGUF, 3,82 GB |
| pplx-decider-flash-v1.3 Q8_0 (Verdict) | 4.841.450.496 (mismo base) | No disponible | 298/320 en Banking77 | Apache 2.0 | GGUF, 5,16 GB |
| Kev Q4_K_M (modelo pequeno de enrutado) | No disponible | No disponible | 284/320 en Banking77; 181/240 en CLINC150 | No disponible | GGUF, 0,53 GB |
| fxoz Q4_K_M | No disponible | No disponible | 272/320 en transfer tickets; 71/80 en SST5 | No disponible | GGUF |

No se dispone de datos de otros clasificadores de intenciones (por ejemplo, modelos encoder de tipo BERT o SetFit) en la informacion proporcionada, por lo que la comparativa se limita a las variantes y modelos auxiliares evaluados por el mismo autor.

## Limitaciones y advertencias

- Idiomas: el modelo declara unicamente ingles (`en`); no hay evidencia de soporte para castellano ni para otros idiomas.
- Sesgos: no se publica informacion sobre sesgos demograficos, linguisticos o de dominio. Al entrenarse o evaluarse sobre Banking77, CLINC150 y SST5, su comportamiento fuera de esos dominios cerrados no esta caracterizado.
- Alucinacion: al ser un clasificador de decision y no un generador, el riesgo de alucinacion de texto libre es bajo, pero si puede asignar una intencion incorrecta con alta confianza; el autor mitiga esto con umbrales de confianza (0,80) y omitiendo peticiones dudosas (147 de 320 en transfer tickets).
- Contexto: no se especifica la longitud de contexto soportada, lo que impide planificar peticiones largas sin pruebas previas.
- Licencia: Apache 2.0, permisiva para uso comercial, pero conviene revisar las condiciones del modelo base `perplexity-ai/pplx-decider-flash-v1.3` antes de redistribuir.
- Benchmarks no verificados: todos los resultados del model-index figuran con `verified: false` y se obtuvieron en un Apple M4 con llama.cpp b13171; el rendimiento en GPU y con lotes grandes no esta documentado.
- Multimodalidad: la etiqueta "screenshot-classification" aparece en los tags, pero no hay metricas ni instrucciones de uso que la respalden en la informacion disponible.
- Repositorio con 1.688 descargas y 1 like: la adopcion es limitada, por lo que hay poca evidencia comunitaria sobre fallos o comportamientos en produccion.
- El modelo base tiene 4,84 mil millones de parametros para una tarea de clasificacion; en despliegues con muchos dominios cerrados conviene comparar coste y latencia frente a clasificadores encoder mas ligeros.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/strangelab/pplx-decider-flash-v1.3-IQ4_XS-GGUF
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Conjunto de evaluacion Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Conjunto de evaluacion SST5: https://huggingface.co/datasets/SetFit/sst5
- Conjunto de evaluacion CLINC150: https://huggingface.co/datasets/clinc/clinc_oos
- llama.cpp (runtime requerido): https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs tecnicos ni demos adicionales en la informacion proporcionada.
