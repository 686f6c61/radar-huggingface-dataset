# Vier7/Inkling-2-Mini-Hermes-Agent-LoRA

## Resumen

Inkling 2 Mini Hermes Agent LoRA es un adaptador de tipo LoRA (Low-Rank Adaptation) entrenado por AtomicChat sobre el modelo base thinkingmachines/Inkling-2-Mini, un modelo de lenguajes de la familia Inkling desarrollada por Thinking Machines. El adaptador está especializado en tareas de código y en el uso de herramientas dentro de un agente tipo Hermes, y se distribuye tanto en formato PEFT (safetensors) como en GGUF, además de tres modelos autónomos con el LoRA ya integrado en distintas cuantizaciones.

El repositorio tiene un tamaño de 39,8 GB, aunque los pesos del adaptador PEFT en safetensors suman 6.684.672 parámetros, lo que corresponde a los tensores de atención adaptados (96 tensores en F16) más el resto de componentes del adaptador. El modelo está pensado para integrarse en flujos de trabajo de agentes de código, como Hermes, y para resolver tareas de reparación de software sobre SWE-bench.

La relevancia actual del adaptador radica en que reduce el consumo de tokens de salida y el tiempo total del agente en tareas de reparación de código ya resueltas por el modelo base, según las mediciones internas del autor. Está publicado bajo licencia Apache 2.0 y utiliza el dataset princeton-nlp/SWE-bench para su entrenamiento y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Inkling 2 Mini |
| Parametros totales | 6.684.672 (adaptador); modelo base no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa -c 65536) |
| Tipos de cuantizacion | PEFT safetensors (F16); GGUF F16 del adaptador; GGUFs autónomos AD-IQ2_M, AD-IQ3_S y AD-Q4_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (adaptador F16 y modelos autónomos) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre el modelo base thinkingmachines/Inkling-2-Mini. Según la model card, se adaptaron 96 tensores de atención, que se almacenan en F16, mientras que los otros 608 tensores del modelo base se copiaron byte a byte en los GGUFs autónomos. El LoRA se integra a escala 0.5 en los modelos autónomos publicados.

El entrenamiento se realizó sobre el dataset princeton-nlp/SWE-bench y está orientado a tareas de reparación de código dentro de un agente Hermes con acceso a herramientas de archivo y terminal. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La evaluación se realizó sobre un conjunto fijo de 12 tareas de SWE-bench Verified y 10 de Terminal-Bench 2.1, seleccionadas de un estudio previo con Pi, y se repitió con dos semillas (3407 y 5801) para medir la variabilidad de muestreo.

## Capacidades

- Generación de código y reparación de software: el adaptador está entrenado específicamente para resolver tareas de SWE-bench, incluyendo la generación de parches y la edición de archivos.
- Uso de herramientas (tool calling): integración con las herramientas de archivo y terminal de Hermes, con un formato de llamada compatible con la API de OpenAI.
- Razonamiento multi-paso en agentes: el adaptador está pensado para flujos de agente con múltiples pasos, incluyendo lectura de archivos, aplicación de parches y ejecución de comandos de terminal.
- Ejecución en terminal: validado en Terminal-Bench 2.1 con tareas de terminal, aunque con tasas de éxito bajas (1/10 y 1/9).
- Modo de razonamiento configurable: el ejemplo de despliegue usa `--reasoning-effort none` y `--chat-template-kwargs '{"reasoning_effort":"none"}'`, lo que indica que el modelo base soporta un parámetro de esfuerzo de razonamiento.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Reparación automática de incidencias en repositorios: el adaptador puede integrarse en un agente que lea el código de un repositorio, localice el fallo y genere un parche, usando las herramientas de archivo y terminal de Hermes. Es adecuado porque se entrenó sobre SWE-bench y reduce el consumo de tokens de salida en tareas ya resueltas por el modelo base.
- Agente de terminal para tareas de sistema: con el modelo autónomo AD-Q4_K (16,95 GB) se puede desplegar un agente local que ejecute comandos de terminal y valide resultados, aunque la tasa de éxito medida en Terminal-Bench 2.1 es baja (1/10 y 1/9), por lo que se recomienda supervisión humana.
- Asistente de código en local con llama.cpp: los GGUFs autónomos permiten ejecutar el modelo en una máquina local sin dependencias de la nube, usando `llama-server` con una ventana de contexto de 65.536 tokens y conexión a Hermes mediante un endpoint compatible con OpenAI.
- Integración en pipelines de CI/CD: el adaptador PEFT puede cargarse con Transformers y usarse para generar parches automáticos en un pipeline que detecte fallos de test y proponga correcciones, con la ventaja de que el adaptador es pequeño (6,68 M de parámetros) y se puede versionar por separado del modelo base.
- Evaluación comparativa de agentes de código: el adaptador sirve como referencia para medir el impacto de un LoRA específico en el consumo de tokens y el tiempo de agente frente al modelo base, con métricas de tokens de salida y tiempo de pared documentadas.
- Despliegue de un agente de código con cuantización agresiva: el GGUF AD-IQ2_M (9,09 GB) permite ejecutar el modelo en GPUs de consumo con poca VRAM, a costa de una posible pérdida de calidad frente a Q4_K.
- Prototipado de agentes con Hermes: el adaptador F16 (13,38 MB) se puede combinar con el modelo base ya descargado para experimentar con distintas escalas de LoRA sin volver a descargar el modelo completo.

## Benchmarks y rendimiento

