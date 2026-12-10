# saxonx/os1-3b

## Resumen

OS1-3B es un adaptador LoRA sobre Qwen2.5-3B-Instruct desarrollado por G. Preetham Saxon, diseñado como un modelo de decisión calibrado (lo que el autor denomina "System One") para responder preguntas tipadas sobre una entrada dada: sí/no, elección única o puntuación graduada. No es un generador de texto libre, sino un clasificador que puntúa cada opción de respuesta mediante la log-verosimilitud asignada tras un prompt fijo y aplica una softmax sobre las opciones para obtener una distribución de probabilidad.

Su aplicación principal es la protección de llamadas a herramientas en agentes de IA, en particular en el protocolo MCP (Model Context Protocol), donde decide si una llamada debe permitirse, bloquearse o escalarse a un humano. Incorpora un fichero `calibration.json` con calibradores por pregunta y umbrales de actuación elegidos mediante Learn-then-Test, de modo que el error entre las decisiones automatizadas se mantiene dentro de un presupuesto declarado con un 90 % de confianza.

El modelo es relevante porque aborda un problema práctico de los sistemas agénticos en producción: distinguir cuándo una decisión automática es fiable y cuándo debe derivarse a revisión humana. El adaptador tiene rango 16, alpha 32 y se aplica a todas las capas lineales del modelo base, con un tamaño de repositorio de 0,1 GB. Está limitado al inglés y su licencia es de uso exclusivamente investigador, no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha=32, todas las capas lineales) sobre Qwen2.5-3B-Instruct, transformer decoder-only; lectura por verosimilitud de opciones |
| Parametros totales | 3B (modelo base Qwen2.5-3B-Instruct); el adaptador LoRA es un subconjunto de estos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M (exportacion del modelo fusionado); el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles |
| Licencia | qwen-research (uso exclusivamente investigador y de evaluacion; no comercial) |
| Formato de pesos | safetensors (adaptador PEFT); GGUF para llama.cpp en el repositorio `saxonx/os1-3b-gguf` (privado) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado a todas las capas lineales de Qwen2.5-3B-Instruct. La innovación clave no está en la arquitectura del transformer, sino en el procedimiento de lectura: el modelo no genera texto, sino que codifica el estado una sola vez y comparte su caché KV entre todas las preguntas y opciones. Cada opción de respuesta se puntúa por la log-verosimilitud que el modelo le asigna tras un prompt fijo, y una softmax sobre las opciones produce la distribución de probabilidad. Los tipos de pregunta soportados son `noul` (sí/no, devuelve P(yes)), `choice` (una entre N opciones) y `score` (niveles ordenados).

Sobre esa distribución se aplica una calibración por pregunta mediante el fichero `calibration.json`, con umbrales de actuación seleccionados con Learn-then-Test, lo que garantiza que el error entre las decisiones automatizadas se mantenga dentro de un presupuesto declarado con un 90 % de confianza. Los datos de entrenamiento incluyen los conjuntos google/boolq, nyu-mll/glue, fancyzhx/ag_news, clinc/clinc_oos y microsoft/ms_marco, entre otros evaluados. No se especifica en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de texto con probabilidades calibradas: sí/no, elección única y puntuación graduada.
- Decisión de actuación automatizada frente a escalado a humano, con umbrales calibrados por pregunta.
- Protección de llamadas a herramientas en agentes MCP: decisión de permitir, bloquear o escalar.
- Clasificación de intenciones (hasta 151 intenciones en CLINC150, 77 en Banking77).
- Clasificación de temas (DBpedia-14, AG News) y tipos de pregunta (TREC).
- Análisis de sentimiento graduado (SST-5, Yelp stars) y detección de discurso ofensivo (TweetEval).
- Reconocimiento de implicación textual (MNLI) y respuesta a preguntas booleanas (BoolQ).
- Evaluación de relevancia con negativos difíciles (MS MARCO).
- Clasificación de tipos de ataque MCP (6 clases) y detección de llamadas inseguras.
- Integración con LangChain mediante el wrapper `os1.langchain`.
- No soporta generación de texto libre, tool calling generativo ni capacidades multimodales.

