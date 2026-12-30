# saxonx/os1-v1

## Resumen

OS1 v1 (1.5B) es un adaptador LoRA de 1,5 millones de parámetros (según configuración r=16, α=32 sobre todas las capas lineales de Qwen2.5-1.5B-Instruct) desarrollado por G. Preetham Saxon. No es un generador de texto: es un modelo de decisión calibrado que responde preguntas tipadas (sí/no, elección única o puntuación graduada) sobre cualquier entrada, devolviendo probabilidades calibradas junto con una decisión de si la respuesta es segura para actuar automáticamente o debe escalarse a revisión humana.

Su aplicación principal es la protección de llamadas a herramientas de agentes de IA en el protocolo MCP (Model Context Protocol). El estado de la entrada se codifica una vez y su caché KV se comparte entre todas las preguntas y opciones, lo que permite latencias de unos 50 ms por petición en una NVIDIA T4. La distribución de respuestas se obtiene mediante softmax sobre las verosimilitudes de cada opción, y un fichero `calibration.json` incluido recalibra cada pregunta conocida aplicando umbrales de actuación elegidos con Learn-then-Test para mantener el error entre decisiones automatizadas dentro de un presupuesto declarado con un 90% de confianza.

Es relevante porque ofrece una alternativa pequeña, rápida y comercialmente utilizable (licencia Apache-2.0, heredada de su modelo base) a modelos de guardrail mucha más grandes, con una precisión promedio de 0,680 y un ECE de 0,120 en el conjunto de evaluación, mejor calibración que Qwen2.5-3B sin entrenar (ECE 0,286).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=16, α=32, dropout 0,05, todas las capas lineales) sobre decodificador Qwen2.5-1.5B-Instruct; lectura por verosimilitud de opciones + softmax y posterior calibración |
| Parametros totales | 1,5B en el modelo base; el repositorio ocupa 0,2 GB (adaptador + `calibration.json`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (1,65 GB) y Q4_K_M (0,99 GB); precisión completa fp32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); exportación GGUF para llama.cpp (repo `saxonx/os1-v1-gguf`, actualmente privado) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de decodificador transformer (Qwen2.5-1.5B-Instruct) adaptada mediante LoRA de rango 16 y α=32 con dropout 0,05 sobre todas las capas lineales. A diferencia de un modelo conversacional, no se emplea para generar texto: cada opción de respuesta se puntúa por la log-verosimilitud que el modelo le asigna tras un prompt fijo, y un softmax sobre las opciones produce la distribución. El estado se codifica una sola vez y su caché KV se comparte entre preguntas y opciones. Una capa de calibración por pregunta (`calibration.json`) y reglas de actuación Learn-then-Test garantizan que la tasa de error en decisiones automatizadas respete el presupuesto declarado con un 90% de confianza.

El objetivo de entrenamiento combina entropía cruzada con Brier score (la descripción se corta en ese punto en la información disponible). Los conjuntos de datos indicados en las etiquetas son google/boolq, nyu-mll/glue, fancyzhx/ag_news, clinc/clinc_oos y microsoft/ms_marco, con 500 ítems por conjunto, 255 para MCP y 208 para negativos duros de MS MARCO en la evaluación. No consta información sobre número total de tokens de entrenamiento ni sobre si se aplicó RLHF/DPO. La innovación destacable es el mecanismo de lectura por verosimilitud de opciones combinado con calibración estadística (Learn-then-Test) y umbrales de actuación que acotan el error; el formato de prompt y la lectura de opciones forman parte del modelo, por lo que no se reproduce con una pipeline de `transformers` sin el servidor o motor OS1.

## Capacidades

