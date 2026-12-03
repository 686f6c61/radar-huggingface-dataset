# VGribAI/Tensor-agent-60M-GGUF

## Resumen

Tensor-agent es un modelo de lenguaje compacto especializado en la generación de comandos de shell, desarrollado desde cero por VGribAI y publicado el 1 de diciembre de 2026. Su función es convertir una petición en lenguaje natural sobre ficheros y directorios en un único comando bash ejecutable, lo que lo sitúa en la categoría de modelos nl2bash (natural language to bash). Está pensado exclusivamente para inglés y para tareas de navegación y manipulación del sistema de ficheros del host.

Arquitectura transformer decoder-only de 12 capas al estilo Qwen2, con grouped-query attention (8 cabezas de consulta y 2 de clave-valor), feed-forwards SwiGLU y embeddings de entrada y salida atados. El checkpoint real en safetensors contiene 58.190.720 parámetros (la model card declara 50,26M con embeddings atados), y la ventana de contexto es de solo 512 tokens, con una longitud de respuesta por defecto de 32 tokens.

Su relevancia práctica es acotada pero clara: es un modelo extremadamente ligero (222 MB en fp32) que puede ejecutarse en CPU, en una GPU de consumo o incluso en una placa de un solo board, lo que lo hace útil como componente de agentes de terminal locales y como caso de estudio de entrenamiento desde cero en un dominio estrecho. La licencia Apache 2.0 permite uso comercial y fine-tuning sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen2, 12 capas, GQA (8 cabezas query, 2 KV), SwiGLU, embeddings atados |
| Parametros totales | 58.190.720 (safetensors); la model card declara 50,26M con embeddings atados |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF cuantizado (incluye Q4_K_M); checkpoint fp32 en safetensors |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 222 MB) y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo decoder-only de 12 capas con atención de consultas agrupadas (GQA), 8 cabezas de consulta y 2 de clave-valor, y capas feed-forward SwiGLU. Los embeddings de entrada y salida están atados, lo que reduce el recuento efectivo de parámetros. La model card lo describe como entrenado desde cero (from-scratch) y ajustado como generador de comandos de un solo turno, con una plantilla de chat al estilo Qwen (etiquetas im_start/im_end).

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El dominio declarado es un corpus estrecho de tareas de sistema de ficheros y navegación en inglés. La innovación técnica destacable no es arquitectónica sino de escala y despliegue: un modelo de decenas de millones de parámetros que cabe en 222 MB y se ejecuta en CPU, con builds GGUF listos para llama.cpp y Ollama.

## Capacidades

- Generación de un único comando bash a partir de una petición en lenguaje natural sobre ficheros y carpetas.
- Navegación de directorios: resuelve correctamente nombres de carpetas solicitados (por ejemplo, abrir Downloads o Videos).
- Creación de ficheros y carpetas.
- Inspección del sistema: comandos como `pwd`, `date`, `df` y `whoami` con salida exacta según la evaluación del autor.
- Operaciones sobre ficheros (dentro de las 4 tareas evaluadas, 3 correctas).
- Copia literal de nombres de fichero y carpeta presentes en la petición, en lugar de inventarlos.
- Soporte de plantilla de chat conversacional de un solo turno.
- No soporta tool calling genérico, agentes multi-paso, razonamiento encadenado ni lógica condicional: está diseñado para operaciones atómicas.
- Sin capacidades multimodales (ni visión ni audio) y sin multilingüismo: solo inglés.

## Casos de uso

- Agente de terminal local: integrado en una CLI o en un asistente de escritorio, traduce órdenes como "abre la carpeta de descargas" en un comando ejecutable sin salir del host, gracias a su tamaño de 222 MB que permite ejecución en CPU.
- Automatización de tareas de mantenimiento en servidores sin GPU: al correr con llama.cpp o Ollama en CPU, puede desplegarse en máquinas modestas para generar comandos de inspección (`df`, `whoami`, `pwd`) de forma reproducible.
- Componente de un pipeline de agentes mayor: usado como submodelo especializado que recibe la parte de la tarea relativa al sistema de ficheros y devuelve el comando atómico, mientras un modelo mayor orquesta el razonamiento multi-paso.
- Entornos educativos y de investigación: sirve como ejemplo reproducible de entrenamiento desde cero en un dominio estrecho, con pesos abiertos y licencia Apache 2.0 para experimentar con fine-tuning sobre otros dominios de comandos.
- Herramientas de administración con sandbox: desplegado detrás de una lista blanca de binarios permitidos, genera comandos de creación de ficheros y carpetas en entornos controlados donde la ejecución se valida antes de correr.
- Pruebas de concepto de asistentes de escritorio para sistemas embebidos o de placa única: su reducido consumo permite incluirlo en dispositivos con recursos limitados para tareas de navegación de ficheros por voz o texto transcrito.

## Benchmarks y rendimiento

Resultados publicados por el autor en tareas retenidas, decodificación greedy y comando correcto contado como acierto:

| Suite | Tareas | Puntuación |
|---|---|---|
| Navegación | 10 | 8/10 |
| Creación de ficheros | 5 | 4/5 |
| Inspección | 7 | 7/7 |
| Operaciones de ficheros | 4 | 3/4 |
| Información del sistema | 3 | 3/3 |
| **Total** | **29** | **25/29 (86%)** |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ninguna mínima; el checkpoint fp32 ocupa 222 MB y los builds GGUF cuantizados son aún menores.
- GPU recomendadas: cualquier GPU moderna sirve; también funciona en CPU y en placas de un solo board.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, integradas) y en CPU sin aceleración.
- Opciones de despliegue: Transformers con safetensors, llama.cpp con GGUF y Ollama mediante Modelfile.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo de 12 capas y 512 tokens de contexto, la generación de 32 tokens es de baja latencia incluso en CPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, existen modelos nl2bash basados en LLM generales de mayor tamaño (por ejemplo, variantes de CodeLlama o Qwen-Coder ajustadas a shell), pero no se aportan cifras verificables para una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tensor-agent | 58,19M (safetensors) | 512 | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Alternativas nl2bash de propósito general | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de ejecución: la salida es un comando ejecutable; en un modelo de 50M una fracción pequeña de comandos es incorrecta y algunos tienen forma destructiva. El modelo no da confirmación ni explicación.
- Una sola operación atómica: no maneja pipelines multi-paso ni lógica condicional.
- Dominio estrecho: fuera de tareas de ficheros y navegación, la calidad cae bruscamente y la salida es texto, no un hecho fiable.
- Solo inglés: el rendimiento con entradas en otros idiomas no está evaluado y probablemente sea deficiente.
- Contexto de 512 tokens y sin memoria más allá de la ventana.
- Riesgo de alucinación e incumplimiento de instrucciones, común a modelos pequeños.
- Recomendaciones del autor: filtrar los comandos generados por una lista blanca de binarios, no ejecutar nunca formas destructivas (`rm`, `mv`, `dd`, `curl | sh`) sin confirmación y ejecutar en sandbox en lugar de un shell sin restricciones.
- Licencia Apache 2.0: permite uso comercial y modificación, sin restricciones adicionales conocidas más allá de las obligaciones de la propia licencia.

## Enlaces

- Hugging Face: https://huggingface.co/VGribAI/Tensor-agent-60M-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Documentación de Transformers: https://huggingface.co/docs/transformers
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com/
