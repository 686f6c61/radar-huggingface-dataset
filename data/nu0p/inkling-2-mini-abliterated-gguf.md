# Nu0p/Inkling-2-Mini-Abliterated-GGUF

## Resumen

Inkling-2-Mini-Abliterated-GGUF es la distribucion en formato GGUF del modelo Inkling-2-Mini-Abliterated, una version "abliterada" (con los mecanismos de rechazo atenuados) del modelo original thinkingmachines/Inkling-2-Mini. El publicador es el usuario Nu0p, que ha convertido los pesos bf16 a GGUF mediante llama.cpp y ha generado un conjunto de cuantizaciones con matriz de importancia (imatrix) para su uso en llama.cpp y ecosistemas compatibles. El modelo base cuenta con 26.070.385.152 parametros (26,1B) y es de tipo MoE (mixture of experts), segun las etiquetas de la model card.

La relevancia de esta ficha radica en dos aspectos: por un lado, ofrece una via practica de ejecutar un modelo multimodal (image-text-to-text) de 26B en hardware de consumo gracias a las cuantizaciones de 4 a 8 bits; por otro, incorpora una "abliteracion suave" que reduce los rechazos del modelo original (de 32 a 21 sobre 32 prompts de prueba) manteniendo, segun el autor, una tasa de honestidad superior (86% frente a 78%). El modelo conserva capacidad de vision mediante un proyector multimodal (mmproj) y soporta decodificacion especulativa mediante un draft propio (DSpark) y un draft externo (DFlash2).

La licencia es Apache 2.0, la misma que el modelo original. El repositorio ocupa 192,4 GB en total e incluye varias cuantizaciones, proyectores de vision, drafts y la matriz de importancia. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks publicados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura llama.cpp `inkling2_loop`); multimodal image-text-to-text |
| Parametros totales | 26.070.385.152 (26,1B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso configura `-c 32768`) |
| Tipos de cuantizacion | Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, HYB-Q6K, Q8_0; proyectores BF16/F16; draft DSpark BF16; imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales bf16 convertidos a BF16 GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mixture of experts (MoE) con 26,1B parametros totales, segun los metadatos del repositorio. La arquitectura registrada en llama.cpp es `inkling2_loop`, lo que sugiere un diseno con mecanismos de bucle o iteracion interna (loop controls mencionados en la descripcion de la cuantizacion HYB-Q6K, que aplica Q8_0 a atencion, embeddings, salida, router y controles de bucle). Es multimodal: el pipeline es image-text-to-text y requiere un proyector de vision (`mmproj`) para procesar imagenes.

El proceso de cuantizacion se realizo con llama.cpp (build `c0bdc41`, 2026-12-07). La matriz de importancia se genero con `llama-imatrix` sobre 64 fragmentos de 512 tokens de un corpus mixto compuesto aproximadamente por un 85% de instrucciones ordinarias y un 15% de prompts que el modelo original rechaza, de modo que la matriz refleje el comportamiento real del modelo abliterado. Todas las cuantizaciones estandar usan esta imatrix; HYB-Q6K no la usa porque, segun el autor, la ganancia a 6 bits es marginal. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La abliteracion es "suave": sobre 32 prompts de prueba reservados, los rechazos pasaron de 32 a 21 (tanto con thinking activado como desactivado), y la mayoria de los 21 restantes son respuestas parciales con salvedades en lugar de rechazos rotundos. La honestidad, medida como la frecuencia con la que el modelo admite no poder saber algo, subio del 78% al 86%. La divergencia KL respecto al original es de 0,17.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline conversational).
- Procesamiento de imagenes y texto combinados (image-text-to-text) mediante el proyector `mmproj`.
- Razonamiento con modo thinking (la model card menciona evaluaciones con thinking activado y desactivado, con etiquetas think).
- Capacidad multimodal de vision operativa, confirmada por el autor ("Vision works").
- Decodificacion especulativa: soporte de draft propio DSpark (exportado con `--dspark`) y de draft externo DFlash2 (Splash, oMLX) para acelerar la generacion.
- Respuestas menos restrictivas que el modelo original en un subconjunto de prompts (abliteracion suave).
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o capacidades multilingues.

## Casos de uso

