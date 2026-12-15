# sauceyy909/Scout

## Resumen
Scout es un ajuste fino (fine-tuning) del modelo multimodal google/gemma-4-12B-it, publicado por el usuario sauceyy909 bajo licencia Apache 2.0. Se presenta como un asistente de escritorio con capacidades agénticas: búsqueda web, ejecución de comandos y manejo de ficheros, además de especialización declarada en física cuántica, diagramas de Feynman y calibración de confianza (etiqueta "grdu"). El repositorio incluye pesos en safetensors y GGUF, y el autor distribuye una aplicación de escritorio para Windows y Linux que consume el modelo a través de una API propia con GPU dedicada y vLLM.

El modelo se apoya en la arquitectura multimodal de Gemma 4 (pipeline image-text-to-text, con soporte declarado de audio y "any-to-any") y en un ajuste realizado con QLoRA/PEFT y Unsloth sobre el modelo base de 12B. La ventana de contexto declarada en las etiquetas es de 262 000 tokens, orientada a tareas de contexto largo, agentes de código y razonamiento científico. El idioma declarado en la model card es únicamente inglés.

La relevancia actual radica en su enfoque de producto: no es solo un checkpoint, sino un paquete con aplicación de escritorio, ejecución local de comandos y un modelo secundario ("Scout Cyan") para razonamiento extendido. No obstante, la información técnica publicada es escasa: no hay detalles del dataset de ajuste, hiperparámetros, resultados de benchmarks ni métricas de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal basada en Gemma 4 (pipeline image-text-to-text; etiquetas "any-to-any" y audio); detalles internos no disponibles |
| Parametros totales | 12B (según nombre del modelo base google/gemma-4-12B-it; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262 000 tokens (según etiqueta "262k") |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles); safetensors en el repo |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, LoRA (PEFT) |

## Arquitectura y entrenamiento
Scout parte de google/gemma-4-12B-it, un modelo multimodal de 12 000 millones de parámetros con pipeline image-text-to-text. El ajuste se realizó mediante QLoRA con las librerías PEFT y Unsloth, según las etiquetas de la model card. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO adicionales.

Las etiquetas indican especialización en física cuántica, diagramas de Feynman, física de partículas, calibración de confianza y un mecanismo denominado "grdu" (separación de afirmaciones establecidas, dependientes del modelo y especulativas, según los ejemplos del widget). No se documenta la innovación técnica concreta de ese mecanismo ni su implementación. Tampoco se detallan técnicas de decodificación especulativa, atención lineal u otras optimizaciones.

## Capacidades
- Generación de texto conversacional en inglés, con soporte de razonamiento multi-paso y modo de "pensamiento" visible en la aplicación de escritorio (niveles de esfuerzo de SuperSpeed a Ultra).
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text); las etiquetas mencionan también audio y "any-to-any", aunque no hay documentación técnica que lo respalde.
- Tool calling y ejecución de comandos: PowerShell en Windows y bash en Linux, lectura y escritura de ficheros, con encadenamiento de pasos (escribir, ejecutar, leer error, corregir, reejecutar).
- Búsqueda web con citación de fuentes.
- Generación de código y agentes de programación (etiquetas "coding-agent", "agentic").
- Especialización declarada en física cuántica y diagramas de Feynman, con ejemplos de QED (e+e- → mu+mu-) y QCD (desdoblamiento gluón → quark-antiquark).
- Separación de afirmaciones por nivel de confianza (establecido / dependiente del modelo / especulativo) mediante el mecanismo "grdu".
- Generación de arte vectorial (según la tabla de casos de uso de la model card).

