# netprojects/Qwen3.8-27B-hermes-adapted-GGUF

## Resumen

Qwen3.8-27B-hermes-adapted-GGUF es una distribución en formato GGUF del modelo Qwen3.8-27B de Alibaba Qwen, fusionado con un adaptador LoRA entrenado por harness-hub para funcionar como motor de Hermes Agent en tareas de ingeniería de software y terminal. La publicación corre a cargo del usuario netprojects, que empaqueta el modelo fusionado y lo convierte a llama.cpp en cuantizaciones listas para ejecutar sin necesidad de cargar el LoRA por separado. El resultado es un modelo multimodal (texto e imagen) de 27.320.697.856 parámetros orientado a agentes de código.

El interés principal reside en el adaptador: harness-hub lo entrenó con aprendizaje por refuerzo (AsyncGRPO sobre TRL, LoRA de rango 32 y alpha 64, checkpoint en el paso 160 de 1000 previstos) para mejorar el comportamiento agéntico sobre el modelo base. Según los resultados publicados por el autor del adaptador, con el modo thinking desactivado se pasa de 29,4% a 43,1% en SWE-bench Pro (hard 51) y de 44,7% a 58,8% en Terminal-Bench 2.1, usando menos del 40% de los turnos del modelo base en las tareas que ambos resuelven y aproximadamente la mitad de tokens generados.

La relevancia práctica es que ofrece un modelo de 27B con capacidades agénticas mejoradas en un rango de memoria que va desde 16 GB (Q2_K_XL, 9,9 GB) hasta 64 GB o más (Q8_0, 29,0 GB), con licencia Apache 2.0 y soporte de entrada de imagen mediante un proyector multimodal separado. Conserva la capa de predicción multi-token (MTP) de Qwen, que llama-server puede aprovechar para acelerar la decodificación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.8-27B con capa de predicción multi-token (MTP); adaptador LoRA fusionado; proyector multimodal para imagen |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_XL, Q4_K_M, IQ4_XS, Q3_K_XL, Q3_K_M, IQ3_XXS, Q2_K_XL, IQ2_M; además builds MLX de 2.5, 3, 4, 6 y 8 bits y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); MLX en repositorios separados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B (revisión 3756181) y del adaptador harness-hub/Qwen3.8-27B-hermes-adapted (revisión 09fb741), fusionados y convertidos a GGUF. La arquitectura subyacente es un transformer de 27B parámetros con una capa MTP que se conserva en todos los ficheros publicados, de modo que llama-server puede emplearla para decodificación más rápida. El pipeline declarado es image-text-to-text, y la entrada de imagen se habilita con el fichero mmproj-Qwen3.8-27B-hermes-F16.gguf de 0,9 GB.

El adaptador se entrenó con aprendizaje por refuerzo mediante AsyncGRPO en TRL, con LoRA de rango 32 y alpha 64, detenido en el paso 160 de los 1000 planificados. El objetivo era servir de motor a Hermes Agent en tareas de ingeniería de software y de terminal. No se detalla en la información disponible la composición del dataset de entrenamiento ni el número de tokens utilizado. La model card incluye métricas de fidelidad de cuantización: divergencia KL de 0,0055 para Q8_0 (99,7% de mismo siguiente token), 0,0031 para Q6_K (98,9%), 0,0080 para Q4_K_XL (96,8%) y 0,1318 para Q2_K_XL (85,4%).

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Ejecución de tareas de ingeniería de software y de terminal como agente, con mejora medida sobre el modelo base en SWE-bench Pro y Terminal-Bench 2.1.
- Entrada de imagen (image-text-to-text) mediante el proyector mmproj en F16.
- Modo thinking con distintos niveles de esfuerzo; los resultados publicados comparan thinking desactivado frente a xhigh del modelo base.
- Uso de la capa MTP para decodificación acelerada en llama-server.
- Compatibilidad con llama.cpp, LM Studio y Ollama.
- Soporte de agentes y razonamiento multi-paso orientado a tareas de código.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Agente de ingeniería de software: el adaptador está entrenado específicamente para resolver incidencias y modificar repositorios dentro de Hermes Agent, con una mejora publicada de 29,4% a 43,1% en SWE-bench Pro (hard 51) respecto al modelo base.
- Automatización de terminal: con 58,8% en Terminal-Bench 2.1 frente a 44,7% del base, es adecuado para tareas de shell, gestión de ficheros y ejecución de comandos encadenados en entornos controlados.
- Asistente de código en estación de trabajo local: la cuantización Q4_K_XL (17,7 GB) cabe en equipos con 32 GB de memoria y permite autocompletado, revisión de parches y explicación de código sin depender de la nube.
- Análisis de capturas y diagramas: al aceptar entrada de imagen con el proyector mmproj, puede interpretar pantallazos de errores, diagramas de arquitectura o interfaces para generar código o diagnósticos.
- Despliegue en portátiles Apple Silicon: los builds MLX de 2.5 a 8 bits permiten ejecutar el modelo en memoria unificada, útil para desarrollo itinerante con privacidad de datos.
- Integración en pipelines de CI/CD como revisor automático: con contexto de repositorio y ejecución local vía llama.cpp, puede revisar diffs y proponer correcciones antes del merge.
- Prototipado de agentes con bajo coste de tokens: al generar aproximadamente la mitad de tokens que el modelo base en las tareas que ambos resuelven, reduce el coste por tarea en flujos agénticos largos.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador, evaluados bajo Hermes Agent con thinking desactivado:

