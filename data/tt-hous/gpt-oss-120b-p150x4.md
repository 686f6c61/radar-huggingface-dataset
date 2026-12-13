# tt-hous/gpt-oss-120b-p150x4

## Resumen

`tt-hous/gpt-oss-120b-p150x4` es un paquete de despliegue del modelo `openai/gpt-oss-120b` de OpenAI, publicado por el usuario tt-hous para ejecutarse sobre hardware Tenstorrent p150x4. No se trata de un modelo nuevo ni de un fine-tune con pesos distintos: es un contenedor de servido (imagen Docker, manifiesto y perfiles de inferencia) que empaqueta los pesos originales de OpenAI en la revisión `b5c939de` y los sirve mediante vLLM con una API compatible con OpenAI.

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 117.000 millones de parámetros totales y unos 5.100 millones activos por token, orientado a razonamiento, chat, generación de código y function calling. La ventana de contexto que expone este paquete es de 131.072 tokens, con caché de prefijos activada en ambos perfiles de servido.

Su relevancia es de nicho pero clara: permite ejecutar un modelo de razonamiento de gran tamaño sobre aceleradores Tenstorrent (cuatro chips P150, es decir, dos placas P300C en una QuietBox 2 o cuatro placas P150) sin depender de GPU NVIDIA. El paquete incluye dos perfiles de servido (`default` para tráfico interactivo y agentic, `throughput` para procesamiento por lotes) y publica cifras de rendimiento propias frente a las de referencia de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 117.000 millones (117B) |
| Parametros activos | 5.100 millones (5,1B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la evaluacion MMMLU cubre 14 idiomas, sin listado explicito) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos originales de `openai/gpt-oss-120b` descargados aparte, no incluidos en la imagen) |

Datos adicionales del paquete: tamano del repositorio 29,6 GB, creado el 2026-09-03 y actualizado el 2026-10-29, 0 descargas y 0 likes en el momento de la consulta. Hardware objetivo: p150x4 (malla P150x4). Empaquetado con tt-model-manager 0.1.0, esquema de manifiesto 5.1.

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base de OpenAI, un transformer MoE con 117B de parámetros totales y 5,1B activos por token, disenado para razonamiento con etiquetas think y modo de esfuerzo de razonamiento configurable (`reasoning_effort` con valores `low`, `medium` y `high`). Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada; la model card remite explicitamente a la model card original de `openai/gpt-oss-120b` para esos datos.

La innovación técnica de este paquete no está en el modelo sino en el stack de servido. Se usa vLLM con un plugin para Tenstorrent y dos perfiles de planificación de prefijo y decodificación: el perfil `default` prellena prompts largos en pasos de 8.192 tokens e intercala 8 pasos de decodificación para los usuarios en curso, de modo que ningún usuario se queda sin tokens durante el prefill de otro; el perfil `throughput` prellena primero en pasos de 32.768 tokens y pausa la decodificación durante el prefill largo. Ambos perfiles usan `max_num_seqs` de 32, `max_model_len` de 131.072 y caché de prefijos. El muestreo se ejecuta en el dispositivo cuando `temperature` es 0 o `top_k` es 32 o menor; otros campos de la petición fuerzan muestreo en host (ver limitaciones).

## Capacidades

- Generación de texto y razonamiento con cadena de pensamiento, devuelta en un campo separado de la respuesta final.
- Control del esfuerzo de razonamiento mediante `reasoning_effort` (`low`, `medium`, `high`), con reporte del consumo en `usage.completion_tokens_details.reasoning_tokens`.
- Generación de código y resolución de tareas de ingeniería de software (evaluado en SWE-bench Verified con el scaffold mini-swe-agent).
- Function calling y tool calling: parser `openai` activado, las peticiones con `tools` devuelven `tool_calls` y `finish_reason: tool_calls`.
- Razonamiento matemático de competición (AIME 2024 y 2025) y científico (GPQA Diamond).
- Capacidades multilingües: la evaluación MMMLU cubre 14 idiomas.
- Seguimiento de instrucciones (IFEval en variantes strict y loose, a nivel de prompt y de instrucción).
- API compatible con OpenAI: chat completions, completions y `/v1/models` en `http://127.0.0.1:20000/v1`.
- Caché de prefijos para reutilizar contexto en conversaciones multi-turno y RAG.

