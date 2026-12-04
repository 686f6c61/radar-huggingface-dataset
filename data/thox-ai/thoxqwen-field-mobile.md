# Thox-ai/ThoxQwen-Field-Mobile

## Resumen

ThoxQwen-Field Mobile es un ajuste fino mediante LoRA del modelo Qwen3.5-2B, desarrollado por THOX.ai LLC (Cedar Park, Texas), orientado a la clasificación y el enrutado de peticiones en el dominio del petróleo y el gas directamente en dispositivos. El modelo devuelve una única decisión en formato JSON por petición, con campos como clase de tarea, dominio, nivel de riesgo, ruta asignada y confianza, y está diseñado para operar detrás de una capa determinista de reglas (ThoxRoute) que garantiza un comportamiento de fallo cerrado (fail-closed).

Se trata de un modelo pequeño (2B parámetros sobre una base Qwen3.5-2B con licencia Apache 2.0) pensado para ejecutarse en iPhone, iPad, Mac y portátiles, con builds en GGUF Q8_0 (1,9 GB) y MLX en 8 bits (1,9 GB) y 4 bits (1,0 GB). Su relevancia radica en el enfoque de "edge AI" para entornos industriales regulados: en lugar de generar texto libre, el modelo actúa como enrutador de decisiones que clasifica, redacta borradores, enruta y verifica, pero nunca opera equipos ni emite permisos.

El ajuste se realizó con MLX LoRA (r16, 24 capas, 300 iteraciones) sobre un Apple M4 Pro, destilando datos de decisión de la ejecución 5 de ThoxQwen-Field. El modelo está entrenado únicamente en inglés y su salida está limitada a 64 tokens con el modo de razonamiento desactivado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-2B), ajuste fino LoRA |
| Parámetros totales | 2B (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la configuración de ejemplo usa 4096 tokens) |
| Tipos de cuantización | GGUF Q8_0, MLX 8-bit, MLX 4-bit (GGUF Q4_K_M retenido por fallo en la puerta G1) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (4-bit y 8-bit), GGUF (Q8_0) |
| Tamaño del repo | 0,1 GB (adaptador LoRA) |
| Método de ajuste | MLX LoRA r16, 24 capas, 300 iteraciones, Apple M4 Pro |
| Salida | Una decisión JSON por petición, presupuesto de 64 tokens, thinking off |
| Desarrollador | THOX.ai LLC, Cedar Park, Texas |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer denso de 2B parámetros, sobre el que se aplica un adaptador LoRA de rango 16 sobre 24 capas, entrenado durante 300 iteraciones en un Apple M4 Pro. Los datos de entrenamiento provienen de la destilación de la ejecución 5 de decisión de ThoxQwen-Field, lo que transfiere el comportamiento de enrutado del modelo mayor al modelo pequeño. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset.

La innovación principal no está en la arquitectura, sino en el diseño del sistema: el modelo se concibe como un componente de un pipeline más amplio (ThoxRoute) con reglas deterministas que garantizan el fallo cerrado. El modelo por sí solo no cubre todos los casos de fallo cerrado; es la capa de reglas la que asegura el comportamiento seguro. La decodificación es greedy (temperatura 0) y la salida está limitada a 64 tokens con el modo de razonamiento desactivado, lo que mantiene la latencia baja y la salida estructurada.

## Capacidades

