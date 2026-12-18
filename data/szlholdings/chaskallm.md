# SZLHOLDINGS/ChaskaLLM

## Resumen

ChaskaLLM es un modelo de generacion de texto de la familia Qwen3, con un tamano de 4B parametros y cuantizacion Q4_K_M en formato GGUF, publicado por SZLHOLDINGS bajo licencia Apache 2.0. El repositorio de Hugging Face no aloja los pesos: segun la propia model card, el repositorio original desaparecio del Hub el 2 de diciembre de 2026 y la unica copia operativa de los pesos reside en la cache local de Ollama de un dispositivo del autor. El contenido del repositorio es exclusivamente textual: una correccion validada de la plantilla de chat y una tarjeta con resultados de evaluacion medidos.

El modelo resuelve generacion de texto general, razonamiento y respuesta a preguntas de opcion multiple, y su relevancia actual es limitada: la ausencia de pesos publicados impide su uso o replicacion por terceros, y las metricas disponibles provienen de un arnes de evaluacion privado ("estate-harness") con n=100 por suite, no de evaluaciones estandar publicadas. La model card documenta un defecto en la plantilla de chat almacenada que colapsaba las respuestas a opcion multiple en respuestas vacias, y una correccion validada mediante un Modelfile de cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia Qwen3 (transformer); detalles internos no disponibles |
| Parametros totales | 4B (segun el titulo de la model card, "estate 4B, qwen3-family") |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos no alojados en el repositorio) |

## Arquitectura y entrenamiento

La model card identifica el modelo como perteneciente a la familia Qwen3 con 4B parametros y cuantizacion Q4_K_M, pero no proporciona detalles sobre la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. No se documenta ninguna innovacion tecnica especifica mas alla de la correccion de la plantilla de chat.

El unico artefacto tecnico documentado es un Modelfile de cliente (`chatfix_Modelfile`) que corrige la plantilla de chat almacenada. Segun la model card, la plantilla original colapsaba las peticiones de opcion multiple a una respuesta vacia inmediata (eval_count=1). La correccion se valido con una bateria de 8 casos (8/8 sustantivos, 5/7 correctos en opcion multiple a temperatura 0) y no modifica pesos, tokenizador ni la plantilla almacenada. El repositorio incluye ademas `chatfix_validation.md` y `chatfix_battery_v2.json` con las recepciones de la validacion.

## Capacidades

- Generacion de texto autoregresiva en ingles (idiomas no declarados explicitamente).
- Razonamiento y respuesta a preguntas de opcion multiple: el modelo razona primero y emite la respuesta final al final, segun los diagnosticos de la model card.
- Codigo: HumanEval (mini) con 87.0 en el arnes del autor.
- Matematicas: GSM8K con 67.0 y MATH (mini) con 54.0.
- Razonamiento multi-paso: BBH (mini split) con 92.0 en la ruta generate.
- Modo de razonamiento con etiquetas think: la model card menciona que el modelo puede operar con "thinking disabled" en el control de A11OY-MINI, lo que implica soporte de etiquetas think en la familia.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Evaluacion de modelos de 4B en hardware de consumo: el modelo cabe en una GPU RTX 5050 de 8 GB via Ollama con cuantizacion Q4_K_M, segun la model card, lo que permite experimentar con inferencia local de un modelo de la familia Qwen3 en equipos modestos.
- Generacion de texto general en ingles: puede emplearse para tareas de continuacion de texto y respuesta a preguntas simples en entornos locales donde no se requiere acceso a la nube.
- Razonamiento de opcion multiple: los resultados en ARC-Challenge (85.0), HellaSwag (70.0) y BBH (92.0) sugieren utilidad en tareas de seleccion de respuesta, siempre que se use la plantilla de chat corregida o la ruta generate.
- Generacion de codigo asistida: con HumanEval (mini) de 87.0, puede emplearse como asistente de autocompletado o generacion de funciones en un entorno de desarrollo local, aunque no se documenta tool calling.
- Resolucion de problemas matematicos de nivel escolar: GSM8K de 67.0 lo hace adecuado para prototipos de tutoria o verificacion de ejercicios, con supervision humana.
- Investigacion sobre defectos de plantillas de chat: el repositorio documenta un caso real de defecto en plantilla de chat y su correccion, util como referencia para diagnosticar problemas similares en despliegues con Ollama.

## Benchmarks y rendimiento

Resultados medidos por el autor con "estate-harness" en un dispositivo con RTX 5050 de 8 GB via Ollama, temperatura 0, n=100 por suite. La ruta de referencia es la generate con plantilla Qwen3 manual.

