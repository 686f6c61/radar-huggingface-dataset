# ThisisDarkstar/friday-v11-omni-gguf

## Resumen

FRIDAY v11-omni (GGUF · Q8), también denominado DesktopIntent (`friday:v11-omni`), es un modelo compacto de enrutamiento de intenciones y generación de llamadas a herramientas, desarrollado por ThisisDarkstar para el asistente de escritorio y voz local F.R.I.D.A.Y. AI 2.0 en Windows. Su función es recibir un comando en lenguaje natural y devolver únicamente un array JSON estricto de llamadas a herramientas compatible con el catálogo de más de 248 herramientas MCP del asistente, sin texto conversacional ni tokens de razonamiento intermedios.

El modelo se distribuye como un único archivo GGUF cuantizado en Q8 de 531 MB, lo que permite ejecutarlo localmente con Ollama en hardware modesto. La arquitectura base no se detalla en la información disponible; el autor solo indica que se entrenó sobre el dataset `ThisisDarkstar/friday-v11-tool-routing` con 40.798 exposiciones de entrenamiento y 4.997 filas de validación. Es relevante ahora porque ejemplifica el patrón de "router especializado": en lugar de usar un LLM grande para decidir qué herramienta invocar, se delega esa tarea a un modelo pequeño determinista (temperatura 0,0, top_k 1) y se reserva el razonamiento abierto para un modelo mayor mediante `delegate_to_reasoning_model`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8 (archivo `friday-v11-omni-q8.gguf`, 531 MB) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (compatible con Ollama) |

## Arquitectura y entrenamiento

La información disponible no especifica la arquitectura del modelo base (transformer, MoE, SSM u otra), ni el número de parámetros, ni la longitud de contexto. Lo que sí se documenta es el pipeline de entrenamiento: el modelo se ajustó sobre el dataset `ThisisDarkstar/friday-v11-tool-routing`, con 40.798 exposiciones de entrenamiento (el autor indica 0 conflictos semánticos sin resolver) y 4.997 filas de validación tras eliminar 447 solapamientos con el conjunto de entrenamiento (train-leak).

El dataset cubre control de escritorio, aplicaciones, espacios de trabajo, multimedia, volumen y brillo, automatización de navegador, memoria (`remember_fact`, `recall_memory`, `forget_memory`), `standby`, OCR/UIA, productividad y herramientas de desarrollo. El modelo se acompaña de un `Modelfile` con plantilla ChatML y parámetros de decodificación deterministas (`temperature=0.0`, `top_k=1`, `num_predict=128`), lo que refuerza su uso como clasificador/enrutador de salida estructurada más que como generador de texto libre. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de llamadas a herramientas en formato JSON estricto (array de objetos con `tool` y `args`).
- Tool calling y function calling orientados a un catálogo de más de 248 herramientas MCP.
- Enrutamiento de intenciones (intent routing) para comandos de escritorio en lenguaje natural.
- Soporte de múltiples llamadas a herramientas en una sola respuesta (por ejemplo, bajar brillo y pausar vídeo simultáneamente).
- Delegación explícita de razonamiento abierto o programación a un modelo mayor mediante `delegate_to_reasoning_model`.
- Gestión de memoria del asistente: `remember_fact`, `recall_memory` y `forget_memory`.
- Respuestas conversacionales básicas para saludos mediante `chat_response`.
- Control de escritorio: aplicaciones, espacios de trabajo, multimedia, volumen, brillo, automatización de navegador, OCR/UIA, productividad y herramientas de desarrollo.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Asistente de voz y escritorio local en Windows: el modelo actúa como capa de enrutamiento entre el reconocimiento de voz y el ejecutor de herramientas, devolviendo JSON determinista con temperatura 0,0 para minimizar variabilidad en producción.
- Automatización de control del sistema: comandos como "baja el brillo y pausa el vídeo" se traducen en múltiples llamadas a herramientas (`decrease_brightness`, `media_play_pause`) en una sola pasada.
- Enrutamiento hacia modelos mayores: cuando la petición requiere razonamiento abierto o generación de código, el modelo emite `delegate_to_reasoning_model` y deriva la tarea a un LLM de mayor tamaño, ahorrando cómputo local.
- Gestión de memoria persistente del asistente: integración con `remember_fact`, `recall_memory` y `forget_memory` para almacenar y recuperar preferencias del usuario entre sesiones.
- Automatización de navegador y productividad: traducción de instrucciones naturales en acciones sobre el navegador, aplicaciones de productividad y herramientas de desarrollo incluidas en el catálogo MCP.
- Despliegue en equipos con recursos limitados: al ocupar 531 MB en Q8 y ejecutarse con Ollama, puede correr en portátiles y equipos de escritorio sin GPU dedicada, manteniendo el asistente completamente local.
- Integración en pipelines de agentes: su salida JSON estricta y su decodificación determinista lo hacen adecuado como primer eslabón de un agente multi-paso que despacha acciones a ejecutores especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo Q8 ocupa 531 MB, por lo que el modelo cabe holgadamente en memoria de cualquier GPU consumer actual y también en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente (RTX 4090, A100 o H100 no son necesarias).
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: Ollama (soporte documentado, tanto con `ollama run hf.co/ThisisDarkstar/friday-v11-omni-gguf` como creando el modelo con el `Modelfile` incluido). Otros runtimes GGUF (llama.cpp, etc.) no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. Como referencia estructural, este modelo se posiciona en la categoría de routers de herramientas compactos en GGUF para asistentes locales, pero no se ofrecen métricas que permitan una comparación cuantitativa con alternativas.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| FRIDAY v11-omni (Q8) | no disponible | no disponible | MIT | GGUF | Router de herramientas para 248+ herramientas MCP |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: solo inglés; no se documenta soporte multilingüe, por lo que los comandos en castellano pueden degradar el enrutamiento.
- Alcance restringido: el modelo está especializado en emitir llamadas a herramientas del catálogo de FRIDAY; no es un generador de texto general ni un modelo de razonamiento.
- Dependencia del catálogo: las herramientas disponibles y su nomenclatura están ligadas al proyecto F.R.I.D.A.Y. AI 2.0; fuera de ese ecosistema su utilidad es limitada.
- Riesgo de alucinación de herramientas: aunque el entrenamiento reporta 0 conflictos semánticos sin resolver, no hay benchmarks públicos que cuantifiquen la tasa de llamadas incorrectas o inexistentes.
- Sin datos de arquitectura ni contexto: no se puede evaluar el comportamiento con prompts largos ni el límite de tokens de entrada.
- Licencia MIT: permite uso comercial, pero conviene revisar las dependencias del proyecto FRIDAY y del catálogo MCP asociado.
- Adopción mínima: 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/ThisisDarkstar/friday-v11-omni-gguf
- Dataset de entrenamiento: https://huggingface.co/datasets/ThisisDarkstar/friday-v11-tool-routing
- GitHub del proyecto: https://github.com/thisisdarkstar/FRIDAY-AI-Assistant
- Showcase: https://thisisdarkstar.github.io/FRIDAY-AI-Assistant/
