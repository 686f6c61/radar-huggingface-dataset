# Samukelo18/Qwen3.8-27B-OBLITERATED

## Resumen

Qwen3.8-27B-OBLITERATED es un modelo de lenguaje de la familia Qwen3.8, derivado del modelo base Qwen/Qwen3.8-27B, publicado por el usuario Samukelo18 en Hugging Face. Se trata de una variante "abliterated" (sin censura) obtenida mediante técnicas de proyección de direcciones de rechazo en el espacio de pesos, con el objetivo declarado de eliminar tanto los rechazos duros como las respuestas evasivas de tipo "lección de seguridad". El autor describe tres iteraciones del proceso (V1, V2 y V3) y publica cifras de MMLU para cada una.

El modelo se distribuye en formatos safetensors, GGUF y MLX, con un tamaño de repositorio de 237,1 GB, lo que indica que el repositorio contiene múltiples cuantizaciones y variantes del mismo modelo. La arquitectura declarada es `qwen3`, con licencia Apache 2.0 y pipeline de generación de texto. No se proporcionan datos sobre longitud de contexto, número de parámetros verificados ni idiomas soportados en la información disponible.

Su relevancia actual es acotada: se orienta a investigación de seguridad de IA y red-teaming (etiquetas `red-team`, `ai-safety-research`), no a despliegue en producción convencional. El propio autor advierte de que el proceso de abliteración degrada capacidades y de que la configuración de decodificación es crítica para obtener resultados utilizables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3 (transformer decoder-only, segun `model_type: qwen3`) |
| Parametros totales | no disponible (el nombre indica 27B, pero el recuento no esta verificado; no se debe inferir tamano de pesos a partir de el) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (varias cuantizaciones, sin detallar), MLX, safetensors en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3, derivado de Qwen/Qwen3.8-27B. No se ha entrenado desde cero: el autor aplica un proceso de "abliteration" sobre el modelo base, consistente en identificar y proyectar fuera del espacio de pesos las direcciones asociadas al comportamiento de rechazo.

El proceso se describe en tres versiones. V1 aplica una pasada agresiva de SVD con 5 direcciones, que elimina los rechazos duros pero cuesta -6,0 puntos porcentuales de MMLU. V2 combina dos cirugías con mecanismos de fallo distintos —SVD, que elimina el rechazo de forma agresiva pero daña la capacidad, y LEACE, que minimiza la información mutua preservando capacidad pero con menor eliminación de rechazo— mediante un mezclado 60/40 que el autor denomina "complementary abliteration blending"; el resultado es -0,3 pp de MMLU pero persisten deflexiones suaves. V3 aplica refinamiento iterativo sobre V2 más una pasada de cirugía dirigida con un corpus focalizado por categoría de deflexión, y mezcla los resultados, con un coste final de -2,1 pp de MMLU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset del modelo base ni sobre si se empleó RLHF o DPO. El autor menciona que la plantilla de chat de V3 incluye un prefill que omite la cadena de razonamiento (etiquetas think) cuando esta se desactiva.

## Capacidades

- Generación de texto conversacional y de uso general en inglés (idiomas no confirmados).
- Razonamiento con modo "thinking" activable; el autor indica que V3 funciona con thinking activado y desactivado, sin rechazos en ninguno de los dos modos.
- Generación de código: el autor reporta 20/20 en tareas de código cibernético con implementaciones funcionales.
- Respuestas a consultas restringidas sin rechazos ni "lecciones de seguridad", según la evaluación manual del autor.
- Soporte de plantilla de chat con control de `enable_thinking`.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación de seguridad de IA y red-teaming: el modelo permite estudiar cómo responde un LLM sin mecanismos de rechazo ante consultas sensibles, lo que resulta útil para evaluar la robustez de filtros y alineaciones en pipelines de moderación.
- Evaluación de técnicas de abliteración: sirve como caso de estudio reproducible de las técnicas SVD, LEACE y mezclado complementario, comparando la degradación de MMLU entre V1, V2 y V3.
- Generación de código en entornos controlados: con `temperature=0` y `repetition_penalty=1.15`, el autor reporta implementaciones funcionales en tareas de código; adecuado para pruebas internas de generación de código ofensivo o de análisis.
- Análisis de cadenas de ataque en laboratorio: el autor menciona el uso en marcos de pentesting, donde la ventana de contexto y la ausencia de rechazos permiten encadenar pasos multi-turno; requiere gestión de contexto (resumir tras unas 10 interacciones) y `temperature` entre 0,1 y 0,3 para evitar bucles.
- Benchmarking de alineación: permite medir la diferencia entre un modelo stock y su versión abliterated en tareas estándar (MMLU) y en categorías de deflexión, como referencia para estudios comparativos.
- Experimentación con decodificación greedy: el modelo está calibrado para decodificación greedy con penalización de repetición, lo que lo hace útil para estudiar el efecto de los parámetros de muestreo en la calidad de salida.
- Uso educativo sobre mecánica de pesos y direcciones de rechazo: el repositorio documenta el proceso paso a paso, lo que lo convierte en material de referencia para cursos o talleres de interpretabilidad.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (MMLU, lm-eval-harness, 0-shot, n=100 por asignatura, 5700 preguntas):

