# netprojects/Qwen3.8-27B-pi-GGUF

## Resumen

Qwen3.8-27B-pi-GGUF es una cuantización en formato GGUF del modelo Qwen3.8-27B-pi-adapted, un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.8-27B (27.320.697.856 parámetros). El adaptador fue entrenado por harness-hub con aprendizaje por refuerzo (AsyncGRPO en TRL) para convertir el modelo en el motor del agente de programación pi (earendil-works/pi) en tareas de ingeniería de software y de terminal. netprojects se encarga de fusionar el adaptador con el modelo base y publicar los pesos cuantizados listos para llama.cpp, sin necesidad de cargar el LoRA por separado.

El modelo resuelve un problema muy concreto: mejorar la fiabilidad de un LLM como agente autónomo que opera en terminal y modifica repositorios de código. Según los resultados publicados por harness-hub, con el modo thinking desactivado, el adaptador eleva Terminal-Bench 2.1 del 39,5 % al 55,8 % y SWE-bench Pro (hard 51) del 29,4 % al 62,7 % respecto al modelo base, con entre un 55 % y un 64 % menos de llamadas a herramientas por tarea.

La relevancia actual reside en que es un modelo de 27B con capacidades multimodales (image-text-to-text), una capa de multi-token prediction (MTP) conservada en todos los ficheros para acelerar la decodificación en llama-server, y una licencia Apache 2.0 que permite uso comercial. El repositorio ocupa 191 GB y ofrece cuantizaciones desde 9,9 GB (Q2_K_XL) hasta 29,0 GB (Q8_0), lo que permite desplegarlo desde equipos con 16 GB de memoria hasta servidores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8) con capa de multi-token prediction (MTP); adaptador LoRA fusionado |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de llama-server usa `-c 65536`) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_XL, Q4_K_M, IQ4_XS, Q3_K_XL, Q3_K_M, IQ3_XXS, Q2_K_XL, IQ2_M; además builds MLX de 2.5, 3, 4, 6 y 8 bits y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); MLX en repositorios separados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B (revisión `3756181`), un transformer de 27,3 mil millones de parámetros. Sobre él se aplicó el adaptador harness-hub/Qwen3.8-27B-pi-adapted (revisión `e786f84`), entrenado con aprendizaje por refuerzo mediante AsyncGRPO en la librería TRL. El objetivo del entrenamiento fue optimizar el comportamiento del modelo como agente de programación dentro del harness pi, sobre tareas de ingeniería de software y de terminal. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, remitiendo a la ficha del adaptador original.

La innovación técnica destacable es la conservación de la capa de multi-token prediction (MTP) de Qwen en todos los ficheros GGUF: llama-server puede activarla con `--spec-type draft-mtp` para una decodificación especulativa más rápida. Además, el repositorio incluye un proyector multimodal (`mmproj-Qwen3.8-27B-pi-F16.gguf`, 0,9 GB) que habilita la entrada de imágenes. Las cuantizaciones se generaron con imatrix y mezclas por tensor (sufijo `_XL`), y el autor publica métricas de fidelidad frente al original: Q8_0 conserva el 99,2 % del siguiente token con KL 0,0003, Q6_K el 98,4 % con KL 0,0038 y Q4_K_XL el 96,6 % con KL 0,0075.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.8-27B.
- Agente de programación: resolución de tareas de ingeniería de software y operación en terminal, optimizado explícitamente para el harness pi.
- Uso intensivo de herramientas (tool calling / function calling) con menor número de llamadas por tarea (55-64 % menos que el base).
- Razonamiento multi-paso y ejecución de agentes autónomos.
- Entrada de imágenes (pipeline image-text-to-text) mediante el proyector mmproj.
- Modo thinking configurable (`enable_thinking`); el adaptador fue entrenado y evaluado con thinking desactivado.
- Decodificación especulativa mediante la capa MTP integrada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agente de terminal autónomo: desplegado con llama-server y el harness pi, el modelo ejecuta comandos, inspecciona salidas y corrige errores en bucles multi-paso; sus resultados en Terminal-Bench 2.1 (55,8 %) lo hacen adecuado para automatizar tareas de administración y depuración.
- Resolución de incidencias en repositorios (SWE-bench Pro): puede localizar el fallo, editar los ficheros afectados y validar el cambio, con un 62,7 % en la variante hard 51, lo que lo hace viable para triaje automatizado de issues.
- Integración en pipelines de CI/CD: con tool calling y menos llamadas por tarea, encaja como paso de corrección automática de tests fallidos o de generación de parches antes de la revisión humana.
- Asistente de programación local en estación de trabajo: la cuantización Q4_K_XL (17,7 GB) cabe en GPUs de 24-32 GB y permite autocompletado y refactorización sin enviar código a la nube.
- Análisis de capturas y diagramas: gracias al proyector mmproj, puede recibir imágenes junto al texto, por ejemplo para interpretar errores en pantalla o diagramas de arquitectura durante una sesión de depuración.
- Despliegue en hardware de consumo: la variante Q2_K_XL (9,9 GB) permite ejecutar el modelo en equipos con 16 GB de memoria, útil para prototipos y pruebas de agentes en local.
- Servicio de agente en servidor: con Q8_0 (29,0 GB) y decodificación MTP en una GPU de 48 GB o superior, se obtiene la variante más fiel al original para entornos de producción.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador, con thinking desactivado bajo el harness pi, frente al modelo base:

