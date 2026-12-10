# saxonx/os1-v1

## Resumen

OS1 v1 es un adaptador LoRA sobre Qwen2.5-1.5B-Instruct que no se utiliza como generador de texto, sino como un modelo de decisión calibrado. Dado un texto de entrada y un conjunto de preguntas tipadas (sí/no, elección única o puntuación graduada), el modelo puntúa cada opción de respuesta mediante la log-verosimilitud asignada tras un prompt fijo y aplica un softmax sobre las opciones. El resultado es una distribución de probabilidad que después se recalibra con un fichero `calibration.json` incluido en el repositorio. Lo desarrolla G. Preetham Saxon y su aplicación principal es la protección de llamadas a herramientas en agentes de IA (MCP).

La relevancia del modelo reside en su enfoque de calibración: las reglas de actuación se eligen con Learn-then-Test, de modo que el error entre las decisiones automatizadas se mantiene dentro de un presupuesto declarado con un 90 % de confianza. Esto permite automatizar decisiones de bloqueo o permiso en pipelines de agentes sin revisión humana constante, o escalar a un humano cuando la confianza no alcanza el umbral. Frente a OS1-3B, más preciso pero restringido a uso de investigación por la licencia de su modelo base, OS1 v1 es la variante pequeña, rápida y comercialmente utilizable bajo Apache-2.0.

