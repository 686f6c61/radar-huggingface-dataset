# Theonenamedd/DeepSeek-V4-Pro-0813

## Resumen

DeepSeek-V4-Pro-0813 es el lanzamiento oficial del modelo DeepSeek-V4-Pro, que sustituye a la versión preview e incorpora mejoras centradas en capacidades agénticas y en rendimiento en entornos de producción. Se publica en el repositorio de Hugging Face `Theonenamedd/DeepSeek-V4-Pro-0813`, que replica la model card del modelo oficial de DeepSeek AI, e incluye un módulo de decodificación especulativa denominado DSpark.

El modelo está orientado a tareas de agente: uso de herramientas, razonamiento multi-paso, generación de código en repositorios completos y ejecución de tareas en terminal. La model card declara mejoras notables frente a la versión preview en benchmarks como Terminal Bench 2.1 (87,9 frente a 72,1), DeepSWE (62,7 frente a 12,8) o Cybergym (83,3 frente a 52,7), y sitúa el modelo como competitivo con modelos propietarios de primer nivel en esas mismas pruebas.

La información disponible no detalla el número de parámetros, la arquitectura interna ni la longitud de contexto del modelo; el tamaño del repositorio (892,8 GB) y las referencias a paralelismo de expertos y a caché de indexación FP4 indican un modelo de gran escala con componentes MoE, pero esos datos no se confirman en la documentación proporcionada.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; la configuración de despliegue menciona paralelismo de expertos (`--enable-expert-parallel`, backend `deep_gemm_mega_moe`) y caché de indexador FP4, lo que apunta a una arquitectura con mezcla de expertos |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP8 (etiqueta del repositorio y caché KV en FP8 en la receta de vLLM); 8-bit (etiqueta del repositorio); FP4 para el caché del indexador de atención |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors |
| Módulo adicional | DSpark (decodificación especulativa), configurable con `num_speculative_tokens: 7` y muestreo greedy |
| Librería | Transformers |
| Plantilla de chat | No incluye plantilla Jinja; se distribuye una carpeta `encoding` con scripts Python para codificar mensajes en formato compatible con OpenAI |
| Parámetro de esfuerzo de razonamiento | `reasoning_effort` con niveles `low`, `high` y `max` |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna, el volumen de tokens de entrenamiento, la composición del conjunto de datos ni si se emplearon técnicas de ajuste como RLHF o DPO. Lo que sí se documenta es que el modelo se construye sobre la estructura de DeepSeek-V4-Pro (Preview) y que añade un módulo de decodificación especulativa llamado DSpark, que se activa en vLLM mediante `--speculative-config` con `method: dspark` y en SGLang con `--speculative-algorithm DSPARK`.

La configuración de servicio publicada revela varios elementos técnicos relevantes: caché KV en FP8, tamaño de bloque de 256, paralelismo de datos de 4, paralelismo de expertos y un backend de MoE denominado `deep_gemm_mega_moe`. También se menciona un indexador de atención con caché en FP4 (`use_fp4_indexer_cache`), lo que sugiere mecanismos de atención dispersa o indexada. El razonamiento se controla mediante el parámetro `reasoning_effort`, con tres niveles que ajustan cuánto delibera el modelo antes de responder, y la codificación de mensajes se gestiona con la carpeta `encoding`, ya que no se incluye plantilla Jinja.

## Capacidades

- Generación de texto y razonamiento con niveles configurables de esfuerzo (`low`, `high`, `max`).
- Uso de herramientas y función de llamada, evaluado en benchmarks como Toolathlon-Verified y Terminal Bench 2.1.
- Comportamiento agéntico multi-paso, evaluado en Agents' Last Exam, AutomationBench y Cybergym.
- Generación de código a nivel de repositorio completo, evaluada en NL2Repo y DeepSWE.
- Desarrollo full-stack, evaluado en el conjunto interno DSBench-FullStack.
- Ejecución de tareas en terminal, evaluado en Terminal Bench 2.1.
- Tareas de ciberseguridad, evaluadas en Cybergym.
- Modo de razonamiento explícito mediante `thinking_mode` y etiquetas think en la codificación de mensajes.
- Decodificación especulativa DSpark para reducir la latencia de generación.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de programación autónomos: el modelo puede recibir un repositorio y ejecutar tareas de edición, refactorización y creación de código, con resultados de 61,5 en NL2Repo y 62,7 en DeepSWE, y con soporte de llamadas a herramientas para interactuar con el sistema de archivos y la terminal.
- Automatización de operaciones en terminal: con 87,9 en Terminal Bench 2.1, es adecuado para agentes que ejecutan comandos, diagnostican fallos y aplican correcciones en entornos de servidor.
- Pipelines de CI/CD con agentes de código: su soporte de tool calling y razonamiento multi-paso permite integrarlo como paso de revisión, generación de parches o resolución de incidencias dentro de flujos automatizados.
- Asistentes de desarrollo full-stack: los resultados en DSBench-FullStack (71,1) y DSBench-Hard (67,2) lo hacen apto para tareas de construcción de aplicaciones completas a partir de especificaciones.
- Análisis y auditoría de seguridad: con 83,3 en Cybergym, puede emplearse en tareas de detección de vulnerabilidades y análisis de código con fines defensivos.
- Automatización de flujos de trabajo empresariales: con 31,8 en AutomationBench y 74,1 en Toolathlon-Verified, puede orquestar herramientas y APIs en procesos de negocio multi-paso.
- Razonamiento complejo asistido por herramientas: con 60,0 en HLE cuando se permiten herramientas, es útil en escenarios de investigación donde el modelo combina deliberación interna con consultas externas.
- Servicio de inferencia de alta concurrencia: la decodificación especulativa DSpark y las recetas de vLLM y SGLang permiten desplegarlo en clústeres con paralelismo de datos y de expertos para reducir latencia.