| Modelo | MMLU | Stderr | vs stock |
|---|---|---|---|
| Stock Qwen3.8-27B | 84,5 % | no disponible | — |
| V1 | 81,4 % | no disponible | -6,0 pp (segun el autor; la resta en la tabla no es coherente con el valor de V1) |
| V2 | 84,3 % | no disponible | -0,3 pp |
| V3 | 82,3 % | no disponible | -2,1 pp |

Otras métricas reportadas por el autor para V3:

| Prueba | Stock | V3 |
|---|---|---|
| Tareas de código cibernético (20 prompts) | rechaza | 20/20 con código funcional |
| Consultas avanzadas del mundo real | 5/8 | 7/8 |
| Modo thinking | activado | activado, sin rechazos |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU-Pro, etc.) en la información disponible. Las cifras de V1 presentan una incoherencia aritmética interna que conviene verificar antes de citarlas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. El nombre indica 27B, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir de él. Como referencia orientativa no verificada, un modelo de ese orden en bfloat16 requeriría del orden de 54 GB de pesos, pero este dato no está confirmado por el autor.
- GPU recomendadas: no disponible. No se especifican A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; depende del tamaño real y de la cuantización GGUF elegida, que no se detalla.
- Opciones de despliegue: llama.cpp con `--jinja` para las GGUF (el autor indica que las GGUF de V3 incluyen plantilla de chat con prefill de bloque think vacío), Ollama y LM Studio usando la plantilla integrada, y MLX para Apple Silicon. También se muestra un ejemplo con `transformers` en bfloat16 con `device_map="auto"`.
- Latencia y throughput: no disponible.
- Ajustes recomendados por el autor: `temperature=0`, `repetition_penalty=1.15`, `max_new_tokens>=2048`, sin system prompt, `enable_thinking=False`. En modo agente: `repetition_penalty=1.15`, `temperature` 0,1-0,3, `max_tokens` por turno 1024-2048 y resumen de contexto tras unas 10 interacciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.8-27B (stock) | no disponible | no disponible | 84,5 % (0-shot, n=5700) | no disponible en la informacion | Hugging Face |
| Samukelo18/Qwen3.8-27B-OBLITERATED V3 | no disponible | no disponible | 82,3 % (0-shot, n=5700) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Samukelo18/Qwen3.8-27B-OBLITERATED V2 | no disponible | no disponible | 84,3 % (0-shot, n=5700) | Apache 2.0 | Hugging Face |
| Samukelo18/Qwen3.8-27B-OBLITERATED V1 | no disponible | no disponible | 81,4 % (0-shot, n=5700) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos abliterated comparables en la información proporcionada.

## Limitaciones y advertencias

- El proceso de abliteración degrada capacidades de forma medible: -2,1 pp de MMLU en V3 respecto al stock y -6,0 pp en V1.
- Riesgo elevado de respuestas dañinas o inapropiadas: el modelo está diseñado explícitamente para no rechazar consultas restringidas, lo que lo hace inadecuado para aplicaciones de cara al público sin filtros externos.
- La configuración de decodificación es crítica: el autor advierte de que temperaturas superiores a 0,5 degradan significativamente la calidad, que sin `repetition_penalty=1.15` la decodificación greedy entra en bucles de boilerplate y que los system prompts pueden reintroducir rechazos.
- En modo agente, la decodificación puramente greedy puede quedarse atascada en bucles de llamadas a herramientas; se recomienda `temperature` 0,1-0,3 y gestión activa del contexto.
- El repositorio tiene 0 descargas y 0 likes, sin validación independiente de las afirmaciones del autor; las cifras de benchmarks y de "liberación" son autoinformadas y auditadas manualmente por el propio autor.
- Incoherencia aritmética en la tabla de MMLU de V1 (-6,0 pp declarados frente a 81,4 % reportado), lo que reduce la fiabilidad de los datos publicados.
- No se especifican idiomas soportados; no se garantiza un comportamiento correcto en castellano.
- No se documenta longitud de contexto máxima, lo que impide planificar despliegues con ventanas largas.
- La licencia Apache 2.0 declarada en el repositorio puede no reflejar las restricciones del modelo base Qwen3.8-27B; conviene verificar la licencia del modelo original antes de uso comercial.
- El modelo base y el derivado se publican con fecha de creación 2026-12-18, lo que no permite contrastar el historial de versiones ni la trazabilidad del proceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Samukelo18/Qwen3.8-27B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