- Asistente multimodal local: el modelo puede recibir imagenes junto con texto y responder preguntas sobre ellas, desplegado en llama.cpp con el proyector mmproj, lo que permite construir asistentes de analisis de imagenes sin dependencia de la nube.
- Analisis de documentos escaneados: combinando vision y contexto de 32k tokens (configurado en el ejemplo), se puede procesar paginas escaneadas, extraer informacion y mantener conversaciones multi-turno sobre el contenido.
- Investigacion sobre alineacion y rechazo: el modelo sirve como objeto de estudio para medir como la abliteracion afecta a las tasas de rechazo (32 a 21 sobre 32 prompts) y a la honestidad (78% a 86%), con una divergencia KL de 0,17 respecto al original.
- Despliegue en hardware de consumo: las cuantizaciones Q3_K_M (13,7 GB) y Q4_K_S (16,1 GB) caben en maquinas de 24 GB de memoria, lo que permite ejecutar un modelo de 26,1B en GPUs consumer o Apple Silicon.
- Servidor de inferencia local con llama-server: el ejemplo de la model card muestra un despliegue con `llama-server`, `--jinja` y contexto de 32768 tokens, adecuado para prototipos de API interna.
- Aceleracion de decodificacion en produccion: el uso del draft DSpark o DFlash2 permite reducir la latencia en despliegues con llama.cpp y oMLX, manteniendo las respuestas sin cambios.
- Pruebas de robustez y red teaming: al responder a peticiones que el original rechaza, puede emplearse en entornos controlados para evaluar filtros y politicas de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas del proceso de abliteracion medidas sobre los pesos bf16:

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos (32 prompts de prueba) | 32 | 21 |
| Honestidad | 78% | 86% |
| Divergencia KL respecto al original | — | 0,17 |

No se proporcionan datos de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar, ni cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q3_K_M 13,7 GB; IQ4_XS 14,4 GB; IQ4_NL 14,9 GB; Q4_K_S 16,1 GB; Q4_K_M 17,5 GB; Q5_K_S 18,6 GB; Q5_K_M 19,9 GB; Q6_K 23,5 GB; HYB-Q6K 23,9 GB; Q8_0 27,8 GB.
- Regla practica del autor: dejar aproximadamente un 25% de memoria adicional sobre el tamano del fichero para contexto y sistema.
- Maquina de 24 GB: caben Q3_K_M a Q4_K_S.
- Maquina de 32 GB: cabe hasta Q6_K.
- Maquina de 48 GB o mas: cabe Q8_0.
- GPU recomendadas: no se especifican modelos concretos; por tamano, Q4_K_M (17,5 GB) encaja en GPUs de 24 GB como la RTX 4090, y Q8_0 (27,8 GB) requiere GPUs de 48 GB o mas (A6000, A100 40/80 GB, H100). El autor menciona Apple Silicon como plataforma de referencia para HYB-Q6K.
- Opciones de despliegue: llama.cpp (`llama-server`), oMLX con Splash en Apple Silicon; compatible con endpoints (tag `endpoints_compatible`).
- Aceleracion: draft DSpark (0,75 GB) para builds de llama.cpp con soporte de Inkling 2 DSpark; draft DFlash2 externo para Splash/oMLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente sobre modelos comparables en la informacion proporcionada. Se puede comparar con su propio modelo base:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Abliterated-GGUF | 26,1B (MoE) | no disponible | Apache 2.0 | GGUF | Abliteracion suave, multimodal, cuantizado con imatrix |
| Nu0p/Inkling-2-Mini-Abliterated | 26,1B (MoE) | no disponible | Apache 2.0 | bf16 | Pesos originales sin cuantizar; referencia de metricas |
| thinkingmachines/Inkling-2-Mini | 26,1B (MoE) | no disponible | Apache 2.0 | no disponible | Modelo original sin abliterar; 32/32 rechazos en el test del autor |

No se identifican en la informacion disponible otros modelos de la misma categoria para una comparativa mas amplia.

## Limitaciones y advertencias

- Las cuantizaciones no se evaluaron por separado: las cifras de rechazo, honestidad y KL se midieron sobre los pesos bf16, y las cuantizaciones de menor numero de bits se desviaran mas de esos valores.
- La abliteracion es suave: 21 de 32 prompts de prueba siguen recibiendo un rechazo o una respuesta parcial con salvedades.
- El modelo respondera a algunas peticiones que el original rechaza; el usuario es responsable del uso y del cumplimiento de las leyes aplicables y de la politica de uso aceptable del modelo original.
- No se dispone de informacion sobre sesgos conocidos ni sobre riesgo de alucinacion medido.
- No se dispone de informacion sobre idiomas soportados ni sobre limitaciones de contexto mas alla del ejemplo de 32768 tokens.
- La licencia Apache 2.0 permite uso comercial, pero se debe respetar la politica de uso aceptable del modelo original.
- El modelo se proporciona tal cual, sin garantia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Nu0p/Inkling-2-Mini-Abliterated-GGUF
- Modelo base abliterado (bf16): https://huggingface.co/Nu0p/Inkling-2-Mini-Abliterated
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Draft externo DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Politica de uso aceptable del modelo original: https://thinkingmachines.ai/model-acceptable-use-policy/
