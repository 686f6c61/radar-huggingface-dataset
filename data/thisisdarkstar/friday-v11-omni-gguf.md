# ThisisDarkstar/friday-v11-omni-gguf

## Resumen

FRIDAY v11-omni (GGUF Q8) es un modelo de enrutamiento de intenciones y llamadas a herramientas, denominado DesktopIntent (`friday:v11-omni`), desarrollado por ThisisDarkstar para el asistente local de escritorio y voz F.R.I.D.A.Y. AI 2.0, orientado a Windows. Está afinado a partir de Qwen/Qwen2.5-0.5B-Instruct y se distribuye como un archivo GGUF cuantizado en Q8_0 de 531 MB, con 494.032.768 parámetros en los pesos. Su función no es conversar, sino transformar una orden en lenguaje natural en un array JSON estricto de llamadas a herramientas compatibles con el conjunto de más de 248 herramientas MCP del asistente.

El modelo delega el razonamiento abierto y la generación de código a un modelo mayor mediante la herramienta `delegate_to_reasoning_model`, y redirige los saludos hacia `chat_response`, de modo que su salida queda restringida a JSON sin texto conversacional ni etiquetas think. Se entrenó con el conjunto de datos ThisisDarkstar/friday-v11-tool-routing, con 40.798 exposiciones de entrenamiento y 4.997 filas de validación.

