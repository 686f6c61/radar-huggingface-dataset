# Rumiii/Qwen4-35B-A3B-Supervise-GGUF

## Resumen

Qwen4-35B-A3B-Supervise-GGUF es la versión cuantizada en formato GGUF del modelo Qwen4-35B-A3B-Supervise, un ajuste fino de tipo agente orientado a terminal Linux e ingeniería de software sobre la base Qwen4-35B-A3B de Alibaba Qwen. Lo publica el usuario Rumiii en Hugging Face bajo licencia Apache 2.0. El modelo está pensado para ejecutarse en local mediante llama.cpp, Ollama o LM Studio, y resuelve el problema de desplegar un agente de terminal capaz de razonar, emitir comandos de shell estructurados y operar sobre repositorios de código sin depender de APIs en la nube.

La arquitectura es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y aproximadamente 3B activos por token, lo que permite un rendimiento de inferencia propio de un modelo mucho más pequeño manteniendo la capacidad de uno grande. Según la model card, soporta una ventana de contexto de 1M tokens, capacidades de visión mediante un proyector multimodal (mmproj) y decodificación especulativa mediante una cabeza de predicción multi-token (MTP). El ajuste se realizó sobre el dataset OpenThoughts-Agent-SFT-10K con el modo de razonamiento activado.

Este lanzamiento es relevante porque empaqueta en un único repositorio GGUF todos los componentes necesarios para un agente local completo: pesos cuantizados en seis niveles (de Q2_K a Q8_0), proyector de visión y cabeza MTP. El tamaño del repositorio es de 221,8 GB y el modelo base en safetensors declara 55.518.065.792 parámetros reales, cifra que no coincide exactamente con los 35B del nombre comercial, probablemente por incluir capas adicionales o el proyector.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 55.518.065.792 (según safetensors del modelo base); nombre comercial 35B |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1M tokens (según model card); ejemplo de despliegue con `-c 32768` |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q8_0; proyector de visión en BF16; cabeza MTP en Q8_0 |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con 35B parámetros totales y unos 3B activos por token, lo que reduce el coste computacional de la inferencia manteniendo la capacidad de un modelo de mayor tamaño. Incluye un proyector multimodal para entrada de imágenes (pipeline image-text-to-text) y una cabeza de predicción multi-token (MTP) que actúa como borrador para decodificación especulativa, activable con `--spec-type draft-mtp` en compilaciones de llama.cpp que lo soporten.

El ajuste fino se realizó sobre el dataset OpenThoughts-Agent-SFT-10K, orientado a tareas de agente, y según la model card se entrenó con el modo de razonamiento activado (`reasoning_effort="high"`, `preserve_thinking=True`). No se detalla en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO adicionales. La model card menciona defensa contra inyección de prompts como una de las capacidades buscadas, pero no se aportan detalles técnicos sobre cómo se implementó.

## Capacidades

- Generación de texto y razonamiento en cadena de pensamiento con modo de razonamiento activado.
- Agente de terminal Linux: emite comandos de shell y estructuras JSON con los campos `analysis`, `plan`, `commands` y `task_complete` (formato terminus-2).
- Ingeniería de software: resolución de tareas de tipo SWE-bench, edición de código y operaciones sobre repositorios.
- Uso de herramientas y function calling, con salida estructurada en JSON.
- Razonamiento multi-paso y planificación de agentes.
- Capacidades de visión mediante el proyector mmproj (entrada image-text-to-text).
- Decodificación especulativa mediante la cabeza MTP.
- Contexto largo de hasta 1M tokens según la model card.
- Capacidades multilingües limitadas: solo se declara inglés.
- Defensa contra inyección de prompts (mencionada en los tags, sin detalles técnicos).

## Casos de uso

