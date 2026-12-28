# strangelab/Kev-0.8B-Q4_K_M-GGUF

## Resumen

Kev-0.8B-Q4_K_M-GGUF es una cuantización en formato GGUF del modelo base `jaredpalmer/kev-0.8b`, publicada por el usuario `strangelab` para su ejecución local con llama.cpp. No es un modelo generativo conversacional: la model card lo describe explícitamente como un "decision model" orientado a clasificación de intenciones y enrutamiento (routing), que devuelve opciones estructuradas, probabilidades y puntuaciones a través del endpoint `/v1/systemone`. La arquitectura del modelo base no se detalla en la información disponible; los metadatos del Hub indican 752.917.824 parámetros de pesos completos, correspondientes a un modelo de aproximadamente 0,8B, cuantizado a Q4_K_M con un tamaño de archivo de 529.597.984 bytes (unos 529,6 MB).

El modelo está pensado para una tarea muy concreta: clasificar texto en inglés contra una lista fija de etiquetas que proporciona el usuario, por ejemplo intenciones de viaje o asignación de tickets de soporte a equipos. Su relevancia actual radica en que ofrece una alternativa de muy baja huella (530 MB) con un tiempo mediano de 0,20 s por frase en un Apple M4, compitiendo en esa franja con modelos locales más grandes como Decider Flash y Clef Flash. La licencia es Apache 2.0 y el único idioma declarado es el inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `jaredpalmer/kev-0.8b`; cuantización GGUF para llama.cpp) |
| Parámetros totales | 752.917.824 (metadatos del Hub) |
| Parámetros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (esta publicación); comparativas con Q6_K (Artemis) y Q8_0 en la model card |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, probabilidades a través de `/v1/systemone`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base `jaredpalmer/kev-0.8b`, ni el número de tokens de entrenamiento, la composición del dataset o si se emplearon técnicas como RLHF o DPO. Lo que sí se especifica es que la publicación es una cuantización Q4_K_M del modelo base, con un archivo único de 529.597.984 bytes que incluye la "decision head" (cabeza de decisión), y que los resultados se obtuvieron con llama.cpp b13171.

La model card indica que el modelo no responde a peticiones de chat: devuelve elecciones estructuradas, probabilidades y puntuaciones, siempre que el usuario suministre la lista de opciones. Cualquier detalle adicional sobre attention, ventana de contexto o datos de entrenamiento no está disponible.

## Capacidades

- Clasificación de texto en inglés contra una lista fija de etiquetas proporcionada por el usuario (intent classification, routing).
- Enrutamiento de tickets de soporte a un conjunto predefinido de equipos o categorías.
- Clasificación de temas en feedback de cliente, incluyendo comentarios con varias etiquetas (multi-topic).
- Devuelve opciones estructuradas, probabilidades y puntuaciones a través de `/v1/systemone`.
- Ejecución local en llama.cpp, con integración compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- No responde a peticiones de chat conversacionales.
- No consta soporte de tool calling, agentes, visión, audio ni modo de razonamiento.
- Multilingüe: no; solo inglés.

## Casos de uso

- Enrutamiento de tickets de soporte: se construye una lista fija de equipos (facturación, infraestructura, atención al cliente, etc.) y se llama al modelo para que devuelva las probabilidades por etiqueta; el sistema aplica un umbral y asigna el ticket. Apropiado por su latencia baja y su tamaño reducido.
- Clasificación de intenciones en un asistente de viajes: la model card lo evalúa sobre ocho intenciones de CLINC150 (travel y reservation); se puede integrar para seleccionar una de esas rutas antes de invocar herramientas concretas.
- Análisis de reseñas por tema: replicando el flujo de Jigsaw Sensemaking Tools, se clasifica cada frase de reseñas de restaurantes en food, service, price y ambience, con la opción "Other" para comentarios sin tema nombrado.
- Enrutamiento en pipelines de soporte con procesamiento por lotes: el tiempo mediano de 0,20 s por frase en Apple M4 permite procesar decenas de miles de tickets al día en portátiles o servidores modestos.
- Triage previo en un sistema de agentes: se usa como "guarda" de entrada para decidir a qué subagente o modelo mayor se envía cada solicitud, reduciendo el coste de los modelos principales.
- Clasificación en el borde (edge) o entornos con restricciones de disco y memoria: 530 MB de archivo permiten desplegarlo en contenedores pequeños o portátiles sin GPU.
- Categorización de encuestas abiertas con un conjunto fijo de categorías y asignación de "Other" a respuestas fuera de la taxonomía.

## Benchmarks y rendimiento

Los resultados proceden del `model-index` declarado en la model card (datos no verificados por el Hub).

Clasificación de intenciones de viaje y reservas (CLINC150 test, 8 intenciones, 240 peticiones, llama.cpp b13171):

| Modelo | Tamaño | Correctas / 240 | Brier loss (media multiclase) | MAE en scores de reseñas (200) | Binarias correctas / 160 |
|---|---:|---:|---:|---:|---:|
| Kev Q4_K_M | 529,6 MB | 220 | 0,15749 | 0,71524 | 140 |
| Artemis Q6_K | 619,8 MB | 220 | 0,15255 | 0,70408 | 140 |
| Kev Q8_0 | 812,4 MB | 219 | 0,15285 | 0,70649 | 141 |

Además, Q4_K_M y Q8_0 coinciden en 232 de las 240 peticiones.

Clasificación de temas en reseñas de restaurantes (SemEval 2014 Task 4, 160 frases, asignación Jigsaw a 0,5, Apple M4):

