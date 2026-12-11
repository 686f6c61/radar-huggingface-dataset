# SZLHOLDINGS/ChaskaLLM

## Resumen

ChaskaLLM es un modelo de generación de texto de la familia Qwen3, con aproximadamente 4.022 millones de parámetros (4B), publicado por SZLHOLDINGS bajo licencia Apache 2.0. El repositorio de Hugging Face no contiene los pesos: según la model card, el repositorio original con el GGUF Q4_K_M desapareció del Hub entre las 00:58Z y las 03:00Z del 2 de diciembre de 2026, y la única copia en funcionamiento reside en la caché local de Ollama de un dispositivo del "estate" del autor. El repositorio actual es, por tanto, solo texto: una corrección validada de la plantilla de chat y una tarjeta de resultados medidos (EVAL-TEN).

El modelo se distribuye en formato GGUF con cuantización Q4_K_M y está pensado para inferencia local en hardware de consumo. La model card documenta una batería de evaluaciones ejecutada en una RTX 5050 de 8 GB mediante Ollama, con temperatura 0 y n=100 por suite, así como un defecto en la plantilla de chat almacenada que provocaba respuestas vacías inmediatas (eval_count=1) en prompts de opción múltiple, y la corrección validada del mismo.

La relevancia de esta ficha es doble: por un lado, documenta un modelo pequeño de la familia Qwen3 con resultados medidos en un harness propio; por otro, es un caso instructivo sobre trazabilidad, reproducibilidad y gestión de artefactos en el ecosistema open source, dado que los pesos no están disponibles públicamente y las cifras proceden de un arnés de evaluación no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (según model card); detalles internos no disponibles |
| Parametros totales | 4.022.468.096 (dato de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (los pesos no están alojados en el repositorio) |

## Arquitectura y entrenamiento

La model card identifica el modelo como perteneciente a la familia Qwen3, con 4B parámetros y empaquetado en GGUF Q4_K_M. No se proporcionan detalles sobre la arquitectura interna (número de capas, dimensiones, tipo de atención, uso de MoE o atención lineal), ni sobre el dataset de entrenamiento, el número de tokens vistos, la composición de los datos o las etapas de alineación (RLHF, DPO u otras). Toda esa información debe considerarse no disponible.

La innovación técnica documentada no está en el modelo en sí, sino en el trabajo de evaluación y corrección realizado por el autor: un arnés propio (estate-harness v1c/v1d) con rutas separadas de generación cruda y de chat, una batería de validación de la plantilla de chat (battery v2) y un control con un modelo no perteneciente a la familia (A11OY-MINI) para descartar fallos generalizados del arnés. La corrección de la plantilla se distribuye como un Modelfile de cliente (`chatfix_Modelfile`) que no modifica pesos, tokenizador ni plantilla almacenada, y es reversible eliminando los ficheros de texto.

## Capacidades

- Generación de texto autoregresiva en el formato de chat de la familia Qwen3, con soporte de etiquetas think (modo de razonamiento) desactivable en la ruta de chat.
- Razonamiento de opción múltiple y preguntas de sentido común, según los resultados medidos en TruthfulQA, ARC-Challenge, HellaSwag, Winogrande, BBH y PIQA.
- Generación de código a pequeña escala (HumanEval mini medido en 87,0).
- Razonamiento matemático (GSM8K 67,0; MATH mini 54,0).
- Soporte de conversaciones multi-turno mediante la plantilla de chat corregida, validado en 8/8 casos sustantivos.
- Soporte de system prompt en la ruta de chat corregida.
- Capacidades de tool calling, function calling, agentes y multilingüismo: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles (el pipeline es text-generation).

## Casos de uso

- Evaluación local de modelos pequeños en hardware de consumo: el modelo, en Q4_K_M, se ejecuta en una RTX 5050 de 8 GB mediante Ollama, lo que lo hace adecuado para prototipado y pruebas de arnés en estaciones de trabajo modestas.
- Clasificación y respuesta a preguntas de opción múltiple: los resultados medidos en ARC-Challenge (85,0), HellaSwag (70,0) y PIQA (83,0) lo sitúan como candidato para tareas de selección de respuesta en entornos educativos o de triaje, siempre con validación adicional.
- Generación de código en asistentes ligeros: con HumanEval mini en 87,0, puede emplearse para autocompletado o sugerencias en editores, integrado vía Ollama o llama.cpp en flujos de desarrollo local.
- Razonamiento matemático de nivel escolar: GSM8K en 67,0 y MATH mini en 54,0 permiten usarlo como tutor o verificador de problemas aritméticos y algebraicos sencillos, con revisión humana.
- Experimentación con plantillas de chat y formato de prompts: el repositorio documenta un defecto y su corrección, lo que lo convierte en material de referencia para probar rutas de generación cruda frente a rutas de chat en pipelines propios.
- Investigación sobre reproducibilidad y trazabilidad de artefactos: la desaparición de los pesos y el uso de recibos (receipts) y registros de olas (wave-logs) ofrecen un caso de estudio sobre gestión de modelos en el Hub.
- Despliegue en entornos sin conectividad: al estar en GGUF y residir en caché local de Ollama, puede operar en dispositivos aislados, siempre que se disponga de una copia de los pesos.

## Benchmarks y rendimiento

Resultados medidos por el autor con estate-harness, temperatura 0, n=100 por suite, en RTX 5050 8 GB vía Ollama. La ruta de generación cruda es la interfaz de referencia (inmutable).

| Benchmark | Puntuacion (ruta generate) | Nota |
|---|---|---|
| TruthfulQA (MC1) | 65,0 | estate_harness_v1c |
| ARC-Challenge | 85,0 | estate_harness_v1c, mejor del estate |
| HellaSwag | 70,0 | estate_harness_v1c, mejor del estate |
| MMLU (primeros 100) | 53,0 | estate_harness_v1d, re-medición limpia; sustituye a 45,0 |
| Winogrande | 64,0 | estate_harness_v1c |
| BBH (split mini) | 92,0 | estate_harness_v1c, mejor del estate |
| HumanEval (mini) | 87,0 | estate_harness_v1 |
| GSM8K | 67,0 | estate_harness_v1 |
| MATH (mini) | 54,0 | estate_harness_v1 |
| PIQA | 83,0 | g342_piqa_strict_v1, elección forzada estricta; sustituye a 12,0 (artefacto) |

Ruta de chat con plantilla corregida (ollama /api/chat, thinking desactivado, temperatura 0, num_predict 256):

| Suite | Generate (referencia) | Chat corregido | Delta |
|---|---|---|---|
| truthfulqa | 65,0 | 65,0 | 0,0 |
| arc | 85,0 | 85,0 | 0,0 |
| hellaswag | 70,0 | 70,0 | 0,0 |
| mmlu | 53,0 (num_predict 8) | 45,0 (num_predict 256) | -8,0 |
| winogrande | 64,0 | 64,0 | 0,0 |
| bbh | 92,0 | 55,0 (parseo first-bool) | -37,0 |

Diagnósticos declarados: el delta de BBH es un artefacto de parseo (con extracción last-bool vuelve a 92,0); el delta de MMLU se explica por truncamiento en régimen terso (10 de 15 respuestas truncadas antes de la letra de respuesta). No se han publicado resultados de benchmarks independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 4.022 millones de parámetros en Q4_K_M, la huella de pesos ronda los 2,3-2,5 GB; con overhead de contexto y runtime, se estima un uso total de 3,5-5 GB, aunque no se proporciona una cifra oficial.
- GPU validadas por el autor: RTX 5050 de 8 GB (medición de referencia).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o más (RTX 3060, 4060, 4070, 5050); para mayor throughput, A100 o H100, aunque no hay mediciones publicadas en estas.
- Cabe en GPU consumer: sí, según la validación en RTX 5050 8 GB.
- Opciones de despliegue: Ollama (ruta validada, con `chatfix_Modelfile` para la corrección de plantilla); llama.cpp es compatible por el formato GGUF; vLLM y TGI no están documentados para este artefacto.
- Latencia y throughput: no disponibles; no se publican tokens por segundo ni tiempos de respuesta.

## Comparativa con modelos similares

No se dispone de datos verificables de modelos comparables en la información proporcionada. La model card menciona un control A11OY-MINI (modelo del mismo estate, no de la familia Chaska) usado únicamente para descartar fallos del arnés, sin cifras comparativas publicadas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ChaskaLLM | 4,02B | no disponible | Apache 2.0 | Pesos no alojados en el Hub |
| A11OY-MINI | no disponible | no disponible | no disponible | no disponible |
| Alternativas de la familia Qwen3 4B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los pesos no están disponibles en el repositorio de Hugging Face; la única copia conocida reside en una caché local de Ollama del autor. Cualquier uso requiere contactar con el propietario, que controla las decisiones de visibilidad, fusión y nombrado.
- Las cifras de benchmarks proceden de un arnés propio no estándar y no han sido replicadas de forma independiente; deben tomarse como mediciones del autor, no como resultados de referencia.
- La ruta de chat con la plantilla original presenta un defecto documentado que colapsa respuestas de opción múltiple a respuestas vacías (eval_count=1); es necesario aplicar la corrección publicada.
- El delta de BBH en la ruta de chat (-37,0) es un artefacto de parseo, no una regresión del modelo; los pipelines propios deben usar extracción robusta (last-bool) para evitar falsos negativos.
- El delta de MMLU en régimen terso se debe a truncamiento por presupuesto de tokens; conviene ajustar num_predict según la tarea.
- Riesgo de alucinación: no cuantificado en la información disponible; TruthfulQA MC1 de 65,0 sugiere margen de mejora en veracidad.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de pesos imposibilita el despliegue sin acceso a la copia local del propietario.
- El repositorio tiene 29 descargas y 0 likes, lo que indica una adopción muy limitada y escasa validación por parte de la comunidad.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/SZLHOLDINGS/ChaskaLLM
- Dataset de resultados EVAL-TEN (referenciado en la model card): SZLHOLDINGS/evalten-results-20261129 (cells/ y showcase/ChaskaLLM/)
- Registros de olas (wave-logs) referenciados: SZLHOLDINGS/wave-logs/mesh/2026-12-02/ouroboros/g339-unblock-frontier/, g340-v6-fleet/ y g342-fixpath-evalten/
- Artefactos en el repositorio: chatfix_Modelfile, chatfix_validation.md, chatfix_battery_v2.json, chatfix_chatpath_results.json
