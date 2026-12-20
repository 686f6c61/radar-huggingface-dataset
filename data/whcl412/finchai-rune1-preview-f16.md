# whcl412/FinchAI-Rune1-Preview-f16

## Resumen

FinchAI-Rune1-Preview es un modelo multimodal de 1,55 mil millones de parametros desarrollado por el usuario whcl412 como primer lanzamiento de la serie FinchAI. Se construye mediante ajuste fino con LoRA sobre el modelo base MiniCPM-V 4.7-1B de OpenBMB (面壁智能), una arquitectura de tipo `minicpmv4_7` orientada a entrada de imagen y texto. El objetivo principal no es la generacion generica, sino la "capacidad de juicio" en tool calling: decidir cuando llamar a una herramienta, cual elegir entre varias candidatas, cuando pedir aclaracion si faltan parametros y cuando no llamar a ninguna.

El modelo se distribuye en formato bfloat16 completo (2,9 GB de pesos, 3,1 GB de repositorio) con licencia Apache 2.0 y soporte para chino e ingles. Su relevancia actual radica en que aborda un problema recurrente en modelos pequenos: la mayoria de los modelos de ~1B aprenden a invocar herramientas por coincidencia de patrones, pero fallan en la seleccion semantica y en la deteccion de parametros faltantes. FinchAI-Rune1-Preview documenta una mejora de 9 puntos sobre el modelo base en una bateria de 27 pruebas de juicio de tool calling (27/27 frente a 21/27), con especial enfasis en la generalizacion a herramientas nunca vistas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | minicpmv4_7 (multimodal, vision-lenguaje) |
| Parametros totales | 1.554.476.272 (~1,55B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con secuencias de hasta 950 tokens) |
| Tipos de cuantizacion | bfloat16 (f16); GGUF verificado pero no publicado; MLX 4bit no soportado |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal `minicpmv4_7` del base MiniCPM-V 4.7-1B de OpenBMB, que combina un tronco de lenguaje con una torre de vision para entrada de imagen y texto. Sobre este base se aplico un ajuste fino con LoRA enfocado exclusivamente en el tronco de texto, por lo que la torre de vision permanece en su estado original sin refuerzo adicional. El entrenamiento se realizo en Apple Silicon con transformers, PEFT y MPS, sin verificacion en CUDA.

Los datos de entrenamiento son 100% sinteticos y programaticamente generados (600 muestras), organizados en cinco subtipos de agente: `single` (25%, llamada estandar en dos pasos), `recover` (20%, recuperacion ante errores), `disambig` (20%, desambiguacion entre herramientas similares), `no_tool` (20%, casos donde no se debe llamar a ninguna herramienta) y `ask_back`/`ask_direct` (15%, pedir aclaracion o invocar directamente segun completitud de parametros). Cada muestra proviene de un "sandbox" con nombres de herramientas, esquemas de parametros, estilos de rutas y mensajes de error independientes, de modo que el modelo debe leer las definiciones para resolver la tarea. Se aplicaron seis capas de prevencion de fuga de datos, incluyendo aislamiento fisico de espacios de nombres y bloqueo duro en el generador para sandboxes reservados. Para evitar olvido catastrofico durante el entrenamiento incremental se mantuvo la proporcion completa de las seis categorias, se redujo la tasa de aprendizaje a la mitad y se entreno solo 0,5 epocas.

## Capacidades

- Generacion de texto conversacional en chino e ingles, con respuestas breves y sin adulacion.
- Tool calling y function calling con formato de salida XML (`<tool_call>`, `<function=...>`, `<parameter=...>`).
- Capacidad de juicio para decidir si invocar una herramienta, cual elegir entre varias y si faltan parametros obligatorios.
- Recuperacion ante errores de herramientas: leer el mensaje de error y reintentar con parametros corregidos.
- Generalizacion a definiciones de herramientas no vistas durante el entrenamiento (verificado en sandboxes reservados).
- Modo de razonamiento con contenido separado en el campo `reasoning_content`.
- Capacidad multimodal de entrada de imagen y texto heredada del base, aunque la torre de vision no fue reforzada durante el ajuste fino.
- Soporte de razonamiento multi-paso limitado por el tamano del modelo.

## Casos de uso

- Agente local de escritorio: el modelo actua como "cerebro de seleccion de herramientas" para un asistente que gestiona ficheros, procesos o notificaciones, decidiendo que accion ejecutar segun la peticion del usuario y las definiciones disponibles.
- Automatizacion de tareas administrativas con sandbox de herramientas: integrado en un pipeline que expone funciones de consulta a bases de datos, envio de correos o generacion de informes, donde el modelo debe elegir la herramienta correcta y pedir aclaracion si faltan datos.
- Asistente de atencion al cliente en chino o ingles: gestiona conversaciones multi-turno con respuestas concisas y puede invocar herramientas de consulta de pedidos o tickets cuando el usuario proporciona los parametros necesarios.
- Enrutamiento de peticiones en sistemas RAG: el modelo decide si una consulta requiere busqueda en indice, consulta a base de datos o respuesta directa, evitando invocaciones innecesarias.
- Prototipado de agentes sobre Apple Silicon: al ejecutarse en MPS con ~3,1 GB de memoria residente, es adecuado para desarrollo local en MacBook Pro M4 con 16 GB de RAM.
- Evaluacion de diseno de herramientas: sirve como banco de pruebas para validar si las descripciones y esquemas de parametros de un conjunto de herramientas son lo bastante claros para que un modelo pequeno las seleccione correctamente.
- Generacion de codigo asistida con herramientas: puede invocar funciones de lectura de ficheros o ejecucion de comandos en flujos de desarrollo, siempre que el host valide las llamadas contra un registro.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados corresponden a una bateria propia de 27 pruebas de juicio de tool calling, comparando el modelo ajustado con el base MiniCPM-V 4.7-1B:

