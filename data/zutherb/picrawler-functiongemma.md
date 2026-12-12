# zutherb/picrawler-functiongemma

## Resumen

PiCrawler FunctionGemma (revisión `round5c`) es un ajuste fino de `google/functiongemma-270m-it` desarrollado por zutherb para convertir comandos de voz cortos en llamadas a herramientas (tool calls) destinadas a un robot cuadrúpedo SunFounder PiCrawler montado sobre una Raspberry Pi 5. El modelo actúa como el "cerebro rápido" del robot: las peticiones que no puede mapear a una herramienta se derivan a un modelo de mayor tamaño.

Se trata de un modelo pequeño (270 millones de parámetros, arquitectura Gemma 3) especializado exclusivamente en alemán: tanto el prompt de sistema como todos los datos de entrenamiento están en alemán, y los comandos en inglés nunca se entrenaron. La revisión actual añade herramientas de misión (explorar una habitación o la casa, nombrar y visitar salas, seguir a una persona, buscar un objeto, saludar) a las siete herramientas de movimiento de la revisión anterior.

Su relevancia radica en el despliegue en el borde (edge): se distribuye una versión int8 en formato LiteRT-LM que se ejecuta en la CPU de la Raspberry Pi 5 con una latencia mediana de 2,0 a 2,2 segundos por comando, incluyendo la comprobación de confianza y la respuesta hablada, y un tiempo de carga de 3,5 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3), ajuste fino completo del modelo base `google/functiongemma-270m-it` |
| Parametros totales | 270 millones (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la versión LiteRT-LM usa una caché KV de 1536 |
| Tipos de cuantizacion | int8 dinámico (LiteRT-LM, `q8_ekv1536`); pesos float32 en safetensors |
| Idiomas soportados | Alemán (`de`) únicamente; los resultados de herramientas conservan las cadenas en inglés del robot |
| Licencia | Gemma Terms of Use y Gemma Prohibited Use Policy |
| Formato de pesos | safetensors (float32) y `.litertlm` (int8) |

## Arquitectura y entrenamiento

El modelo parte de `google/functiongemma-270m-it`, un modelo Gemma 3 de 270 millones de parámetros orientado a function calling, y se somete a un ajuste fino completo (full fine-tune) sobre datos sintéticos de comandos en alemán. Estos datos se generaron a partir de plantillas y de un LLM, e incorporan ruido procedente de reconocimiento de voz, además de peticiones de chat que no invocan ninguna herramienta (para que el modelo aprenda a no forzar llamadas). El entrenamiento, la evaluación y la conversión se realizaron en un Mac con Apple Silicon, y la conversión al formato LiteRT-LM se hizo con las herramientas oficiales de LiteRT-LM.

La innovación principal no está en la arquitectura, sino en el pipeline de despliegue: el modelo se convierte a int8 dinámico con una caché KV de 1536 entradas y se ejecuta en la CPU de la Raspberry Pi 5 mediante LiteRT-LM, manteniendo las mismas puntuaciones que la versión int8 en el Mac. Las declaraciones de herramientas y el prompt de sistema forman parte del código del robot (`services/agent/functiongemma.py`), de modo que el modelo solo funciona correctamente con ese prompt concreto.

## Capacidades

- Generación de llamadas a herramientas (tool calls) a partir de comandos de voz cortos en alemán, con verificación de confianza integrada en el pipeline del robot.
- Herramientas de movimiento: siete herramientas de desplazamiento heredadas de la revisión `round4`.
- Herramientas de misión (nuevas en `round5c`): explorar una habitación o la casa, nombrar y visitar salas, seguir a una persona, buscar un objeto y saludar.
- Gestión de peticiones que no requieren herramienta: el modelo puede responder a peticiones de chat sin invocar ninguna función, gracias a los ejemplos de entrenamiento sin tool call.
- Capacidad multilingüe: limitada al alemán; no se entrenó con comandos en inglés.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking); su función es la clasificación y estructuración rápida de comandos.

## Casos de uso

