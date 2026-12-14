# SicariusSicariiStuff/Roleplay_Cards

## Resumen

Roleplay_Cards es un repositorio de fichas de personaje (character cards) para roleplay 1-a-1, publicado por el usuario SicariusSicariiStuff en Hugging Face. No se trata de un modelo de lenguaje entrenado, sino de una coleccion de prompts estructurados en texto plano que definen la persona, escenario, ambientacion y saludo inicial de un personaje con el que un LLM puede interactuar. El repositorio se distribuye bajo licencia Apache 2.0 y esta pensado para usarse con cualquier modelo de chat compatible con prompts de sistema largos.

Las fichas siguen un formato propio denominado SICAtxt (Simple, Inexpensive, Character Attributes plain-text), que organiza los atributos del personaje en secciones legibles: persona, rasgos, gustos, disgustos, manias, objetivos, escenario, ambientacion del mundo y saludo. El autor indica que la lista se actualiza de forma continua y que estas fichas estan disenadas exclusivamente para interaccion individual, no para chats grupales ni aventuras abiertas (para eso ofrece un repositorio separado de adventure cards).

La relevancia del repositorio es practica: proporciona una convencion sencilla y legible por humanos y por modelos para construir personajes consistentes sin depender de formatos propietarios como JSON de SillyTavern o esquemas de cartas de personaje de plataformas cerradas. Al ser texto plano, las fichas son faciles de versionar, editar y portar entre motores de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de lenguaje; es un repositorio de fichas de texto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (contenido en texto plano y Markdown; el repo ocupa 0.0 GB) |

## Arquitectura y entrenamiento

No aplica: Roleplay_Cards no es un modelo entrenado ni contiene pesos. Es un conjunto de artefactos de texto (fichas de personaje) que se inyectan como contexto en un LLM externo. La estructura de cada ficha sigue el formato SICAtxt, con bloques etiquetados para persona, rasgos, gustos, disgustos, manias, objetivos, escenario, ambientacion y saludo. No hay informacion sobre datos de entrenamiento, RLHF, DPO ni innovaciones de inferencia porque el repositorio no entrena ningun modelo.

El diseno de las fichas impone convenciones narrativas: el usuario escribe en primera persona y presente, las acciones entre asteriscos, el dialogo sin comillas y se dirige al personaje en segunda persona; el personaje responde en tercera persona limitada y presente. Estas reglas se documentan en la model card y condicionan como debe formatearse el prompt de sistema para obtener respuestas coherentes.

## Capacidades

- Definicion de personajes consistentes mediante atributos estructurados (persona, rasgos, gustos, disgustos, manias, objetivos).
- Especificacion de escenario y ambientacion del mundo para anclar la narrativa.
- Saludo inicial predefinido que establece el tono y el punto de partida de la conversacion.
- Convencion de formato de roleplay 1-a-1 con reglas explicitas de perspectiva, tiempo verbal y uso de asteriscos.
- Compatibilidad con cualquier LLM de chat que acepte prompts de sistema largos, ya que el contenido es texto plano.
- Separacion clara entre fichas de roleplay individual y fichas de aventura (repositorio Adventure_Cards), lo que facilita elegir el tipo de experiencia.
- No incluye tool calling, function calling, vision, audio ni modo de razonamiento: esas capacidades dependen exclusivamente del modelo subyacente que consuma las fichas.

## Casos de uso

