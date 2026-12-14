# Snapkitty/sovereign-emulator

## Resumen
Sovereign Emulator es un proyecto publicado en Hugging Face bajo el identificador Snapkitty/sovereign-emulator que, segun su model card, no es un modelo de lenguaje con pesos entrenados, sino un emulador de agentes autonomos gobernados que se ejecuta en el navegador. El autor, Snapkitty, lo describe como un runtime de inspeccion para agentes de IA: un entorno virtual donde los agentes proponen acciones, un motor de constitucion tipo Prolog decide si pueden ejecutarse y un registro WORM con cadena SHA-256 deja constancia criptografica de cada decision. No se trata, por tanto, de un transformer con parametros, contexto o cuantizaciones, sino de una aplicacion web (HTML/JavaScript) que simula un telefono con aplicaciones de navegador, terminal bash virtual, visor de ledger y editor de reglas.

La relevancia del artefacto es conceptual y de investigacion: propone un patron de gobernanza para agentes (propuesta, verificacion constitucional, ejecucion y recibo inmutable) que puede servir de referencia a quien disene sistemas multiagente con restricciones de seguridad. Incluye 34 agentes con rol, nivel de confianza, dominio y puertas de control, y una funcion can_execute/2 que evalua trust_gte, domain_ok, resonance_ok y risk_gate antes de permitir una accion. Las acciones de alto riesgo con baja confianza se deniegan y se derivan a una via de consejo.

No hay evidencia de que el repositorio contenga pesos de modelo, tokenizador, configuracion de arquitectura ni datos de entrenamiento. El pipeline no esta declarado, las descargas y likes son cero y los idiomas no estan especificados. Cualquier evaluacion como modelo de IA generativa debe hacerse con cautela: la ficha refleja lo que el autor declara, no un artefacto verificable de aprendizaje automatico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; emulador de agentes en navegador (JavaScript) con motor de reglas tipo Prolog y ledger SHA-256 |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | cc0-1.0 |
| Formato de pesos | no disponible (no se publican pesos; el artefacto es una aplicacion web) |

## Arquitectura y entrenamiento
Segun la model card, el sistema se organiza en capas: una capa de agentes (34 agentes con rol, confianza, dominio, puertas y cola de mensajes), un motor de constitucion que evalua can_execute(Agent, Action) mediante predicados trust_gte, domain_ok, resonance_ok y risk_gate, una superficie de herramientas (navegador, bash de entrada y salida, chat, volcado de mundo) y un ledger WORM append-only con cadena SHA-256 que permite verificar y volcar los registros. Los agentes solo proponen acciones; nunca las ejecutan de forma unilateral.

La terminal virtual implementa un shell seguro en el navegador (no el shell del sistema anfitrion) con comandos como help, clear, echo, date, whoami, id, uname, pwd, agents, ls, cat, status, gates, history, worm [verify|dump], constitution, browse, fetch, msg, tick y export. Las lecturas se clasifican como bash_read (riesgo bajo) y las escrituras o acciones peligrosas como bash o bash_write (requieren alta confianza). El navegador integrado permite navegacion por iframe y captura de texto mediante proxy CORS para que los agentes puedan leer sitios que bloquean iframes. No se documenta ningun proceso de entrenamiento, dataset, RLHF, DPO ni innovacion de decodificacion, porque no existe un modelo neuronal subyacente descrito.

## Capacidades
- Emulacion de agentes gobernados: 34 agentes con identidad, rol, nivel de confianza, dominio y puertas de control.
- Verificacion constitucional previa a la ejecucion: evaluacion de confianza, dominio, resonancia y riesgo antes de permitir una accion.
- Registro inmutable WORM: cadena SHA-256 append-only con operaciones de verificacion y volcado.
- Navegador integrado con barra de URL, historial, recarga, iframe y captura de texto via proxy CORS para lectura por agentes.
- Terminal bash virtual en el navegador con comandos de sistema, gestion de agentes, ledger y constitucion.
- Comandos de chat con barra: /browse, /bash, /worm, /const, /status y /help.
- Fallback de API local: el chat funciona sin conexion cuando la API de malla no esta disponible.
- Simulacion de llamadas entrantes y aplicacion de mensajes con el agente activo.
- Atajos de teclado documentados: Espacio, P, C, V, W, ?, B, T, H.
- Ejecucion sin instalacion en cualquier dispositivo con navegador.

