# Valen-Team/Valen-CUA-Preview

## Resumen

Valen-CUA-Preview es un modelo de decisión de clase 4B desarrollado por Valen-Team, construido sobre la arquitectura y la interfaz de inferencia de Valen-Decision-1.5. Está diseñado específicamente como apoyo para Open Skydive, un agente de escritorio controlable por voz o texto. Su función dentro del flujo de trabajo de doble modelo es actuar como verificador y localizador: propone la siguiente acción, localiza controles concretos en capturas de pantalla, comprueba si la acción previa tuvo éxito y detecta cambios que exijan un nuevo plan.

El modelo combina razonamiento multimodal (texto e imagen) con tareas de decisión estructurada: elección entre opciones, verificación de resultados y localización de controles mediante bounding boxes y puntos normalizados. Está entrenado para transcripciones de comandos en inglés y chino, y para selección y localización de controles en capturas de escritorio y web. Con 4.547.291.949 parámetros y licencia Apache 2.0, es relevante ahora porque los agentes computer-use están pasando de prototipos a producto, y este tipo de modelo especializado cubre la capa de grounding y control de calidad que los LLM generalistas no resuelven de forma fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal de decisión y grounding; backbone congelado durante el entrenamiento de las cabezas) |
| Parametros totales | 4.547.291.949 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el ejemplo usa `dtype="auto"`) |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9,1 GB) |

## Arquitectura y entrenamiento

Valen-CUA-Preview reutiliza la arquitectura y la interfaz de inferencia de Valen-Decision-1.5-4B. El backbone se mantuvo congelado y se entrenaron las cabezas de decisión y grounding sobre 14.000 preguntas supervisadas. Las tareas cubren transcripciones de comandos en inglés y chino, resultados de acciones y la selección y localización de controles en capturas de pantalla de escritorio y web.

La interfaz de inferencia es un método `predict` que recibe un diccionario con un campo `model`, una entrada multimodal (texto o lista de bloques con `input_text` e `input_image`) y una lista de preguntas tipadas (`choice`, `bbox`). Las respuestas devuelven la opción elegida o, en el caso de grounding, un `bbox` en formato `[left, top, right, bottom]`, un `point` en formato `[x, y]` y un `confidence`, con coordenadas normalizadas al ancho y alto de la imagen y origen en la esquina superior izquierda. El repositorio incluye checkpoint completo, procesador y código de inferencia, y requiere `trust_remote_code=True` y Python 3.12 con las versiones fijadas en `requirements.txt`.

## Capacidades

- Decisión estructurada entre opciones: clasifica cómo debe actuar un agente ante una instrucción del usuario (pausar, continuar, detener, corregir, etc.).
- Grounding visual: localiza controles y etiquetas en capturas de pantalla mediante bounding boxes y puntos normalizados con puntuación de confianza.
- Verificación de resultados: comprueba si la acción anterior del agente tuvo éxito.
- Detección de cambios de plan: señala situaciones que requieren un nuevo plan por parte del planner.
- Distinción de intención: diferencia un comando nuevo de una corrección, una pausa o conversación de fondo.
- Procesamiento multimodal de texto e imagen en una misma llamada.
- Soporte de transcripciones de voz en inglés y chino.
- Tool calling / function calling: no disponible como capacidad documentada; la interfaz es de decisión y grounding, no de generación de llamadas a herramientas.
- Agentes y razonamiento multi-paso: actúa como componente de verificación dentro de un flujo de agente de doble modelo (planner + verificador), no como agente autónomo completo.
- Capacidades multilingües: inglés y chino.
- Capacidad especial: modo de decisión con preguntas tipadas y salida estructurada con confianza.

## Casos de uso