| Grupo | FinchAI-Rune1-Preview | Base MiniCPM-V 4.7-1B |
|---|---|---|
| Juicio (cuando llamar / pedir aclaracion / elegir herramienta) | 9/9 | 3/9 |
| Identidad | 3/3 | 0/3 |
| Sandbox reservado (herramientas no vistas) | 6/6 | 6/6 |
| Sandbox entrenado | 6/6 | 6/6 |
| General (QA / codigo / rechazo) | 3/3 | 3/3 |
| Total | 27/27 | 21/27 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Rendimiento medido en MacBook Pro M4 con 16 GB de RAM (MPS):

| Metrica | Valor |
|---|---|
| Tamano de pesos | 2,9 GB (bfloat16) |
| Memoria residente tras carga | ~3,1 GB |
| Pico de memoria en entrenamiento/inferencia | ~6,5 GB |
| Velocidad de entrenamiento | 2,2-3,5 s/muestra (secuencias de hasta 950 tokens) |

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,1 GB en bfloat16; no hay versiones cuantizadas publicadas (GGUF verificado pero sin publicar, MLX 4bit no soportado por `mlx_lm`).
- GPU recomendadas: Apple Silicon con MPS (unico entorno verificado); no se ha probado en CUDA.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4 GB de VRAM en bfloat16; en Apple Silicon requiere ~3,1 GB de memoria unificada.
- Opciones de despliegue: transformers >= 5.18.0 con `AutoModelForImageTextToText`; Ollama y llama.cpp no disponibles (GGUF sin publicar); vLLM y TGI no verificados.
- Latencia y throughput: no disponibles; el entrenamiento en M4 se midio a 2,2-3,5 s/muestra, pero no hay datos de inferencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinchAI-Rune1-Preview | 1,55B | No disponible (entrenamiento <=950 tokens) | Tool calling con juicio | Apache 2.0 | Hugging Face, ModelScope |
| MiniCPM-V 4.7-1B (base) | ~1B | No disponible | Multimodal general | Apache 2.0 | Hugging Face |
| Otros modelos de ~1B para tool calling | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con alternativas de la misma categoria en la informacion proporcionada. La unica comparacion documentada es frente a su propio modelo base, con una mejora de 9 puntos en la bateria de 27 pruebas (27/27 frente a 21/27).

## Limitaciones y advertencias

- Sesgos conocidos: el modelo muestra un sesgo de posicion en la seleccion de herramientas; cambiar el orden de las herramientas en la lista altera la eleccion aunque la pregunta sea identica. Se recomienda colocar las herramientas mas probables primero y pasar solo las relevantes.
- Riesgo de alucinacion: puede inventar nombres de herramientas que no estan en la lista proporcionada. El host debe validar toda llamada contra un registro antes de ejecutarla.
- Riesgo de fabricacion de resultados: si la salida de una herramienta no contiene directamente la respuesta, el modelo puede inventar cifras en lugar de indicar que falta informacion (ejemplo documentado: respondio "269" cuando el valor real era 20). Se recomienda exponer herramientas que devuelvan directamente la respuesta final.
- Limitaciones de contexto: el entrenamiento se realizo con secuencias de hasta 950 tokens, por lo que la comprension de documentos largos es limitada.
- Limitaciones de idioma: solo chino e ingles; la generalizacion entre distintas formulaciones linguisticas es limitada.
- Capacidad multimodal no reforzada: aunque el base soporta imagenes, el LoRA solo entreno el tronco de texto, por lo que el rendimiento en tareas visuales no esta garantizado.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion; no obstante, es una version Preview con datos sinteticos y el autor recomienda autoevaluacion antes de produccion.
- Caveats de produccion: el modelo puede emitir etiquetas think huerfanas en la salida (el host debe filtrarlas); el contenido de razonamiento puede mostrar artefactos de plantilla con mezcla de chino e ingles; los detalles de identidad pueden ser inventados.
- Compatibilidad: no hay version MLX 4bit porque `mlx_lm` no soporta la arquitectura `minicpmv4_7`; no hay GGUF publicado porque la conversion pierde la capacidad visual.
- Entorno verificado: el flujo completo (carga, ajuste fino y fusion) solo se ha probado en Apple Silicon con MPS, no en CUDA.

## Enlaces

- Hugging Face: https://huggingface.co/whcl412/FinchAI-Rune1-Preview-f16
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- ModelScope: whcl412/FinchAI-Rune1-Preview-f16
- GitHub (scripts de entrenamiento, generador de datos, scripts de evaluacion y adapter LoRA): hwc-cell/FinchAI-Rune1-Preview