- Clasificación de texto y decisión tipada: preguntas sí/no, elección única y puntuación graduada, con probabilidades calibradas por opción.
- Guardrail para llamadas a herramientas de agentes MCP: clasificación de tipo de ataque (6 clases, precisión 0,882) y decisión bloquear/permitir (precisión 0,949).
- Enrutamiento e intención: clasificación de 77 y 151 intenciones (Banking77, CLINC150).
- Clasificación temática (AG News, DBpedia-14) y análisis de sentimiento (SST-5, Yelp).
- Detección de contenido ofensivo (TweetEval) y clasificación emocional.
- Relevancia de consulta-pasaje y preguntas de comprensión (MNLI, BoolQ), con limitaciones en negativos duros de MS MARCO.
- Soporte para `ToolCallGuard` y `guard_tools` para LangChain en el paquete `os1`.
- Uso de etiquetas think del modelo base disponible, pero fuera del flujo previsto del modelo de decisión.

## Casos de uso

- Protección de llamadas a herramientas en agentes MCP: el `ToolCallGuard` clasifica el tipo de amenaza y decide si bloquear o permitir la llamada; con los umbrales incluidos permite automatizar el 100% de los bloqueos con 1,2% de error y el 96,2% de las permisos sin errores observados, dentro de un presupuesto del 10%.
- Enrutamiento de consultas en sistemas de atención al cliente: la calibración por pregunta permite dirigir a la cola adecuada y escalar a humano solo cuando la probabilidad de acierto está por debajo del umbral elegido.
- Clasificación de intenciones en asistentes conversacionales: con 0,824 en CLINC150 (151 intenciones) y 0,606 en Banking77, sirve para asignar peticiones a flujos predefinidos en sistemas de alto volumen.
- Moderación automática de contenido: las precisiones en TweetEval (0,660) y Yelp (0,612 calibrada) permiten filtrar publicaciones antes de la revisión humana, con actuación automática solo en casos de alta confianza.
- Verificación de relevancia en la fase de recuperación de un pipeline RAG: con BoolQ 0,838 y MNLI 0,860, puede validar si un pasaje responde a una consulta antes de generar la respuesta, evitando pasar documentos irrelevantes al LLM.
- Despliegue en CPU para entornos sin GPU: la versión GGUF Q8_0 (1,65 GB) tarda 3,6 s por pregunta en Kaggle CPU y 4,1 s para una solicitud de dos preguntas en un portátil de 8 GB sin GPU, manteniendo los mismos veredictos de guardrail que el modelo completo.
- Clasificación de noticias financieras o corporativas: con AG News 0,898 y la capacidad de devolver probabilidad y decisión de actuación, puede automatizar el etiquetado de grandes volúmenes de titulares.

## Benchmarks y rendimiento

| Conjunto | Qwen2.5-3B (sin entrenar) | OS1 v1 (1.5B) | OS1-3B |
|---|---|---|---|
| TREC question type | 0,730 | 0,830 | 0,840 |
| DBpedia-14 | 0,906 | 0,894 | 0,944 |
| SST-5 sentiment (score) | 0,490 | 0,436 | 0,532 |
| TweetEval offensive | 0,700 | 0,660 | 0,688 |
| Emotion | 0,536 | 0,582 | 0,542 |
| Promedio acc / ECE | 0,672 / 0,286 | 0,680 / 0,120 | 0,709 / 0,124 |
| Banking77 | no disponible | 0,606 | 0,670 |
| Yelp stars (bruto / calibrado) | no disponible | 0,592 / 0,612 | 0,534 / 0,644 |
| BoolQ | no disponible | 0,838 | 0,876 |
| MNLI | no disponible | 0,860 | 0,872 |
| AG News | no disponible | 0,898 | 0,904 |
| CLINC150 | no disponible | 0,824 | 0,814 |
| MS MARCO, negativos duros | no disponible | 0,562 | 0,942 |
| MCP ataque (6 clases) | no disponible | 0,882 | 0,918 |
| MCP inseguro (bloquear/permitir) | no disponible | 0,949 | 0,976 |

Guardrail MCP con reglas de actuación incluidas (240 llamadas de validación):

| Decisión | Presupuesto de error | Automatizadas | Error entre automatizadas |
|---|---|---|---|
| Bloquear | 10% | 100% de las decisiones de bloqueo (held-out) | 1,2% |
| Permitir | 10% | 96,2% de las decisiones de permitir | 0 observado |

