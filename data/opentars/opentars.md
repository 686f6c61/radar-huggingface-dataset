# OpenTARS/openTARS

## Resumen

openTARS es una aplicacion de asistente de IA local para escritorio, no un modelo de lenguaje en sentido estricto. Desarrollada por MastLLM, permite controlar el sistema operativo mediante lenguaje natural: abrir programas, pulsar botones por nombre, escribir texto, buscar en la web, inspeccionar la pantalla y ejecutar comandos. Todo el procesamiento ocurre en la maquina del usuario, sin suscripciones ni dependencia de servicios en la nube. La version empaquetada es la 5.3.5 "Tesseract" (revision 2026112202).

El repositorio de Hugging Face es un espejo de la aplicacion; la fuente de verdad, las incidencias y las releases residen en GitHub. Incluye el paquete Debian `opentars_all.deb`, el codigo fuente en `app/` y los instaladores para Windows, macOS y Linux. En la primera ejecucion, la aplicacion descarga su motor de inferencia (llama.cpp) y el modelo principal, verificados ambos mediante SHA-256 fijo.

El motor cognitivo no esta incluido en este repositorio: la app orquesta modelos de la familia Gargantua, construidos sobre Gemma 4. El modelo principal es Gargantua 2.5 (Gemma 4 E4B, con vision y audio), acompanado de variantes Lite (E2B), Pro (12B), Code y un pequeno clasificador de peticiones llamado Murph. La relevancia actual radica en su propuesta de agente de escritorio totalmente local con control de interfaz grafica y tool use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicacion de escritorio (orquestador de agentes); motor de inferencia llama.cpp |
| Parametros totales | no disponible (depende del modelo Gargantua cargado: E2B, E4B o 12B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (gestionadas por llama.cpp) |
| Idiomas soportados | en, pt |
| Licencia | MIT |
| Formato de pesos | no disponible (el motor descarga pesos compatibles con llama.cpp) |

## Arquitectura y entrenamiento

openTARS no es un transformer unico, sino un sistema compuesto: una capa de aplicacion que interpreta ordenes en lenguaje natural, planifica acciones sobre el escritorio y las ejecuta mediante herramientas del sistema (apertura de programas, clics por nombre de boton, tecleo, busqueda web, captura de pantalla y ejecucion de comandos). Para la inferencia delega en llama.cpp, que se descarga en el primer arranque junto con el modelo principal, ambos verificados por hash SHA-256.

Los modelos subyacentes pertenecen a la familia Gargantua, derivada de Gemma 4. La variante principal, Gargantua 2.5, corresponde a Gemma 4 E4B y anade vision y audio; la Lite usa Gemma 4 E2B, la Pro usa Gemma 4 12B y existe una variante especifica para programacion (Gargantua Code Gen 2). Murph actua como clasificador ligero de peticiones dentro de la app. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la documentacion proporcionada.

## Capacidades

- Control de escritorio mediante lenguaje natural: abrir programas, pulsar botones identificados por su nombre, escribir texto y ejecutar comandos del sistema.
- Inspeccion visual de la pantalla (el modelo principal Gargantua 2.5 incorpora vision).
- Busqueda web integrada como herramienta del agente.
- Tool calling y ejecucion de acciones en multiples pasos sobre el sistema operativo.
- Procesamiento de audio en el modelo principal (Gargantua 2.5).
- Generacion de codigo mediante la variante Gargantua Code Gen 2.
- Clasificacion de peticiones con el modelo auxiliar Murph.
- Soporte multilingue limitado a ingles y portugues.
- Ejecucion completamente local, sin envio de datos a servicios externos.

## Casos de uso

- Automatizacion de tareas de escritorio: un usuario dicta "abre el navegador y busca X" y el agente ejecuta la secuencia de apertura, foco de ventana y tecleo, adecuado por su capacidad de identificar controles por nombre.
- Soporte tecnico guiado en equipos de oficina: el agente puede inspeccionar la pantalla y ejecutar comandos de diagnostico, reduciendo la intervencion manual en entornos Windows, macOS o Linux.
- Asistencia a usuarios con movilidad reducida: el control por voz o texto de programas y botones permite operar el escritorio sin raton, apoyado en las capacidades de audio y vision de Gargantua 2.5.
- Desarrollo y scripting asistido: con Gargantua Code Gen 2, el agente puede generar y ejecutar comandos en terminal dentro de un flujo de trabajo local, util para tareas de administracion de sistemas.
- Procesamiento de documentos con capturas de pantalla: la vision del modelo principal permite interpretar el contenido visible y actuar en consecuencia, por ejemplo rellenar formularios o extraer datos de una ventana.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local con llama.cpp y licencia MIT, encaja en organizaciones que no pueden enviar datos a la nube, incluyendo misiones en maquina virtual con la variante Pro.
- Clasificacion y enrutado de peticiones: Murph permite filtrar y dirigir solicitudes dentro de la propia aplicacion antes de invocar el modelo mayor, reduciendo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende del modelo Gargantua seleccionado (E2B, E4B o 12B) y de la cuantizacion aplicada por llama.cpp.
- GPU recomendadas: no disponible. La variante Pro (Gemma 4 12B) esta pensada para ejecutarse en una maquina virtual, lo que sugiere requisitos superiores a los de un equipo de escritorio convencional.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion; la arquitectura basada en llama.cpp permite teoricamente ejecucion en CPU y GPU, pero no se especifican modelos concretos.
- Opciones de despliegue: aplicacion nativa para Windows 10/11, macOS 12+ (Apple Silicon e Intel) y Ubuntu/Debian; motor llama.cpp descargado automaticamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Sistema | Tipo | Modelo subyacente | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openTARS | Agente de escritorio local | Gargantua 2.5 (Gemma 4 E4B) | no disponible | MIT | Windows, macOS, Linux |
| Alternativas de agente de escritorio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre sistemas comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a ingles y portugues; no hay soporte declarado de castellano.
- El repositorio de Hugging Face es solo un espejo: las actualizaciones, incidencias y releases se gestionan en GitHub, por lo que puede quedar desactualizado.
- La instalacion ejecuta scripts remotos desde GitHub (`irm ... | iex`, `curl ... | bash`), lo que introduce un riesgo de seguridad si no se revisan previamente.
- La aplicacion descarga el motor y los pesos en el primer arranque; sin conexion a internet la instalacion no se completa.
- El control de interfaz grafica (clics por nombre de boton, tecleo) es fragil ante cambios de UI, escalado de pantalla o ventanas no estandar.
- Riesgo de alucinacion y de ejecucion de comandos no deseados: el agente opera directamente sobre el sistema, por lo que conviene limitar permisos y supervisar acciones destructivas.
- No se publican datos sobre sesgos, contexto maximo ni cuantizaciones soportadas.
- La licencia MIT permite uso comercial, pero no se detallan restricciones adicionales de los modelos Gargantua subyacentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenTARS/openTARS
- GitHub (fuente de verdad): https://github.com/MastLLM/OpenTARS
- Sitio web: https://mastllm.github.io/OpenTARS/
- Verificacion del paquete: https://mastllm.github.io/OpenTARS/verify.html
- Modelo principal Gargantua 2.5: https://huggingface.co/Mast-LLM/Gargantua-2.5
- Modelo Lite: https://huggingface.co/Mast-LLM/Gargantua-2.5-Lite
- Modelo Pro: https://huggingface.co/Mast-LLM/Gargantua-Pro
- Modelo Code: https://huggingface.co/Mast-LLM/Gargantua-Code-Gen2
- Clasificador Murph: https://huggingface.co/Mast-LLM/Murph
- Perfil del autor: https://huggingface.co/Mast-LLM
