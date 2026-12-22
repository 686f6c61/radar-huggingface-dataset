# ValentinoFish16/hush-e2b-GGUF

## Resumen

Hush E2B es un ajuste fino mediante LoRA de Gemma 4 E2B (modelo base de Google con licencia Apache-2.0), desarrollado por ValentinoFish16 como el componente de razonamiento de Hush, un asistente privado diseñado para ejecutarse íntegramente en local en equipos sin GPU dedicada. El modelo parte del checkpoint con cuantización consciente (QAT) de Google y se distribuye en formato GGUF Q4_0, listo para llama.cpp. El repositorio ocupa 3,3 GB y los pesos completos suman 4.628.569.635 parámetros.

El modelo está especializado en el arnés (harness) de Hush: almacenamiento y recuperación de hechos como formularios JSON, búsqueda y lectura de correo y calendario, ejecución de acciones mediante formularios que el usuario aprueba, integración con herramientas de terceros (Notion, GitHub, Slack) y planificación con respuestas breves y fundamentadas. Su relevancia radica en que demuestra que un modelo de ~4,6B parámetros puede ofrecer tool calling fiable y respuestas útiles en CPU pura con un consumo residente de solo 1,5–1,8 GB, compitiendo con alternativas más pequeñas como LFM3 1.7B.

El modelo es solo en inglés y se publica bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B) con embeddings por capa; inferencia vía llama.cpp |
| Parámetros totales | 4.628.569.635 (~4,6B), de los cuales ~2,3B son embeddings por capa |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuración de referencia en llama.cpp) |
| Tipos de cuantización | Q4_0 (GGUF, con tipos de tensor tomados del GGUF oficial de Google) |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, build b13267) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA sobre `google/gemma-4-E2B-it`, partiendo del checkpoint QAT `google/gemma-4-E2B-it-qat-q4_0-unquantized`. Tras el entrenamiento, el LoRA se fusiona con la base y se recuantiza a Q4_0 reutilizando los tipos de tensor del GGUF oficial de Google, lo que garantiza compatibilidad con llama.cpp (build b13267). El modelo conserva la arquitectura Gemma 4 E2B, con aproximadamente 2,3B de sus 4,6B parámetros en embeddings por capa que se leen una fila por token y permanecen mapeados en memoria en CPU.

Los datos de entrenamiento proceden de dos fuentes principales: escenarios de Hush generados por el modelo profesor `Qwen/Qwen3-30B-A3B-Instruct-2507` (Apache-2.0), renderizados a través del código real de Hush y filtrados mediante comprobaciones de código, sin datos de usuario; y prompts de instrucciones generales de `allenai/IF_multi_constraints_upto5` (ODC-BY), con respuestas verificadas por los verificadores IFEvalG de `allenai/open-instruct` (Apache-2.0). No se utilizaron conjuntos de test de benchmarks ni salidas de modelos cerrados.

## Capacidades

- Generación de texto conversacional en inglés con respuestas breves y fundamentadas.
- Almacenamiento y recuperación de hechos en formularios JSON.
- Tool calling / function calling: herramientas de correo y calendario (`search_email`, `read_email`, `list_events`), incluyendo hilos antiguos.
- Ejecución de acciones de correo y calendario mediante formularios que requieren aprobación del usuario.
- Integración con herramientas de aplicaciones de terceros: Notion, GitHub y Slack.
- Planificación y razonamiento multi-paso dentro del arnés de Hush.
- Cumplimiento de instrucciones con restricciones múltiples (evaluado con IFEval e IFBench).
- No dispone de modo thinking, visión ni audio según la información disponible.

## Casos de uso

