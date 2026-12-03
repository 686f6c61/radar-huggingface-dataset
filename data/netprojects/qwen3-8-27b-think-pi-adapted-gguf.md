# netprojects/Qwen3.8-27B-think-pi-adapted-GGUF

## Resumen

Qwen3.8-27B-think-pi-adapted-GGUF es la versión cuantizada en formato GGUF para llama.cpp de un adaptador LoRA entrenado por harness-hub sobre el modelo base Qwen/Qwen3.8-27B. El adaptador se ha fusionado directamente en los pesos del modelo base y se ha convertido a GGUF, de modo que puede ejecutarse sin necesidad de cargar el LoRA por separado mediante `--lora`. El resultado es un modelo listo para usar en llama.cpp, LM Studio y Ollama, con soporte de entrada de imágenes a través del proyector multimodal `mmproj`.

El modelo pertenece a la familia Qwen3.8, con 27.320.697.856 parámetros totales (aproximadamente 27,3 mil millones), y está especializado en tareas de agente de programación. El adaptador se entrenó con aprendizaje por refuerzo (AsyncGRPO en TRL) dentro del agente de programación pi, con el modo de razonamiento (thinking) activado, a esfuerzo de razonamiento xhigh y con un límite de salida de 32.768 tokens. Se liberó el checkpoint del paso 90, elegido entre los pasos 70, 90, 120 y 150.

La relevancia de esta ficha radica en que el adaptador consigue resultados equivalentes a los del modelo base con razonamiento activado en tareas de ingeniería de software, pero con un consumo de tokens de salida notablemente menor: aproximadamente un 42 % menos en SWE-bench Pro (media) y un 35 % menos en Terminal-Bench 2.1 (mediana) en comparación con el adaptador pi-adapted con thinking activado. Esta reducción de tokens se traduce directamente en menor latencia y menor coste de inferencia en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8) con capa de predicción multi-token (MTP) |
| Parámetros totales | 27.320.697.856 (27,3 mil millones) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 131.072 tokens configurados en llama-server (`-c 131072`); no se especifica el máximo nativo del modelo base |
| Tipos de cuantización | Q4_K_M (16,8 GB), Q5_K_S (19,0 GB), Q6_K (22,4 GB); también versiones MLX en 4-bit, 6-bit, 8-bit y bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); MLX en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B es un transformer de 27,3 mil millones de parámetros. La versión distribuida aquí incorpora una capa de predicción multi-token (MTP) que llama-server puede aprovechar para decodificación especulativa mediante la opción `--spec-type draft-mtp`, lo que acelera la generación. El adaptador se entrenó con aprendizaje por refuerzo usando AsyncGRPO en la librería TRL, dentro del agente de programación pi, con el modo thinking activado, esfuerzo de razonamiento xhigh y un límite de salida de 32.768 tokens. Se seleccionó el checkpoint del paso 90 entre los pasos 70, 90, 120 y 150.

La fusión del LoRA en los pesos del modelo base y la conversión posterior a GGUF elimina la necesidad de cargar el adaptador por separado, simplificando el despliegue. Los archivos GGUF conservan la capa MTP del modelo original. La model card documenta métricas de fidelidad de la cuantización frente a los pesos BF16 originales: Q6_K conserva el 98,6 % del siguiente token con divergencia KL de 0,0070; Q5_K_S el 97,3 % con KL de 0,0074; y Q4_K_M el 94,2 % con KL de 0,0391. Estas métricas se midieron sobre 12 prompts de chat cortos (las de Q5_K_S sobre un texto fijo más largo, por lo que no son directamente comparables).

## Capacidades

- Generación de texto y razonamiento con modo thinking activado, entrenado específicamente para razonamiento de largo alcance.
- Programación y resolución de tareas de ingeniería de software: corrección de bugs, ejecución de tests y trabajo sobre repositorios reales.
- Uso como agente de programación dentro del harness pi, con integración vía API compatible con OpenAI Chat Completions.
- Capacidad multimodal de entrada de imagen y texto (`image-text-to-text`) mediante el proyector `mmproj-Qwen3.8-27B-think-pi-F16.gguf`.
- Razonamiento multi-paso orientado a tareas de terminal y línea de comandos (evaluado en Terminal-Bench 2.1).
- Decodificación especulativa nativa mediante la capa MTP para acelerar la inferencia.
- Soporte de plantilla de chat Jinja con activación del modo thinking mediante `--chat-template-kwargs '{"enable_thinking": true}'`.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Corrección automática de bugs en repositorios: el modelo puede recibir el fallo de una suite de tests (por ejemplo, `tests/test_parser.py`) y localizar y corregir el error, aprovechando su entrenamiento específico en SWE-bench Pro y su ventana de contexto ampliable hasta 131.072 tokens para incluir código fuente relevante.
- Agente de programación en local con pi: integrado mediante `~/.pi/agent/models.json` con `"api": "openai-completions"` y `"maxTokens": 32768`, permite ejecutar tareas de refactorización y depuración desde la línea de comandos sin depender de servicios en la nube.
- Automatización de tareas de terminal: con resultados evaluados en Terminal-Bench 2.1, es adecuado para agentes que ejecutan comandos, interpretan salidas y encadenan pasos en entornos de shell.
- Asistencia en pipelines de CI/CD: puede analizar fallos de compilación o de tests e integrarse en flujos automatizados de revisión, con la ventaja de un menor consumo de tokens de salida (35-42 % menos que el adaptador pi-adapted con thinking) que reduce coste y latencia.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (16,8 GB) y Q5_K_S (19,0 GB) permiten ejecutar el modelo en equipos con 32 GB de memoria, y Q6_K (22,4 GB) en equipos con 48 GB, sin necesidad de hardware de centro de datos.
- Procesamiento de documentación técnica con imágenes: gracias al proyector multimodal, puede recibir capturas de pantalla de errores, diagramas de arquitectura o interfaces para diagnosticar problemas y proponer soluciones.
- Razonamiento de largo alcance con contexto extenso: el modo thinking con límite de 32.768 tokens de salida y contexto de hasta 131.072 tokens lo hace apto para análisis de bases de código grandes o conversaciones multi-turno prolongadas.