| Benchmark | Modelo base | Qwen3.8-27B-pi-adapted |
|---|---|---|
| Terminal-Bench 2.1 | 39,5 % | 55,8 % |
| SWE-bench Pro (hard 51) | 29,4 % | 62,7 % |
| Llamadas a herramientas por tarea | referencia | 55-64 % menos |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de las cuantizaciones GGUF concretas sobre estos benchmarks.

## Requisitos de hardware

- VRAM estimada según fichero: Q2_K_XL 9,9 GB; IQ2_M 10,2 GB; IQ3_XXS 10,9 GB; Q3_K_XL 13,1 GB; Q3_K_M 13,5 GB; IQ4_XS 15,3 GB; Q4_K_M 16,8 GB; Q4_K_XL 17,7 GB; Q5_K_M 19,5 GB; Q6_K 22,4 GB; Q8_0 29,0 GB. Añadir 0,9 GB si se usa entrada de imágenes (mmproj F16).
- Guía del autor por memoria del sistema: 16 GB → Q2_K_XL; 24 GB → Q3_K_XL; 32 GB → Q4_K_XL; 48 GB → Q6_K (recomendado); 64 GB o más → Q8_0.
- GPU de consumo: cabe en RTX 4090 (24 GB) con Q4_K_XL o Q5_K_M; en GPUs de 16 GB, con Q3_K_XL o inferiores. En Mac con memoria unificada, el autor ofrece builds MLX de 2,5 a 8 bits y bf16.
- GPU de centro de datos: A100 (40/80 GB) y H100 permiten Q8_0 con contexto largo; para Q6_K basta una GPU de 48 GB.
- Despliegue: llama.cpp (llama-server), LM Studio y Ollama; el repositorio está etiquetado como compatible con endpoints. Para entrada de imágenes, cargar `-mm mmproj-Qwen3.8-27B-pi-F16.gguf`.
- Aceleración: activar la capa MTP con `--spec-type draft-mtp` en llama-server para decodificación especulativa; el ejemplo del autor usa `-c 65536`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi (este) | 27,3 B | no disponible | Agente de código y terminal (RL sobre Qwen3.8-27B) | Apache 2.0 | GGUF y MLX en Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27,3 B | no disponible | Modelo generalista multimodal | no disponible en la información | Hugging Face |
| harness-hub/Qwen3.8-27B-pi-adapted | 27,3 B | no disponible | Adaptador LoRA del anterior | no disponible en la información | Hugging Face (requiere cargar LoRA) |

No se dispone en la información proporcionada de datos de benchmarks de modelos de la competencia (por ejemplo, otras familias de agentes de código) para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El adaptador fue entrenado y evaluado con thinking desactivado; activar el modo thinking puede degradar el rendimiento esperado en tareas de agente.
- Las cuantizaciones agresivas pierden fidelidad: Q2_K_XL conserva el 85,1 % del siguiente token (KL 0,1308) e IQ2_M el 89,6 % (KL 0,1715), lo que puede afectar a tareas de razonamiento largo.
- El modelo está especializado en tareas de ingeniería de software y terminal; su comportamiento en dominios generales puede diferir del modelo base.
- Riesgo de alucinación inherente a los LLM, especialmente en la generación de parches de código y comandos de terminal; se recomienda sandboxing y validación automática de los cambios.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento uniforme fuera de los idiomas del entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y del adaptador original.
- El repositorio ocupa 191 GB; descargar solo los ficheros necesarios.
- En equipos de 16 GB el autor advierte de que hay que cerrar otras aplicaciones y limitar el prompt a unos pocos miles de tokens.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-pi-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Agente pi: https://github.com/earendil-works/pi
- Builds MLX: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit · https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit · https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit · https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit · https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit · https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16