El modelo está entrenado únicamente en inglés y su tamaño de repositorio es de 0,1 GB, correspondiente al adaptador LoRA (r=16, α=32, todas las capas lineales). La latencia medida en una NVIDIA T4 es de aproximadamente 50 ms por petición (p50, BoolQ), y en CPU requiere unos 6 GB de RAM en precisión completa. Se distribuye junto con un servidor, SDK y guardrail en el repositorio `sysonebench`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=16, α=32, dropout 0.05, todas las capas lineales) sobre un transformer decoder-only (Qwen2.5-1.5B-Instruct), con lectura por verosimilitud de opciones |
| Parametros totales | 1.500 millones (modelo base); el adaptador LoRA añade un conjunto reducido de parámetros entrenables (no disponible el número exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (1,65 GB) y Q4_K_M (0,99 GB); precisión completa en fp32 para el adaptador |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF para llama.cpp (repo `saxonx/os1-v1-gguf`, privado en el momento de la consulta) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct en fp32 y se entrena mediante LoRA con rango 16, α=32, dropout 0.05 y adaptadores en todas las capas lineales. La innovación principal no está en la arquitectura del transformer, sino en el modo de lectura: el modelo no genera texto libre. Para cada pregunta, cada opción de respuesta se puntúa con la log-verosimilitud que el modelo le asigna tras un prompt fijo, y un softmax sobre las opciones produce la distribución. El estado de entrada se codifica una sola vez y su caché KV se comparte entre todas las preguntas y opciones, lo que reduce el coste computacional en entradas con múltiples preguntas.

El objetivo de entrenamiento combina entropía cruzada con el Brier score, una regla de puntuación propia (proper scoring rule) que penaliza la sobreconfianza, sobre hasta 8 opciones muestreadas por pregunta, con objetivos suaves cuando existe etiqueta de profesor. Los datos de entrenamiento provienen de google/boolq, nyu-mll/glue, fancyzhx/ag_news, clinc/clinc_oos y microsoft/ms_marco, en una sola pasada (el número de tokens no está disponible). Tras el entrenamiento se aplica una recalibración por pregunta y reglas de actuación elegidas con Learn-then-Test, empaquetadas en `calibration.json`.

## Capacidades

- Clasificación de texto con probabilidades calibradas: intención, tema, relevancia, sentimiento, emoción y contenido ofensivo.
- Preguntas de sí/no (por ejemplo, BoolQ) y preguntas de elección única entre opciones definidas.
- Puntuaciones graduadas (por ejemplo, estrellas de Yelp o sentimiento en escala SST-5).
- Decisión de actuación: para cada pregunta devuelve `answer`, `p_correct` y `act`, indicando si la respuesta es segura para automatizar o debe escalarse a un humano.
- Guardrail de llamadas a herramientas en agentes (MCP): clasificación del tipo de ataque en 6 clases y decisión de bloqueo/permiso.
- Integración con LangChain mediante `os1.langchain.guard_tools` y guardrail específico `os1.guardrail.ToolCallGuard`.
- Servidor HTTP propio (`python -m os1.server`) con backends `os1` y `gguf`.
- No soporta generación de texto abierta, tool calling generativo ni razonamiento multi-paso en el sentido de un LLM conversacional; su función es la evaluación de opciones.

## Casos de uso

- Guardrail de llamadas a herramientas en agentes MCP: antes de ejecutar una herramienta, el modelo clasifica la llamada (tipo de ataque y decisión bloqueo/permiso) con un presupuesto de error del 10 %; en validación automatiza el 100 % de las decisiones de bloqueo con un 1,2 % de error y el 96,2 % de las de permiso sin errores observados.
- Enrutamiento de intenciones en asistentes conversacionales: con 77 intenciones de Banking77 alcanza 0,606 de acierto y con 151 intenciones de CLINC150 llega a 0,824, suficiente para dirigir consultas al flujo adecuado y escalar las dudosas.
- Moderación de contenido: clasificación de ofensividad en TweetEval (0,660) y de emoción (0,582), con probabilidades calibradas que permiten fijar umbrales de revisión humana.
- Clasificación temática de noticias: AG News con 0,898 de acierto para etiquetar y enrutar artículos en pipelines de agregación.
- Filtrado de relevancia en recuperación: aunque el modelo tiene una limitación documentada en relevancia de pasajes (0,562 en negativos duros de MS MARCO), puede usarse para descartar candidatos fáciles antes de un reranker más costoso.
- Despliegue en CPU o entornos sin GPU: con GGUF Q8_0 (1,65 GB) responde una petición de dos preguntas en 4,1 s en un portátil de 8 GB sin GPU, y 2,7 s por pregunta con Q4_K_M en CPU de Kaggle, lo que permite guardrails locales de bajo coste.
- Verificación de afirmaciones y preguntas de comprensión: BoolQ con 0,838 y MNLI con 0,860 permiten comprobar si un texto respalda una afirmación antes de actuar sobre ella.

## Benchmarks y rendimiento

Conjuntos de test retenidos con etiquetas humanas (500 ítems por dataset):

| Dataset | Qwen2.5-3B (sin entrenar) | OS1 v1 (1.5B) | OS1-3B |
|---|---|---|---|
| TREC question type | 0,730 | 0,830 | 0,840 |
| DBpedia-14 | 0,906 | 0,894 | 0,944 |
| SST-5 sentiment (score) | 0,490 | 0,436 | 0,532 |
| TweetEval offensive | 0,700 | 0,660 | 0,688 |
| Emotion | 0,536 | 0,582 | 0,542 |
| Media accuracy / ECE | 0,672 / 0,286 | 0,680 / 0,120 | 0,709 / 0,124 |

Otras tareas:

| Dataset | OS1 v1 (1.5B) | OS1-3B |
|---|---|---|
| Banking77 (77 intenciones, retenido) | 0,606 | 0,670 |
| Yelp stars (retenido), bruto / calibrado | 0,592 / 0,612 | 0,534 / 0,644 |
| BoolQ | 0,838 | 0,876 |
| MNLI | 0,860 | 0,872 |
| AG News | 0,898 | 0,904 |
| CLINC150 (151 intenciones) | 0,824 | 0,814 |
| MS MARCO, negativos duros de la misma consulta | 0,562 | 0,942 |
| MCP attack type (6 clases) | 0,882 | 0,918 |
| MCP unsafe? (bloqueo/permiso) | 0,949 | 0,976 |

Guardrail MCP con las reglas de actuación incluidas (validación limpia, 240 llamadas):

| Decisión | Presupuesto de error | Automatizado | Error entre automatizadas |
|---|---|---|---|
| Bloqueo | 10 % | 100 % de las decisiones de bloqueo (retenido) | 1,2 % |
| Permiso | 10 % | 96,2 % de las decisiones de permiso | 0 observado |

Rendimiento en GGUF sobre el benchmark de 1.400 preguntas:

| Formato | Tamano | Misma respuesta que el modelo completo | Precision (completo → GGUF) | CPU Kaggle, por pregunta |
|---|---|---|---|---|
| Q8_0 | 1,65 GB | 98,9 % | 0,732 → 0,729 | 3,6 s |
| Q4_K_M | 0,99 GB | 94,6 % | 0,732 → 0,729 | 2,7 s |

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA sobre Qwen2.5-1.5B en fp16 requiere del orden de 3-4 GB de VRAM (no confirmado en la model card); en fp32 en CPU requiere unos 6 GB de RAM.
- GPU recomendadas: NVIDIA T4 es suficiente (unos 50 ms por petición, p50, en BoolQ); cualquier GPU con al menos 8 GB de VRAM puede servir el modelo en precisión reducida.
- Consumer GPU: cabe en GPUs de consumo con 8 GB o más, como RTX 3060, RTX 4060 o superiores; en CPU funciona con GGUF Q8_0 (1,65 GB) o Q4_K_M (0,99 GB).
- Opciones de despliegue: servidor propio `python -m os1.server` con backend `os1` (transformers/PEFT) o backend `gguf` (llama.cpp); SDK de cliente `os1.client`; wrapper de LangChain. No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: aproximadamente 50 ms por petición en T4; 4,1 s para una petición de dos preguntas en un portátil de 8 GB sin GPU (Intel, 12 hilos, AVX2) con Q8_0, frente a 102,6 s en precisión completa; 3,6 s por pregunta con Q8_0 y 2,7 s con Q4_K_M en CPU de Kaggle.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OS1 v1 (1.5B) | 1.500 M | no disponible | Decisión calibrada con LoRA sobre Qwen2.5-1.5B | Apache-2.0 | Público en Hugging Face |
| OS1-3B | 3.000 M (aprox.) | no disponible | Decisión calibrada, misma familia | Restringida a investigación por licencia del modelo base | Referenciado en la model card |
| Qwen2.5-3B (sin entrenar) | 3.000 M | no disponible | LLM generativo usado como referencia | No disponible | Público |
| Qwen2.5-1.5B-Instruct | 1.500 M | no disponible | LLM generativo instruct | Apache-2.0 | Público |

La comparación directa con OS1-3B muestra que el modelo de 1.5B queda ligeramente por detrás en precisión media (0,680 frente a 0,709) pero con una ECE mejor (0,120 frente a 0,124) y con licencia comercial plena. En el guardrail MCP, OS1-3B automatiza el 99,4 % de los bloqueos con un 0,6 % de error, frente al 100 % y 1,2 % de OS1 v1.

## Limitaciones y advertencias

- Solo inglés: no está entrenado ni evaluado en otros idiomas.
- No es un generador de texto: usar un pipeline `transformers` estándar no reproduce los resultados; hay que emplear el servidor o motor OS1 con su formato de prompt y lectura de opciones.
- Relevancia de pasajes: limitación explícita en la model card; obtiene 0,562 en negativos duros de MS MARCO, muy por debajo de OS1-3B (0,942).
- Rendimiento moderado en sentimiento graduado (0,436 en SST-5) y en intenciones bancarias (0,606 en Banking77).
- Las reglas de actuación dependen de `calibration.json`; sin ese fichero no se garantiza el presupuesto de error declarado.
- Q4_K_M cambia aproximadamente el 5 % de las respuestas respecto al modelo completo; se recomienda Q8_0 con el fichero de calibración.
- El repositorio GGUF (`saxonx/os1-v1-gguf`) figura como privado en la información disponible.
- Uso fuera de alcance: decisiones con consecuencias legales, médicas o financieras sin revisión humana, y generación abierta.
- Riesgo de alucinación en el sentido generativo reducido por el enfoque de puntuación de opciones, pero persisten sesgos heredados de los datos de entrenamiento (BoolQ, GLUE, AG News, CLINC, MS MARCO) y del modelo base.
- El modelo tiene un volumen de adopción muy bajo (36 descargas, 1 like) y fue creado en diciembre de 2026, por lo que la validación externa es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saxonx/os1-v1
- Repositorio de código, servidor y SDK: https://github.com/GPREETHAMSAXON/sysonebench
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- GGUF (privado según la model card): https://huggingface.co/saxonx/os1-v1-gguf
- Dataset BoolQ: https://huggingface.co/datasets/google/boolq
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Dataset CLINC OOS: https://huggingface.co/datasets/clinc/clinc_oos
- Dataset MS MARCO: https://huggingface.co/datasets/microsoft/ms_marco