- Agente de escritorio controlado por voz: integrado en Open Skydive, el modelo interpreta la transcripción, decide si es un comando nuevo, una corrección o una pausa, y propone la siguiente acción mientras el planner principal genera el plan.
- Localización de controles en entornos de escritorio: dado un comando como "haz clic en Apariencia" y una captura de pantalla, devuelve el bounding box y el punto exacto del control, lo que permite a un agente ejecutar clics con precisión sin depender de selectores de accesibilidad.
- Automatización de flujos web sin API: en lugar de integrar selectores DOM, el agente captura la pantalla y usa el modelo para localizar botones y campos de formulario, útil en aplicaciones legacy o con interfaces cambiantes.
- Control de calidad de acciones de agentes: tras cada paso de un agente, el modelo verifica si la acción surtió efecto (por ejemplo, si se abrió el menú esperado) y marca fallos que deban provocar un replan.
- Asistentes de accesibilidad: para usuarios que operan el escritorio por voz, el modelo ayuda a resolver la ambigüedad de "pulsa el botón de guardar" localizando el control visible en la pantalla actual.
- Supervisión de tareas largas: el modelo detecta interrupciones del usuario ("pausa hasta que confirme") y clasifica la intención para que el orquestador pause, cancele o continúe la tarea en curso.
- Automatización de pruebas de interfaz: puede usarse como oráculo de grounding en suites de pruebas que validen que un control concreto es visible y localizable en una captura dada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 4.547.291.949 parámetros, en fp16 el peso ocupa aproximadamente 9,1 GB; en cuantización de 8 bits rondaría 4,5-5 GB y en 4 bits unos 2,5-3 GB, cifras estimadas a partir del tamaño de parámetros y no publicadas por el autor.
- GPU recomendadas: no disponibles en la documentación. El ejemplo de la model card usa `cuda:0` sin especificar modelo de GPU.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 12-16 GB o más en fp16 (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) y en tarjetas de 8 GB con cuantización; no confirmado por el autor.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `attn_implementation="sdpa"` es la vía documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el uso de código personalizado y el pipeline `feature-extraction` hacen que esas integraciones no estén garantizadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Valen-CUA-Preview (Valen-Team) | 4.547.291.949 | no disponible | Decisión y grounding para agentes computer-use | Apache 2.0 | Hugging Face, con código de inferencia incluido |
| Valen-Decision-1.5-4B (Valen-Team) | clase 4B | no disponible | Decisión multimodal general (texto, imagen y vídeo) | no disponible en la información proporcionada | Hugging Face |
| Valen (Valen-Team, GitHub) | 0.8B y otros | no disponible | Modelos de decisión multimodales abiertos | no disponible en la información proporcionada | GitHub |

No se dispone de datos de benchmarks ni de comparativas publicadas frente a modelos de grounding de terceros en la información proporcionada.

## Limitaciones y advertencias

- Las transcripciones de voz incompletas y la conversación de fondo pueden clasificarse erróneamente; el autor recomienda usar transcripciones para los comandos de voz.
- El grounding puede apuntar a un control similar cuando el objetivo solicitado no está presente en la pantalla; conviene verificar la ventana activa y la captura actual antes de actuar.
- Requiere confirmación del usuario para acciones sensibles; el modelo no ejecuta acciones por sí mismo, solo decide y localiza.
- El modelo está especializado en decisión y grounding para agentes de escritorio; no es un generador de texto general ni un modelo de razonamiento abierto.
- Idiomas limitados a inglés y chino; no hay soporte documentado de castellano.
- Requiere ejecutar código personalizado (`trust_remote_code=True`); el autor recomienda revisarlo antes de habilitarlo y fijar el snapshot a un commit revisado para despliegues reproducibles.
- Es una versión preview con pesos actualizados y un identificador de release específico, por lo que su comportamiento puede cambiar entre versiones.
- Licencia Apache 2.0, con un archivo adicional `LICENSE-Valen` que debe revisarse antes de uso comercial.
- No se han publicado datos de benchmarks, longitud de contexto ni requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/Valen-Team/Valen-CUA-Preview
- Modelo base de referencia: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Repositorio Open Skydive: https://github.com/Valen-Team/open-skydive
- Repositorio Valen en GitHub: https://github.com/Valen-Team/Valen
