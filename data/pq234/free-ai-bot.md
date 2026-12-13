# Pq234/free-ai-bot

## Resumen

Free AI Bot es un repositorio de Hugging Face publicado por el usuario Pq234 que no contiene pesos de modelo, sino la model card y la configuracion de un chatbot web estatico. La aplicacion se ejecuta como un Space de tipo Static HTML/JavaScript y envia las peticiones a modelos abiertos alojados en el router de inferencia de Hugging Face, por lo que no requiere servidor propio ni clave de API de pago.

El modelo por defecto es Qwen/Qwen2.5-7B-Instruct, y el usuario puede seleccionar alternativas como meta-llama/Llama-3.1-8B-Instruct y mistralai/Mistral-7B-Instruct-v0.3. La inferencia se realiza mediante el endpoint router.huggingface.co con formato compatible con la API de chat completions de OpenAI, usando el token gratuito del propio usuario, que se almacena unicamente en el navegador.

Su relevancia es practica: ofrece una interfaz de chat sin coste de hosting ni backend, util para demostraciones, aprendizaje y pruebas rapidas de modelos abiertos de 7-8B parametros. No aporta innovacion en arquitectura ni en entrenamiento, ya que la calidad de las respuestas depende enteramente de los modelos subyacentes que invoca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de configuracion; la inferencia la realizan los modelos subyacentes) |
| Parametros totales | No disponible (depende del modelo seleccionado: 7B en Qwen2.5-7B-Instruct y Mistral-7B-Instruct-v0.3, 8B en Llama-3.1-8B-Instruct) |
| Parametros activos | No aplica (los modelos subyacentes no son MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo subyacente) |
| Tipos de cuantizacion | No disponible (la inferencia se delega al router de Hugging Face) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | free-ai-bot-access-terms (licencia personalizada, ver LICENSE); cada modelo subyacente conserva su propia licencia |
| Formato de pesos | No aplica (el repositorio no contiene pesos; solo model card y configuracion) |

## Arquitectura y entrenamiento

Este repositorio no define una arquitectura de red neuronal ni un proceso de entrenamiento propio. Se trata de una aplicacion web estatica en HTML y JavaScript que actua como cliente del router de inferencia de Hugging Face. La logica consiste en recoger el token del usuario, almacenarlo en el navegador, enviar los mensajes en formato de chat compatible con OpenAI a router.huggingface.co y mantener el historial de conversacion en el almacenamiento de sesion, que se borra al cerrar la pestana o pulsar Clear.

Los modelos que responden son Qwen2.5-7B-Instruct (por defecto), Llama-3.1-8B-Instruct y Mistral-7B-Instruct-v0.3, cada uno con su propia arquitectura transformer densa y su propio entrenamiento (instruccion y alineamiento) publicado por sus respectivos desarrolladores. No hay innovaciones tecnicas propias como decodificacion especulativa, atencion lineal o modos de razonamiento extendido; cualquier capacidad de ese tipo proviene exclusivamente de los modelos subyacentes.

## Capacidades

- Generacion de texto conversacional en ingles mediante los modelos subyacentes (Qwen2.5-7B-Instruct, Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3).
- Interfaz de chat multi-turno con historial de conversacion en session storage.
- Seleccion de modelo subyacente por parte del usuario entre las tres opciones configuradas.
- Uso de token gratuito de Hugging Face para autenticar las peticiones al router de inferencia.
- Formato de peticion compatible con la API de chat completions de OpenAI.
- Aplicacion estatica sin backend, desplegable como Space de Hugging Face.
- Capacidades avanzadas (tool calling, agentes, vision, audio, modo thinking): no disponibles en la informacion proporcionada para este repositorio; dependerian del modelo subyacente elegido.

## Casos de uso

