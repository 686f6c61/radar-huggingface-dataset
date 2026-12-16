# rcheber76/wish-tree

## Resumen

`rcheber76/wish-tree` es un repositorio alojado en Hugging Face que, pese a su ubicacion, no contiene un modelo de inteligencia artificial sino una aplicacion web completa de listas de deseos navideñas para uso familiar. El proyecto, denominado "The Tree Knows", se describe como una aplicacion privada con un arbol de Navidad 3D con ojos saltones que "come" los deseos y los convierte en regalos, acompanada de un entorno de bayou con Papa Noel en piragua tirada por caimanes.

La aplicacion incluye funcionalidades de asignacion de regalos entre miembros de la familia, amigo invisible (Secret Santa), lista de la compra, peleas de bolas de nieve y un modo disco. No utiliza cuentas de usuario: todos los miembros acceden mediante una contrasena compartida integrada en el enlace de invitacion.

El repositorio proporciona un instalador de un solo comando (`deploy.sh`) que despliega la aplicacion en Google Cloud (Cloud Run y Firestore, nivel gratuito) o en AWS (Lambda y DynamoDB, nivel siempre gratuito). La relevancia de este repositorio en Hugging Face es cuestionable desde el punto de vista de IA, ya que no contiene pesos, arquitectura de red neuronal ni pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es una aplicacion web) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene codigo HTML, JavaScript y scripts de despliegue) |

## Arquitectura y entrenamiento

No se trata de un modelo de aprendizaje automatico. El repositorio contiene una aplicacion web compuesta por archivos JavaScript y HTML: `app/index.html` (interfaz 3D con el arbol, el bayou y las listas), `app/core.js` (logica de negocio: quien puede reclamar que, amigo invisible y visibilidad por usuario), `app/api.js` (logica del servidor web compartida entre nubes, incluida la verificacion de contrasena), `app/icon.js` (generacion del icono de pantalla de inicio), `app/store-firestore.js` y `gcp/` (version para Google Cloud Run), y `app/store-dynamo.js`, `app/lambda.js` y `aws/` (version para AWS Lambda).

El despliegue se realiza mediante `deploy.sh`, un instalador de un solo comando que aprovisiona los recursos en Google Cloud o AWS. No existe entrenamiento, dataset, RLHF ni innovacion tecnica en el sentido de modelos de lenguaje.

## Capacidades

- Gestion de listas de deseos navideñas con asignacion de regalos entre miembros de la familia.
- Amigo invisible (Secret Santa) con visibilidad restringida: cada usuario solo ve su propio emparejamiento.
- Lista de la compra compartida.
- Peleas de bolas de nieve y modo disco como funcionalidades interactivas.
- Escena 3D con arbol de Navidad con ojos saltones, bayou y caimanes.
- Autenticacion mediante contrasena compartida integrada en el enlace de invitacion, sin cuentas de usuario.
- Despliegue automatizado en Google Cloud (Cloud Run + Firestore) y AWS (Lambda + DynamoDB).
- Actualizacion in-place conservando deseos y contrasena; rotacion de contrasena y borrado completo mediante opciones del instalador.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades multilingues propias de un modelo de IA.

## Casos de uso

- Organizacion de una lista de deseos navideña familiar: la aplicacion permite a cada miembro registrar sus deseos y a los demas reclamar regalos sin que el autor del deseo vea quien los ha reclamado, gracias a la logica de visibilidad de `app/core.js`.
- Amigo invisible entre familiares o grupos pequenos: el reparto se gestiona en el servidor y cada participante solo ve su asignacion, evitando la necesidad de cuentas individuales.
- Despliegue rapido en Google Cloud: con el comando de Cloud Shell se aprovisionan Cloud Run y Firestore en el nivel gratuito, adecuado para un uso estacional de bajo trafico.
- Despliegue rapido en AWS: la variante con Lambda y DynamoDB aprovecha el nivel siempre gratuito, util para familias con cuenta de AWS existente.
- Lista de la compra compartida durante las fiestas: los miembros pueden anadir y consultar articulos desde el mismo enlace con contrasena.
- Actividad interactiva para niños: la escena 3D con el arbol que "come" deseos, el bayou y las peleas de bolas de nieve sirven como entretenimiento visual en reuniones familiares.
- Reinstalacion o migracion sin perdida de datos: al volver a ejecutar el mismo comando de despliegue se conservan los deseos y la contrasena, lo que facilita actualizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo de IA evaluable.

## Requisitos de hardware

- No requiere GPU ni VRAM: es una aplicacion web desplegada en servicios gestionados (Cloud Run, Lambda) o ejecutada en un navegador.
- No aplica el concepto de cuantizacion ni de formatos de pesos (safetensors, GGUF, etc.).
- Opciones de despliegue: Google Cloud Run con Firestore, o AWS Lambda con DynamoDB, ambas mediante `deploy.sh`.
- No se dispone de datos de latencia ni throughput; el rendimiento dependera de los limites del nivel gratuito de cada proveedor.
- No cabe en GPU de consumo porque no es un modelo de inferencia.

## Comparativa con modelos similares

No disponible. No existen modelos comparables porque el repositorio no contiene un modelo de IA, sino una aplicacion web de listas de deseos. Como referencia de categoria funcional, podria compararse con aplicaciones de listas de deseos familiares (por ejemplo, listas compartidas en servicios de notas o apps de regalos), pero no se dispone de datos de esas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio esta alojado en Hugging Face pero no contiene un modelo de IA; quien busque pesos o un pipeline de inferencia no los encontrara.
- La licencia no esta declarada, lo que impide conocer las condiciones de uso, redistribucion o explotacion comercial.
- La autenticacion se basa en una unica contrasena compartida: cualquier persona con el enlace y la contrasena puede ver todas las listas, segun advierte la propia documentacion.
- Los deseos propios y el emparejamiento de amigo invisible se mantienen en el servidor, pero el resto de listas son visibles para todos los usuarios autenticados.
- El despliegue depende de los niveles gratuitos de Google Cloud o AWS; superar sus limites puede generar costes o interrupciones del servicio.
- No hay informacion sobre idiomas soportados por la interfaz; la documentacion esta en ingles.
- No se dispone de datos sobre sesgos, alucinacion ni limitaciones de contexto porque no aplica a un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rcheber76/wish-tree
- Script de despliegue (Google Cloud y AWS): https://huggingface.co/rcheber76/wish-tree/resolve/main/deploy.sh
- Paquete zip de la aplicacion: `tree-knows.zip` (referenciado en la model card, sin URL directa disponible)
- Google Cloud Shell: https://shell.cloud.google.com
