# Science-genius/science-genius-platform

## Resumen

Science-genius/science-genius-platform es un repositorio publicado en Hugging Face por el usuario Science-genius que, segun su model card, no contiene un modelo de lenguaje sino una plataforma educativa web completa. La descripcion del autor indica que el proyecto se ha desarrollado con Node.js sin dependencias externas y con paginas HTML/CSS/JS sin paso de compilacion, de modo que puede ejecutarse en cualquier alojamiento que soporte Node. El README explica el funcionamiento de una plataforma para estudiantes y profesores: lecciones con video, hojas de ejercicios en PDF, entrega de tareas, examenes de opcion multiple con correccion automatica y cuentas de alumno con acceso restringido por curso.

No se dispone de informacion sobre arquitectura de red neuronal, numero de parametros, longitud de contexto, cuantizaciones ni conjunto de datos de entrenamiento, ya que el contenido publicado corresponde al codigo y la documentacion de una aplicacion web. El identificador del repositorio, los tags (`region:us`) y las fechas de creacion y actualizacion (26 de diciembre de 2026) son los unicos metadatos disponibles en Hugging Face; no consta pipeline, licencia ni idiomas declarados.

La relevancia de esta ficha es, por tanto, acotada: sirve para documentar que el repositorio no es un modelo evaluable en terminos de inferencia, sino un proyecto de software educativo. Cualquier comparativa con modelos de lenguaje o requisitos de GPU no aplica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (aplicacion web en Node.js sin librerias externas) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la documentacion y la interfaz estan en arabe) |
| Licencia | No disponible |
| Formato de pesos | No disponible (repositorio de codigo: JavaScript, HTML, CSS y datos JSON) |

## Arquitectura y entrenamiento

No hay arquitectura de modelo que describir. El proyecto se estructura como una aplicacion Node.js con un servidor propio (`server.js`), modulos de autenticacion de estudiantes (`student-auth.js`), utilidades HTTP (`lib.js`), almacenamiento en ficheros JSON (`store.js`) y generadores de vistas (`views.js`, `views-lesson.js`, `views-admin.js`, `views-admin-students.js`, `views-student.js`). La persistencia se realiza en los directorios `data/` (site.json, courses.json, lessons.json, exams.json, homework.json, attempts.json, students.json) y `uploads/` (sheets, videos, homework).

No existe informacion sobre datos de entrenamiento, tokens, composicion del dataset ni tecnicas de ajuste como RLHF o DPO, porque el repositorio no publica pesos de un modelo. Como innovaciones tecnicas del software se documentan: almacenamiento de contrasenas con scrypt y salt, sesiones de 30 dias, proteccion de ficheros servidos a traves de rutas intermedias (`/sheet/<lesson>` y `/media/<lesson>`), y conversion automatica de enlaces de YouTube (incluidos Shorts) a embeds.

## Capacidades

- Gestion de cursos, lecciones y anos academicos desde un panel de administracion (`/admin`).
- Reproduccion de video mediante enlaces de YouTube o ficheros MP4.
- Descarga de hojas de ejercicios en PDF asociadas a cada leccion.
- Entrega de tareas por parte del alumno con ficheros de imagen o PDF de hasta 15 MB.
- Creacion de examenes de opcion multiple (enunciado, cuatro opciones, respuesta correcta y explicacion).
- Correccion automatica en servidor con almacenamiento de puntuaciones y porcentajes en `data/attempts.json`.
- Gestion de cuentas de estudiante con codigo de primer acceso, contrasena posterior, cambio de clave, baja y reactivacion.
- Control de acceso por curso: un alumno solo ve sus cursos y recibe una pagina de "no disponible" ante cualquier intento de acceso no autorizado.
- Exportacion de entregas a CSV desde el panel del profesor.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso

- Plataforma de aula para un profesor individual: el docente publica lecciones con video y PDF, y los alumnos acceden solo a sus cursos autorizados; encaja porque el sistema de cuentas con codigo de primer acceso y permisos por curso cubre el flujo basico sin infraestructura extra.
- Correccion automatica de examenes tipo test: las pruebas se construyen en el panel y la puntuacion se calcula en el servidor, lo que elimina la revision manual de examenes objetivos.
- Recepcion digital de tareas: los alumnos envian imagenes o PDF de hasta 15 MB desde el movil y el profesor los consulta o exporta a CSV, util para centros con poco soporte tecnico.
- Despliegue de bajo coste en VPS o PaaS: al no requerir base de datos ni paso de build, basta un disco persistente para `data/` y `uploads/`, lo que simplifica el alojamiento en Railway, Render o Fly.io.
- Entorno de formacion para desarrolladores: el codigo usa solo Node.js y ficheros JSON, por lo que sirve como ejemplo didactico de servidor HTTP, multipart, cookies y autenticacion sin frameworks.
- Gestion de cohortes con acceso temporal: la posibilidad de desactivar cuentas, pedir cambio de contrasena y cerrar sesiones abiertas permite revocar accesos al terminar un curso o periodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no se distribuyen pesos de modelo.
- GPU recomendadas: no aplica.
- Ejecucion en GPU de consumo: no aplica.
- Requisitos de ejecucion del software: entorno con Node.js y un disco persistente para `data/` y `uploads/`; el servidor escucha en el puerto 3000 por defecto o en el indicado por la variable `PORT`.
- Opciones de despliegue: ejecucion directa con `node server.js` o `npm start`, en VPS pequeno, Railway, Render o Fly.io, con Nginx o Caddy delante para dominio y TLS.
- Latencia y throughput: no disponibles.
- Se recomienda alojar los videos grandes en YouTube (no listado) en lugar de subirlos al servidor.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo de lenguaje, por lo que no existe una categoria de modelos comparables en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El repositorio no incluye un modelo de IA; quien busque pesos, tokenizador o configuracion de inferencia no los encontrara.
- La licencia no esta declarada en Hugging Face ni en la model card, por lo que el uso comercial queda sin marco legal explicito hasta que el autor lo aclare.
- La documentacion y la interfaz estan en arabe; no se declaran idiomas adicionales ni traducciones.
- No hay pipeline ni idiomas declarados en los metadatos de Hugging Face, lo que dificulta el descubrimiento y la integracion con herramientas del ecosistema.
- El codigo de acceso por defecto del panel es `genius2026` y el README indica que debe cambiarse; dejarlo activo en produccion expone la administracion.
- Los ficheros de datos y subidas residen en disco local, por lo que un despliegue sin disco persistente provoca perdida de informacion.
- No se documentan pruebas de seguridad mas alla del cifrado de contrasenas con scrypt y salt y de la proteccion de rutas; no hay auditoria externa ni analisis de vulnerabilidades publicado.
- No existen datos de rendimiento, escalabilidad ni concurrencia soportada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Science-genius/science-genius-platform