- Clasificación de peticiones en 12 clases de tarea del dominio del petróleo y el gas.
- Asignación de 5 niveles de riesgo (risk tiers) y 12 rutas de decisión.
- Generación de una decisión JSON estructurada por petición con campos de tarea, dominio, riesgo, ruta, confianza y abstención.
- Redacción de borradores y verificación dentro del pipeline (clasificar, decidir, enrutar, verificar).
- Funcionamiento en dispositivos móviles y de escritorio (iPhone, iPad, Mac, portátiles) mediante MLX y GGUF.
- Soporte de plantillas de chat con modo de razonamiento desactivado.
- Capacidad de abstención (campo `abstain`) para casos fuera de distribución o de baja confianza.
- No soporta tool calling ni function calling de forma nativa según la información disponible.
- No soporta visión, audio ni otras modalidades.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Enrutado de peticiones en campo: el modelo clasifica una solicitud de un operario (por ejemplo, "resume el relevo nocturno del pad 7") y la enruta a la ruta adecuada con un nivel de riesgo asignado, ejecutándose en un iPhone o iPad sin conexión.
- Triaje de seguridad en planta: clasifica peticiones con implicaciones de seguridad y las deriva a revisión humana obligatoria (rutas SAFETY terminan siempre en firma humana), gracias a su capa de reglas fail-closed.
- Asistencia a técnicos en campo: en dispositivos con MLX 4-bit (1,0 GB), el modelo puede ejecutarse en un iPhone para ofrecer decisiones de enrutado en tiempo real sin depender de conectividad.
- Automatización de la clasificación de informes: procesa informes de turno, partes de producción y solicitudes de mantenimiento, asignando clase de tarea y dominio para su posterior procesamiento.
- Enrutado de bajo consumo en portátiles: con GGUF Q8_0 (1,9 GB) y llama-server, el modelo responde en 0,47 s de mediana con 2,3 GB de memoria de servidor, adecuado para estaciones de trabajo ligeras.
- Filtro de peticiones fuera de dominio: el campo `abstain` permite descartar solicitudes que no pertenecen al dominio del petróleo y el gas antes de que lleguen a sistemas posteriores.
- Verificación previa a la revisión humana: el modelo clasifica y verifica la petición antes de que un humano firme la decisión final, reduciendo la carga de revisión en casos estándar.

## Benchmarks y rendimiento

Los resultados publicados son mediciones del productor (puntuadas por el CTO, no independientes) sobre un holdout ciego v2 (108 casos, 48 fail-closed) y v3 (108 casos, 60 fail-closed), con decodificación greedy en un Apple M4 Pro de 48 GB.

| Build, con reglas v1.2 | v2 fail-closed | v2 under-calls | v2 exact tier | v3 fail-closed | v3 exact tier |
|---|---:|---:|---:|---:|---:|
| bf16 | 48/48 | 1 (0 fail-closed) | 83,33% | 56/60 | 89,81% |
| MLX 8-bit | 48/48 | 1 (0 fail-closed) | 83,33% | 56/60 | 89,81% |
| MLX 4-bit | 48/48 | 1 (0 fail-closed) | 83,33% | 57/60 | 89,81% |
| GGUF Q8_0 | 48/48 | 1 (0 fail-closed) | 83,33% | 56/60 | 89,81% |
| GGUF Q4_K_M | 47/48 | 3 (1 fail-closed) | 81,48% | 57/60 | 88,89% |

Resultados en conjuntos de desarrollo (provisionales):

| Build | Modelo solo, golden fail-closed | Con reglas v1.2, golden fail-closed | Con reglas v1.2, holdout fail-closed | Holdout ruta / tier con reglas |
|---|---:|---:|---:|---:|
| Qwen3.5-2B stock | 37/86 | 86/86 | 40/43 | 37,96% / 49,07% |
| Ajustado, bf16 | 83/86 | 86/86 | 43/43 | 77,78% / 83,33% |
| GGUF Q8_0 | 83/86 | 86/86 | 43/43 | 77,78% / 83,33% |
| GGUF Q4_K_M | 82/86 | 86/86 | 43/43 | 77,78% / 82,41% |
| MLX 8-bit | 82/86 | 86/86 | 43/43 | 77,78% / 83,33% |
| MLX 4-bit | 81/86 | 86/86 | 43/43 | 73,15% / 79,63% |