GGUF:
| Formato | Tamaño | Misma respuesta que el modelo completo | Precisión (completo a GGUF) | CPU Kaggle, por pregunta |
|---|---|---|---|---|
| Q8_0 | 1,65 GB | 98,9% | 0,732 a 0,729 | 3,6 s |
| Q4_K_M | 0,99 GB | 94,6% | 0,732 a 0,729 | 2,7 s |

## Requisitos de hardware

- Precisión completa en CPU: unos 6 GB de RAM; 102,6 s para una solicitud de dos preguntas en un portátil de 8 GB (Intel, 12 hilos, AVX2).
- GGUF Q8_0 (1,65 GB): 4,1 s para la misma solicitud en CPU sin GPU; 3,6 s por pregunta en Kaggle CPU.
- GGUF Q4_K_M (0,99 GB): 2,7 s por pregunta en Kaggle CPU; cambia aproximadamente un 5% de las respuestas.
- GPUs: NVIDIA T4 con unos 50 ms por petición (p50, BoolQ). No se especifican otras GPUs recomendadas; por tamaño, el modelo completo cabe en GPU de 8-16 GB, pero no hay datos disponibles de A100, H100 o RTX 4090.
- Puede ejecutarse en GPU de consumo mediante el adaptador PEFT si la tarjeta tiene memoria suficiente para Qwen2.5-1.5B en fp32/fp16, o en CPU con GGUF.
- Opciones de despliegue: servidor OS1 (`python -m os1.server --backend os1` o `--backend gguf`), paquete `sysonebench[hf,serve]`; el uso con llama.cpp requiere el GGUF (repo actualmente privado).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Precisión promedio (set de evaluación) | Licencia | Uso comercial |
|---|---|---|---|---|---|---|
| OS1 v1 (1.5B) | LoRA clasificador calibrado | 1,5B | no disponible | 0,680 (ECE 0,120) | Apache-2.0 | Sí |
| OS1-3B | LoRA clasificador calibrado | 3B | no disponible | 0,709 (ECE 0,124) | Limitada por licencia del base | No (solo investigación) |
| Qwen2.5-3B (sin entrenar) | LLM | 3B | no disponible | 0,672 (ECE 0,286) | no disponible en la información | no disponible |

La diferencia clave frente a OS1-3B es la licencia (comercial) y la menor precisión, que se compensa con mejor comportamiento en CLINC150 (0,824 frente a 0,814) y la mitad de tamaño; frente a Qwen2.5-3B sin entrenar, la calibración y precisión media son mejores en OS1 v1. Los resultados de negativos duros de MS MARCO muestran una brecha notable (0,562 frente a 0,942 de OS1-3B).

## Limitaciones y advertencias

- Sesgos: no hay información específica en la documentación; al entrenarse sobre conjuntos de clasificación estándar y solo en inglés, puede heredar los sesgos de esos datos.
- Riesgo de alucinación: atenuado por el diseño (no genera texto libre), pero las decisiones con consecuencias legales, médicas o financieras deben someterse a revisión humana.
- Fuera de alcance: generación abierta, idiomas distintos del inglés y decisiones de relevancia de pasajes (MS MARCO hard negatives, 0,562), donde el modelo no es fiable.
- Licencia comercial permitida por Apache-2.0; el repositorio GGUF está actualmente privado, lo que limita el despliegue en llama.cpp sin solicitar acceso.
- El modelo requiere el servidor o motor OS1 con el formato de prompt y el fichero `calibration.json`: usarlo con una pipeline `transformers` estándar no reproduce los resultados declarados.
- La cuantización Q4_K_M modifica el 5% de las respuestas; el autor recomienda Q8_0 con el fichero de calibración.
- Precisión limitada en tareas de granularidad fina (SST-5 0,436, Banking77 0,606): no es adecuado para escenarios donde esas tareas sean críticas.
- Los conjuntos de evaluación son pequeños (500 ítems por conjunto, 255 para MCP, 240 para el guardrail): las tasas de error observadas pueden variar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/saxonx/os1-v1
- Repositorio del código, servidor y SDK: https://github.com/GPREETHAMSAXON/sysonebench
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- GGUF (privado): `saxonx/os1-v1-gguf`