- Asistente personal local de correo y calendario: el modelo puede buscar hilos antiguos, leer correos y listar eventos mediante tool calling, integrándose en un cliente de escritorio que ejecute llama.cpp en CPU sin GPU.
- Gestión de acciones con aprobación humana: las acciones de envío de correo o creación de eventos se generan como formularios JSON que el usuario revisa antes de ejecutarse, un patrón adecuado para flujos con requisitos de seguridad.
- Integración con herramientas de productividad: conexión con Notion, GitHub y Slack a través de function calling para consultar y actualizar información desde un asistente de escritorio.
- Memoria persistente de hechos del usuario: almacenamiento y recuperación de preferencias y datos personales como formularios JSON, útil para asistentes que mantienen contexto entre sesiones.
- Automatización de tareas de planificación en local: descomposición de peticiones en pasos y ejecución secuencial de herramientas en un entorno sin conexión a servicios en la nube.
- Despliegue en portátiles sin GPU: con 1,5–1,8 GB residentes en CPU y 16k de contexto, es adecuado para equipos de 8–15 GB de RAM donde no se puede ejecutar un modelo mayor.
- Evaluación de cumplimiento de instrucciones: su buen rendimiento en IFEval (79,1 prompt-strict) lo hace útil en pipelines que requieren respuestas que respeten restricciones de formato.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan el modelo con su versión anterior y con el modelo base, usando el mismo arnés y configuración. Hush Bench consta de 103 casos, contando un caso solo si pasa todos los intentos (2×k=3), en una simulación CPU-only de 8 GB. IFEval/IFBench se evaluaron con thinking desactivado y decodificación greedy.

| Modelo | Hush Bench | IFEval prompt-strict | IFBench prompt-strict |
|---|---|---|---|
| Hush E2B round 2 (este modelo) | 99/103, pass@1 97,1% | 79,1 | 26,7 |
| Hush E2B round 1 | 97/103, pass@1 95,5% | 79,7 | 25,0 |
| LFM3 1.7B (anterior Hush S) | 94/103, pass@1 94,5% | 67,5 | 24,3 |
| Gemma 4 E2B (base, QAT Q4_0) | – | 75,8 | 27,0 |

Latencia: respuesta nueva mediana de aproximadamente 5,4 s en una máquina CPU-only de 8 GB y 8 vCPU, frente a 13,0 s de Hush 4B en el mismo entorno (llama.cpp b13267).

## Requisitos de hardware

- VRAM/RAM estimada: ~1,5–1,8 GB residentes en CPU (el resto de los embeddings por capa permanece mapeado en memoria); el repositorio completo ocupa 3,3 GB.
- GPU recomendadas: no requiere GPU; está diseñado para CPU-only.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2–3 GB de VRAM, aunque el caso de uso principal es CPU.
- Opciones de despliegue: llama.cpp (build b13267), `llama-server -m hush-e2b-s2-r2-Q4_0.gguf -c 16384 --jinja`; el propio Hush lo descarga y ejecuta automáticamente.
- Latencia y throughput: mediana de ~5,4 s por respuesta nueva en 8 GB / 8 vCPU CPU-only con 16k de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hush Bench | IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hush E2B round 2 | ~4,6B | 16k | 99/103 (97,1%) | 79,1 | Apache-2.0 | GGUF en HF |
| Hush E2B round 1 | ~4,6B | 16k | 97/103 (95,5%) | 79,7 | Apache-2.0 | GGUF en HF |
| LFM3 1.7B | 1,7B | no disponible | 94/103 (94,5%) | 67,5 | no disponible | no disponible |
| Gemma 4 E2B base (QAT Q4_0) | ~4,6B | no disponible | – | 75,8 | Apache-2.0 | GGUF en HF |

Hush E2B round 2 mejora a su ronda anterior en Hush Bench (+2 casos) y a LFM3 1.7B en ambas métricas, manteniendo la licencia permisiva Apache-2.0 del modelo base.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni evaluado para otros idiomas.
- Es un modelo especializado en el arnés de Hush: fuera de ese contexto, su rendimiento en tool calling y formularios JSON puede degradarse.
- Riesgo de alucinación inherente a modelos de este tamaño, especialmente en respuestas abiertas; el diseño de formularios con aprobación humana mitiga parte del riesgo en acciones.
- La cuantización Q4_0 introduce pérdida de precisión respecto al modelo base en punto flotante.
- El contexto de referencia es de 16k tokens; ventanas mayores no están validadas en la información disponible.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.
- Requiere llama.cpp build b13267 o superior para la compatibilidad de tipos de tensor.

## Enlaces

- Hugging Face: https://huggingface.co/ValentinoFish16/hush-e2b-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Hush 4B: https://huggingface.co/ValentinoFish16/hush-4b-GGUF
- Profesor de entrenamiento: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset de instrucciones: https://huggingface.co/datasets/allenai/IF_multi_constraints_upto5
- Verificadores IFEvalG: https://github.com/allenai/open-instruct
