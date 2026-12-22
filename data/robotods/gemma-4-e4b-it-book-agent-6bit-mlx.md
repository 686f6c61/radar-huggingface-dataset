# RobotoDS/gemma-4-E4B-it-book-agent-6bit-mlx

## Resumen

`RobotoDS/gemma-4-E4B-it-book-agent-6bit-mlx` es un ajuste fino del modelo `google/gemma-4-E4B-it` de Google, publicado por el usuario RobotoDS y distribuido en formato MLX cuantizado a 6 bits. Su proposito es especializar al modelo base en tareas de agente de busqueda y analisis sobre libros tecnicos en PDF, con enfasis en tool calling nativo (`gemma4Native`) y razonamiento multi-salto (multi-hop) dentro de aplicaciones como PDFAssistan o Eureka Buddy sobre Apple Silicon.

El ajuste se realizo mediante autodestilacion on-policy verificada de modo Think-ON a Think-OFF, con LoRA de rango 8 sobre las 24 capas superiores (10,66 millones de parametros, un 0,14 % del total), seguida de fusion a BF16 y cuantizacion MLX de 6 bits con grupo de 64. El resultado es un modelo que mantiene la precision del modo con razonamiento activado pero con una latencia aproximadamente cuatro veces menor.

Su relevancia radica en que demuestra que un ajuste muy pequeno y dirigido puede corregir comportamientos concretos del modelo base (activacion de busqueda en espanol sobre libros en ingles, persistencia en busquedas de segundo salto, precision del esquema de 10 herramientas) sin sacrificar la fidelidad de los embeddings por capa de Gemma 4. El repositorio ocupa 6,1 GB y esta orientado exclusivamente a inferencia local en hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, con Per-Layer Embeddings); no se detalla la configuracion interna exacta |
| Parametros totales | No disponible (el modelo base es `gemma-4-E4B-it`; el adaptador LoRA tiene 10,66 M de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits MLX (`q-bits=6`, `q-group-size=64`) |
| Idiomas soportados | Bilingue espanol-ingles (segun la model card) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | MLX safetensors (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y se ajusta mediante LoRA de rango 8 aplicado a las 24 capas superiores, con un total de 10,66 millones de parametros entrenables (0,14 % del modelo). El procedimiento descrito es una autodestilacion on-policy verificada de modo Think-ON a Think-OFF, con tasa de aprendizaje coseno de 1,5e-5 y sin plantillas de prosa sintetica. Tras el ajuste, el adaptador se fusiona en BF16 y se cuantiza a 6 bits en MLX, preservando la fidelidad de los Per-Layer Embeddings de Gemma 4.

Los objetivos concretos del ajuste son tres: corregir la tendencia del modelo base en modo Think-OFF a omitir la busqueda (`book`) en preguntas en espanol sobre libros en ingles (de 6/8 a 8/8); forzar la persistencia multi-salto disparando busquedas de segundo salto (`search_graph`, `read_pages(from, to)`) cuando los resultados del primer turno son parciales; y desambiguar el uso de `note` frente a `annotate`, priorizando `op` en las busquedas de seguimiento. No se mencionan datos sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Tool calling nativo mediante el esquema `gemma4Native` de Gemma 4, con precision del 100 % en llamadas validas sobre 10 herramientas estructuradas y 0,0 % de prosa conversacional antes de la etiqueta de llamada a herramienta.
- Razonamiento multi-salto (multi-hop) sobre documentos: encadena busquedas y lecturas de paginas cuando los resultados iniciales son parciales.
- Busqueda en libro completo (whole-book search) con activacion bilingue espanol-ingles.
- Modo Think-OFF por defecto, con latencia reducida frente al modo Think-ON del modelo base.
- Abstencion controlada cuando no hay informacion suficiente (suite de evaluacion B: Multi-Hop & Abstain).
- Precision sin herramienta (No-Tool On-Page Precision) para respuestas directas sobre la pagina actual.
- Capacidad de generacion de texto general heredada del modelo base Gemma 4 E4B-it.
- No se documentan capacidades de vision, audio ni otros modos.

## Casos de uso

- Asistente de investigacion sobre libros tecnicos en PDF: el modelo decide cuando lanzar una busqueda en el libro completo y cuando responder directamente sobre la pagina visible, gracias a la suite No-Tool On-Page Precision (6/6 en la evaluacion).
- Busqueda bilingue en corpus en ingles con consultas en espanol: el ajuste corrige la omision de busqueda del modelo base en este escenario (8/8 frente a 6/8), lo que lo hace adecuado para usuarios hispanohablantes consultando documentacion tecnica en ingles.
- Investigacion multi-salto en documentacion: cuando una primera busqueda devuelve resultados parciales, el modelo dispara automaticamente una segunda busqueda (`search_graph`) o una lectura de rango de paginas (`read_pages(from, to)`), lo que permite responder preguntas que requieren cruzar varias secciones.
- Integracion en aplicaciones nativas de Apple Silicon: el modelo se distribuye como preset MLX para MLX Swift (PDFAssistan), con aproximadamente 6,1 GB de RAM activa y una carga en frio de unos 1,2 s en Apple Silicon.
- Automatizacion de anotaciones y notas sobre documentos: la desambiguacion entre `note` y `annotate` permite generar anotaciones estructuradas con el esquema correcto en pipelines de lectura asistida.
- Agente de RAG local con baja latencia: al operar en modo Think-OFF con una latencia media de unos 2,5 s en M4 Max (frente a 10,45 s del base con Think-ON), es adecuado para interacciones conversacionales en tiempo real sobre corpus privados sin salida a la nube.
- Evaluacion de esquemas de herramientas en produccion: la tasa de 100 % de llamadas validas y 0,0 % de prosa previa a la herramienta lo hace util como componente de agentes que requieren salida estrictamente estructurada.

## Benchmarks y rendimiento

Evaluacion retenida de 32 casos sobre un libro tecnico no visto, dividida en cuatro suites: A (busqueda en libro completo, EN+ES), B (multi-hop y abstencion), C (las 10 acciones estructuradas) y D (precision sin herramienta).

| Modelo / modo | Global | A: busqueda (EN+ES) | B: multi-hop y abstencion | C: 10 acciones | D: sin herramienta | Esquema valido | Prosa previa a herramienta | Latencia media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base `gemma-4-E4B-it` (`.xml` + Think ON) | 29/32 (90,6 %) | 8/8 | 7/8 | 9/10 | 5/6 | 100 % | 0,0 % | 10,45 s |
| Base `gemma-4-E4B-it` (`gemma4Native` + Think OFF) | 26/32 (81,3 %) | 6/8 | 5/8 | 9/10 | 6/6 | 100 % | 17,4 % | 3,86 s |
| `RobotoDS/gemma-4-E4B-it-book-agent-6bit-mlx` (Think OFF) | 31/32 (96,9 %) | 8/8 | 7/8 | 10/10 | 6/6 | 100 % | 0,0 % | ~2,5 s |

Los datos proceden de la model card del autor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM activa estimada: aproximadamente 6,1 GB segun la model card, con una carga en frio de unos 1,2 s en Apple Silicon.
- Hardware objetivo: Apple Silicon (Mac, iPad, iPhone) mediante MLX y MLX Swift. No se documenta soporte para GPU NVIDIA, AMD ni otros aceleradores.
- Cabe en equipos consumer Apple Silicon con al menos 8 GB de memoria unificada; el tamano del repositorio (6,1 GB) condiciona el espacio en disco.
- Opciones de despliegue: MLX (Python) y MLX Swift como `MLXModelPreset` en PDFAssistan. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 2,5 s de media en M4 Max en modo Think-OFF, frente a 10,45 s del base con Think-ON y 3,86 s del base con Think-OFF.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la eval. del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `RobotoDS/gemma-4-E4B-it-book-agent-6bit-mlx` | No disponible (base E4B; LoRA de 10,66 M) | No disponible | 31/32 (96,9 %), ~2,5 s | Gemma Terms of Use | Hugging Face, formato MLX 6 bits |
| `google/gemma-4-E4B-it` (Think ON, `.xml`) | Familia E4B | No disponible | 29/32 (90,6 %), 10,45 s | Gemma Terms of Use | Hugging Face, BF16 |
| `google/gemma-4-E4B-it` (Think OFF, `gemma4Native`) | Familia E4B | No disponible | 26/32 (81,3 %), 3,86 s | Gemma Terms of Use | Hugging Face, BF16 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste esta especializado en un dominio concreto (agente de busqueda sobre libros en PDF con 10 herramientas `gemma4Native`); su comportamiento fuera de ese esquema no esta evaluado y puede degradarse respecto al modelo base.
- La evaluacion se limita a 32 casos sobre un unico libro tecnico retenido; el tamano de muestra es reducido y no garantiza generalizacion a otros corpus o dominios.
- El modelo esta disenado para modo Think-OFF; no se documenta el comportamiento con razonamiento activado tras el ajuste.
- La cuantizacion a 6 bits puede introducir perdida de precision frente al BF16 original, aunque el autor afirma preservar la fidelidad de los Per-Layer Embeddings; no se aportan mediciones de perplexity ni de degradacion.
- El soporte de idiomas se declara bilingue espanol-ingles; no hay evaluacion de otros idiomas.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos antes de un despliegue en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.
- Al ser un formato MLX, no es portable a entornos con GPU NVIDIA o AMD sin reconversion.
- Riesgo de alucinacion: no se aportan metricas especificas de fidelidad factual fuera de la suite de abstencion (7/8).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RobotoDS/gemma-4-E4B-it-book-agent-6bit-mlx
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