| Benchmark | Puntuacion (ruta generate) | Nota |
|---|---|---|
| TruthfulQA (MC1) | 65.0 | estate_harness_v1c |
| ARC-Challenge | 85.0 | estate_harness_v1c |
| HellaSwag | 70.0 | estate_harness_v1c |
| MMLU (primeros 100) | 53.0 | re-medicion limpia v1d; sustituye a 45.0 |
| Winogrande | 64.0 | estate_harness_v1c |
| BBH (mini split) | 92.0 | estate_harness_v1c |
| HumanEval (mini) | 87.0 | estate_harness_v1 |
| GSM8K | 67.0 | estate_harness_v1 |
| MATH (mini) | 54.0 | estate_harness_v1 |
| PIQA | 83.0 | medicion estricta g342_piqa_strict_v1 |

Ruta chat con plantilla corregida (ollama /api/chat, thinking disabled, num_predict 256):

| Suite | Generate | Chat corregida | Delta |
|---|---|---|---|
| truthfulqa | 65.0 | 65.0 | 0.0 |
| arc | 85.0 | 85.0 | 0.0 |
| hellaswag | 70.0 | 70.0 | 0.0 |
| mmlu | 53.0 | 45.0 | -8.0 |
| winogrande | 64.0 | 64.0 | 0.0 |
| bbh | 92.0 | 55.0 | -37.0 |

El autor atribuye el delta de BBH a un artefacto de parseo (el modelo emite el booleano final al final del razonamiento y la extraccion v1 captura booleanos intermedios; con extraccion last-bool la puntuacion vuelve a 92.0). El delta de MMLU se atribuye a truncamiento por presupuesto de tokens en regimen terse (num_predict 8). No hay resultados de benchmarks publicados por terceros ni comparaciones con modelos de referencia en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 4B parametros en Q4_K_M, el modelo se ejecuto en una GPU RTX 5050 de 8 GB via Ollama segun la model card.
- GPU recomendadas: no disponibles; la unica referencia es la RTX 5050 de 8 GB del entorno del autor.
- Cabe en GPU de consumo: si, segun la medicion en RTX 5050 de 8 GB.
- Opciones de despliegue: Ollama (unico entorno documentado, con el Modelfile `chatfix_Modelfile` para la correccion de plantilla). No se documentan vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Pesos disponibles | Notas |
|---|---|---|---|---|---|
| ChaskaLLM | 4B | No disponible | Apache 2.0 | No (desaparecidos del Hub) | Familia Qwen3, GGUF Q4_K_M, metricas del arnes privado del autor |
| Qwen3 4B (referencia de familia) | 4B | No disponible en esta ficha | Apache 2.0 | Si, en el Hub de Qwen | Mismo linaje declarado; no se dispone de comparacion directa de metricas |
| Otros modelos 4B GGUF | 4B | No disponible | Variable | Si | No disponible comparacion concreta en la informacion proporcionada |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada. El unico control mencionado es A11OY-MINI, un modelo del mismo entorno del autor, sin datos comparativos publicados.

## Limitaciones y advertencias

- Los pesos no estan alojados en el repositorio de Hugging Face; el repositorio original desaparecio del Hub el 2 de diciembre de 2026 y la unica copia operativa esta en la cache local de Ollama del autor. No es posible descargar ni replicar el modelo desde el Hub.
- Las metricas provienen de un arnes de evaluacion privado ("estate-harness") con n=100 por suite y sin publicacion de codigo ni datasets de evaluacion; no son comparables directamente con resultados de benchmarks estandar publicados.
- La plantilla de chat almacenada presenta un defecto documentado que colapsa las respuestas a opcion multiple en respuestas vacias; requiere aplicar el Modelfile de cliente o usar la ruta generate.
- El delta de BBH (-37.0) en la ruta chat se atribuye a un artefacto de parseo, pero la model card reconoce que la ruta chat falla la banda de +/-3 puntos pre-registrada.
- El delta de MMLU en regimen terse (-14.0 respecto a la ruta generate) se atribuye a truncamiento por presupuesto de tokens.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de idioma; los idiomas soportados figuran como no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de pesos publicados impide ejercerla en la practica.
- El alcance del recuento de parametros no esta verificado; el tamano de 4B proviene del titulo de la model card.
- El tamano del repositorio es 0.0 GB, coherente con la ausencia de pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/ChaskaLLM
- Repositorio fuente en GitHub: https://github.com/szl-holdings/ChaskaLLM
- Artefactos citados en la model card (no enlazados directamente): `chatfix_Modelfile`, `chatfix_validation.md`, `chatfix_battery_v2.json`, `chatfix_chatpath_results.json`
- Recepciones y registros citados: wave-logs `SZLHOLDINGS/wave-logs/mesh/2026-12-02/ouroboros/g339-unblock-frontier/`, `g340-v6-fleet/`, `g341-frontier-cards/`, `g342-fixpath-evalten/`
- Dataset de celdas de evaluacion citado: `SZLHOLDINGS/evalten-results-20261129/cells/` y `SZLHOLDINGS/evalten-results-20261129/showcase/ChaskaLLM/`
