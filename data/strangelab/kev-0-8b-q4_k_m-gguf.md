# strangelab/Kev-0.8B-Q4_K_M-GGUF

## Resumen

Kev-0.8B-Q4_K_M-GGUF es una cuantizacion en formato GGUF (Q4_K_M) del modelo base jaredpalmer/kev-0.8b, publicada por el usuario strangelab. No es un modelo generativo conversacional al uso: se trata de un "decision model" disenado para clasificacion de intenciones y enrutamiento (routing) de peticiones en ingles, que devuelve opciones estructuradas, probabilidades y puntuaciones a traves de un endpoint especifico (`/v1/systemone`) en lugar de generar texto libre. El modelo base cuenta con 752.917.824 parametros (aproximadamente 0,8 mil millones) y este archivo cuantizado ocupa 529.597.984 bytes (unos 530 MB).

Su relevancia practica reside en el compromiso entre tamano y calidad: con 530 MB, el autor reporta 220 aciertos de 240 en un subconjunto de CLINC150 de ocho intenciones de viaje y reserva, igualando a una variante Q6_K de 620 MB y superando ligeramente a la Q8_0 de 812 MB (219 aciertos), con una perdida de Brier algo peor (0,1575 frente a 0,1525). Esto lo posiciona como una alternativa ligera para clasificacion local en CPU o GPU de gama baja, siempre que el caso de uso sea enrutamiento o etiquetado con una lista fija de opciones proporcionada por el usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 0,8B; el archivo es una cuantizacion GGUF para llama.cpp) |
| Parametros totales | 752.917.824 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (este archivo); el autor compara con Q6_K y Q8_0 de otros repositorios |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo que incluye la cabeza de decision) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base jaredpalmer/kev-0.8b ni su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se indica es que el archivo GGUF incorpora la "decision head" en el mismo fichero, lo que sugiere que el modelo base fue ajustado especificamente para tareas de decision y clasificacion estructurada, no para generacion de texto abierto.

El autor describe el modelo como un "decision model" bajo el paraguas de "System One", con etiquetas de intent-classification y routing. El mecanismo de salida no es texto generativo: el modelo devuelve elecciones estructuradas, probabilidades y puntuaciones a traves de `/v1/systemone`. No se han publicado detalles sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal u otras.

## Capacidades

- Clasificacion de intenciones en ingles sobre una lista fija de opciones proporcionada por el usuario.
- Enrutamiento de tickets de soporte hacia equipos o categorias predefinidas.
- Devolucion de opciones estructuradas, probabilidades y puntuaciones (no texto libre).
- Clasificacion de topicos en comentarios y resenas (el autor evalua asignacion de topicos en resenas de restaurantes de SemEval 2014).
- Clasificacion de sentimiento binario (positivo/negativo) y puntuacion ordinal sobre SST5.
- No soporta peticiones de chat generativas: el autor indica explicitamente que "no puede responder peticiones de chat".
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y una lista fija de equipos o categorias, y devuelve la opcion mas probable junto con su probabilidad. Es adecuado porque el autor lo disena explicitamente para routing y porque el archivo de 530 MB puede ejecutarse en local con llama.cpp sin GPU dedicada.
- Clasificacion de intenciones en asistentes de viaje y reservas: con 220 aciertos de 240 en ocho intenciones de viaje de CLINC150, es util para pre-clasificar peticiones antes de derivarlas a un flujo conversacional mayor.
- Analisis de encuestas y feedback de clientes: el autor evalua la asignacion de topicos en resenas de restaurantes (comida, servicio, precio, ambiente) con un tiempo mediano de 0,20 s por frase en un Apple M4, lo que permite procesar volumenes moderados en local.
- Etiquetado de sentimiento en resenas: sobre SST5 el modelo obtiene 140 aciertos de 160 etiquetas binarias con Q4_K_M, adecuado para tareas de triaje rapido donde no se requiere una puntuacion fina de sentimiento.
- Filtrado previo en pipelines de atencion al cliente: al devolver probabilidades, permite aplicar umbrales configurables para decidir cuando escalar a un modelo mayor o a un humano; el autor recomienda calibrar los umbrales con ejemplos propios antes de automatizar.
- Clasificacion local en entornos con recursos limitados: al ocupar 530 MB y ejecutarse con llama.cpp (probado con la build b13171), es viable en portatiles y equipos sin GPU dedicada para tareas de etiquetado por lotes.
- Enrutamiento de consultas en sistemas RAG o de busqueda: puede usarse para decidir a que indice o coleccion dirigir una consulta antes de recuperar documentos, siempre que las categorias sean fijas y en ingles.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en la model card:

| Prueba | Metrica | Kev Q4_K_M | Artemis Q6_K | Kev Q8_0 |
|---|---|---:|---:|---:|
| CLINC150, 8 intenciones de viaje (240 peticiones) | Aciertos | 220 | 220 | 219 |
| CLINC150, 8 intenciones de viaje | Perdida de Brier multiclase | 0,15749 | 0,15255 | 0,15285 |
| SST5, 40 por clase (160 etiquetas binarias) | Aciertos binarios | 140 | 140 | 141 |
| SST5, 40 por clase (200 puntuaciones) | Error absoluto medio | 0,71524 | 0,70408 | 0,70649 |
| SemEval 2014 restaurantes (160 frases) | Conjuntos de topicos exactos | 99 | no disponible | no disponible |
| SemEval 2014 restaurantes (125 con topico nombrado) | Comentarios enviados a "Other" | 16 | no disponible | no disponible |
| SemEval 2014 restaurantes (35 sin topico nombrado) | Asignaciones falsas | 17 | no disponible | no disponible |
| SemEval 2014 restaurantes (36 con varios topicos) | Conjuntos correctos | 16 | no disponible | no disponible |
| SemEval 2014 restaurantes | Tiempo mediano por frase (Apple M4) | 0,1979 s | no disponible | no disponible |