## Casos de uso

- Protección de agentes MCP en producción: el modelo evalúa cada llamada a herramienta (nombre, descripción, parámetros y contexto de invocación) y devuelve allow, block o escalate con una probabilidad calibrada, lo que permite bloquear accesos no autorizados como la lectura de `../../../etc/shadow` con una confianza cercana a 1,0.
- Enrutamiento de consultas en sistemas de atención al cliente: clasifica la intención del usuario entre decenas de categorías (77 en Banking77 con 0,670 de exactitud) para dirigir la conversación al flujo adecuado.
- Moderación de contenido: detección de discurso ofensivo (TweetEval, 0,688) y clasificación de emociones con probabilidades calibradas que permiten fijar umbrales de actuación según el presupuesto de error aceptado.
- Filtrado de relevancia en búsqueda: evaluación de pares consulta-documento con negativos difíciles del mismo query (MS MARCO, 0,942 de exactitud), útil para reordenar resultados o descartar candidatos antes de un reranker más costoso.
- Clasificación temática a gran escala: etiquetado de noticias y documentos en 14 categorías (DBpedia-14, 0,944) o en categorías de actualidad (AG News, 0,904) para pipelines de indexación y enriquecimiento.
- Verificación de hechos y preguntas booleanas: respuesta sí/no con probabilidad calibrada sobre pasajes de contexto (BoolQ, 0,876), adecuada para sistemas de control de calidad documental.
- Puerta de escalado en pipelines de decisión automatizada: cualquier flujo donde se requiera una señal explícita de "seguro para actuar" frente a "requiere revisión humana", con garantía estadística sobre el error de las decisiones automatizadas.
- Despliegue en CPU para entornos sin GPU: la versión GGUF Q8_0 (3,29 GB) procesa una pregunta en unos 7,0 s en CPU de Kaggle, con un 98,9 % de coincidencia de respuesta respecto al modelo completo.

## Benchmarks y rendimiento

Conjuntos de validación con etiquetas humanas nunca usadas en entrenamiento (500 ítems por conjunto; exactitud, y ECE donde se indica):

| Dataset | Qwen2.5-3B (sin entrenar) | OS1 v1 (1.5B) | OS1-3B |
|---|---|---|---|
| TREC question type | 0,730 | 0,830 | 0,840 |
| DBpedia-14 | 0,906 | 0,894 | 0,944 |
| SST-5 sentiment (score) | 0,490 | 0,436 | 0,532 |
| TweetEval offensive | 0,700 | 0,660 | 0,688 |
| Emotion | 0,536 | 0,582 | 0,542 |
| Media exactitud / ECE | 0,672 / 0,286 | 0,680 / 0,120 | 0,709 / 0,124 |

Otras tareas:

| Dataset | OS1 v1 (1.5B) | OS1-3B |
|---|---|---|
| Banking77 (77 intenciones, held out) | 0,606 | 0,670 |
| Yelp stars (held out), bruto / calibrado | 0,592 / 0,612 | 0,534 / 0,644 |
| BoolQ | 0,838 | 0,876 |
| MNLI | 0,860 | 0,872 |
| AG News | 0,898 | 0,904 |
| CLINC150 (151 intenciones) | 0,824 | 0,814 |
| MS MARCO, negativos difíciles del mismo query | 0,562 | 0,942 |
| Tipo de ataque MCP (6 clases) | 0,882 | 0,918 |
| MCP insegura (block/allow) | 0,949 | 0,976 |

Protección MCP con las reglas de actuación incluidas (conjunto de validación limpio, 240 llamadas):

| Decisión | Presupuesto de error | Automatizadas | Error entre automatizadas |
|---|---|---|---|
| Block | 10 % | 99,4 % de las decisiones de bloqueo (held-out) | 0,6 % |
| Allow | 10 % | las 77 decisiones de allow | 0 observado |

Rendimiento GGUF sobre el benchmark de 1.400 preguntas:

| Formato | Tamano | Misma respuesta que el modelo completo | Exactitud (completo → GGUF) | CPU Kaggle, por pregunta |
|---|---|---|---|---|
| Q8_0 | 3,29 GB | 98,9 % | 0,752 → 0,750 | 7,0 s |
| Q4_K_M | 1,93 GB | 94,9 % | 0,752 → 0,735 | 5,0 s |