## Casos de uso

- **Atención al cliente automatizada:** conversaciones multi-turno con hasta 131.072 tokens de contexto y caché de prefijos, de modo que el historial y la base de conocimiento se reutilizan entre turnos sin reprocesar el prefijo. El perfil `default` mantiene la decodificación activa durante prefills largos, lo que evita pausas perceptibles.
- **Agentes autónomos con herramientas:** el soporte de tool calling con parser `openai` permite encadenar llamadas a APIs externas, consultas a bases de datos y ejecución de comandos dentro de bucles de razonamiento multi-paso, con el esfuerzo de razonamiento ajustable según la complejidad de cada paso.
- **Generación y revisión de código en pipelines de CI/CD:** el modelo resuelve tareas de reparación de repositorios (50,0 % en SWE-bench Verified con mini-swe-agent en este paquete) y puede integrarse como paso de revisión o corrección automática de parches antes de la fusion.
- **Procesamiento por lotes de documentos:** con el perfil `throughput`, clasificación, resumen o extracción sobre lotes de hasta 32 peticiones concurrentes de 16.384 o 32.768 tokens, donde prima el tiempo total de finalización y no la latencia interactiva.
- **RAG sobre corpus extensos:** la ventana de 131.072 tokens permite insertar varios fragmentos recuperados y el historial de la conversación en una sola petición, con caché de prefijos para abaratar las consultas repetidas sobre el mismo contexto.
- **Evaluación y benchmarking interno:** el paquete publica recetas de evaluación (GPQA Diamond, AIME, MMLU, MMMLU, HLE, SWE-bench, IFEval) que pueden reproducirse sobre el mismo hardware para comparar configuraciones de servido.
- **Asistencia a investigación científica y matemática:** resolución de problemas de nivel competición (90,0 % en AIME 2025 en este paquete) con trazas de razonamiento separadas de la respuesta para su auditoría.

## Benchmarks y rendimiento

Resultados publicados en la model card del paquete, comparados con la referencia de la model card de OpenAI:

| Evaluacion | Este paquete | Referencia | Prompts | Notas |
|---|---:|---:|---|---|
| GPQA Diamond, CoT zero-shot | 78,3 % | 80,1 % | 198 | extracción de letra en caja |
| AIME 2025 | 90,0 % | 92,5 % | 30 | |
| AIME 2024 | 90,0 % | 95,8 % | 30 | |
| MMLU, generativo | 85,3 % | 90,0 % | 3.529 (25 % de cada materia) | referencia sobre el conjunto completo |
| MMMLU, 14 idiomas | 82,2 % | 81,3 % | 9.842 (5 % de cada uno) | referencia sobre el conjunto completo |
| HLE, solo texto | 13,2 % | 14,9 % | 500 | juez: gpt-oss-120b en este paquete, o3-mini en la referencia |
| SWE-bench Verified | 50,0 % | 62,4 % | 50 (primeros 50 por id) | mini-swe-agent aquí; referencia con 500 instancias y scaffold de OpenAI |
| IFEval, prompt-level strict | 85,8 % | 78,2 % | 541 | referencia: ejecución de frozebench |
| IFEval, instruction-level strict | 90,2 % | no disponible | 541 | |
| IFEval, prompt-level / instruction-level loose | 88,9 % / 92,2 % | no disponible | 541 | |
| AIME 2025, flujo de release de tt-inference-server | 76,67 % | 92,5 % | 30 | receta del flujo de release |
| GPQA Diamond, flujo de release de tt-inference-server | 71,72 % | 80,1 % | 198 | receta del flujo de release |
| MMLU, flujo de release de tt-inference-server | 86,06 % | 85,9 % | 14.042 | receta del flujo de release |

Rendimiento de servido: donde la tabla de velocidades mide ambos perfiles en el mismo punto, el perfil `throughput` termina 8 o 32 prompts de 16.384 tokens y 8 prompts de 32.768 tokens entre un 7 % y un 9 % antes que `default`, y 32 prompts de 4.096 tokens aproximadamente un 1 % antes.

## Requisitos de hardware