| Modelo | Exactas / 160 | Comentarios que van a Other (de 125 con tema) | Asignaciones falsas (de 35 sin tema) | Sets correctos multi-tema / 36 | Mediana por frase |
|---|---:|---:|---:|---:|---:|
| Kev Q4_K_M | 99 | 16 | 17 | 16 | 0,20 s |
| Decider Flash IQ4_XS | 122 | 6 | 18 | 31 | 1,37 s |
| Clef Flash Q4_K_M | 113 | 4 | 25 | no disponible | 2,20 s |

## Requisitos de hardware

- El archivo Q4_K_M ocupa 529.597.984 bytes (unos 530 MB); la model card indica que el tamaño de archivo excluye la memoria del runtime.
- Con cuantización Q4_K_M, un modelo de 0,8B requiere del orden de 1 GB de RAM/VRAM para inferencia (estimación genérica; la información disponible no da una cifra exacta).
- Cabe en CPU y en GPUs de gama de entrada; la medición de latencia publicada se hizo en Apple M4 (sin GPU).
- El autor reporta 0,20 s de mediana por frase en Apple M4 para clasificación de temas; el throughput exacto no se detalla.
- Opciones de despliegue: llama.cpp (versión probada b13171) y servidor compatibles con el endpoint `/v1/systemone`; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Recomendación de GPU concreta: no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento (exactas / 160 en temas de restaurantes) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Kev Q4_K_M (este) | 529,6 MB | No disponible | 99 | Apache 2.0 | Hugging Face (strangelab/Kev-0.8B-Q4_K_M-GGUF) |
| Artemis Q6_K (base 0,8B) | 619,8 MB | No disponible | No disponible en tarea de temas; 220/240 rutas y Brier 0,15255 | No disponible | huggingface.co/turintech/Kev-0.8B-Artemis-GGUF |
| Decider Flash IQ4_XS | 2,91 GB | No disponible | 122; 1,37 s por frase | No disponible | huggingface.co/strangelab/pplx-decider-flash-v1.3-IQ4_XS-GGUF |
| Clef Flash Q4_K_M | 6,73 GB | No disponible | 113; 2,20 s por frase | No disponible | huggingface.co/ggml-org/Clef-Flash-GGUF |
| Kev Q8_0 | 812,4 MB | No disponible | No disponible en tarea de temas; 219/240 rutas y Brier 0,15285 | Apache 2.0 (heredada) | huggingface.co/ggml-org/Kev-0.8B-GGUF |

## Limitaciones y advertencias

- No es un modelo de chat: no responde a peticiones conversacionales; requiere que el usuario proporcione la lista de opciones.
- Idiomas: únicamente inglés; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no es aplicable como en un generador, pero el modelo puede asignar etiquetas incorrectas; en la evaluación de temas produjo 17 asignaciones falsas de 35 comentarios sin tema y envió a Other 16 de 125 comentarios con tema.
- Calibración: los scores de probabilidad de Q4_K_M son ligeramente peores que los de Q6_K y Q8_0 (Brier 0,15749 frente a 0,15255 y 0,15285); el autor recomienda usar Artemis Q6 atau Kev Q8 si se priorizan las probabilidades.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene revisar la licencia del modelo base `jaredpalmer/kev-0.8b`, no detallada en la información disponible.
- Caveat de producción: el autor recomienda calibrar los umbrales con ejemplos propios antes de automatizar decisiones, y advierte de que el solapamiento de entrenamiento en SemEval 2014 es desconocido.
- Evaluación declarada por el autor y no verificada por el Hub (`verified: false` en todas las métricas).

## Enlaces

- [strangelab/Kev-0.8B-Q4_K_M-GGUF](https://huggingface.co/strangelab/Kev-0.8B-Q4_K_M-GGUF)
- [jaredpalmer/kev-0.8b (modelo base)](https://huggingface.co/jaredpalmer/kev-0.8b)
- [turintech/Kev-0.8B-Artemis-GGUF](https://huggingface.co/turintech/Kev-0.8B-Artemis-GGUF)
- [ggml-org/Kev-0.8B-GGUF](https://huggingface.co/ggml-org/Kev-0.8B-GGUF)
- [strangelab/pplx-decider-flash-v1.3-IQ4_XS-GGUF](https://huggingface.co/strangelab/pplx-decider-flash-v1.3-IQ4_XS-GGUF)
- [ggml-org/Clef-Flash-GGUF](https://huggingface.co/ggml-org/Clef-Flash-GGUF)
- [Jigsaw Sensemaking Tools — README](https://github.com/Jigsaw-Code/sensemaking-tools/blob/71c0bcb3e4c8e703261b61551da1e8807330c1ea/README.md#L142-L162)
- [Jigsaw Sensemaking Tools — categorization.py](https://github.com/Jigsaw-Code/sensemaking-tools/blob/71c0bcb3e4c8e703261b61551da1e8807330c1ea/src/tasks/categorization.py#L2134-L2157)
- [Dataset SemEval 2014 Task 4 (restaurantes)](https://huggingface.co/datasets/alexcadillon/SemEval2014Task4/blob/3fd43769112ef6517c263e303fbb7dc3002c35df/ABSA_Gold_TestData/Restaurants_Test_Gold.xml)
- [CLINC150 (clinc/clinc_oos)](https://huggingface.co/datasets/clinc/clinc_oos)
- [SetFit/sst5](https://huggingface.co/datasets/SetFit/sst5)
