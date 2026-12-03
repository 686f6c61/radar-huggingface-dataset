# netprojects/Qwen3.8-27B-pi-adapted-GGUF

## Resumen

Qwen3.8-27B-pi-adapted-GGUF es una compilación de cuantizaciones GGUF del modelo `harness-hub/Qwen3.8-27B-pi-adapted`, un adaptador LoRA fusionado sobre `Qwen/Qwen3.8-27B` y entrenado mediante aprendizaje por refuerzo (AsyncGRPO con TRL) para funcionar como el modelo subyacente del agente de programación [pi](https://github.com/earendil-works/pi). El resultado es un modelo de 27.320.697.856 parámetros (~27,3 B) orientado a tareas de ingeniería de software y uso de terminal, con soporte multimodal imagen-texto y una capa de predicción multi-token (MTP) preservada para acelerar la decodificación en llama.cpp.

El repositorio lo publica el usuario `netprojects` y ofrece una matriz completa de cuantizaciones (desde IQ2_M de 10,2 GB hasta Q8_0 de 29,0 GB), junto con un proyector multimodal `mmproj` de 0,9 GB en F16 para entrada de imágenes. Todas las variantes están listas para ejecutarse sin necesidad de cargar el LoRA por separado con `--lora`, lo que simplifica el despliegue en llama.cpp, LM Studio y Ollama.

Su relevancia actual radica en que empaqueta un adaptador especializado en agentes de código con métricas publicadas de mejora sustancial frente al modelo base (Terminal-Bench 2.1 de 39,5 % a 55,8 % y SWE-bench Pro de 29,4 % a 62,7 %, con 55-64 % menos llamadas a herramientas), y lo distribuye en formatos que caben en equipos de consumo desde 16 GB de memoria. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8) con capa de predicción multi-token (MTP); adaptador LoRA fusionado; proyector multimodal para imagen |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | Hasta 65.536 tokens en el ejemplo de despliegue (`-c 65536`); valor máximo nativo no disponible |
| Tipos de cuantizacion | GGUF: IQ2_M, Q2_K_XL, IQ3_XXS, Q3_K_M, Q3_K_XL, IQ4_XS, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q8_0; además builds MLX en 2.5, 3, 4, 6, 8 bits y bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), MLX; proyector `mmproj` en F16 |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.8-27B` (revisión `3756181`) y le aplica el adaptador `harness-hub/Qwen3.8-27B-pi-adapted` (revisión `e786f84`), fusionado en los pesos base antes de la conversión a GGUF. El adaptador se entrenó con aprendizaje por refuerzo mediante AsyncGRPO en TRL, con el objetivo de optimizar el comportamiento del agente pi en tareas de ingeniería de software y terminal. La evaluación se realizó con el modo *thinking* desactivado, por lo que el autor recomienda mantenerlo apagado en producción.

La arquitectura conserva la capa de predicción multi-token (MTP) de Qwen en todas las cuantizaciones, lo que permite activar decodificación especulativa en `llama-server` con `--spec-type draft-mtp` para acelerar la generación. Las cuantizaciones se generaron con mezclas por tensor (`_XL`) e imatrix, y el autor publica métricas de fidelidad frente al original: Q8_0 mantiene un 99,2 % de coincidencia en el siguiente token con divergencia KL de 0,0003, Q6_K un 98,4 % con KL 0,0038, y Q4_K_XL un 96,6 % con KL 0,0075. Los detalles completos del método, datos y resultados del adaptador están en la model card original de `harness-hub`.

## Capacidades

- Generación de texto y razonamiento general heredados de Qwen3.8-27B.
- Agente de programación especializado: resolución de tareas de ingeniería de software y uso de terminal, optimizado con RL para el arnés pi.
- Uso de herramientas (tool calling / function calling) con reducción de llamadas por tarea (55-64 % menos según el autor).
- Razonamiento multi-paso y comportamiento agéntico en entornos de línea de comandos.
- Entrada de imágenes (image-text-to-text) mediante el proyector `mmproj-Qwen3.8-27B-pi-F16.gguf`.
- Decodificación especulativa mediante la capa MTP integrada.
- Modo *thinking* disponible en el modelo base, aunque el adaptador fue entrenado y evaluado con él desactivado.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de programación autónomo en terminal: ejecutar el modelo con el arnés pi y `--spec-type draft-mtp` para resolver tareas de SWE-bench Pro y Terminal-Bench, aprovechando el entrenamiento específico que eleva el rendimiento del 29,4 % al 62,7 % en SWE-bench Pro (hard 51).
- Automatización de tareas de refactorización y corrección de bugs en pipelines de CI/CD: el modelo puede integrarse como servicio local en `llama-server` expuesto en el puerto 8000 con alias `qwen3.8-pi`, y consumirse desde scripts que apliquen parches y validen tests.
- Asistente de línea de comandos para operaciones de sistema: dado su entrenamiento en tareas de terminal, es adecuado para interpretar salidas de shell, encadenar comandos y diagnosticar errores con menos iteraciones de herramienta.
- Análisis de capturas de pantalla o diagramas en flujos de desarrollo: gracias al proyector multimodal, puede recibir imágenes junto con texto para tareas como revisar interfaces, leer trazas visuales o interpretar documentación escaneada.
- Despliegue en estaciones de trabajo de desarrollo con 32-48 GB de memoria: las variantes Q4_K_XL (17,7 GB) y Q6_K (22,4 GB, recomendada) permiten ejecución local con contexto largo en Macs con memoria unificada o GPUs de consumo.
- Evaluación e investigación de adaptadores RL para agentes: el repositorio sirve como referencia reproducible de cómo un LoRA entrenado con AsyncGRPO se fusiona y cuantiza preservando MTP y métricas de divergencia KL documentadas.
- Servicio de generación de código en equipo pequeño: con Q8_0 (29,0 GB) en una GPU de 48 GB o superior se obtiene la variante más fiel al original (99,2 % de coincidencia de siguiente token) para tareas sensibles a la calidad.

## Benchmarks y rendimiento

Resultados publicados por el autor del adaptador, medidos bajo el arnés pi con *thinking* desactivado, comparando el modelo adaptado frente al base:

| Benchmark | Modelo base | Qwen3.8-27B-pi-adapted |
|---|---|---|
| Terminal-Bench 2.1 | 39,5 % | 55,8 % |
| SWE-bench Pro (hard 51) | 29,4 % | 62,7 % |
| Llamadas a herramientas por tarea | Referencia | 55-64 % menos |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales para este modelo o sus cuantizaciones.

## Requisitos de hardware

- VRAM/memoria estimada según cuantización: IQ2_M 10,2 GB; Q2_K_XL 9,9 GB; IQ3_XXS 10,9 GB; Q3_K_XL 13,1 GB; Q3_K_M 13,5 GB; IQ4_XS 15,3 GB; Q4_K_M 16,8 GB; Q4_K_XL 17,7 GB; Q5_K_M 19,5 GB; Q6_K 22,4 GB; Q8_0 29,0 GB. Añadir 0,9 GB si se usa el proyector de imagen.
- Guía del autor por memoria del sistema: 16 GB → Q2_K_XL; 24 GB → Q3_K_XL; 32 GB → Q4_K_XL; 48 GB → Q6_K (recomendada); 64 GB o más → Q8_0.
- Cabe en GPU de consumo: sí, desde tarjetas de 16 GB (Q2_K_XL, con prompts cortos y cerrando otras aplicaciones) hasta 24-32 GB (RTX 4090, RTX 3090) para Q3_K_XL y Q4_K_XL. Para Q6_K y Q8_0 se recomienda 48 GB o más (A6000, A100 40/80 GB, H100).
- En Mac con memoria unificada, el autor sugiere `sudo sysctl iogpu.wired_limit_mb=12800` para la variante de 16 GB; también ofrece builds MLX de 2,5 a 8 bits y bf16.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio y Ollama; el ejemplo oficial usa `--jinja --chat-template-kwargs '{"enable_thinking": false}' --spec-type draft-mtp -c 65536 --port 8000 --alias qwen3.8-pi`.
- Latencia y throughput: no disponibles en la información proporcionada; la capa MTP habilita decodificación especulativa para reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi-adapted (este) | ~27,3 B | hasta 65.536 en el ejemplo de despliegue | Agente de código/terminal con RL (pi) | Apache 2.0 | GGUF y MLX en HF |
| Qwen/Qwen3.8-27B (base) | ~27,3 B | no disponible | Modelo generalista multimodal | Apache 2.0 (según repo base) | Pesos originales en HF |
| Alternativas de misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos suficientes para comparar con otros modelos de tamaño o tarea similares más allá del modelo base.

## Limitaciones y advertencias

- El adaptador fue entrenado y evaluado con el modo *thinking* desactivado; activarlo puede degradar el comportamiento esperado en tareas agénticas.
- Las mejoras de benchmarks proceden del autor del adaptador y se midieron bajo el arnés pi concreto; no está garantizado que se trasladen a otros arneses o prompts.
- Las cuantizaciones bajas pierden fidelidad de forma medible: IQ2_M retiene un 89,6 % de coincidencia de siguiente token con KL 0,1715, y Q2_K_XL un 85,1 % con KL 0,1308; para producción sensible a calidad se recomienda Q6_K o Q8_0.
- La variante de 16 GB requiere cerrar otras aplicaciones y limitar los prompts a unos miles de tokens; no es apta para contextos largos en ese hardware.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo de código, conviene validar parches y comandos generados antes de aplicarlos en sistemas reales.
- Idiomas soportados no especificados; el comportamiento multilingüe no está verificado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse también la licencia del modelo base Qwen3.8-27B y del adaptador original.
- El repositorio ocupa 191 GB; conviene descargar únicamente el archivo GGUF y el `mmproj` necesarios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Arnés pi: https://github.com/earendil-works/pi
- Builds MLX: [2.5-bit](https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit) · [3-bit](https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit) · [4-bit](https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit) · [6-bit](https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit) · [8-bit](https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit) · [bf16](https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16)
- Proyector multimodal: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF/blob/main/mmproj-Qwen3.8-27B-pi-F16.gguf