## Casos de uso
- Investigacion sobre gobernanza de agentes: usar el emulador como banco de pruebas para validar reglas can_execute/2 antes de trasladarlas a un sistema multiagente real, gracias a la separacion entre propuesta, veredicto y ejecucion.
- Auditoria y trazabilidad: emplear el ledger WORM con cadena SHA-256 para demostrar que cada decision de un agente quedo registrada y no fue alterada, util en entornos con requisitos de cumplimiento.
- Formacion y docencia en seguridad de IA: el entorno de navegador sin instalacion permite que estudiantes experimenten con niveles de confianza, dominios y puertas de riesgo sin tocar sistemas reales.
- Prototipado de asistentes con shell restringido: la terminal virtual bash in/bash out sirve para disenar interfaces donde un agente solo puede ejecutar lecturas de bajo riesgo y requiere alta confianza para escrituras.
- Diseno de navegacion asistida por agentes: el navegador con captura de texto via proxy CORS es adecuado para probar flujos de lectura web automatizada en sitios que bloquean iframes.
- Demostracion de arquitecturas de "consejo" para decisiones de alto riesgo: la derivacion a una via de consejo cuando el riesgo es alto y la confianza baja puede replicarse en sistemas de aprobacion humana en produccion.
- Evaluacion de interfaces de inspeccion de runtime: los menus, dock, atajos y comandos de barra permiten estudiar como exponer el estado interno de un agente a un operador humano.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- No requiere GPU: el emulador se ejecuta integramente en el navegador con cero instalacion, segun la model card.
- VRAM estimada: no aplica, al no existir pesos de modelo.
- GPU recomendadas: no aplica.
- Cabe en cualquier dispositivo con navegador moderno; no se especifican requisitos minimos de CPU, RAM ni version de navegador.
- Opciones de despliegue: pagina estatica alojada en GitHub Pages (snapkittywest.github.io/sovereign-emulator); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no hay modelo que servir.
- Latencia y throughput: no disponibles; dependeran del navegador y de la red al usar el proxy CORS y la API de malla.

## Comparativa con modelos similares
No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (emuladores de agentes gobernados en navegador), y el artefacto no es comparable con modelos de lenguaje en parametros, contexto ni rendimiento.

## Limitaciones y advertencias
- No es un modelo de lenguaje: no genera texto por si mismo ni contiene pesos, tokenizador o arquitectura de red neuronal documentada.
- El chat depende de una API de malla externa; existe un fallback local, pero su calidad y alcance no estan especificados.
- La captura de texto web depende de un proxy CORS externo; su disponibilidad, privacidad y limites de uso no se detallan.
- El shell es virtual y seguro por diseno, pero las acciones clasificadas como bash_write requieren alta confianza; una configuracion laxa de la constitucion podria permitir operaciones no deseadas dentro del entorno simulado.
- La cadena WORM SHA-256 garantiza integridad append-only segun lo declarado, pero no se documenta el modelo de amenaza ni la gestion de claves.
- Licencia CC0-1.0: permite uso comercial y modificacion sin atribucion, pero al ser dominio publico no hay garantias ni soporte del autor.
- Cero descargas y cero likes en Hugging Face; proyecto sin validacion externa ni comunidad documentada.
- Idiomas soportados no especificados; la interfaz y la documentacion estan en ingles.
- No hay datos de sesgos, alucinacion ni evaluaciones de seguridad publicadas.

## Enlaces
- Hugging Face: https://huggingface.co/Snapkitty/sovereign-emulator
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/sovereign-emulator
- Demo en vivo: https://snapkittywest.github.io/sovereign-emulator/