- Prototipado rapido de chatbots de personaje: cargar una ficha SICAtxt como system prompt en un LLM para obtener un personaje coherente en minutos, sin escribir un prompt desde cero.
- Evaluacion comparativa de modelos de roleplay: usar la misma ficha con distintos LLM para medir consistencia de personaje, mantenimiento de perspectiva y adherencia al formato narrativo.
- Desarrollo de videojuegos narrativos: integrar las fichas como datos de personaje en un motor de dialogo, versionarlas en Git y sustituirlas sin reentrenar nada.
- Creacion de contenido y escritura asistida: emplear el escenario y el saludo como semilla para sesiones de escritura interactiva con un modelo de chat.
- Educacion y talleres de prompting: mostrar a estudiantes como se estructura un personaje mediante atributos explicitos y reglas de formato verificables.
- Investigacion sobre sesgos y seguridad en roleplay: comparar como distintos modelos responden a la misma persona y escenario bajo condiciones controladas.
- Base para herramientas de generacion de fichas: el formato SICAtxt sirve como especificacion de salida para un generador automatico de personajes (el autor menciona Persona_Maker como herramienta complementaria).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica al repositorio en si: las fichas son texto plano y no requieren GPU para almacenarse o editarse.
- El hardware necesario depende del LLM que consuma las fichas: un modelo de 7-8B en cuantizacion Q4 cabe en GPUs consumer de 8-12 GB de VRAM (RTX 3060, RTX 4060, RTX 4070).
- Para modelos de 13-14B en Q4 se recomiendan 16-24 GB de VRAM (RTX 4090, A6000) o cuantizaciones mas agresivas en GPUs de 12 GB.
- Para modelos de 30B o superiores en precision completa se requieren A100/H100 o configuraciones multi-GPU; en Q4 pueden caber en 24 GB con perdida de calidad.
- Opciones de despliegue compatibles: llama.cpp, Ollama, vLLM, TGI, LM Studio y cualquier runtime que acepte prompts de sistema; la ficha se inyecta como texto, no como adaptador.
- Latencia y throughput: no disponibles para el repositorio; dependen enteramente del modelo y del backend elegidos.

## Comparativa con modelos similares

| Repositorio | Tipo de contenido | Formato | Licencia | Enfoque |
|---|---|---|---|---|
| Roleplay_Cards (SicariusSicariiStuff) | Fichas de personaje 1-a-1 | SICAtxt (texto plano) | apache-2.0 | Roleplay individual |
| Adventure_Cards (SicariusSicariiStuff) | Fichas para aventuras y grupos | SICAtxt (texto plano) | no disponible en la informacion | Aventuras multijugador |
| Cartas de personaje estilo SillyTavern | Fichas de personaje | JSON / PNG con metadatos | variable segun autor | Ecosistema SillyTavern |
| Prompts de sistema ad hoc | Instrucciones libres | Texto libre | no aplica | Uso general |

No se dispone de datos de rendimiento comparativo porque ninguno de estos artefactos es un modelo evaluable con benchmarks estandar.

## Limitaciones y advertencias

- No es un modelo: no genera texto por si mismo; requiere un LLM externo y su calidad depende de este.
- Las fichas estan pensadas solo para roleplay 1-a-1; el autor advierte explicitamente que no sirven para multiples personajes ni aventuras abiertas.
- El idioma de las fichas y de las instrucciones es el ingles; no se declaran idiomas soportados y el rendimiento en castellano dependera del modelo subyacente.
- Riesgo de alucinacion y de deriva de personaje si el LLM tiene ventana de contexto corta o no respeta las convenciones de perspectiva y tiempo verbal.
- La licencia Apache 2.0 cubre el repositorio de fichas, pero no aclara la situacion de posibles personajes de terceros referenciados en el contenido; conviene revisar cada ficha antes de uso comercial.
- El repositorio ocupa 0.0 GB y tiene 0 descargas registradas en el momento de la consulta, lo que sugiere poca validacion comunitaria; los 19 likes indican interes pero no garantizan calidad homogenea entre fichas.
- No hay informacion sobre sesgos, filtros de seguridad ni moderacion del contenido de las fichas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SicariusSicariiStuff/Roleplay_Cards
- Repositorio de adventure cards: https://huggingface.co/SicariusSicariiStuff/Adventure_Cards
- Video de demostracion (widget de la model card): https://huggingface.co/SicariusSicariiStuff/Roleplay_Cards/resolve/main/Resources/Roleplay.mp4
- Herramienta Persona_Maker: mencionada en la model card, enlace no disponible en la informacion proporcionada