Su relevancia radica en que cubre un hueco muy concreto de los asistentes locales: la capa de decisión rápida y determinista entre la voz o el texto del usuario y la ejecución de herramientas del sistema operativo, funcionando en CPU o en GPU de gama baja sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen2.5-0.5B-Instruct, afinado para enrutamiento de herramientas) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (531 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF, con plantilla ChatML incluida en el Modelfile |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer pequeño de 0,5 mil millones de parámetros, y se distribuye únicamente en formato GGUF cuantizado en Q8_0. El Modelfile del repositorio define una plantilla ChatML y unos parámetros de generación orientados a la determinación: `temperature=0.0`, `top_k=1` y `num_predict=128`, de modo que la salida se limita a un array JSON corto con las llamadas a herramientas.

El ajuste se realizó sobre el conjunto de datos ThisisDarkstar/friday-v11-tool-routing, con 40.798 exposiciones de entrenamiento, 0 conflictos semánticos sin resolver declarados y 4.997 filas de validación tras eliminar 447 solapamientos con el entrenamiento. Las categorías cubiertas incluyen control de escritorio, aplicaciones, espacios de trabajo, multimedia, volumen y brillo, automatización de navegador, memoria (`remember_fact`, `recall_memory`, `forget_memory`), `standby`, OCR y automatización de interfaz de usuario (UIA), productividad y herramientas de desarrollo. No se indica en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de salida estructurada: devuelve exclusivamente arrays JSON estrictos con objetos `{"tool": ..., "args": {...}}`.
- Enrutamiento de intenciones: asigna comandos en lenguaje natural a las más de 248 herramientas MCP del asistente F.R.I.D.A.Y. AI 2.0.
- Soporte de tool calling y function calling, con ejecución de múltiples llamadas en una misma petición (por ejemplo, bajar el brillo y pausar el vídeo a la vez).
- Delegación de tareas: redirige el razonamiento abierto y la generación de código a un modelo mayor mediante `delegate_to_reasoning_model`.
- Gestión de memoria del asistente: herramientas para recordar, recuperar y olvidar hechos.
- Control del escritorio y del entorno: aplicaciones, espacios de trabajo, media, volumen y brillo, navegador y herramientas de desarrollo.
- Gestión de saludos y aperturas de conversación mediante `chat_response`.
- Capacidad multilingüe limitada al inglés: el único idioma declarado es `en`.
- No hay soporte declarado de visión, audio ni modo de razonamiento extendido con etiquetas think (la model card lo excluye expresamente de su salida).

## Casos de uso

- Asistentes de voz de escritorio: un orquestador local recibe la transcripción del usuario y llama al modelo para obtener el array JSON de herramientas. Con `temperature=0.0` y `top_k=1` la decisión es reproducible, algo esencial en un sistema de voz donde no hay revisión humana previa a la ejecución.
- Automatización de acciones de sistema en Windows: comandos como "sube el volumen y abre el navegador" se traducen directamente en llamadas a `decrease_brightness`, `media_play_pause` u otras herramientas MCP, sin pasar por la nube.
- Enrutamiento de intenciones en asistentes personales: separa las peticiones que corresponden a herramientas concretas de las que deben ir a un modelo mayor, evitando gastar capacidad de razonamiento en comandos triviales.
- Sistemas con privacidad estricta y poca memoria: 531 MB en Q8_0 permiten ejecutar la capa de decisión íntegramente en local, incluso en CPU, para escenarios donde no se pueden enviar transcripciones a servicios externos.
- Agentes de memoria a largo plazo: las herramientas `remember_fact`, `recall_memory` y `forget_memory` permiten construir un asistente que persiste preferencias del usuario entre sesiones.
- Pipelines de automatización de productividad: control de aplicaciones, OCR y automatización de interfaz de usuario permiten encadenar pasos sobre documentos y ventanas.
- Demos y prototipos de tool calling: el modelo sirve como ejemplo compacto de un router JSON determinista sobre un conjunto de herramientas tipadas, fácil de reproducir con Ollama y el Modelfile incluido.
- Escritorio habilitado para desarrolladores: el bloque de herramientas incluye utilidades de desarrollo, por lo que puede actuar como capa de despacho de tareas concretas mientras el código real lo genera el modelo delegado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,6 GB para el archivo GGUF Q8_0 (531 MB); con el contexto y los buffers de la librería, el consumo real será algo mayor, pero del orden de 1 GB.
- GPU recomendadas: cualquier GPU con 1 GB o más de memoria libre; el modelo no necesita aceleradores de gama alta.
- Cómodo en GPU de consumo: cabe en iGPU integradas, en cualquier RTX o GTX reciente y en CPUs modernas sin aceleración gráfica.
- Despliegue: Ollama (`ollama run hf.co/ThisisDarkstar/friday-v11-omni-gguf:Q8_0` o `ollama create` con el Modelfile incluido); al ser GGUF, es compatible con llama.cpp y otros motores que lean formato GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Con 494 millones de parámetros en Q8_0 y `num_predict=128`, la generación típica debería ser muy rápida en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FRIDAY v11-omni (Q8_0) | 494.032.768 | No disponible | Router JSON para más de 248 herramientas MCP | MIT | Hugging Face (GGUF) |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5 mil millones | No disponible en esta ficha | Instrucciones generales y tool calling | Licencia de Qwen (no verificada en esta ficha) | Hugging Face |
| Alternativas de enrutamiento de herramientas de 0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativos entre FRIDAY v11-omni y otros routers de herramientas del mismo tamaño, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- El modelo solo está declarado para inglés (`language: en`); los comandos en otros idiomas pueden enrutarse mal.
- No es un modelo conversacional: su salida esperada es exclusivamente JSON. Si se usa con otros parámetros de muestreo distintos de los del Modelfile, puede desviarse del formato estricto.
- Está acoplado al conjunto de herramientas MCP de F.R.I.D.A.Y. AI 2.0: las herramientas nombres y argumentos del dataset no coincidirán con los de un asistente propio.
- Riesgo de alucinación de nombres de herramientas o argumentos cuando la orden del usuario no se corresponde con ninguna herramienta del catálogo; conviene validar el JSON contra el esquema antes de ejecutarlo.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada, más allá de los heredados del modelo base Qwen2.5-0.5B-Instruct.
- Licencia MIT: permite uso comercial sin restricción documentada en esta ficha, pero se recomienda revisar también la licencia del modelo base Qwen2.5 por si impusiera condiciones adicionales.
- El número de descargas (236) y de likes (0) indica un proyecto reciente (creado el 23 de diciembre de 2026) y sin validación comunitaria amplia; conviene probarlo antes de llevarlo a producción.
- La longitud de contexto no se documenta; el uso previsto (`num_predict=128`) asume peticiones cortas, no conversaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThisisDarkstar/friday-v11-omni-gguf
- Dataset de entrenamiento: https://huggingface.co/datasets/ThisisDarkstar/friday-v11-tool-routing
- Repositorio GitHub del asistente: https://github.com/thisisdarkstar/FRIDAY-AI-Assistant
- Showcase: https://thisisdarkstar.github.io/FRIDAY-AI-Assistant/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