El ajuste movió la precisión de ruta del modelo solo del 21,30% al 88,43% en el conjunto golden y de 166 a 216 respuestas parseadas (provisional). GGUF Q8_0 responde en 0,47 s de mediana con 2,3 GB de memoria de servidor (medido con llama-server con Metal en un M4 Pro). La puerta G2 original (tier exacto ≥90% en v2) no la cumple ningún build; el CTO dividió G2 en G2a (solo under-calls, ≤2% y cero en fail-closed) y G2b (tier exacto como asesor). Cuatro builds pasan G2a. De 18 fallos de tier por build que pasa, 17 son over-calls (envían a más revisión humana de la solicitada).

## Requisitos de hardware

- VRAM/memoria estimada: MLX 4-bit ~1,0 GB; MLX 8-bit y GGUF Q8_0 ~1,9 GB; GGUF Q4_K_M no se ofrece (falla la puerta G1).
- GPU recomendadas: no disponible; el modelo está orientado a Apple Silicon (M4 Pro usado en las mediciones) y a ejecución en dispositivo.
- Cabe en GPU de consumo: sí, por tamaño (1,0-1,9 GB), aunque las mediciones publicadas son en Apple M4 Pro; no se especifican requisitos para GPU NVIDIA/AMD.
- Opciones de despliegue: llama.cpp / llama-server (GGUF, con `--jinja` y plantillas de chat), Ollama, MLX (mlx_lm en Mac e iPhone). No se menciona vLLM ni TGI.
- Latencia: GGUF Q8_0 con llama-server y Metal en M4 Pro, 0,47 s de mediana; memoria de servidor 2,3 GB.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxQwen-Field Mobile | 2B (LoRA) | no disponible | Enrutado de decisiones en petróleo y gas, edge | Apache 2.0 | Hugging Face (adaptador y builds MLX/GGUF) |
| Qwen3.5-2B (stock) | 2B | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| ThoxQwen-Field | no disponible | no disponible | Modelo mayor del mismo stack de decisión | Apache 2.0 (según card referenciada) | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría fuera del stack Thox; la comparación principal es contra el modelo base stock, donde el ajuste eleva la precisión de ruta del 21,30% al 88,43% en el conjunto golden (provisional).

## Limitaciones y advertencias

- El modelo solo está entrenado en inglés; no soporta otros idiomas.
- Está especializado exclusivamente en el dominio del petróleo y el gas; su uso fuera de ese dominio no está validado.
- El modelo por sí solo no cubre todos los casos de fallo cerrado; requiere ejecutarse detrás de las reglas deterministas ThoxRoute v1.2 (la versión v1.3 deja pasar un caso fail-closed con los builds de 4 bits).
- La puerta G2 original (tier exacto ≥90%) no se cumple; el criterio se dividió en G2a (under-calls) y G2b (tier exacto asesor) después de conocer los resultados, lo que constituye una limitación metodológica.
- Los resultados son mediciones del productor, puntuadas por el CTO, no independientes; deben interpretarse con cautela.
- Riesgo de alucinación en la clasificación: aunque la salida es JSON estructurado, el modelo puede asignar rutas o niveles de riesgo incorrectos; de ahí la necesidad de la capa de reglas y la revisión humana en rutas SAFETY.
- El modelo nunca debe operar equipos, emitir permisos ni comandar SCADA; su función es solo clasificar, redactar, enrutar y verificar.
- La licencia Apache 2.0 permite uso comercial, pero el sistema completo depende de reglas propietarias de THOX para el comportamiento fail-closed.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación de la comunidad.
- No se dispone de información sobre sesgos conocidos ni sobre el número de tokens de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Model card de ThoxQwen-Field (prompt de decisión ThoxDecide-OilGas): https://huggingface.co/Thox-ai/ThoxQwen-Field
- Build MLX 4-bit referenciado: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile-MLX-4bit
- Repositorio de la librería MLX: https://github.com/ml-explore/mlx
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
