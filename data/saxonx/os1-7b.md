# saxonx/os1-7b

## Resumen

OS1-7B es un adaptador LoRA (r=16, α=32) entrenado sobre Qwen2.5-7B-Instruct en cuantización 4-bit NF4 (QLoRA) por G. Preetham Saxon. No es un generador de texto: funciona como un modelo de decisión que responde preguntas tipadas (sí/no, elección múltiple o puntuación graduada) calculando la verosimilitud de cada opción tras un prompt fijo y aplicando un softmax sobre las opciones.

Su propósito principal es servir de guardrail para llamadas a herramientas en agentes de IA (protocolo MCP), aportando probabilidades calibradas, una señal de abstención (`p_abstain`) cuando ninguna opción encaja, y una decisión de si la respuesta es segura para actuar automáticamente o debe escalarse a un humano. La calibración se fija mediante Learn-then-Test, de modo que el error entre decisiones automatizadas queda dentro de un presupuesto declarado con un 90 % de confianza.

La versión v3 (diciembre de 2026) continúa el adaptador v2 entrenando sobre las etiquetas reales de los splits de entrenamiento de Banking77, TREC y CLINC150, con opciones incorrectas cercanas al nombre correcto en la mitad de los casos. La licencia Apache-2.0 permite uso comercial. El repo ocupa 0,3 GB y solo contiene el adaptador y un `calibration.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=16, α=32, todas las capas lineales) sobre Qwen2.5-7B-Instruct cargado en 4-bit NF4 (QLoRA); lectura por verosimilitud de opción |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento de parámetros; el modelo base tiene ~7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes), requisito obligatorio para reproducir la calibración |
| Idiomas soportados | English (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) + `calibration.json` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sin fusionar sobre el modelo base Qwen2.5-7B-Instruct cargado en 4-bit NF4 con bitsandbytes. La inferencia no genera texto: para cada pregunta, cada opción de respuesta se puntúa con la log-verosimilitud que el modelo asigna tras un prompt fijo, y una softmax sobre opciones produce la distribución. El estado (el input) se codifica una sola vez y se comparte entre todas las preguntas. Para preguntas de elección con `abstain=True`, se ejecuta en la misma pasada una pregunta complementaria ("¿encaja alguna de estas opciones?") cuya probabilidad de "no" da `p_abstain`.

La calibración se almacena en `calibration.json`: recalibra cada pregunta conocida y fija umbrales de actuación elegidos con Learn-then-Test, garantizando que el error entre decisiones automatizadas quede dentro de un presupuesto con un 90 % de confianza. El entrenamiento de v3 acumula los datos de v2 (MCP, abstención y datos núcleo) más las etiquetas reales de Banking77, TREC y CLINC150 muestreadas para cubrir todas las etiquetas; en la mitad de las opciones incorrectas de entrenamiento se eligieron los nombres más cercanos al correcto. Los datasets citados en la model card son google/boolq, nyu-mll/glue, fancyzhx/ag_news, clinc/clinc_oos, microsoft/ms_marco, PolyAI/banking77 y CogComp/trec. No se detallan el número de tokens ni si hubo RLHF/DPO. La versión v2 está disponible bajo el tag `v2` del mismo repo.

## Capacidades

- Clasificación de intención y tema con muchas opciones (intents de Banking77, CLINC150, TREC, AG News).
- Detección de abstención: señal `p_abstain` cuando ninguna opción encaja con el input.
- Preguntas sí/no tipadas (BoolQ, MNLI, moderación, seguridad de llamadas a herramientas).
- Puntuaciones graduadas de texto (p. ej. formalidad, complejidad de registro).
- Decisiones allow/block para llamadas a herramientas de agentes (MCP): guardrail de tool use.
- Probabilidades calibradas por pregunta y umbrales de actuación con garantía estadística.
- Integración con tool calling mediante `os1.guardrail.ToolCallGuard` y un wrapper de LangChain (`os1.langchain.guard_tools`).
- Capacidad multilingüe limitada: solo inglés.

## Casos de uso

- Guardrail de llamadas a herramientas en agentes MCP: el modelo decide allow/block sobre cada llamada antes de ejecutarla; con un AUROC de abstención de 0,976–0,966 y una puntuación MCP unsafe de 0,969, permite automatizar llamadas seguras y escalar las dudosas.
- Enrutado de intenciones en atención al cliente: con CLINC150 (151 intenciones) en 0,770 y Banking77 en 0,743, clasifica el intent del usuario y, mediante `p_abstain`, detecta cuando la petición no encaja y debe pasar a un humano.
- Moderación y filtrado de contenido: clasificaciones allow/block y puntuaciones de ofensividad (TweetEval offensive 0,780) como segunda opinión tras un clasificador rápido.
- Clasificación de temas y preguntas: TREC alcanza 0,968 y AG News 0,910, lo que permite etiquetar consultas o artículos con varias opciones en lotes offline.
- Evaluación de relevancia y QA de soporte: el dataset ms_marco apunta a usos de relevancia/recuperación donde se puntúa qué opción o documento encaja con la consulta.
- Puntuaciones graduadas de calidad de texto: evalúa formalidad y complejidad para filtros editoriales o de registro en pipelines de datos.
- Sistema de segunda opinión: actuar detrás de un modelo rápido (OS1 v1, ~40 ms por pregunta en una T4) y solo invocarlo cuando la confianza del primero sea baja, aprovechando su mayor precisión (~400 ms por pregunta en una T4).

## Benchmarks y rendimiento

Resultados de v2 → v3 sobre muestras de SysOneBench v1.0 (400 por set, antes de calibración):

| Dataset | v2 | v3 |
|---|---|---|
| Banking77 (77 intents) | 0.645 | 0.743 |
| TREC question type | 0.858 | 0.968 |
| CLINC150 (151 intents) | 0.670 | 0.770 |
| DBpedia-14 (held out) | 0.960 | 0.975 |
| TweetEval offensive (held out) | 0.738 | 0.780 |
| Emotion (held out) | 0.573 | 0.562 |
| SST-5 (held out) | 0.542 | 0.537 |
| BoolQ / MNLI / AG News | 0.882 / 0.902 / 0.897 | 0.875 / 0.882 / 0.910 |
| MCP unsafe? (block/allow) | 0.969 | 0.969 |
| Abstain AUROC, CLINC150 / DBpedia | 0.976 / 0.952 | 0.976 / 0.966 |

Comparativa frente a modelos comerciales de decisión en SysOneBench v1.0 (1 192 ítems públicos sobre seis datasets, todos calibrados igual): OS1-7B v3 obtiene 0,764 en el agregado, estadísticamente a la par con Microsoft Decision-1.1 (0,780), Baseten Elephant-1 (0,781), Perplexity Decider Flash v1.2 (0,784) y Baseten Joey-1 (0,742), y 2,9–5,3 puntos por detrás de los otros doce (mejor: Liquid d1.2-ultra, 0,817). Tiene el mejor TREC de todos, pero sigue 8–20 puntos por detrás de todos los modelos comerciales en Banking77. v2 obtuvo 0,718 en el mismo agregado. Advertencia del autor: las tablas de v2 se midieron antes de un arreglo de muestreo, por lo que las filas de Banking77, CLINC150 y DBpedia son comparables con cautela.

## Requisitos de hardware

- VRAM: aproximadamente 7 GB de memoria GPU con el modelo base en 4-bit NF4.
- GPU: requiere GPU NVIDIA (bitsandbytes). Los ~400 ms por pregunta se midieron en una T4; no se detallan otras GPUs recomendadas.
- Cabe en GPUs de consumo con al menos 7 GB de VRAM (p. ej. RTX 3060/3070/4060 Ti 8 GB y superiores); no se proporcionan mediciones específicas para ellas.
- Despliegue: mediante el servidor OS1 (`python -m os1.server --backend os1 --model Qwen/Qwen2.5-7B-Instruct --quantize 4bit --adapter saxonx/os1-7b --calibration calibration.json`); requiere instalar `sysonebench[hf,serve]` y `bitsandbytes`. No se ha validado con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~400 ms por pregunta en una T4 (frente a ~40 ms de OS1 v1). Throughput no disponible.
- Crítico: el modelo base debe cargarse en 4-bit NF4; cargarlo en fp16 desplaza las probabilidades. Generar texto con un pipeline de `transformers` no reproduce los resultados porque el formato de prompt y la lectura de opciones forman parte del modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado agregado SysOneBench v1.0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OS1-7B v3 | LoRA sobre base de ~7B | No disponible | 0,764 | Apache-2.0 | Hugging Face (adaptador) |
| OS1 v1 | No disponible | No disponible | No disponible | No disponible | Hugging Face (saxonx/os1-v1) |
| Microsoft Decision-1.1 | No disponible | No disponible | 0,780 | No disponible (comercial) | Servicio comercial |
| Baseten Elephant-1 | No disponible | No disponible | 0,781 | No disponible (comercial) | Servicio comercial |
| Perplexity Decider Flash v1.2 | No disponible | No disponible | 0,784 | No disponible (comercial) | Servicio comercial |
| Baseten Joey-1 | No disponible | No disponible | 0,742 | No disponible (comercial) | Servicio comercial |
| Liquid d1.2-ultra | No disponible | No disponible | 0,817 | No disponible (comercial) | Servicio comercial |

OS1-7B es el único de la comparativa con pesos abiertos y licencia Apache-2.0; los modelos comerciales citados no están disponibles como descarga. La model card define OS1 v1 como la alternativa rápida (~40 ms frente a ~400 ms en T4) para guardrails de alto volumen.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe declarado.
- Idioma y dominio: es un modelo de decisión y clasificación, no un generador de texto; no debe usarse con pipelines generativos estándar.
- Cuantización obligatoria: la calibración se ajustó con el base en 4-bit NF4; cargar en fp16 invalida las probabilidades, y el 4-bit requiere GPU NVIDIA.
- Riesgo de alucinación no aplica a generación de texto, pero sí a la clasificación: tasas de error en tareas held out como SST-5 (0,537), Emotion (0,562) y Banking77 (0,743) son bajas; limitar la automatización a decisiones con umbrales Learn-then-Test.
- Riesgo de sobreajuste a los datos de entrenamiento: TREC (0,968) y Banking77 se entrenaron en v3; los resultados de estos datasets no reflejan rendimiento generalizable. El autor advierte que las tablas de v2 tienen un problema de muestreo que afecta a Banking77, CLINC150 y DBpedia.
- Sesgos: no se documentan análisis de sesgo; los datasets de entrenamiento (incluido ms_marco, TweetEval) pueden introducir sesgos de dominio y de etiquetado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct tiene su propia licencia que debe cumplirse por separado.
- Uso en producción: no se documentan throughput ni latencia fuera de una T4; el repositorio solo contiene el adaptador y `calibration.json`, y requiere el paquete `sysonebench` para funcionar.

## Enlaces

- Hugging Face: https://huggingface.co/saxonx/os1-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- OS1 v1: https://huggingface.co/saxonx/os1-v1
- Código, servidor y SDK (SysOneBench): https://github.com/GPREETHAMSAXON/sysonebench
- Benchmark SysOneBench v1.0 (tabla comercial): https://github.com/GPREETHAMSAXON/sysonebench