- Agente de terminal automatizado: el modelo puede recibir una tarea de administración de sistemas y devolver una secuencia de comandos bash estructurados en JSON, lo que permite integrarlo en un bucle de ejecución y verificación sobre máquinas Linux.
- Resolución de incidencias en repositorios: con su entrenamiento en SWE y su contexto largo, puede analizar un repositorio, localizar el fallo y proponer un parche, integrándose en pipelines de CI/CD para triaje automático.
- Asistente de DevOps: automatización de tareas de despliegue, diagnóstico de logs y generación de scripts de infraestructura, aprovechando la salida estructurada para encadenar acciones.
- Automatización de soporte técnico en terminal: interpretación de errores de sistema y propuesta de comandos de corrección, con la ventaja de ejecutarse en local sin enviar datos a la nube.
- Análisis de capturas de pantalla o diagramas: gracias al proyector de visión, puede interpretar imágenes de terminales o documentación técnica y traducirlas en comandos.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (33,08 GB) y Q3_K_M (26,55 GB) permiten ejecutar el modelo en GPUs de 48 GB o 32 GB, o con offload de expertos a CPU en GPUs de 24 GB.
- Prototipado de agentes de código en local: con llama.cpp u Ollama, un equipo puede experimentar con un agente de terminal sin costes de API, usando la cabeza MTP para acelerar la generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según cuantización (la model card suma 6-10 GB adicionales para la caché KV, más en sesiones de agente largas):
  - Q2_K: 22,98 GB de pesos, ~28 GB de memoria total.
  - Q3_K_M: 26,55 GB de pesos, ~32 GB de memoria total.
  - IQ4_XS: 28,61 GB de pesos, ~34 GB de memoria total.
  - Q4_K_M: 33,08 GB de pesos, ~40 GB de memoria total.
  - Q5_K_M: 37,61 GB de pesos, ~44 GB de memoria total.
  - Q8_0: 55,02 GB de pesos, ~62 GB de memoria total.
- GPU recomendadas según la model card: 32 GB para Q2_K o Q3_K_M, 48 GB para IQ4_XS y Q4_K_M, 48-64 GB para Q5_K_M, 80 GB para Q8_0.
- Cabe en GPU de consumo con offload de expertos a CPU: con `--n-cpu-moe N` o `--cpu-moe` se pueden mantener los expertos en RAM del sistema y ejecutar una cuantización mayor en una GPU de 24 GB.
- Macs con memoria unificada: 48 GB para IQ4_XS, 64 GB para Q4_K_M y Q5_K_M, 96 GB o más para Q8_0.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/...`), LM Studio.
- Componentes adicionales: mmproj en BF16 (0,84 GB) para visión; cabeza MTP en Q8_0 (1,86 GB) para decodificación especulativa.
- Latencia y throughput: no disponibles en la información proporcionada. La model card advierte que las cuantizaciones I-quant son más lentas que las K-quant en CPU y Apple Metal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Supervise-GGUF | 35B totales / ~3B activos (MoE) | 1M tokens | Apache 2.0 | GGUF | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos (MoE) | No disponible | No disponible | safetensors | Hugging Face |
| Modelos de agente de terminal de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- El modelo solo declara inglés como idioma soportado; el rendimiento en castellano no está verificado.
- La model card advierte que las cuantizaciones agresivas pueden romper la salida JSON estructurada; para uso como agente recomienda Q5_K_M o Q8_0.
- El modo de razonamiento debe permanecer activado; desactivarlo puede degradar el comportamiento para el que fue ajustado.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en la generación de comandos de shell que se ejecutarán en producción; se recomienda validación y sandboxing.
- No se detallan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- La cifra de parámetros reales (55.518.065.792) no coincide con el nombre comercial (35B), lo que puede generar confusión sobre el tamaño efectivo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de ajuste pueden tener condiciones adicionales no detalladas.
- El contexto de 1M tokens no está verificado empíricamente y el ejemplo de despliegue de la model card usa 32.768 tokens.
- El repositorio ocupa 221,8 GB, lo que exige espacio de almacenamiento considerable si se descargan todas las cuantizaciones.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Rumiii/Qwen4-35B-A3B-Supervise-GGUF
- Pesos completos (modelo base del ajuste): https://huggingface.co/Rumiii/Qwen4-35B-A3B-Supervise
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de ajuste: https://huggingface.co/datasets/open-thoughts/OpenThoughts-Agent-SFT-10K
- Prompt de sistema del modelo fuente: https://huggingface.co/Rumiii/Qwen4-35B-A3B-Supervise#system-prompt
