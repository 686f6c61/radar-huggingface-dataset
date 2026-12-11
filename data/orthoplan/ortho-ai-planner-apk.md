# orthoplan/ortho-ai-planner-apk

## Resumen

El repositorio `orthoplan/ortho-ai-planner-apk` no contiene un modelo de IA en el sentido habitual del termino. Se trata de un repositorio de distribucion de un binario Android firmado (APK) de la aplicacion Ortho AI Planner, version 1.0, publicada por el usuario orthoplan. La model card indica explicitamente que solo aloja compilaciones de release firmadas y que no hay codigo fuente en el repositorio. El artefacto principal es un fichero APK descargable, no pesos de un modelo.

La aplicacion, segun la descripcion del autor, actua como cliente ligero: carga unicamente la URL `https://ortho-ai-planner.onrender.com/`, de modo que la logica de IA reside en un servicio remoto y no en el dispositivo. El APK solicita una contrasena de aplicacion antes de enviar un caso clinico, y el autor la presenta como herramienta de apoyo a la decision en planificacion ortopedica, con verificacion obligatoria por parte del cirujano responsable.

No se dispone de informacion sobre arquitectura, parametros, contexto, datos de entrenamiento ni licencia. El repositorio no tiene descargas ni likes en el momento de la consulta, y su fecha de creacion (2026-12-11) es posterior a la mayoria de los cortes de conocimiento habituales, lo que impide cualquier verificacion independiente. Esta ficha documenta, por tanto, lo que el repositorio declara, marcando como no disponible todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene pesos de modelo; es un APK cliente de un servicio remoto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (artefacto distribuido: APK Android firmado) |

Datos adicionales del artefacto declarados en la model card:

| Parametro | Valor |
|---|---|
| Version de la app | 1.0 |
| Package Android | `com.orthoplan.app` |
| minSdk / targetSdk | 24 (Android 7.0+) / 36 |
| Backend cargado | `https://ortho-ai-planner.onrender.com/` |
| SHA-256 del APK | `4ce2454fe01eac816e5148eac4e66e7b051ccd966e539ae65290672458da20f8` |
| SHA-256 del certificado de firma | `c2a845baeded6730cd9d5c57c56889188408908b9740a34a5df6d59e5ac74238` |
| Autenticacion | contrasena de aplicacion previa al envio de casos |

## Arquitectura y entrenamiento

No hay informacion sobre arquitectura de modelo, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO u otras). El repositorio no contiene pesos ni codigo de entrenamiento; solo un APK firmado y su descripcion de distribucion.

Lo unico inferible de la model card es la arquitectura de la aplicacion: un cliente Android nativo (minSdk 24, targetSdk 36) que delega toda la inferencia en un servicio web alojado en Render. Esto implica que cualquier capacidad de IA depende del backend remoto, cuya identidad, modelo subyacente y configuracion no se documentan. No se puede determinar si el backend usa un LLM, un sistema basado en reglas o un modelo especializado en imagenologia ortopedica.

## Capacidades

- Distribucion de una aplicacion Android firmada para planificacion ortopedica asistida.
- Envio de casos clinicos a un backend remoto tras autenticacion con contrasena de aplicacion.
- Presentacion de lecturas y recomendaciones como apoyo a la decision, sujetas a verificacion por el cirujano responsable.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni multilingues a nivel de modelo.
- No se documenta modo thinking, vision por imagen ni procesamiento de audio.
- El alcance funcional concreto de la app (que introduce el usuario, que devuelve el sistema) no consta en la informacion disponible.

## Casos de uso

- Evaluacion de la aplicacion en un entorno controlado: instalar el APK en un dispositivo Android 7.0 o superior, verificar el SHA-256 del binario y del certificado de firma antes de la instalacion, y probar el flujo de envio de casos con datos sinteticos para caracterizar el comportamiento del backend.
- Auditoria de seguridad de la cadena de distribucion: comprobar que el APK descargado coincide con el hash publicado y que el certificado de firma es el declarado, como paso previo a cualquier uso en un piloto clinico.
- Analisis de dependencia de terceros: dado que la app carga exclusivamente un endpoint en Render, sirve para estudiar el riesgo de disponibilidad y de fuga de datos asociado a un backend externo antes de plantear su uso.
- Formacion y demostracion: uso en sesiones docentes de planificacion ortopedica como ejemplo de herramienta de apoyo a la decision, nunca como sustituto del juicio clinico.
- Investigacion sobre interfaces de apoyo a la decision: el flujo de contrasena previa al envio de casos puede analizarse como patron de control de acceso en aplicaciones clinicas.
- No se recomienda su uso en atencion real a pacientes sin una evaluacion independiente del backend, de la licencia y del cumplimiento normativo aplicable (por ejemplo, marcado CE de producto sanitario en la UE), datos que no constan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al tratarse de un cliente Android, el requisito es un dispositivo con Android 7.0 (API 24) o superior; targetSdk 36.
- No se requiere VRAM ni GPU local: la inferencia, si existe, se ejecuta en el backend remoto.
- No se dispone de estimaciones de latencia ni de throughput; dependen del servicio en Render y de la red del dispositivo.
- Opciones de despliegue: instalacion directa del APK firmado; no aplican vLLM, llama.cpp, Ollama ni TGI porque no se distribuyen pesos.
- Para replicar el servicio seria necesario disponer del codigo del backend, que no esta en este repositorio.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo de pesos comparable con LLM abiertos; es un artefacto de distribucion de una aplicacion. No se identifican alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo: no hay pesos, tokenizador ni configuracion que puedan inspeccionarse o ejecutarse localmente.
- Ausencia total de licencia declarada: no se puede asumir permiso de uso, copia ni redistribucion, y menos aun uso comercial o clinico.
- El backend remoto no esta documentado: se desconoce que modelo, datos o salvaguardas usa, lo que impide evaluar sesgos, alucinacion o calidad de las recomendaciones.
- Riesgo de dependencia de un servicio externo: si `ortho-ai-planner.onrender.com` deja de estar disponible, la app queda inutilizable.
- Envio de datos clinicos a un tercero: la contrasena de aplicacion es un control de acceso, no una garantia de cifrado extremo a extremo ni de cumplimiento del RGPD o de la normativa de productos sanitarios.
- Caracter de apoyo a la decision: el propio autor exige verificacion por el cirujano responsable; no debe usarse como diagnostico autonomo.
- Sin descargas ni validacion de la comunidad: no hay evidencia independiente de funcionamiento, seguridad ni calidad.
- Fecha de publicacion atipica (2026-12-11): conviene verificar la autenticidad y procedencia del repositorio antes de cualquier uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/orthoplan/ortho-ai-planner-apk
- Descarga del APK: https://huggingface.co/orthoplan/ortho-ai-planner-apk/resolve/main/Ortho-AI-Planner-v1.0.apk
- Backend cargado por la app: https://ortho-ai-planner.onrender.com/
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