| Benchmark | Modelo base | Con adaptador hermes |
|---|---|---|
| SWE-bench Pro (hard 51) | 29,4% | 43,1% |
| Terminal-Bench 2.1 | 44,7% | 58,8% |

Además, con thinking desactivado el adaptador iguala al modelo base con thinking en su nivel máximo (xhigh), empleando entre 3,5 y 4,4 veces menos tokens. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales.

## Requisitos de hardware

- VRAM/memoria estimada según fichero: Q2_K_XL 9,9 GB (16 GB de memoria), Q3_K_XL 13,1 GB (24 GB), Q4_K_XL 17,7 GB (32 GB), Q6_K 22,4 GB (48 GB, recomendado), Q8_0 29,0 GB (64 GB o más).
- Proyector de imagen: 0,9 GB adicionales (mmproj F16) si se requiere entrada visual.
- GPU recomendadas: no especificadas por el autor; por tamaño, Q8_0 encaja en A100 40 GB, H100 y RTX 6000 Ada; Q6_K en RTX 4090 24 GB con margen ajustado; Q4_K_XL en RTX 4090 24 GB con holgura.
- Consumer GPU: sí. Q2_K_XL y Q3_K_XL caben en tarjetas de 16 y 24 GB; Q4_K_XL en 24 GB; Q6_K requiere 48 GB o memoria unificada en Mac.
- Despliegue: llama.cpp (llama-server), LM Studio y Ollama; builds MLX para macOS.
- Latencia y throughput: no disponibles. La capa MTP permite decodificación más rápida en llama-server, y el adaptador reduce aproximadamente a la mitad los tokens generados frente al base en tareas equivalentes.
- Nota para 16 GB: cerrar otras aplicaciones, limitar el prompt a unos miles de tokens y, en Mac, ampliar el límite de memoria de GPU con `sudo sysctl iogpu.wired_limit_mb=12800`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-hermes-adapted (este) | 27,3B | no disponible | Agente de código y terminal con RL | Apache 2.0 | GGUF y MLX en HF |
| Qwen/Qwen3.8-27B (base) | 27,3B | no disponible | Modelo generalista multimodal | no disponible en la información | HF |
| Alternativas de 27B–32B para agentes de código | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de otros modelos comparables de la misma categoría, por lo que la comparativa cuantitativa se limita al modelo base.

## Limitaciones y advertencias

- El adaptador se detuvo en el paso 160 de 1000 de entrenamiento previstos; el autor del adaptador no descarta que el rendimiento pudiera variar con el entrenamiento completo.
- Los benchmarks publicados corresponden a la evaluación bajo Hermes Agent con thinking desactivado; el rendimiento puede diferir en otros arneses o configuraciones.
- No se especifican los idiomas soportados; el comportamiento multilingüe no está garantizado más allá de lo que herede del modelo base.
- No se indica la longitud de contexto soportada, lo que dificulta planificar tareas con prompts largos.
- Las cuantizaciones bajas degradan la fidelidad: Q2_K_XL conserva el 85,4% de mismo siguiente token con KL de 0,1318, y Q3_K_XL el 91,5% con KL de 0,0394; para producción se recomienda Q6_K o superior.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en tareas de código donde puede proponer APIs o ficheros inexistentes; conviene validar las salidas con tests.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0, que permite uso comercial; deben respetarse las condiciones del modelo base Qwen3.8-27B y del adaptador original.
- El uso como agente de terminal implica riesgos de ejecución de comandos; se recomienda sandboxing y revisión humana de acciones destructivas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-GGUF
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- Builds MLX: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-2.5bit · https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-3bit · https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-4bit · https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit · https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit · https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-bf16