- Demostracion de modelos abiertos de 7-8B: el Space permite probar Qwen2.5-7B-Instruct, Llama-3.1-8B-Instruct y Mistral-7B-Instruct-v0.3 sin instalar nada, comparando respuestas entre ellos con el mismo prompt.
- Prototipado rapido de interfaces de chat: desarrolladores que quieran validar una UX conversacional pueden partir de este cliente estatico y sustituir el endpoint o los modelos.
- Aprendizaje y formacion: sirve para explicar como funciona una llamada a una API de chat completions compatible con OpenAI y como se gestiona un token en el navegador.
- Asistencia casual de escritura y lluvia de ideas: la model card declara Q&A casual, ayuda de redaccion y brainstorming como usos previstos.
- Pruebas de integracion con el router de Hugging Face: util para verificar el flujo de autenticacion con token gratuito y el formato de mensajes antes de integrarlo en una aplicacion mayor.
- Despliegue sin coste para talleres o clases: al ser un Space estatico y usar el token del propio usuario, no requiere presupuesto de hosting ni de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones propias; el rendimiento dependera del modelo subyacente seleccionado, cuyos benchmarks pueden consultarse en las model cards de Qwen2.5-7B-Instruct, Llama-3.1-8B-Instruct y Mistral-7B-Instruct-v0.3.

## Requisitos de hardware

- VRAM para inferencia: no aplica en el cliente; el calculo se ejecuta en la infraestructura del router de Hugging Face.
- GPU recomendadas: no aplica para el Space; para autohospedar los modelos subyacentes de 7-8B se necesitarian GPUs con suficiente VRAM (por ejemplo, A100, H100 o RTX 4090 con cuantizacion), dato no especificado en la informacion disponible.
- Cabe en GPU de consumo: el Space en si no requiere GPU; los modelos subyacentes, segun cuantizacion, podrian ejecutarse en GPUs de consumo, aunque no se aportan detalles.
- Opciones de despliegue del cliente: Hugging Face Spaces con SDK Static HTML/JavaScript.
- Opciones de despliegue de los modelos subyacentes: a traves de router.huggingface.co; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la informacion proporcionada.
- Latencia y throughput: no disponibles; dependen del router de Hugging Face y de los limites de la capa gratuita del token del usuario.

## Comparativa con modelos similares

| Proyecto | Tipo | Modelos subyacentes | Backend | Licencia | Coste |
|---|---|---|---|---|---|
| Free AI Bot (Pq234) | Cliente de chat estatico | Qwen2.5-7B-Instruct, Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3 | Router de Hugging Face | Personalizada (free-ai-bot-access-terms) | Gratuito con token propio |
| Hugging Chat | Interfaz de chat alojada | Multiples modelos abiertos | Infraestructura de Hugging Face | Segun la plataforma | Gratuito |
| Open WebUI | Interfaz de chat autohospedada | Configurable (Ollama, OpenAI, etc.) | Servidor propio | Codigo abierto | Coste de infraestructura propia |
| Chatbox / clientes de escritorio | Cliente local | Configurable por API | Local o API externa | Segun el proyecto | Gratuito o segun API |

La comparacion se limita a la categoria de clientes de chat, ya que Free AI Bot no es un modelo con pesos propios. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No contiene pesos de modelo: es una model card y una configuracion de aplicacion; no puede ejecutarse como modelo local por si mismo.
- La calidad de las respuestas depende enteramente del modelo subyacente seleccionado y de sus propios sesgos y riesgos de alucinacion.
- Los modelos subyacentes conservan sus licencias originales; es necesario revisarlas antes de cualquier uso comercial.
- La licencia free-ai-bot-access-terms es personalizada y el acceso esta restringido (gated con aprobacion automatica), con registro de solicitudes visible solo para el propietario del repositorio.
- Idioma declarado: solo ingles; el rendimiento en castellano no esta garantizado.
- Se aplican los limites de la capa gratuita del token de Hugging Face de cada usuario, lo que puede provocar errores o throttling.
- El token se almacena en el navegador; en entornos compartidos conviene borrarlo y cerrar la pestana para eliminar el historial de session storage.
- La model card advierte que no debe usarse para decisiones medicas, legales o financieras sin revision experta.
- No se documentan mecanismos de moderacion, filtrado de contenido ni auditoria de prompts en el lado del cliente.
- Las fechas de creacion y actualizacion del repositorio (2026) no son verificables con la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Pq234/free-ai-bot
- Demo (Space): https://huggingface.co/spaces/Pq234/free-ai-bot
- Perfil del autor: https://huggingface.co/Pq234
- Modelo subyacente por defecto: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo subyacente alternativo: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Modelo subyacente alternativo: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Router de inferencia de Hugging Face: https://router.huggingface.co