## Benchmarks y rendimiento

| Benchmark | DeepSeek-V4-Pro-0813 | DeepSeek-V4-Flash-0731 | DeepSeek-V4-Pro (Preview) | GLM-5.2 | Kimi K3 | Opus-4.8 |
|---|---|---|---|---|---|---|
| HLE (sin / con herramientas) | 42,7 / 60,0 | 37,8 / 51,5 | 37,7 / 48,2 | 40,5 / 54,7 | 43,5 / 56,0 | 49,8 / 57,9 |
| Terminal Bench 2.1 | 87,9 | 82,7 | 72,1 | 81,0 | 88,3 | 85,0 |
| NL2Repo | 61,5 | 54,2 | 38,5 | 48,9 | - | 69,7 |
| Cybergym | 83,3 | 76,7 | 52,7 | - | 80,0 | 78,3 |
| DeepSWE | 62,7 | 54,4 | 12,8 | 46,2 | 67,5 | 58,0 |
| Toolathlon-Verified | 74,1 | 70,3 | 55,9 | 59,9 | 76,5 | 76,2 |
| Agents' Last Exam | 25,7 | 25,2 | 16,5 | 23,8 | 27,6 | 25,7 |
| AutomationBench (público) | 31,8 | 25,1 | 12,8 | 12,9 | 30,8 | 27,2 |
| DSBench-FullStack (interno) | 71,1 | 68,7 | 41,8 | 61,8 | 73,7 | 71,6 |
| DSBench-Hard (interno) | 67,2 | 59,6 | 31,1 | 54,5 | 63,0 | 71,7 |

Notas de la model card: en las tareas de agente de código se evaluó con el modo mínimo de DeepSeek Harness como framework de agente, con nivel de esfuerzo `max` y `temperature = 1.0, top_p = 0.95`. DSBench-FullStack y DSBench-Hard son conjuntos internos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 892,8 GB, pero no se especifica el número de parámetros ni los requisitos de memoria.
- GPU recomendadas: la receta oficial de vLLM documenta un despliegue en un nodo de 4 GPU GB300 con paralelismo de datos de 4, caché KV en FP8 y paralelismo de expertos.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repositorio y el despliegue de referencia en GB300 hacen improbable su ejecución en GPU de consumo sin datos adicionales.
- Opciones de despliegue: vLLM (con decodificación especulativa DSpark mediante `--speculative-config`) y SGLang (con `--speculative-algorithm DSPARK`). No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card solo indica que DSpark reduce la latencia mediante decodificación especulativa con 7 tokens especulados, sin cifras concretas.
- Requisitos adicionales: `--trust-remote-code`, caché KV en FP8 y tamaño de bloque de 256 en la receta de vLLM.

## Comparativa con modelos similares

| Modelo | Contexto | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|
| DeepSeek-V4-Pro-0813 | No disponible | MIT | Hugging Face (este repositorio) | Terminal Bench 2.1: 87,9; DeepSWE: 62,7 |
| DeepSeek-V4-Pro (Preview) | No disponible | No disponible | No disponible | Terminal Bench 2.1: 72,1; DeepSWE: 12,8 |
| DeepSeek-V4-Flash-0731 | No disponible | No disponible | No disponible | Terminal Bench 2.1: 82,7; DeepSWE: 54,4 |
| GLM-5.2 | No disponible | No disponible | No disponible | Terminal Bench 2.1: 81,0; DeepSWE: 46,2 |
| Kimi K3 | No disponible | No disponible | No disponible | Terminal Bench 2.1: 88,3; DeepSWE: 67,5 |
| Opus-4.8 | No disponible | Propietaria | No disponible como pesos abiertos | NL2Repo: 69,7; HLE: 49,8 |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evalúa riesgos de alucinación con métricas específicas; el comportamiento en dominios fuera de los benchmarks presentados no está verificado.
- No se especifica la longitud de contexto, lo que dificulta planificar despliegues con conversaciones o documentos extensos.
- No se declaran los idiomas soportados; la documentación está en inglés y no hay evidencia de rendimiento fuera del inglés.
- La licencia MIT permite uso comercial, pero el repositorio es una réplica en `Theonenamedd/DeepSeek-V4-Pro-0813` con 0 descargas y 0 likes; conviene verificar la procedencia de los pesos antes de utilizarlos en producción.
- No se incluye plantilla de chat Jinja; es imprescindible usar los scripts de la carpeta `encoding` para codificar mensajes, y cualquier error en esa codificación degrada la calidad de la respuesta.
- Las recetas de despliegue dependen de código remoto (`--trust-remote-code`), lo que implica revisar el código antes de ejecutarlo en entornos sensibles.
- Los resultados en DSBench-FullStack y DSBench-Hard provienen de conjuntos internos del autor y no son reproducibles de forma independiente.
- El tamaño del repositorio (892,8 GB) exige infraestructura de clúster; no hay evidencia de que el modelo pueda ejecutarse en hardware de consumo.
- El modelo está etiquetado con el año 2026 y referencias a modelos no verificables de forma independiente; debe tratarse la información de rendimiento como declarada por el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Theonenamedd/DeepSeek-V4-Pro-0813
- Informe técnico: https://arxiv.org/abs/2606.19348
- Página de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organización DeepSeek en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek: https://twitter.com/deepseek_ai
- Receta de vLLM: https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4-Pro
- Repositorio DeepSeek-V2 (imágenes y badges referenciados): https://github.com/deepseek-ai/DeepSeek-V2