## Benchmarks y rendimiento

Resultados publicados por harness-hub bajo pi, con thinking activado y un intento por tarea:

| Benchmark | Qwen3.8-27B, thinking | pi-adapted, thinking | think-pi |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 74,5 % | 74,5 % | 76,5 % |
| Terminal-Bench 2.1 (87 tareas) | 60,9 % | 59,8 % | 57,5 % |

Según harness-hub, las diferencias de puntuación entre los tres modelos no son significativas y se consideran equivalentes. La ventaja principal de think-pi es la eficiencia: aproximadamente un 42 % menos de tokens de salida en SWE-bench Pro (media) y un 35 % menos en Terminal-Bench 2.1 (mediana) que pi-adapted con thinking activado.

## Requisitos de hardware

- VRAM/memoria estimada según cuantización: Q4_K_M 16,8 GB; Q5_K_S 19,0 GB; Q6_K 22,4 GB; proyector multimodal F16 0,9 GB adicional.
- Guía del autor por memoria del equipo: 32 GB de memoria unificada o VRAM para Q5_K_S; 48 GB para Q6_K (recomendado).
- Cabe en GPU de consumo: sí, con las cuantizaciones indicadas en equipos de 32-48 GB de memoria; en Mac con memoria unificada se ofrecen builds MLX en 4-bit, 6-bit, 8-bit y bf16.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio y Ollama; también builds MLX para Apple Silicon.
- Configuración recomendada de llama-server: `--jinja --chat-template-kwargs '{"enable_thinking": true}' --spec-type draft-mtp -c 131072`; reducir `-c` si se necesita ahorrar memoria.
- Latencia y throughput: no se publican cifras concretas; la capa MTP permite decodificación especulativa que acelera la generación, y el menor número de tokens de salida del adaptador reduce la latencia efectiva frente a pi-adapted.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Pro (hard 51) | Terminal-Bench 2.1 | Licencia |
|---|---|---|---|---|---|
| Qwen3.8-27B-think-pi-adapted (este) | 27,3 mil millones | hasta 131.072 configurado | 76,5 % | 57,5 % | Apache 2.0 |
| Qwen3.8-27B-pi-adapted | 27,3 mil millones (base) | no disponible | 74,5 % | 59,8 % | Apache 2.0 (según modelo base) |
| Qwen3.8-27B (base, thinking) | 27,3 mil millones | no disponible | 74,5 % | 60,9 % | Apache 2.0 |

El modelo se posiciona como una variante de eficiencia del adaptador pi-adapted: mantiene puntuaciones equivalentes con un consumo de tokens de salida sustancialmente menor. Frente al modelo base con thinking, ofrece la ventaja de estar ya fusionado y cuantizado para despliegue local.

## Limitaciones y advertencias

- El adaptador se entrenó y evaluó con thinking activado; desactivar el modo thinking puede degradar el rendimiento respecto a los resultados publicados.
- El adaptador se entrenó y evaluó a través de la API Chat Completions, no de la API Responses; usar la API incorrecta puede alterar el comportamiento.
- El límite de salida de 32.768 tokens coincide con el usado en entrenamiento; configurar `maxTokens` por encima no está respaldado por la evaluación y por debajo puede truncar el razonamiento largo.
- Las puntuaciones de benchmarks corresponden a un único intento por tarea y a un conjunto limitado (51 tareas en SWE-bench Pro hard, 87 en Terminal-Bench 2.1); las diferencias entre modelos no se consideran significativas según el autor.
- Las métricas de fidelidad de cuantización se midieron sobre 12 prompts cortos (o un texto fijo largo en el caso de Q5_K_S), por lo que no garantizan el mismo comportamiento en todos los dominios.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada.
- Idiomas soportados: no disponibles; no se confirma cobertura multilingüe.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y del adaptador original.
- El repositorio tiene 59,1 GB en total; descargar solo los archivos necesarios para evitar consumo innecesario de disco.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-GGUF
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador hermano (sin thinking): https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Agente pi: https://github.com/earendil-works/pi
- Builds MLX 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-4bit
- Builds MLX 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit
- Builds MLX 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-8bit
- Builds MLX bf16: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-bf16