- Control por voz de un robot cuadrúpedo: el modelo traduce comandos hablados en alemán ("ve a la cocina", "sigue a la persona") a llamadas estructuradas que el robot ejecuta, con una latencia mediana de 2,0 a 2,2 segundos en la Raspberry Pi 5.
- Enrutamiento en arquitecturas de agente híbridas: al ser el "cerebro rápido", las peticiones que no puede mapear a una herramienta se derivan a un modelo mayor, reduciendo el coste y la latencia de las consultas simples.
- Robótica educativa y de prototipado: sirve como ejemplo reproducible de ajuste fino de un modelo de 270 M para function calling en el borde, con conversión a LiteRT-LM y despliegue en CPU.
- Navegación por misiones domésticas: las herramientas de exploración, nombrado y visita de salas permiten construir flujos de patrulla o reconocimiento de entornos interiores.
- Interacción humano-robot con seguimiento: la herramienta de seguir a una persona y la de búsqueda de objetos habilitan escenarios de asistencia en interiores.
- Investigación en modelos pequeños para el borde: el modelo y sus pesos float32 permiten estudiar el efecto del ruido de ASR en el entrenamiento de function calling y reentrenar con nuevos comandos o herramientas.

## Benchmarks y rendimiento

Resultados publicados en la model card (llamada a herramienta exacta, en float sobre Mac, pérdida final de evaluación 0,059):

| Conjunto | Casos | Correctos |
|---|---|---|
| bench | 20 | 20 |
| FRESH (nuevas formulaciones) | 50 | 49 |
| Conversaciones reservadas (held-out) | 200 | 185 |

En la Raspberry Pi 5 con int8 (con ventilador y todos los servicios del robot activos) se obtienen las mismas puntuaciones que con int8 en el Mac, con un tiempo de carga de 3,5 segundos y una mediana de 2,0 a 2,2 segundos por comando, incluyendo la comprobación de confianza y la respuesta hablada.

## Requisitos de hardware

- VRAM estimada: no aplica para el despliegue principal, que se ejecuta en CPU; el repositorio ocupa 2,8 GB e incluye tanto los pesos float32 como el modelo int8 LiteRT-LM.
- Despliegue validado: Raspberry Pi 5 (CPU, con ventilador) mediante LiteRT-LM, con carga de 3,5 s y latencia mediana de 2,0 a 2,2 s por comando.
- GPU recomendadas: no se especifican; el entrenamiento y la evaluación se hicieron en un Mac con Apple Silicon. Cualquier GPU capaz de ejecutar el modelo base de 270 M en transformers serviría para inferencia en float32.
- GPU de consumo: por el tamaño del modelo (270 M), cabe holgadamente en cualquier GPU de consumo moderna, aunque no se han publicado mediciones específicas.
- Opciones de despliegue: LiteRT-LM (vía oficial en el robot), transformers con safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: no disponible más allá de la latencia por comando indicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| PiCrawler FunctionGemma (este) | 270 M | No disponible (KV 1536 en int8) | Alemán | Gemma | Function calling para robot PiCrawler |
| google/functiongemma-270m-it (base) | 270 M | No disponible | Multilingüe (según modelo base) | Gemma | Function calling general |
| Modelos de function calling de mayor tamaño | No disponible | No disponible | No disponible | No disponible | Enrutamiento y tool calling de propósito general |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo alemán: el prompt de desarrollo y todos los datos de entrenamiento están en alemán; los comandos en inglés nunca se entrenaron y no funcionarán de forma fiable.
- Dependencia estricta del prompt: el modelo solo funciona con las declaraciones de herramientas y el prompt de sistema del código del robot (`services/agent/functiongemma.py`); reutilizarlo con otro prompt degrada su comportamiento.
- Tasa de error no nula: en el conjunto FRESH acertó 49 de 50 casos y en conversaciones reservadas 185 de 200, por lo que existe un porcentaje de fallos en formulaciones nuevas que conviene cubrir con el enrutamiento al modelo mayor.
- Riesgo de alucinación de herramientas: al ser un modelo pequeño especializado, puede generar llamadas a herramientas inexistentes o con argumentos incorrectos ante entradas fuera de distribución.
- Sesgos: no se documentan análisis de sesgo; los datos sintéticos generados por plantillas y LLM pueden heredar sesgos de esas fuentes.
- Licencia: se aplican los Gemma Terms of Use y la Gemma Prohibited Use Policy, que imponen restricciones al uso comercial y a determinados usos prohibidos; es necesario revisarlos antes de un despliegue en producción.
- Madurez: el repositorio no registra descargas ni interacciones, y la revisión actual es `round5c`, con una revisión anterior (`round4`) ya sustituida; conviene fijar la revisión concreta en el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zutherb/picrawler-functiongemma
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- LiteRT-LM: no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