Latencia en una NVIDIA T4: unos 100 ms por petición (p50, BoolQ).

## Requisitos de hardware

- VRAM estimada: el modelo base en precisión completa requiere aproximadamente 12 GB de RAM en CPU; en GPU, el adaptador añade un coste mínimo (repositorio de 0,1 GB) sobre el modelo base de 3B.
- GPU recomendadas: NVIDIA T4 es suficiente (unos 100 ms por petición en BoolQ); A100 o H100 para mayor throughput en despliegues de alto volumen.
- Cabe en GPU de consumo: sí, el modelo base de 3B en cuantización de 8 o 4 bits cabe en GPUs consumer con 8 GB o más de VRAM, aunque no se detallan cifras exactas en la información disponible.
- Opciones de despliegue: servidor propio `os1.server` con backend `hf` (transformers + PEFT) o backend `gguf` (llama.cpp); SDK de cliente `os1.client`; wrapper para LangChain en `os1.langchain`. No se mencionan vLLM ni TGI.
- Latencia y throughput: aproximadamente 100 ms por petición en T4 (p50, BoolQ); 7,0 s por pregunta en CPU de Kaggle con Q8_0 y 5,0 s con Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OS1-3B | 3B (LoRA) | No disponible | Clasificador calibrado con decisión act/escalate sobre Qwen2.5-3B-Instruct | qwen-research (no comercial) | Hugging Face (adaptador); GGUF privado |
| OS1 v1 | 1,5B | No disponible | Mismo enfoque, modelo base distinto | Apache-2.0 | Hugging Face |
| Qwen2.5-3B-Instruct (sin adaptar) | 3B | No disponible | LLM generativo con lectura por verosimilitud de opciones | qwen-research | Hugging Face |

La comparación con OS1 v1 (1,5B) es la más directa: OS1-3B mejora en la mayoría de tareas (DBpedia-14, BoolQ, MNLI, AG News, MS MARCO, MCP) pero empeora en CLINC150 (0,814 frente a 0,824), Emotion (0,542 frente a 0,582) y SST-5 (0,532 frente a 0,436, donde sí mejora). Frente a Qwen2.5-3B-Instruct sin adaptar, la calibración reduce el ECE de 0,286 a 0,124 y eleva la exactitud media de 0,672 a 0,709. No se dispone de datos de benchmarks de otros clasificadores calibrados comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia qwen-research: uso exclusivamente investigador y de evaluación; el uso comercial está prohibido. El autor remite a OS1 v1 (1,5B, Apache-2.0) para uso comercial.
- Solo inglés: no soporta otros idiomas, según la model card.
- No es un generador de texto: usar un pipeline estándar de `transformers` no reproduce los resultados; es obligatorio emplear el servidor o motor OS1 con el fichero de calibración.
- Riesgo de alucinación: aunque el modelo no genera texto libre, las probabilidades calibradas solo son válidas para las preguntas conocidas en el fichero de calibración; preguntas nuevas no tienen garantía de calibración.
- El conjunto de validación MCP consta de solo 240 llamadas, lo que limita la solidez estadística de las cifras de error reportadas.
- En el conjunto de validación, TweetEval offensive y Emotion muestran un rendimiento inferior al modelo base sin entrenar, lo que indica posibles regresiones en algunas tareas.
- La cuantización Q4_K_M cambia aproximadamente el 5 % de las respuestas respecto al modelo completo; se recomienda Q8_0 con el fichero de calibración.
- Fuera de alcance: decisiones con consecuencias legales, médicas o financieras sin revisión humana.
- El repositorio GGUF (`saxonx/os1-3b-gguf`) está actualmente privado, por lo que el despliegue en llama.cpp no es accesible públicamente en el momento de redactar esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saxonx/os1-3b
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Repositorio de código, servidor y SDK (sysonebench): https://github.com/GPREETHAMSAXON/sysonebench
- Repositorio GGUF (privado): https://huggingface.co/saxonx/os1-3b-gguf