Ademas, el autor reporta que Q4_K_M y Q8_0 coincidieron en 232 de 240 peticiones de CLINC150. En la comparativa de asignacion de topicos en resenas de restaurantes, el autor incluye dos modelos mayores: Decider Flash IQ4_XS (2,91 GB) con 122 conjuntos exactos de 160 y 1,37 s por frase, y Clef Flash Q4_K_M (6,73 GB) con 113 conjuntos exactos y 2,20 s por frase.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 529.597.984 bytes (unos 530 MB); el autor advierte que el tamano del fichero excluye la memoria del runtime, por lo que el consumo real sera algo mayor (no se proporciona cifra exacta).
- GPU recomendadas: no disponible. El autor reporta tiempos de ejecucion en un Apple M4 (0,20 s medianos por frase en la tarea de topicos), lo que indica que funciona en hardware consumer.
- Cabe en GPU consumer: si, por tamano (530 MB) es apto para GPUs consumer de gama baja y media; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (el autor indica que las pruebas se hicieron con llama.cpp b13171); el endpoint `/v1/systemone` sugiere compatibilidad con servidores tipo llama.cpp server. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: 0,1979 s medianos por frase en Apple M4 para asignacion de topicos en resenas de restaurantes. No se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Tamano | Aciertos CLINC150 (240) | Brier | Error SST5 | Aciertos binarios SST5 (160) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| Kev Q4_K_M (este) | 529,6 MB | 220 | 0,1575 | 0,715 | 140 | Apache 2.0 | Hugging Face (strangelab) |
| Artemis Q6_K | 619,8 MB | 220 | 0,1525 | 0,704 | 140 | no disponible | Hugging Face (turintech) |
| Kev Q8_0 | 812,4 MB | 219 | 0,1528 | 0,706 | 141 | no disponible | Hugging Face (ggml-org) |
| Decider Flash IQ4_XS | 2,91 GB | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face (strangelab) |
| Clef Flash Q4_K_M | 6,73 GB | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face (ggml-org) |

En la tarea de asignacion de topicos en resenas de restaurantes, Decider Flash IQ4_XS obtiene 122 conjuntos exactos de 160 frente a 99 de Kev Q4_K_M, y Clef Flash Q4_K_M obtiene 113; ambos son varias veces mayores en tamano y mas lentos (1,37 s y 2,20 s por frase frente a 0,20 s).

## Limitaciones y advertencias

- No es un modelo de chat: el autor indica explicitamente que no puede responder peticiones de chat generativas; solo devuelve elecciones estructuradas, probabilidades y puntuaciones.
- Solo ingles: el campo de idioma es `en`; no se documenta soporte multilingue.
- Requiere que el usuario proporcione la lista de opciones: no genera categorias por si mismo.
- Calibracion de umbrales necesaria: el autor recomienda verificar los umbrales con ejemplos propios antes de automatizar decisiones, dado que las probabilidades pueden no estar bien calibradas para dominios distintos a los evaluados.
- Riesgo de asignaciones erroneas en topicos: en SemEval 2014 restaurantes, 17 de 35 comentarios sin topico nombrado recibieron una asignacion falsa y 16 de 125 con topico nombrado fueron enviados a "Other"; para comentarios con varios topicos solo acerto 16 de 36 conjuntos completos.
- Diferencia entre cuantizaciones: Q4_K_M y Q8_0 discreparon en 8 de 240 peticiones de CLINC150; la perdida de Brier de Q4_K_M es ligeramente peor que la de Q6_K y Q8_0.
- Solapamiento de entrenamiento desconocido: el autor senala que el solapamiento entre entrenamiento y el conjunto de prueba de SemEval 2014 es desconocido.
- Licencia Apache 2.0 permite uso comercial, pero no se proporcionan garantias sobre el rendimiento en dominios fuera de los evaluados.
- El tamano del fichero excluye la memoria del runtime: el consumo real de RAM/VRAM sera mayor que 530 MB.
- No se documentan sesgos conocidos ni longitud de contexto; ambos datos son no disponibles.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/strangelab/Kev-0.8B-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/jaredpalmer/kev-0.8b
- Artemis Q6: https://huggingface.co/turintech/Kev-0.8B-Artemis-GGUF
- Kev Q8: https://huggingface.co/ggml-org/Kev-0.8B-GGUF
- Decider Flash IQ4_XS: https://huggingface.co/strangelab/pplx-decider-flash-v1.3-IQ4_XS-GGUF
- Clef Flash Q4_K_M: https://huggingface.co/ggml-org/Clef-Flash-GGUF
- Dataset CLINC150: https://huggingface.co/datasets/clinc/clinc_oos
- Dataset SST5: https://huggingface.co/datasets/SetFit/sst5
- Dataset SemEval 2014 Task 4: https://huggingface.co/datasets/alexcadillon/SemEval2014Task4
- Jigsaw Sensemaking Tools (tarea de categorizacion): https://github.com/Jigsaw-Code/sensemaking-tools/blob/71c0bcb3e4c8e703261b61551da1e8807330c1ea/src/tasks/categorization.py#L2134-L2157
- Jigsaw Sensemaking Tools (ajustes System One): https://github.com/Jigsaw-Code/sensemaking-tools/blob/71c0bcb3e4c8e703261b61551da1e8807330c1ea/README.md#L142-L162
