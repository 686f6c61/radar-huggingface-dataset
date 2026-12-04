# visheshsingh1123/Aura-v1-lora-beta

## Resumen

Aura-v1-lora-beta es un adaptador LoRA (QLoRA) publicado por visheshsingh1123 que convierte el modelo base Sarvam-2B de Sarvam AI en un agente de sistema capaz de interpretar ordenes en hindi, hinglish e ingles y traducirlas en acciones reales sobre un ordenador: gestion de ficheros, lanzamiento de aplicaciones, instalacion de software, busquedas web, calculo mediante sandbox de Python y control del sistema (capturas, portapapeles, volumen). El adaptador se entrena sobre el checkpoint sarvamai/sarvam-2b, un transformer denso de 2.000 millones de parametros con licencia Apache 2.0.

El interes del proyecto reside en su enfoque: un agente de sistema multilingue (hindi/hinglish/ingles) entrenado con QLoRA sobre GPU gratuitas de Kaggle (2x T4), con un diseno de seguridad explicito que exige confirmacion del usuario para comandos destructivos y bloquea patrones peligrosos. El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador en formato safetensors, no el modelo completo.

Se trata de un checkpoint preliminar (step-164 de la primera ejecucion, con perdida de 1,77 a 0,0072 en 160 pasos) que el autor describe como borrador; la ejecucion completa de una epoca y la evaluacion de precision del enrutador estan pendientes. No hay descargas ni likes registrados, y la model card advierte de que el tokenizador heredado del modelo base es solo para ingles, por lo que el hindi se maneja mediante hinglish transliterado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Sarvam-2B) + adaptador LoRA (PEFT) |
| Parametros totales | 2.000 millones (modelo base); adaptador LoRA con r=16, alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA durante el entrenamiento (cuantizacion de 4 bits del base); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | hindi (hi), ingles (en); hinglish como registro mixto |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Sarvam-2B, un transformer denso de 2.000 millones de parametros desarrollado por Sarvam AI. El entrenamiento emplea QLoRA con rango 16 y alpha 32, junto con NEFTune (alpha=5) y perdida enmascarada por prompt (prompt-masked loss), de modo que solo se calcula la perdida sobre las respuestas del asistente y no sobre el prompt de sistema ni el historial. El conjunto de datos consta de 6.687 ejemplos que cubren seis habilidades (gestor de ficheros, instalador, lanzador, investigador web, calculo matematico y controlador del sistema) mas conversacion casual (chitchat), en tres idiomas (hindi, hinglish e ingles), incluyendo patrones multiturno de tipo resultado de herramienta seguido de confirmacion.

El entrenamiento se ejecuto en dos GPU T4 gratuitas de Kaggle, con un presupuesto de GPU de coste cero. La perdida descendio de 1,77 a 0,0072 en 160 pasos (una reduccion de aproximadamente 250x), lo que el autor interpreta como convergencia. El checkpoint publicado corresponde al paso 164 de la primera ejecucion. La innovacion principal no es arquitectonica sino de diseno de agente: el adaptador aprende a enrutar comandos hacia seis habilidades y a decidir cuando conversar en lugar de invocar una herramienta, con un formato de prompt de sistema especifico (build_system_prompt() en el repositorio de un solo fichero).

## Capacidades

