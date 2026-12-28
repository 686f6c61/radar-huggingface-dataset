# takenoko888/glimmer-1.5-30b-128k-4070-super

## Resumen

Repositorio de weights GGUF publicado por el usuario takenoko888 que redistribuye sin modificaciones dos ficheros oficiales de Meta: el modelo Muse Glimmer 1.5 30B en cuantización INT4 Q4_K y su borrador de decodificación especulativa DFlash-2. No es un checkpoint nuevo ni un fine-tune: es un informe de ajuste de runtime orientado a ejecutar el modelo con una ventana de 128K tokens en una GPU de consumo RTX 4070 SUPER de 12 GB.

El aporte principal del repositorio son los parámetros de llama.cpp (b13418, CUDA 12.4) que permiten sostener el contexto largo: caché KV cuantizada en Q8_0, 22 capas en GPU, batch y physical batch de 256, y un physical batch de 64 para el borrador DFlash-2. Con ese perfil se procesó una entrada de 117.649 tokens con una VRAM libre mínima de 1.366 MiB y se recuperaron correctamente dos valores distantes del prompt.

Es relevante para desarrolladores que quieran evaluar inferencia local de largo contexto en hardware de gama media-alta sin recurrir a GPUs de datacenter, y como referencia reproducible de los compromisos entre velocidad de procesamiento de prompt y capacidad de contexto. El peso total en metadatos del Hub es de 27.854.794.240 parámetros y el repositorio ocupa 17,6 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio solo indica modelo base de Meta y decodificación especulativa DFlash-2) |
| Parámetros totales | 27.854.794.240 (metadatos del Hub); el nombre comercial indica 30B |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens (ventana compartida entre prompt, historial, plantilla, razonamiento y respuesta); máximo probado en el repositorio: 117.649 tokens de entrada |
| Tipos de cuantización | Pesos Q4_K (INT4) redistribuidos; caché KV configurable, perfil 128K con K y V en Q8_0 |
| Idiomas soportados | no disponible (se menciona una prueba con tarea JSON en japonés, sin lista oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (destino Q4_K y borrador DFlash-2 Q4_K) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base ni su proceso de entrenamiento: no hay datos sobre tipo de transformer, número de capas, atención, composición del dataset, número de tokens de entrenamiento ni si hubo RLHF o DPO. Lo único verificable es que se redistribuyen dos ficheros GGUF sin modificar respecto a la release oficial de Meta, con hashes SHA-256 coincidentes, y que el modelo base es Muse Glimmer 1.5 30B con el proyector de visión no incluido (las mediciones son solo de texto).

El elemento técnico destacable es la decodificación especulativa mediante DFlash-2: llama.cpp ejecuta un modelo borrador con su propio physical batch (`--spec-draft-n-ubatch 64`, hasta 15 tokens especulados, `--spec-draft-ngl all`) para acelerar la generación. El repositorio también fija un esfuerzo de razonamiento "medium" mediante `chat_template_kwargs.reasoning_effort`, con las etiquetas think gestionadas por la plantilla del chat. El ajuste de runtime incluye flash attention activada, `--no-context-shift`, `--cache-ram 0` y una única ranura de petición (`-np 1`).

## Capacidades

- Generación de texto conversacional, con modo de razonamiento configurable (esfuerzo "medium" en las pruebas publicadas).
- Manejo de contexto largo: el repositorio reproduce una tarea de recuperación de dos valores separados dentro de una entrada de 117.649 tokens, con acierto en el resultado.
- Tareas estructuradas: prueba con una tarea JSON corta en japonés, resuelta correctamente con 315 y 387 tokens generados según el perfil.
- Decodificación especulativa con borrador DFlash-2 integrada en llama.cpp.
- Servidor compatible con API de endpoints (`endpoints_compatible` en los tags), apto para clientes HTTP locales.
- Capacidad de visión: no disponible en este repositorio, ya que el proyector de visión no se espeja.
- Soporte de tool calling / function calling y uso agentico: no disponible en la información proporcionada.
- Lista oficial de idiomas: no disponible.

## Casos de uso

- Análisis de documentos largos en local: con una ventana de 131.072 tokens compartida y caché KV en Q8_0, el modelo puede recibir contratos, informes o ficheros de código extensos en una sola pasada en una RTX 4070 SUPER, sacrificando velocidad de prompt por capacidad.
- Recuperación de información dentro de contexto: el caso medido (localizar dos valores separados en 117.649 tokens y calcular su diferencia) es directamente aplicable a QA sobre transcripciones, logs o actas extensas sin RAG.
- Asistente de escritorio con privacidad: el perfil de 128K corre íntegramente en una GPU de 12 GB con 1.366 MiB de VRAM libre mínima, lo que permite desplegar el servidor en estaciones de trabajo sin conexión a servicios en la nube.
- Integración en pipelines locales mediante API OpenAI-compatible de llama.cpp: útil para generar JSON estructurado en tareas de extracción, como la prueba en japonés con salida JSON validada.
- Evaluación comparativa de perfiles de runtime: el repositorio documenta dos configuraciones (8K F16 con physical batch 768 y 128K Q8 KV con 22 capas) que sirven de base para medir compromisos de latencia frente a capacidad en hardware propio.
- Prototipado con decodificación especulativa: los parámetros de DFlash-2 permiten evaluar ganancias de throughput con modelo borrador en proyectos de inferencia local antes de invertir en GPUs mayores.
- Banco de pruebas de contexto largo en CI o laboratorio: al estar los pesos redistribuidos con hashes coincidentes con la release oficial, el repositorio sirve como origen reproducible para tests de degradación a 128K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas mediciones son de runtime, en Windows 11 con RTX 4070 SUPER (12 GB), Ryzen 9 7900X3D, 32 GB de RAM, llama.cpp b13418 CUDA 12.4, una petición a la vez, temperatura 0, semilla 42, sin reutilización de caché de prompt y razonamiento medium.

| Perfil | Entrada | Tiempo hasta respuesta completa |
|---|---|---|
| 8K F16, physical batch 256 | Prompt de 2.282 tokens | 16,7 s (previamente 29,8 s con physical batch 64; procesamiento de prompt de 20,7 s a 7,0 s) |
| 8K F16, physical batch 768 | 5.758 tokens | 22,3 s (previamente 30,1 s con physical batch 256), ambas ejecuciones correctas |
| 8K F16, physical batch 768 | 228 tokens, tarea JSON corta en japonés | 15,7 s, 315 tokens generados, correcto |
| 128K Q8 KV, 22 capas GPU | Misma tarea de 228 tokens | 20,6 s, 387 tokens generados, correcto |
| 128K Q8 KV, 22 capas GPU | 117.649 tokens, recuperación en contexto largo | 386,5 s, 423 tokens generados, correcto con parada normal; 351,9 s dedicados al procesamiento del prompt |

## Requisitos de hardware

- VRAM estimada: el perfil 128K documentado requiere al menos 10.400 MiB libres para 22 capas en GPU, con caída a 21 capas si hay al menos 10.200 MiB libres; por debajo de ese umbral el lanzador recomendado no arranca.
- GPU de referencia validada: RTX 4070 SUPER de 12 GB, con 1.366 MiB de VRAM libre mínima durante la prueba de 117.649 tokens.
- Configuración alternativa: 8K F16 con physical batch 768 y 24 capas GPU dejaba solo unos 612 MiB libres con caché KV F16, insuficiente para uso diario.
- Cabe en GPU de consumo: sí, en el rango de 12 GB como la RTX 4070 SUPER; con menos VRAM habría que reducir capas en GPU (`-ngl`) y asumir descarga a RAM del sistema.
- CPU y RAM de referencia: Ryzen 9 7900X3D y 32 GB de RAM, con el modelo parcialmente descargado a CPU mediante `-ngl 22`.
- Opciones de despliegue: llama.cpp b13418 con CUDA 12.4 y servidor HTTP integrado (`--fit off`, `--flash-attn on`, `--jinja`). Otros backends como vLLM, Ollama o TGI no aparecen en la documentación del repositorio.
- Latencia y throughput: tiempo hasta respuesta completa de 20,6 s en tarea corta con perfil 128K y 386,5 s con entrada de 117.649 tokens; no se publica throughput de decodificación (tokens/s) ni rendimiento con respuestas largas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en los datos proporcionados; la ficha no puede ofrecer cifras de terceros sin inventarlas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad en este repositorio |
|---|---|---|---|---|
| Muse Glimmer 1.5 30B INT4 Q4_K (este repositorio) | 27.854.794.240 según metadatos | 131.072 tokens (compartidos) | Apache 2.0 | GGUF Q4_K y borrador DFlash-2 Q4_K |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo nuevo ni un fine-tune: los pesos son los originales de Meta redistribuidos sin cambios; cualquier mejora de comportamiento a 128K proviene exclusivamente de la configuración del runtime.
- Sesgos conocidos: no disponible; el autor no documenta evaluación de sesgos ni de seguridad del modelo base.
- Riesgo de alucinación: no evaluado en el repositorio; las pruebas publicadas son de recuperación y tareas cortas, no de generación abierta sobre contextos largos.
- Contexto: la ventana de 131.072 tokens es un presupuesto compartido entre prompt, historial de chat, plantilla, razonamiento y respuesta. La entrada más grande probada fue de 117.649 tokens y el autor indica explícitamente que estas pruebas no establecen un límite real de 131.072 ni paridad de calidad general.
- Idiomas: no hay lista oficial; solo hay evidencia anecdótica de una tarea JSON en japonés.
- Modalidad: solo texto; el proyector de visión no está incluido y las mediciones no cubren entrada multimodal.
- Rendimiento: una sola petición concurrente (`-np 1`), sin reutilización de caché de prompt y con un único equipo, lo que limita la extrapolación a entornos de producción con carga concurrente.
- Ajuste de frontend obligatorio: el autor advierte de que hay que sustituir la comprobación antigua de entrada de 8K, contabilizar plantilla e historial, reservar espacio para razonamiento y respuesta y avisar de desbordamiento de contexto en lugar de recortar en silencio el material fuente.
- Seguridad del despliegue: el ejemplo en PowerShell genera una API key local y advierte de no compartirla; el lanzador no incluye comprobación automática de VRAM, por lo que los umbrales son específicos de la máquina de pruebas.
- Licencia: Apache 2.0, con política de uso adicional (`USAGE_POLICY.md`) que debe revisarse antes de un uso comercial en producción; parte del árbol de licencias proviene de Meta y no del publicador del repositorio.
- Popularidad mínima: 89 descargas y 0 likes en el momento de la consulta, sin validación independiente de las mediciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/takenoko888/glimmer-1.5-30b-128k-4070-super
- Release oficial de Meta en GGUF (revisión fijada): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/tree/916bf4e6737f6e99751310a7d4c569f21da516aa
- Documentación de DFlash-2 de Meta: https://dev.meta.ai/docs/muse-glimmer/spec-decode
- Documentación del servidor de llama.cpp b13418: https://github.com/ggml-org/llama.cpp/blob/b13418/tools/server/README.md
- Release de llama.cpp b13418 para Windows CUDA 12.4: https://github.com/ggml-org/llama.cpp/releases/tag/b13418
