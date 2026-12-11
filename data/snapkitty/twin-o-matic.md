# Snapkitty/twin-o-matic

## Resumen

Twin-O-Matic es una aplicación web experimental publicada por el usuario Snapkitty en Hugging Face bajo el identificador `Snapkitty/twin-o-matic`. No se trata de un modelo de lenguaje entrenado por el autor, sino de un agente de navegador que ejecuta **Llama 3.2 1B Instruct** cuantizado a q4f16 mediante WebLLM y WebGPU, con capacidad de invocar herramientas para construir escenas 3D animadas en tiempo real sobre un viewport de Three.js. El repositorio empaqueta el frontend, el motor de escenas y el prompt de sistema con ejemplos few-shot que enseña al modelo el formato de invocación de herramientas.

El interés técnico del proyecto reside en su enfoque *serverless*: todo el cálculo ocurre en la GPU del cliente, sin llamadas a APIs externas ni claves, y los pesos se descargan una sola vez y quedan cacheados por el navegador (unos 700 MB). El autor declara velocidades de 25 a 120 tokens por segundo según la GPU, y reconoce explícitamente que los modelos de 1B de parámetros son poco fiables generando salidas estructuradas, por lo que incorpora un mecanismo de plantillas de respaldo que detecta la intención de la escena y la construye aunque el modelo no emita herramientas válidas.

