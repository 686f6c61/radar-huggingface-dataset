# TikFesku/Comfy_Duck.ai

## Resumen

Comfy_Duck.ai es un repositorio publicado en Hugging Face por el usuario TikFesku bajo licencia Apache 2.0. A pesar de su identificador y de estar alojado en una plataforma de modelos, no contiene pesos de un modelo de lenguaje: se trata de un userscript para la extension Tampermonkey que actua como interfaz entre el navegador del usuario y los modelos de IA accesibles a traves del sitio web duck.ai.

El script permite tres funciones principales sobre texto seleccionado en cualquier pagina: traduccion, expansion de prompts para ComfyUI y edicion de texto segun instrucciones. Para ello delega la inferencia en la infraestructura de duck.ai, que debe estar abierta en una pestana vecina del navegador; el script no ejecuta ningun modelo de forma local ni incluye pesos, tokenizador o configuracion de arquitectura.

Por tanto, este repositorio no es evaluable como modelo de IA en terminos de parametros, contexto, cuantizacion o benchmarks. La ficha documenta lo que realmente contiene el artefacto y advierte de que cualquier uso en produccion depende de un servicio web de terceros y de las condiciones de dicho servicio, no de las capacidades de un modelo descargable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: userscript JavaScript para Tampermonkey que delega en duck.ai |
| Parametros totales | no disponible (no contiene pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del servicio duck.ai) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles; la funcion de traduccion sugiere uso multilingue, sin lista declarada |
| Licencia | Apache 2.0 |
| Formato de pesos | no aplica (script JavaScript; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

El repositorio no contiene ningun modelo entrenado. El artefacto es un script de usuario en JavaScript que se inyecta en el navegador mediante Tampermonkey y que anade una barra de acciones flotante al seleccionar texto. La barra incluye tres iconos: un globo terraeno para traducir, un segundo icono para expandir prompts (orientado a ComfyUI) y un tercero para editar el texto segun una instruccion. Cuando el texto seleccionado esta dentro de un campo de entrada, aparece ademas un boton para reemplazar el fragmento original.

La inferencia real la realizan los modelos que duck.ai expone en su web. El script solo gestiona el estado de la pestana (indicador rojo si duck.ai no esta abierta o activa, verde si esta lista), el envio del texto y la recepcion de la respuesta. No hay informacion sobre los modelos subyacentes, el volumen de datos de entrenamiento, tecnicas de alineacion (RLHF/DPO) ni innovaciones de arquitectura, porque nada de eso forma parte del repositorio.

## Capacidades

- Traduccion de texto seleccionado en cualquier pagina web, delegando en los modelos de duck.ai.
- Expansion de prompts, pensada para flujos de trabajo de ComfyUI (generacion de imagenes).
- Edicion de texto segun instrucciones en lenguaje natural.
- Reemplazo in situ del fragmento seleccionado cuando este se encuentra en un campo de entrada.
- Indicador de estado de la pestana de duck.ai (rojo/verde) para comprobar disponibilidad del servicio.
- Instalacion automatica mediante la vista raw del script en Tampermonkey.
- No soporta tool calling propio, agentes multi-paso, vision, audio ni modo de razonamiento: esas capacidades, si existen, pertenecen al servicio remoto y no estan documentadas en el repositorio.

## Casos de uso

- Traduccion rapida de fragmentos en la web: seleccionar texto en cualquier pagina y lanzar la traduccion desde la barra flotante, sin copiar y pegar en otra pestana; adecuado para lectura de documentacion tecnica en otros idiomas.
- Redaccion de prompts para ComfyUI: expandir una idea breve en un prompt detallado para generacion de imagenes, aprovechando el contexto de los modelos de duck.ai para enriquecer la descripcion.
- Reescritura de textos en formularios: seleccionar un parrafo dentro de un campo de entrada y aplicar una instruccion de edicion (tono, longitud, correccion), con reemplazo directo del fragmento.
- Apoyo a la localizacion de interfaces: traducir cadenas de texto visibles en aplicaciones web durante tareas de revision manual, sin salir del navegador.
- Prototipado de asistentes de texto en el navegador: usar el script como prueba de concepto de una capa de UI que consume un servicio de IA remoto antes de invertir en una integracion con API propia.
- Flujos de trabajo creativos con imagenes: iterar prompts en ComfyUI desde la misma pestana donde se edita el flujo, reduciendo el cambio de contexto entre herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones, y el rendimiento percibido dependera de la latencia y disponibilidad del servicio duck.ai, no de un modelo descargable.

## Requisitos de hardware

- VRAM: no se requiere GPU local; la inferencia ocurre en los servidores de duck.ai.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: irrelevante para este artefacto.
- Despliegue: navegador con la extension Tampermonkey y scripts de usuario habilitados; es necesario tener duck.ai abierto en una pestana vecina y activo.
- Latencia y throughput: no disponibles; dependen integramente del servicio remoto y de la conexion de red del usuario.
- Almacenamiento: el script es un fichero JavaScript de tamano reducido; no hay pesos que descargar.

## Comparativa con modelos similares

| Criterio | Comfy_Duck.ai | Extensiones de traduccion tipo navegador | Clientes de API LLM (p. ej. scripts con clave propia) |
|---|---|---|---|
| Naturaleza | Userscript que delega en duck.ai | Extension que delega en un servicio | Script que llama a una API con credenciales |
| Parametros | no aplica | no aplica | no aplica |
| Contexto | no disponible | no disponible | depende del modelo contratado |
| Licencia | Apache 2.0 | variable | variable |
| Control sobre el modelo | nulo (servicio de terceros) | nulo | alto (eleccion de modelo y parametros) |
| Requiere cuenta o clave | no declarado | segun servicio | si |

No se dispone de datos para comparar con modelos de lenguaje de la misma categoria porque este repositorio no es un modelo.

## Limitaciones y advertencias

- No es un modelo de IA: no contiene pesos, tokenizador ni configuracion; no puede ejecutarse con vLLM, llama.cpp, Ollama o TGI.
- Dependencia critica de duck.ai: si el sitio cambia su interfaz, aplica limitaciones de uso o deja de estar disponible, el script deja de funcionar sin aviso.
- Dependencia de una pestana activa: el propio autor indica que duck.ai debe estar abierto y despierto; una pestana en segundo plano puede provocar fallos.
- Privacidad: el texto seleccionado se envia a un servicio de terceros; no debe usarse con datos personales, confidenciales o regulados sin revisar las condiciones de duck.ai.
- Licencia: el codigo se publica bajo Apache 2.0, pero eso no concede derechos sobre el servicio remoto ni sobre los modelos que este utiliza.
- Ausencia de documentacion tecnica: no hay informacion sobre idiomas soportados, limites de longitud, cuotas de uso ni manejo de errores.
- Riesgo de alucinacion y de traducciones inexactas inherente al servicio subyacente, que no puede auditarse desde este repositorio.
- Sin mantenimiento verificable: cero descargas y cero likes en el momento de la consulta; no hay historial de issues ni pruebas publicadas.
- No apto para pipelines de produccion automatizados: carece de API estable, gestion de errores y garantias de nivel de servicio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TikFesku/Comfy_Duck.ai
- Servicio duck.ai: https://duck.ai
- Extension Tampermonkey: https://www.tampermonkey.net
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
