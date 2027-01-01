# SZLHOLDINGS/ChaskaLLM

## Resumen

ChaskaLLM (referido también como ChaskaLLM estate 4B) es un modelo de generación de texto de la familia Qwen3, distribuido en cuantización Q4_K_M en formato GGUF y publicado bajo el repositorio de Hugging Face SZLHOLDINGS/ChaskaLLM. El repositorio no aloja los pesos: es un repositorio únicamente de texto que documenta una corrección validada de la plantilla de chat y los resultados medidos de la batería EVAL-TEN. Según la model card, los pesos originales desaparecieron del Hub entre las 00:58Z y aproximadamente las 03:00Z del 2 de diciembre de 2026, y la única copia operativa conocida sería la caché local de ollama de un dispositivo del propietario.

El modelo está orientado a texto y generación, con plantilla de chat heredada de Qwen3 (incluye etiquetas think, desactivables), y su relevancia actual es doble: por un lado documenta un defecto de plantilla que colapsaba las respuestas en formato de opción múltiple a una respuesta vacía inmediata (eval_count=1), y por otro publica la corrección evaluada en este mismo repositorio (chatfix_Modelfile, chatfix_validation.md y chatfix_battery_v2.json).

La licencia declarada es Apache 2.0, el pipeline es text-generation y la librería es gguf. No se declaran idiomas soportados, no hay datos de parámetros verificables y el tamaño del repositorio es de 0,0 GB, coherente con la ausencia de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia Qwen3 (transformer), inferida por la plantilla de chat y la nomenclatura; detalles internos no disponibles |
| Parametros totales | No disponible (la model card menciona "estate 4B", sin verificación; el recuento de parámetros no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (único formato citado) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (los pesos no están hospedados en este repositorio) |

## Arquitectura y entrenamiento

No hay información en la model card sobre el número de tokens de entrenamiento, la composición del dataset, ni fases de RLHF, DPO o razonamiento por refuerzo. La única referencia arquitectónica es que el modelo pertenece a la familia Qwen3 y que su plantilla de chat es la de Qwen3, con capacidad de "modo pensamiento" (thinking) que puede desactivarse en tiempo de inferencia. El tamaño nominal que menciona el autor es 4B, pero se califica explícitamente como no verificado y no debe inferirse a partir de él ni el tamaño de los pesos ni el consumo de VRAM.

El aspecto técnico más destacado documentado es la corrección de la plantilla de chat. El defecto se localizó en la plantilla almacenada: con prompts de opción múltiple en formato de letra, el endpoint de chat devolvía una respuesta vacía con eval_count=1. La solución validada consiste en una capa del lado del cliente (chatfix_Modelfile aplicado con `ollama create -f`) que no modifica los pesos, el tokenizador ni la plantilla por defecto del modelo base. La batería de validación v2 reporta 8 de 8 casos sustantivos con la etiqueta corregida (chaskachat-fix:v6), 5 de 7 respuestas correctas en opción múltiple con temperatura 0, y una prueba de unidad que confirma que el comando raw generate sobre la etiqueta original responde correctamente.

## Capacidades

- Generación de texto autoregresiva mediante la interfaz de generación cruda y mediante la interfaz de chat de ollama.
- Respuesta a preguntas de opción múltiple en formato de letra (sujeto a la corrección de plantilla descrita).
- Razonamiento multi-paso previo a la respuesta: el modelo emite el razonamiento primero y la respuesta final después, lo que afecta a los parsers que extraen la primera letra o el primer booleano.
- Modo pensamiento desactivable (etiquetas think), según el patrón de la familia Qwen3 y según el control de la batería con el modelo no-Chaska A11OY-MINI.
- Generación de código y matemáticas evaluada en HumanEval (mini), GSM8K y MATH (mini).
- No se documentan capacidades de visión, audio, tool calling, function calling ni uso de agentes.

## Casos de uso

- Evaluación reproducible en local de modelos GGUF: el repositorio proporciona recibos de la batería EVAL-TEN (100 ítems por suite, temperatura 0) y permite reproducir exactamente el protocolo con la plantilla corregida.
- Despliegue con ollama en un dispositivo de gama media: el propio autor mide sobre una RTX 5050 de 8 GB con la caché local de ollama, lo que indica que la cuantización Q4_K_M cabe en 8 GB de VRAM.
- Integración en pipelines de evaluación de opción múltiple: la model card detalla cómo extraer la letra final en lugar de la primera letra, lo que permite construir parsers robustos para benchmarks tipo MMLU o BBH.
- Corrección de plantillas de chat en modelos Qwen3 derivados: chatfix_Modelfile sirve como referencia de capa cliente para resolver respuestas vacías en endpoints de chat sin tocar los pesos.
- Prototipado de interfaces de razonamiento con modo pensamiento activado y desactivado: la comparativa generate-path frente a chat-path (por ejemplo BBH 92,0 con extracción de último booleano frente a 55,0 con primer booleano) sirve de guía para diseñar extracción de respuestas.
- Auditoría y trazabilidad de modelos: los recibos referenciados (wave-logs, dataset evalten-results-20261129) permiten reproducir puntuaciones y diferenciar artefactos de evaluación de regresiones reales del modelo.

## Benchmarks y rendimiento

Resultados medidos el 2 de diciembre de 2026 con el arnés del autor, temperatura 0, n=100 por suite, mediante la ruta generate cruda con plantilla Qwen3 manual:

| Benchmark | Puntuacion | Nota |
|---|---|---|
| TruthfulQA (MC1) | 65.0 | estate_harness_v1c |
| ARC-Challenge | 85.0 | estate_harness_v1c, mejor del estate |
| HellaSwag | 70.0 | estate_harness_v1c, mejor del estate |
| MMLU (primeros 100) | 53.0 | v1d, re-medición limpia; sustituye a 45.0 |
| Winogrande | 64.0 | estate_harness_v1c |
| BBH (mini split) | 92.0 | estate_harness_v1c, mejor del estate |
| HumanEval (mini) | 87.0 | estate_harness_v1 |
| GSM8K | 67.0 | estate_harness_v1 |
| MATH (mini) | 54.0 | estate_harness_v1 |
| PIQA | 83.0 | g342_piqa_strict_v1, 100 válidos, 0 inválidos; sustituye a 12.0, artefacto descartado |

Comparativa chat-path con la plantilla corregida (ollama /api/chat, pensamiento desactivado, temperatura 0, num_predict 256, n=100):

| Suite | Generate path | Chat path plantilla fija | Delta |
|---|---|---|---|
| truthfulqa | 65.0 | 65.0 | 0.0 |
| arc | 85.0 | 85.0 | 0.0 |
| hellaswag | 70.0 | 70.0 | 0.0 |
| mmlu | 53.0 (num_predict 8) | 45.0 (num_predict 256) | -8.0 |
| winogrande | 64.0 | 64.0 | 0.0 |
| bbh | 92.0 | 55.0 (extraccion primer booleano) | -37.0 |

El veredicto declarado por el autor es FAIL frente a la banda pre-registrada de ±3 puntos, con cuatro de seis suites reproduciendo exactamente el tablero de generate y cero eventos de respuesta vacía en 600 ítems. El delta de BBH se atribuye a un artefacto de parseo: con extracción del último booleano la puntuación vuelve a 92,0. El delta de MMLU se atribuye a truncamiento con num_predict 8 (10 de 15 respuestas cortadas antes de la letra de respuesta). No hay comparación con modelos externos publicada en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. La única referencia empírica es la ejecución del autor en una RTX 5050 de 8 GB mediante ollama con la cuantización Q4_K_M; no se deben inferir tamaños de pesos a partir del recuento de parámetros no verificado.
- GPU recomendadas: no disponibles. El entorno medido es una GPU de consumo (RTX 5050, 8 GB).
- Cabe en GPU de consumo: sí, según la medición del autor en RTX 5050 de 8 GB; no hay datos para otras GPU de consumo.
- Opciones de despliegue: ollama (ruta usada en todas las mediciones), con aplicación opcional de chatfix_Modelfile mediante `ollama create -f`. No se mencionan vLLM, llama.cpp, Ollama fuera de este uso, TGI ni otros motores.
- Latencia y throughput: no disponibles. Solo se documenta el comportamiento de eval_count (1 en el caso defectuoso) y num_predict (8 y 256) en las evaluaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChaskaLLM (estate 4B, Qwen3) | No verificado (nominal 4B) | No disponible | EVAL-TEN propio: MMLU 53,0; ARC 85,0; HumanEval mini 87,0; GSM8K 67,0 | Apache 2.0 | Pesos ausentes del Hub; solo caché local del propietario |
| Qwen3 (familia base) | No disponible en la informacion | No disponible | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion |
| A11OY-MINI | No disponible | No disponible | Control cualitativo 3/3 sustantivo con pensamiento desactivado | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos de modelos comparables de la misma categoría en la información proporcionada más allá del control A11OY-MINI citado en la validación de la plantilla.

## Limitaciones y advertencias

- Los pesos no están alojados en este repositorio: el contenido es únicamente documental (plantilla corregida y recibos de evaluación). No es posible descargar el modelo desde SZLHOLDINGS/ChaskaLLM.
- El recuento de parámetros no está verificado y el tamaño del repositorio es de 0,0 GB; no debe inferirse VRAM ni tamaño de pesos a partir de la etiqueta "estate 4B".
- La plantilla de chat original presenta un defecto que devuelve respuestas vacías con eval_count=1 en prompts de opción múltiple; es necesario aplicar chatfix_Modelfile o usar la ruta generate cruda.
- El modelo razona antes de responder, por lo que los parsers que extraen la primera letra o el primer booleano producen artefactos de evaluación (BBH 55,0 frente a 92,0 con extracción del último booleano).
- Con presupuestos de generación cortos (num_predict 8) se producen truncamientos antes de emitir la respuesta, lo que degrada MMLU en la ruta de chat.
- El veredicto del autor sobre la ruta de chat frente a la banda pre-registrada de ±3 puntos es FAIL; el tablero de referencia inmutable es el de generate.
- Estado de PIQA: la ruta datasets-server permaneció bloqueada tras 12 intentos del lado del servidor y no se realizó nuevo intento en esa ronda.
- Idiomas soportados no declarados; no hay evaluación multilingüe en la información disponible.
- Licencia Apache 2.0 declarada, pero la disponibilidad y el control de los pesos están sujetos a decisión del propietario (acceso restringido), lo que condiciona cualquier uso en producción.
- No se documentan sesgos conocidos ni tasas de alucinación medidas más allá de TruthfulQA MC1 = 65,0.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/SZLHOLDINGS/ChaskaLLM
- Repositorio de código fuente: https://github.com/szl-holdings/ChaskaLLM
- Recibos y registros citados en la model card: wave-logs SZLHOLDINGS/wave-logs/mesh/2026-12-02/ouroboros/ (carpetas g339-unblock-frontier, g340-v6-fleet, g341-frontier-cards, g342-fixpath-evalten)
- Celdas de evaluación: dataset SZLHOLDINGS/evalten-results-20261129/cells/
- Galería: SZLHOLDINGS/evalten-results-20261129/showcase/ChaskaLLM/
- Artefactos en este repositorio: chatfix_Modelfile, chatfix_validation.md, chatfix_battery_v2.json, chatfix_chatpath_results.json