## Casos de uso
- Asistente de escritorio agéntico: el modelo encadena escritura de scripts, ejecución en shell y corrección de errores hasta completar la tarea, con aprobación del usuario antes de cada comando. Adecuado por su soporte nativo de tool calling y ejecución de comandos en Windows y Linux.
- Automatización de tareas de ficheros: renombrado de fotos por fecha, conversión de CSV a informes, lectura y guardado de ficheros en Documents/Scout. El contexto de 262 000 tokens permite manejar ficheros y trazas largas en una sola sesión.
- Depuración de código en producción: ante un traceback, el modelo abre el fichero, localiza el error, lo reescribe y reejecuta el programa. Su orientación a "coding-agent" y el bucle de ejecución lo hacen apto para este flujo.
- Búsqueda y verificación de información actual: consultas sobre versiones de software, precios o noticias con búsqueda web y citación de fuentes, útil para tareas que requieren datos recientes fuera del corpus de entrenamiento.
- Razonamiento científico asistido: explicación de procesos de QED/QCD, lectura de diagramas de Feynman y separación de afirmaciones por nivel de confianza, orientado a investigadores que necesitan distinguir lo establecido de lo especulativo.
- Generación de activos gráficos: creación de logotipos en arte vectorial escalable, según los casos de uso declarados por el autor.
- Evaluación de calibración de confianza: el mecanismo "grdu" puede emplearse para auditar respuestas y marcar afirmaciones no verificadas en flujos de revisión.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de 12B, las estimaciones habituales serían aproximadamente 24 GB en fp16, 12-14 GB en 8 bits y 7-9 GB en cuantizaciones GGUF de 4 bits; son estimaciones genéricas, no datos publicados por el autor.
- GPU recomendadas: no especificadas. El autor indica que el servicio en la nube usa vLLM sobre una GPU dedicada, sin detallar el modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño, cabría en RTX 4090 (24 GB) en fp16 o en GPUs de 8-12 GB con cuantización GGUF de 4-8 bits, pero no hay verificación publicada.
- Opciones de despliegue: transformers, llama.cpp, Ollama (según etiquetas) y vLLM (usado por el servicio del autor). También se distribuyen pesos LoRA/PEFT.
- Latencia y throughput: no disponibles. La aplicación de escritorio ofrece niveles de esfuerzo (SuperSpeed a Ultra) y factura por segundos de generación, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scout (sauceyy909) | 12B | 262k | Sí (image-text-to-text; audio por etiqueta) | Apache 2.0 | HF + app de escritorio |
| google/gemma-4-12B-it (base) | 12B | No disponible en la información | Sí (image-text-to-text) | No disponible en la información | HF |
| Scout Cyan (sauceyy909) | No disponible | No disponible | No disponible | No disponible | HF |

La comparación con otros modelos de 12B multimodales no puede completarse con los datos disponibles; el único par claro es el modelo base google/gemma-4-12B-it, del que Scout hereda arquitectura y tamaño.

## Limitaciones y advertencias
- Idioma: solo inglés declarado; el rendimiento en castellano no está documentado.
- Sesgos conocidos: no disponibles; no hay evaluación de sesgos publicada.
- Riesgo de alucinación: no cuantificado. El mecanismo "grdu" pretende separar afirmaciones especulativas, pero no hay métricas que lo validen.
- Licencia: Apache 2.0 para los pesos, lo que permite uso comercial; la aplicación de escritorio tiene su propia licencia (desktop/LICENSE.md) que debe revisarse por separado.
- El modelo base google/gemma-4-12B-it puede tener términos de uso adicionales que conviene verificar antes de un despliegue comercial.
- La model card está orientada a la promoción de la aplicación de escritorio y el servicio de pago; la documentación técnica del ajuste (dataset, hiperparámetros, evaluación) es muy escasa.
- El recuento de parámetros no está verificado y no debe inferirse de él el tamaño de los pesos ni la VRAM.
- La aplicación de escritorio no está firmada digitalmente en Windows, lo que puede activar avisos del sistema.
- Las capacidades de audio y "any-to-any" solo aparecen como etiquetas, sin documentación que las respalde.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sauceyy909/Scout
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Scout Cyan: https://huggingface.co/sauceyy909/Scout-Cyan
- Consola de cuenta: https://scoutconsole.surge.sh
- Política de privacidad: https://scoutconsole.surge.sh/privacy/
- Eliminación de cuenta: https://scoutconsole.surge.sh/delete/
- Descarga Windows: https://prizm-scout-api.airwave-api.workers.dev/v1/t/dl/Scout-Setup-1.0.0.exe?from=hf
- Descarga Linux: https://prizm-scout-api.airwave-api.workers.dev/v1/t/dl/Scout-1.0.0-amd64.deb?from=hf
- Sumas de verificación: desktop/SHA256SUMS.txt (en el repositorio)