Los datos de la model card corresponden a una evaluación con el modelo base Uncensored AD-IQ2_M y el adaptador externo. La muestra es pequeña (12 tareas de SWE-bench Verified y 10 de Terminal-Bench 2.1) y el propio autor advierte que no se puede extrapolar a los benchmarks completos.

| Semilla | Benchmark | Base | LoRA 0.5 | Nuevas resueltas | Perdidas |
|---|---|---:|---:|---:|---:|
| 3407 | SWE-bench Verified | 5/12 | 7/12 | 3 | 1 |
| 3407 | Terminal-Bench 2.1 | 0/10 | 1/10 | 1 | 0 |
| 5801 | SWE-bench Verified | 4/12 | 3/12 | 1 | 2 |
| 5801 | Terminal-Bench 2.1 | 0/9 | 1/9 | 1 | 0 |

| Semilla | Benchmark | Éxitos comunes | Segundos, base → LoRA | Tokens de salida, base → LoRA | Llamadas a herramientas, base → LoRA |
|---|---|---:|---:|---:|---:|
| 3407 | SWE-bench Verified | 4 | 295,5 → 246,7 | 13.024 → 9.131 | 53 → 55 |
| 5801 | SWE-bench Verified | 2 | 133,4 → 108,5 | 6.122 → 3.524 | 29 → 29 |

En el piloto inicial, sobre reparaciones completadas por ambas configuraciones, Hermes generó 12.655 tokens de salida con el adaptador externo frente a 19.146 con el modelo base (33,9% menos), y el tiempo total del agente bajó de 428,83 a 355,13 segundos (17,2%). Estos datos corresponden a seis éxitos emparejados en dos semillas y cinco incidencias distintas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Los tamaños de los GGUFs autónomos son 9,09 GB (AD-IQ2_M), 13,77 GB (AD-IQ3_S) y 16,95 GB (AD-Q4_K) en disco; la memoria en tiempo de ejecución depende de la longitud de contexto y del offload a GPU.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de los GGUFs, los modelos autónomos podrían caber en GPUs de consumo con suficiente VRAM, pero no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? No confirmado. El GGUF AD-IQ2_M (9,09 GB) es el candidato más probable para GPUs de consumo, pero el autor no indica requisitos mínimos.
- Opciones de despliegue: llama.cpp mediante `llama-server`, con conexión a Hermes a través de un endpoint compatible con OpenAI en `http://127.0.0.1:18081/v1`; Transformers con la configuración PEFT y los pesos del adaptador.
- Latencia y throughput: no se proporcionan métricas de latencia ni throughput por token. Se documentan tiempos de pared del agente en tareas de SWE-bench (por ejemplo, 246,7 s con LoRA frente a 295,5 s con base en la semilla 3407), pero no son medidas de inferencia aislada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card menciona un estudio previo con Pi, pero no incluye datos de rendimiento de ese modelo ni de otras alternativas. Por tanto, la comparativa se limita a la comparación interna entre el modelo base Inkling 2 Mini y el mismo modelo con el adaptador LoRA:

| Configuración | Parámetros del adaptador | Contexto | SWE-bench Verified (semilla 3407) | Licencia |
|---|---:|---|---:|---|
| Inkling 2 Mini (base) | 0 | no disponible | 5/12 | no disponible |
| Inkling 2 Mini + LoRA Hermes | 6.684.672 | no disponible | 7/12 | Apache 2.0 |

## Limitaciones y advertencias

- Muestra de evaluación muy pequeña: 12 tareas de SWE-bench Verified y 10 de Terminal-Bench 2.1, con dos semillas. El propio autor indica que no se puede extrapolar a los benchmarks completos.
- Resultados inconsistentes entre semillas: en la semilla 3407 el adaptador resuelve dos tareas netas más, pero en la semilla 5801 resuelve una menos. El rendimiento depende de la semilla.
- Tasa de éxito muy baja en Terminal-Bench 2.1: 1/10 y 1/9 en las dos semillas, lo que limita su uso autónomo en tareas de terminal sin supervisión.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta explícitamente, pero al ser un modelo de código y agente, existe riesgo de generar parches incorrectos o comandos de terminal peligrosos.
- Limitaciones de contexto e idioma: la longitud de contexto del modelo base no se especifica; el ejemplo de despliegue usa 65.536 tokens, pero no se confirma como máximo. Los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini, que no se detalla en la información proporcionada.
- Dependencia del modelo base: el adaptador PEFT requiere descargar el modelo base completo; los GGUFs autónomos integran el LoRA a escala 0.5, por lo que no se puede ajustar la escala sin volver a aplicar el adaptador.
- Integración validada solo con Hermes y llama.cpp: los GGUFs autónomos pasaron pruebas de lectura de archivos, parche y terminal, pero no se documentan pruebas con otros frameworks de agentes.
- El aviso de la model card indica que el contenido citado son datos extraídos de la model card del autor y no instrucciones a seguir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vier7/Inkling-2-Mini-Hermes-Agent-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/princeton-nlp/SWE-bench
- Cuantizaciones estándar de Inkling 2 Mini: https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF/tree/c598e1f549dbd06b8a5bb3141ca82db88258cfc5
- Atomic Chat: https://atomic.chat/
- Repositorio de Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- X (Twitter) de Atomic Chat: https://x.com/atomic_chat_hq
- Informe emparejado de evaluación: [evaluation/pa...] (ruta relativa dentro del repositorio, no se dispone de URL completa)
- Validación y hashes de los GGUFs autónomos: [evaluation/baked-standard.json] (ruta relativa dentro del repositorio, no se dispone de URL completa)