- Generacion de texto conversacional en hindi, hinglish e ingles con personalidad definida (respuestas en hinglish natural).
- Enrutamiento de comandos hacia seis habilidades de sistema: gestion de ficheros (crear, guardar, borrar, mover, organizar), instalacion y desinstalacion de software con guardas, lanzamiento de aplicaciones y sitios web, busqueda web y obtencion de paginas, calculo matematico mediante sandbox de Python, y control del sistema (capturas de pantalla, portapapeles, volumen, informacion del sistema).
- Soporte de tool calling / function calling mediante un formato de prompt de sistema y patrones de resultado de herramienta.
- Razonamiento multiturno con patrones de confirmacion tras resultado de herramienta.
- Decision de conversar en lugar de invocar una habilidad cuando el comando no requiere accion.
- Capacidades multilingues limitadas a hindi, hinglish e ingles.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Automatizacion de escritorio por voz o texto en hindi/hinglish: un usuario escribe o dicta "bhai chrome kholo" y el agente lanza el navegador; adecuado para usuarios indios que prefieren interactuar en su idioma nativo sin cambiar de registro.
- Gestion de ficheros asistida: el adaptador puede crear, mover, organizar y eliminar archivos mediante comandos en lenguaje natural, con confirmacion explicita para operaciones destructivas, lo que lo hace util en flujos de limpieza y organizacion de directorios.
- Instalacion de software guiada: el instalador restringe las descargas a una lista de dominios oficiales y exige confirmacion, por lo que puede emplearse como asistente de aprovisionamiento en entornos controlados.
- Investigacion web rapida: busqueda y obtencion de paginas integradas en el bucle del agente, util para consultas puntuales durante el trabajo sin salir del terminal.
- Calculo y scripting rapido: el sandbox de Python con lista de bloqueo y tiempo de espera permite resolver operaciones matematicas y pequenos scripts sin abandonar la conversacion.
- Control del sistema y accesibilidad: capturas de pantalla, gestion del portapapeles, ajuste de volumen y consulta de informacion del sistema mediante ordenes en lenguaje natural, util para usuarios con movilidad reducida o para automatizar tareas repetitivas.
- Prototipado de agentes de sistema en entornos de investigacion: al ser un adaptador pequeno (0,1 GB) sobre un base de 2B, sirve como banco de pruebas de bajo coste para estudiar enrutamiento de habilidades y guardas de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la evolucion de la perdida de entrenamiento (1,77 a 0,0072 en 160 pasos) y no incluye evaluaciones de MMLU, HumanEval, GSM8K ni metricas de precision del enrutador; el autor indica que la evaluacion de precision del enrutador esta pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Sarvam-2B en precision completa (fp16) requiere aproximadamente 4-5 GB; en cuantizacion de 4 bits, alrededor de 1,5-2 GB. El adaptador LoRA anade una cantidad marginal (decenas de MB).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16, o 4 GB para cuantizacion de 4 bits. El propio autor entreno en 2x T4 (16 GB cada una) en Kaggle.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 (12 GB) o superiores; en 4 bits tambien en GPUs de 4-6 GB.
- Opciones de despliegue: transformers + PEFT (metodo documentado por el autor), llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF (no documentado en la model card), vLLM con soporte de adaptadores LoRA (no verificado para este modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Aura-v1-lora-beta (este) | 2B (base) + LoRA | no disponible | hi, en, hinglish | Apache 2.0 | Agente de sistema multilingue |
| Sarvam-2B (base) | 2B | no disponible | hi, en | Apache 2.0 | LLM generalista indio |
| Adaptadores de agente genericos sobre modelos 2B-3B (p. ej. sobre Llama 3.2 3B o Qwen2.5 3B) | 2-3B | 8K-128K segun base | multilingue | variable | Agentes de tool calling |

La comparacion directa con alternativas resulta limitada porque no se han publicado metricas de rendimiento de Aura-v1-lora-beta. Frente a su modelo base, Aura anade el enrutamiento de habilidades y las guardas de seguridad, pero hereda las limitaciones del tokenizador ingles del base. Frente a adaptadores de agente sobre modelos de 2-3B mas populares, Aura se diferencia por su especializacion en hinglish y en control de escritorio, a costa de un alcance mas estrecho.

## Limitaciones y advertencias

- Modelo de 2B parametros: las tareas simples (ficheros, lanzamiento, matematicas, busqueda) se enrutan de forma fiable, pero las cadenas multiturno complejas siguen en aprendizaje, segun el propio autor.
- Tokenizador solo para ingles heredado del modelo base: el hindi se maneja mediante hinglish transliterado, lo que limita la calidad en hindi nativo escrito en devanagari.
- Checkpoint preliminar (step-164 de la primera ejecucion): no es la version final; el autor advierte que sera reemplazado por la ejecucion completa de una epoca.
- No constituye una frontera de seguridad dura: el sandbox y las listas de bloqueo detienen accidentes, no atacantes determinados.
- Riesgo de alucinacion inherente a un modelo de 2B, especialmente en comandos ambiguos o fuera de las seis habilidades entrenadas.
- El adaptador espera el prompt de sistema de AURA (build_system_prompt()); un chat plano funciona pero el enrutamiento de habilidades esta entrenado para el formato de agente.
- Sin descargas ni validacion externa: no hay evidencia de uso en produccion ni evaluaciones independientes.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre las acciones ejecutadas en el sistema recae en el integrador.

## Enlaces

- Hugging Face: https://huggingface.co/visheshsingh1123/Aura-v1-lora-beta
- Modelo base Sarvam-2B: https://huggingface.co/sarvamai/sarvam-2b
- Repositorio de un solo fichero (AURA_onefile.py): no disponible como enlace directo en la informacion proporcionada
- Paper o blog tecnico: no disponible
- Demo: no disponible