- **Hardware obligatorio:** Tenstorrent p150x4, es decir, cuatro chips P150 (dos placas P300C en una QuietBox 2 o cuatro placas P150). No se ejecuta sobre GPU convencionales.
- **VRAM estimada:** no disponible; el paquete está orientado a memoria y malla de aceleradores Tenstorrent, no a VRAM de GPU.
- **GPU recomendadas:** no aplica; no se documenta soporte para A100, H100 ni RTX 4090.
- **Consumer GPU:** no soportado según la información disponible.
- **Despliegue:** vLLM con plugin de Tenstorrent, gestionado mediante tt-cli (`tt serve tt-hous/gpt-oss-120b`) o tt-model (`tt-model serve tt-hous/gpt-oss-120b`). Requiere Docker y descarga los pesos de `openai/gpt-oss-120b` en la revisión `b5c939de8f754692c1647ca79fbf85e8c1e70f8a` a la caché de Hugging Face (no van incluidos en la imagen).
- **Arranque:** la primera ejecución compila kernels para el dispositivo y tarda varios minutos; el servidor está listo cuando registra `Application startup complete`.
- **Latencia y throughput:** no se publican cifras absolutas de tokens por segundo ni de latencia; solo las comparaciones relativas entre perfiles indicadas en la sección anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| gpt-oss-120b (este paquete) | 117B | 5,1B | 131.072 | Apache 2.0 | Tenstorrent p150x4, vLLM |
| openai/gpt-oss-120b (original) | 117B | 5,1B | no disponible en la informacion | Apache 2.0 | GPU convencionales, vLLM y otros |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada con datos es contra el propio modelo original de OpenAI, cuyas cifras de referencia se recogen en la tabla de benchmarks. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- **Dependencia de hardware exótica:** requiere cuatro chips Tenstorrent P150; no es desplegable en GPU NVIDIA ni en hardware de consumo.
- **Paquete, no modelo:** los pesos no están incluidos en el repositorio (29,6 GB de artefactos de servido); se descargan por separado desde `openai/gpt-oss-120b`. Cualquier cambio en el modelo base afecta al comportamiento.
- **Muestreo en host:** ciertos campos de la petición mueven el lote a muestreo en host, lo que puede degradar el rendimiento; la model card los enumera sin detallarlos en el extracto disponible.
- **Presupuesto de respuesta:** el servidor reserva `clamp(max_tokens // 8, 128, 1024)` tokens de cada petición de chat para la respuesta, de modo que una petición que agota el presupuesto razonando aún devuelve contenido con `finish_reason: "length"`.
- **Riesgo de alucinación:** inherente a los modelos generativos; las cifras de HLE (13,2 %) y de SWE-bench Verified (50,0 %) indican que las tareas de razonamiento difícil y de ingeniería real siguen teniendo margen de error significativo.
- **Diferencias frente a la referencia:** varias evaluaciones se han ejecutado sobre subconjuntos reducidos (por ejemplo, 50 de 500 instancias en SWE-bench Verified o el 25 % de MMLU), por lo que no son directamente comparables con las cifras completas de OpenAI.
- **Resultados variables según la receta:** el flujo de release de tt-inference-server obtiene resultados notablemente inferiores en AIME 2025 (76,67 % frente a 90,0 %) y GPQA Diamond (71,72 % frente a 78,3 %), lo que indica sensibilidad a la configuración de evaluación.
- **Idiomas:** no se publica una lista explícita de idiomas soportados; la cobertura multilingüe solo está respaldada por la evaluación MMMLU de 14 idiomas.
- **Licencia:** Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias (vLLM, plugin de Tenstorrent, tt-model-manager) en cada despliegue.
- **Madurez:** 0 descargas y 0 likes en el momento de la consulta; el paquete es reciente (creado en septiembre de 2026) y su soporte depende del proyecto Tenstorrent, no de OpenAI.

## Enlaces

- Repositorio del paquete: https://huggingface.co/tt-hous/gpt-oss-120b-p150x4
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Model card de OpenAI (PDF): https://cdn.openai.com/pdf/419b6906-9da6-406c-a19d-1bb078ac7637/oai_gpt-oss_model_card.pdf
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tt-cli y prerrequisitos: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Ejecución de referencia de IFEval en frozebench: https://frozebench.com/runs/openai-mirror%2Fgpt-oss-120b__ifeval__2025-10-20T07-31-55.208086
