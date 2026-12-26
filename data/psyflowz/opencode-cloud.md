# psyflowz/opencode-cloud

## Resumen

`psyflowz/opencode-cloud` no es un modelo de lenguaje, sino un Space de Hugging Face que empaqueta OpenCode, un agente de programacion con IA de codigo abierto, dentro de un contenedor Docker. El repositorio contiene un `Dockerfile` que instala OpenCode mediante su script oficial y arranca `opencode web` escuchando en el puerto 4096, con autenticacion basica HTTP controlada por la variable `OPENCODE_SERVER_PASSWORD`. El autor, `psyflowz`, publica el Space con licencia MIT y sin descargas ni likes registrados en el momento de la consulta.

El valor del espacio es practico: permite desplegar en el tier gratuito de CPU de Hugging Face Spaces una interfaz web para un agente de codigo que soporta mas de 75 proveedores de LLM (Anthropic, OpenAI, Gemini, OpenCode Zen y otros). El usuario debe duplicar el Space, configurar sus claves de API como secretos y acceder con el usuario `opencode` y la contrasena elegida. El agente no ejecuta modelos localmente: el Space solo aporta el entorno de ejecucion y el frontend, mientras que la inferencia ocurre en el proveedor externo que se configure.

Es relevante para desarrolladores que quieran probar un agente de programacion en navegador sin infraestructura propia, pero conviene tener presente que el almacenamiento es efimero: los Spaces gratuitos de CPU se reinician tras unas 48 horas de inactividad y borran sesiones y archivos no enviados a un repositorio Git.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (no es un modelo; Space Docker con OpenCode y UI web en el puerto 4096) |
| Parametros totales | No aplica (modelo de LLM delegado a un proveedor externo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del proveedor LLM configurado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | No disponible (repositorio de codigo y Dockerfile, sin pesos) |

## Arquitectura y entrenamiento

No existe un modelo entrenado en este repositorio. El componente tecnico es un `Dockerfile` que instala OpenCode con el script oficial, expone la interfaz web en `0.0.0.0:4096` para que el proxy inverso de Hugging Face pueda alcanzarla y activa autenticacion basica HTTP mediante el secreto `OPENCODE_SERVER_PASSWORD`. El espacio de trabajo del contenedor se situa en `/home/user/workspace`.

La capacidad de razonamiento y generacion de codigo proviene integramente del proveedor LLM que el usuario configure con sus propias claves (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY` u `OPENCODE_API_KEY`). No hay datos de entrenamiento, dataset, RLHF ni innovaciones de inferencia asociadas al repositorio; la card indica explicitamente que el Dockerfile es "solo pegamento" sobre el proyecto OpenCode de Anomaly.

## Capacidades

- Interfaz web para un agente de programacion con IA accesible desde el navegador.
- Soporte de mas de 75 proveedores de LLM, según la documentacion de OpenCode citada en la card.
- Modo plan (tecla `Tab`) para que el agente redacte un plan antes de modificar archivos.
- Panel de archivos para explorar el espacio de trabajo, subir codigo y usar un editor en el navegador.
- Funcion de compartir sesiones mediante un enlace publico.
- Comando `/init` para generar un archivo `AGENTS.md` con contexto persistente del proyecto.
- Ejecucion de comandos en terminal dentro del contenedor, incluido `git clone` de repositorios publicos.
- No ejecuta modelos en local: el Space es solo CPU y la inferencia depende del proveedor externo.
- Capacidades multilingues, vision, audio y tool calling: no disponibles a nivel del repositorio, dependen del modelo subyacente configurado.

## Casos de uso

- Pruebas rapidas de un agente de codigo: duplicar el Space y configurar una clave de API permite disponer de una interfaz web funcional en unos minutos, util para evaluar el flujo de trabajo del agente antes de invertir en infraestructura propia.
- Refactorizacion asistida de proyectos pequenos: el panel de archivos y el modo plan permiten revisar el plan propuesto antes de aplicar cambios, aunque los refactors multiarchivo intensivos pueden ser lentos por las limitaciones del tier gratuito.
- Edicion y exploracion de codigo desde un dispositivo sin entorno local: al ejecutarse en el navegador, resulta adecuado para revisar repositorios o hacer cambios puntuales desde equipos con recursos limitados.
- Generacion de documentacion de proyecto: el comando `/init` crea un `AGENTS.md` que el agente reutiliza entre sesiones para mantener contexto del proyecto.
- Colaboracion y depuracion compartida: la funcion de compartir sesion genera un enlace publico util para discutir una tarea concreta con otro desarrollador.
- Integracion con repositorios Git: el contenedor permite clonar repositorios publicos y hacer commit y push, lo que posibilita incorporar aportes puntuales si se cuenta con las credenciales adecuadas.
- Experimentacion con distintos proveedores LLM: al soportar decenas de proveedores, sirve para comparar el comportamiento de distintos modelos sobre la misma tarea de programacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el Space se ejecuta en CPU sin GPU y no carga ningun modelo localmente.
- GPU recomendadas: no aplica; la inferencia se realiza en los servidores del proveedor LLM configurado.
- Tier gratuito de Hugging Face Spaces con CPU, con recursos limitados y apagado automatico tras unas 48 horas de inactividad.
- Opciones de despliegue: Space Docker en Hugging Face; tambien es posible autoalojarlo en otro entorno Docker, por ejemplo en Oracle Cloud Always Free (24 GB de RAM y 4 nucleos ARM), según sugiere la propia card.
- Mejoras de pago sugeridas en la card: CPU persistente a partir de unos 0,03 USD por hora, almacenamiento persistente y planes `cpu-upgrade` o `cpu-performance`.
- Latencia y throughput: no disponibles; dependen del proveedor LLM y de las limitaciones de red y CPU del Space.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje, por lo que no existen parametros, contexto ni rendimiento comparables con modelos de la misma categoria dentro de la informacion proporcionada. Como referencia de contexto, la alternativa natural es desplegar OpenCode en un entorno propio (contenedor local o servidor dedicado) con acceso opcional a GPU, con la diferencia de que el Space ofrece una puesta en marcha inmediata pero con almacenamiento efimero y sin GPU.

## Limitaciones y advertencias

- El almacenamiento es efimero: los Spaces gratuitos de CPU se reinician tras unas 48 horas de inactividad o al restablecerse la cuota, y se pierde todo lo que no se haya enviado a Git.
- Solo CPU: no es posible ejecutar modelos de lenguaje locales en el Space.
- Recursos limitados y limitacion de rendimiento del tier gratuito, lo que hace mas lentos los refactors que afectan a muchos archivos.
- No hay puertos salientes adicionales: se pueden clonar repositorios publicos, pero no exponer servicios propios.
- Las sesiones se almacenan en el sistema de archivos del contenedor, por lo que los reinicios las eliminan; se recomienda guardar enlaces con `/share` o hacer commit frecuente.
- La seguridad depende de la clave `OPENCODE_SERVER_PASSWORD` y de las buenas practicas con las claves de API almacenadas como secretos; si se filtran, hay riesgo de uso indebido de la cuenta del proveedor.
- La licencia MIT cubre el Dockerfile del Space; el proyecto OpenCode pertenece a Anomaly y conviene revisar sus condiciones propias para uso comercial.
- Riesgo de alucinacion del modelo subyacente y calidad final muy dependientes del proveedor LLM configurado; el repositorio no hace afirmaciones al respecto.
- La informacion sobre idiomas, contexto y pesos no esta disponible porque no hay un modelo propio empaquetado.

## Enlaces

- Repositorio del Space en Hugging Face: https://huggingface.co/psyflowz/opencode-cloud
- Sitio oficial de OpenCode: https://opencode.ai
- Documentacion de OpenCode: https://opencode.ai/docs/
- Consola de Anthropic: https://console.anthropic.com
- Plataforma de OpenAI: https://platform.openai.com/api-keys
- Google AI Studio: https://aistudio.google.com/apikey
- OpenCode Zen: https://opencode.ai/zen