La relevancia del proyecto es fundamentalmente demostrativa: ilustra un patrón de despliegue de LLM en el navegador con *tool calling* y *fallback* determinista, útil para prototipos de agentes locales con requisitos de privacidad estrictos. No obstante, la documentación disponible no aporta detalles sobre el entrenamiento del modelo subyacente (que es Llama 3.2 1B, ajeno al autor), ni sobre evaluación, ni sobre el contenido completo del backend Python mencionado al final de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el artefacto; el motor de inferencia es WebLLM (MLC) sobre WebGPU y el modelo ejecutado es Llama 3.2 1B Instruct |
| Parametros totales | 1B (modelo subyacente Llama 3.2 1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4f16 (cuantizacion de 4 bits con acumulacion en fp16) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | sovereign-source-license (licencia propia, enlazada en el repositorio) |
| Formato de pesos | Pesos gestionados por WebLLM/MLC; no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto no define una arquitectura de red neuronal propia: es un paquete de aplicación (`library_name: custom`) que orquesta un modelo Llama 3.2 1B Instruct ejecutado con WebLLM, la implementación de MLC para inferencia en navegador mediante compute shaders de WebGPU. La aplicación combina tres capas: un viewport Three.js con WebGL y controles de órbita, un terminal de LLM que gestiona la inferencia en streaming con contador de tokens por segundo, y un motor de escenas que interpreta las líneas `TOOL:` emitidas por el modelo y las traduce en primitivas 3D (cajas, esferas, cilindros, toros, conos, partículas y luces).

No se documenta ningún proceso de entrenamiento, ajuste fino, RLHF o DPO por parte del autor sobre el modelo base. La adaptación al dominio se realiza exclusivamente mediante ingeniería de prompt: un prompt de sistema con ejemplos few-shot que fija el formato exacto de invocación de herramientas. La innovación destacable no es arquitectónica sino de robustez del sistema: ante la baja fiabilidad de un modelo de 1B para producir salidas estructuradas, se añade una capa de detección de intención por palabras clave (solar, city, forest, ocean, space, abstract, además de verbos como create, build, make, show, generate o draw) que dispara plantillas de escena predefinidas cuando el modelo solo devuelve texto. La model card menciona además un backend Python (`tom.py`) descrito como motor de auto-mejora recursiva que usa Ollama para inferencia local, pero el contenido se trunca y no se detalla su funcionamiento.

## Capacidades

- Generación de texto en inglés mediante Llama 3.2 1B Instruct ejecutado localmente en el navegador con WebGPU.
- Invocación de herramientas (*tool calling*) mediante un formato textual propio basado en líneas `TOOL:`, no en el protocolo nativo de Llama.
- Herramientas disponibles: `add_box`, `add_sphere`, `add_cylinder`, `add_torus`, `add_cone`, `add_particles`, `add_light`, `set_background` y `reset_scene`.
- Construcción de escenas 3D animadas en tiempo real, con rotación en el eje Y, flotación sinusoidal y desfase de fase por objeto.
- Detección de intención de escena por palabras clave con plantillas de respaldo para seis categorías (sistema solar, ciudad neón, bosque, océano, espacio profundo y arte abstracto).
- Controles de viewport: órbita, zoom, paneo, reinicio de escena, alternancia de giro, modo wireframe, efecto de explosión y captura de pantalla en PNG.
- Inferencia en streaming con contador de tokens por segundo visible en la interfaz.
- Sin soporte declarado de visión, audio, matemáticas avanzadas, razonamiento multi-paso ni capacidades multilingües más allá del inglés.
- Sin llamadas externas a APIs: toda la computación es local en el cliente.

## Casos de uso

- Prototipado de agentes locales con privacidad estricta: el modelo y las herramientas se ejecutan íntegramente en el navegador del usuario, sin que ningún prompt o dato salga del equipo, lo que encaja en entornos con requisitos de confidencialidad.
- Demostraciones educativas de *tool calling*: el proyecto sirve para explicar cómo un LLM emite llamadas estructuradas y cómo un parser las convierte en efectos sobre el estado de una aplicación, con un caso visual inmediato.
- Generación de escenas 3D para previsualización rápida: un diseñador puede escribir "create a solar system" y obtener en segundos una maqueta animada con planetas, anillos y campo de estrellas, útil para bocetos conceptuales.
- Aplicaciones web de bajo coste operativo: al no requerir servidor ni GPU en la nube, el coste marginal por usuario es cero y el despliegue se reduce a servir ficheros estáticos desde GitHub Pages.
- Pruebas de concepto de interfaces conversacionales sobre canvas 3D: el patrón terminal más viewport más parser de herramientas es reutilizable para otros dominios (diagramas, visualización de datos, editores gráficos).
- Evaluación de viabilidad de WebGPU en flotas de clientes: el proyecto permite medir en condiciones reales la tasa de tokens por segundo (25-120 tok/s según GPU) y el consumo de VRAM (unos 700 MB de pesos) en distintos equipos.
- Base para experimentos de *fallback* determinista: la combinación de modelo generativo con plantillas por palabras clave es un patrón trasladable a asistentes donde la fiabilidad del modelo pequeño es insuficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente declara un rendimiento de inferencia aproximado de 25 a 120 tokens por segundo en función de la GPU, sin especificar el hardware empleado en la medición ni el método de medida.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 700 MB para los pesos cuantizados a q4f16, más el espacio de trabajo de WebGPU; la model card indica un mínimo de 2 GB de VRAM.
- GPU recomendadas: no se especifican modelos concretos; se indica cualquier GPU con soporte de WebGPU y al menos 2 GB de VRAM.
- Compatibilidad con GPU de consumo: sí, siempre que el navegador exponga WebGPU; el requisito declarado es Chrome 113+ o Edge 113+.
- Opciones de despliegue: GitHub Pages (servido estáticamente) o servidor local de desarrollo con `node server.js` en el puerto 8080. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto; Ollama aparece solo como dependencia del backend Python `tom.py`, separado del frontend.
- Latencia y throughput: 25-120 tokens por segundo según GPU, según la model card; la descarga inicial de pesos es de aproximadamente 700 MB y queda cacheada por el navegador.
- Almacenamiento en cliente: la caché del navegador debe retener los pesos entre sesiones para evitar descargas repetidas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros proyectos de LLM en navegador ni con modelos de 1B de parámetros, y no se han publicado métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El modelo subyacente es Llama 3.2 1B, con la capacidad de razonamiento y la fiabilidad de salida estructurada propias de un modelo de ese tamaño; el propio autor reconoce que es poco fiable generando herramientas y por eso añade plantillas de respaldo.
- Riesgo elevado de alucinación en texto libre y de formatos de herramienta mal formados que el parser debe descartar.
- Soporte limitado al inglés; no se declaran capacidades multilingües.
- Longitud de contexto no documentada, lo que impide planificar conversaciones multi-turno largas.
- La licencia `sovereign-source-license` es una licencia propia del autor, no una licencia de código abierto reconocida por la OSI; es imprescindible revisar el fichero LICENSE antes de cualquier uso comercial o redistribución.
- La licencia del modelo subyacente (Llama 3.2) impone sus propias condiciones adicionales que deben respetarse por separado.
- Dependencia de WebGPU: sin soporte de WebGPU en el navegador, la aplicación no funciona; no se documenta una ruta de respaldo en CPU.
- El backend Python `tom.py` descrito como motor de auto-mejora recursiva aparece truncado en la documentación y no puede evaluarse; no debe asumirse su comportamiento ni su seguridad.
- El artefacto tiene cero descargas y cero valoraciones en el momento de la consulta, por lo que no existe validación comunitaria de su funcionamiento.
- No se documentan sesgos específicos, pero al heredar el modelo base Llama 3.2 1B arrastra los sesgos conocidos de su corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Snapkitty/twin-o-matic
- Licencia: https://huggingface.co/Snapkitty/twin-o-matic/blob/main/LICENSE
- Demo en vivo (GitHub Pages): https://snapkittywest.github.io/twin-o-matic/
- Repositorio del proyecto: https://github.com/SNAPKITTYWEST/twin-o-matic
- WebLLM (MLC): no se proporciona enlace en la información disponible
- Three.js: no se proporciona enlace en la información disponible
