# sinhaankur/sinhaankur

## Resumen

El repositorio `sinhaankur/sinhaankur` no contiene un modelo de inteligencia artificial, sino la model card de perfil del desarrollador Ankur Sinha, publicada en Hugging Face. El contenido describe su actividad profesional en torno a sistemas de IA que se ejecutan en local (on-device), herramientas de datos espaciales y proyectos de ingenieria abierta, pero no incluye pesos, configuracion de arquitectura ni artefactos de inferencia. Por tanto, no es un modelo evaluable ni desplegable.

El autor se presenta como ingeniero y disenador que construye sistemas reales a partir de datos reales: un motor de sistema solar y orbitas de satelites basado en datos de NASA, JPL, ESA y CelesTrak; un asistente personal privado llamado Vera; un gemelo cognitivo para programacion llamado Helmsman; y Unhosted, una iniciativa para agrupar hardware propio en un cluster de inferencia privado. La model card actua como indice de su ecosistema de repositorios, no como documentacion tecnica de un modelo.

Dado que no hay informacion sobre arquitectura, parametros, contexto, licencia ni formato de pesos, esta ficha documenta la ausencia de esos datos y recoge las referencias a los proyectos que el autor si publica por separado, como `helmsman-4b`, `cognitive-twin`, `delta-agent-prompt` y `stockmonitor`. Cualquier evaluacion tecnica del modelo debe realizarse sobre esos repositorios concretos, no sobre este.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No disponible. La model card no describe arquitectura de red, composicion del dataset de entrenamiento, numero de tokens, ni tecnicas de alineacion como RLHF o DPO. El repositorio no expone pesos ni ficheros de configuracion, por lo que no es posible determinar si se trata de un transformer, un modelo MoE o una arquitectura hibrida.

El unico dato con relevancia tecnica indirecta es la mencion a `helmsman-4b`, descrito como un modelo de 4B parametros afinado con QLoRA sobre Qwen3-4B para QA fundamentado en documentos y ejecucion on-device, con aproximadamente un 71% en prompts de validacion reservados. Esa informacion corresponde a otro repositorio y no al presente.

## Capacidades

- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas o vision para este repositorio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues.
- No se documentan modos especiales como thinking mode, vision o audio.
- La model card si menciona, a nivel de ecosistema del autor, funciones de prompt y function calling en `cognitive-twin`, y esquemas de herramientas en `delta-agent-prompt`, pero son artefactos separados.

## Casos de uso

- Evaluacion de ecosistema: usar la model card como indice para localizar los repositorios reales del autor (`helmsman-4b`, `cognitive-twin`, `delta-agent-prompt`, `stockmonitor`) antes de iniciar cualquier prueba tecnica.
- Investigacion de IA on-device: revisar los principios declarados (privacidad por diseno, sin telemetria, sin cuentas) como marco de referencia para disenar despliegues locales, sin implicar que este repositorio aporte codigo reutilizable.
- Analisis de datos geoespaciales: consultar el proyecto Celestial Engine, construido con datos de NASA, JPL, ESA y CelesTrak, como caso de estudio de integracion de fuentes cientificas en una aplicacion web.
- RAG local: estudiar el planteamiento de `rag-engine` (chunk, embed, retrieve, generate) con degradacion controlada para responder siempre desde documentos reales del usuario.
- Agentes de navegador con privacidad: examinar `delta-agent-prompt` como ejemplo de definicion de system prompt y esquemas de herramientas para un agente que opera con un modelo local del propio usuario.
- Monitorizacion de cadena de suministro: revisar `stockmonitor` como ejemplo de capa LLM local sobre datos de minerales criticos y seguridad energetica.
- Formacion y divulgacion: emplear la estructura de la model card como plantilla de documentacion de proyectos abiertos con separacion explicita entre hechos medidos e inferencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato numerico de rendimiento aparece asociado a otro repositorio: `helmsman-4b` reporta aproximadamente un 71% en prompts de validacion reservados. No es aplicable a este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos ni parametros publicados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible para este repositorio. La model card menciona Ollama y LM Studio en el contexto del proyecto `cognitive-twin`, no como opciones de despliegue de este artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No procede. El repositorio no contiene un modelo, por lo que no existe una categoria tecnica con la que compararlo en parametros, contexto, rendimiento o licencia.

| Criterio | `sinhaankur/sinhaankur` | Modelo de referencia |
|---|---|---|
| Tipo de artefacto | Model card de perfil | Pesos y configuracion de modelo |
| Parametros | no disponible | no disponible |
| Contexto | no disponible | no disponible |
| Licencia | no disponible | no disponible |
| Despliegue | no aplicable | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene un modelo ejecutable: no hay pesos, tokenizador, configuracion ni pipeline declarado.
- Ausencia total de licencia explicita, lo que impide determinar condiciones de uso comercial incluso si en el futuro se anadieran artefactos.
- Cero descargas y cero likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- La model card es material promocional y de indice personal; no debe interpretarse como documentacion tecnica verificable.
- Las afirmaciones de rendimiento citadas pertenecen a otros repositorios y no han sido verificadas de forma independiente en la informacion disponible.
- Riesgo de confusion: un identificador de repositorio que coincide con el nombre de usuario puede llevar a error al buscar un modelo real.
- No se dispone de informacion sobre sesgos, alucinacion o limitaciones de contexto e idioma porque no hay modelo que evaluar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sinhaankur/sinhaankur
- Sitio personal: https://www.sinhaankur.com
- GitHub del autor: https://github.com/sinhaankur
- LinkedIn: https://www.linkedin.com/in/sinhaankur
- Organizacion Unhosted AI en GitHub: https://github.com/unhosted-ai
- Proyecto Celestial Engine: https://www.sinhaankur.com/lab/celestial
- Modelo helmsman-4b: https://huggingface.co/sinhaankur/helmsman-4b
- Especificacion cognitive-twin: https://huggingface.co/sinhaankur/cognitive-twin
- Prompt de agente delta-agent-prompt: https://huggingface.co/sinhaankur/delta-agent-prompt
- Proyecto stockmonitor: https://huggingface.co/sinhaankur/stockmonitor
- Dataset my-personal-codex-data: https://huggingface.co/datasets/sinhaankur/my-personal-codex-data
