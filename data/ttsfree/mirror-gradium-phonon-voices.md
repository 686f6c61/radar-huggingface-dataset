# ttsfree/mirror-gradium-phonon-voices

## Resumen

`ttsfree/mirror-gradium-phonon-voices` es un repositorio espejo publicado por el usuario `ttsfree` que replica sin modificaciones los ficheros de voz del repositorio original `gradium/phonon-voices`. No es un modelo entrenado ni publicado por el autor del espejo: se trata de un conjunto de ficheros de pesos en formato `safetensors` (cada uno de 256 136 bytes) almacenados bajo la ruta `voices/`, que la aplicacion TTSFree4U descarga en tiempo de ejecucion para sintetizar voz. El espejo existe para garantizar la continuidad del servicio si el repositorio de origen se mueve o se retira.

La relevancia de este repositorio es, por tanto, documental y operativa mas que tecnica: permite verificar la integridad de los ficheros de voz mediante hashes SHA-256 frente a una revision concreta del origen (`6eb682034a8b7ddf8b0cc14664975b93f1bcb403`) y ofrece una copia de respaldo de artefactos ligeros (unos 256 KB por voz). La licencia declarada en la model card es Apache 2.0, heredada del repositorio original, pero la propia tarjeta advierte de que la clase de derechos asignada en TTSFree4U es "no comercial" y que las voces no comerciales o de estatus poco claro se eliminan antes de cualquier uso comercial del sitio.

El repositorio no incluye informacion sobre arquitectura, numero de parametros, idiomas ni pipeline de inferencia: la model card se limita a listar ficheros con sus tamanos y hashes. Cualquier dato sobre el modelo subyacente debe consultarse en el repositorio de origen `gradium/phonon-voices`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del repositorio de origen) |
| Formato de pesos | safetensors (ficheros individuales por voz, 256 136 bytes cada uno) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la model card del espejo. Los artefactos incluidos son ficheros `safetensors` de 256 136 bytes cada uno, almacenados en la carpeta `voices/` con nombres identificadores aleatorios (por ejemplo, `0Pak5sD3E4uyVSpb.safetensors`, `1JsurIoznDCTSXrT.safetensors`). Por su tamano homogeneo y su ubicacion, corresponden previsiblemente a representaciones de embeddings o perfiles de voz individuales que consume un motor TTS, pero la model card no confirma esta hipotesis ni detalla la arquitectura del sintetizador.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. El unico dato de trazabilidad disponible es la revision de origen fijada (`6eb682034a8b7ddf8b0cc14664975b93f1bcb403`) y la verificacion SHA-256 de cada fichero frente al repositorio original.

## Capacidades

- Sintesis de voz (text-to-speech) mediante ficheros de voz individuales, segun se deduce del proposito declarado del espejo y de la ruta `voices/`.
- No consta soporte de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No consta modo de pensamiento ni capacidades de audio distintas de la propia sintesis de voz.
- Verificacion de integridad: cada fichero incluye su hash SHA-256 en la model card para comprobar que coincide con el origen.

## Casos de uso

- Respaldo de disponibilidad para un servicio TTS: si el repositorio `gradium/phonon-voices` se retira o cambia de ubicacion, un cliente puede seguir descargando los mismos ficheros de voz desde este espejo y mantener la sintesis operativa sin cambios de codigo.
- Verificacion de integridad en cadena de suministro: antes de desplegar un motor TTS en produccion, un pipeline de CI puede comparar el SHA-256 de cada fichero descargado con el listado de la model card y detectar artefactos alterados o truncados.
- Auditoria de licencias: un equipo legal o de compliance puede usar la model card para identificar que las voces provienen de un repositorio con licencia Apache 2.0 y que, segun TTSFree4U, se clasifican como no comerciales, lo que permite decidir si se excluyen de un producto comercial.
- Replicacion de entornos de desarrollo: desarrolladores que integran TTSFree4U en local pueden fijar una revision concreta (`6eb682034a8b7ddf8b0cc14664975b93f1bcb403`) para obtener resultados reproducibles entre maquinas.
- Archivo a largo plazo de artefactos ligeros: al ocupar unos 256 KB por voz, el conjunto completo es facil de almacenar en un repositorio interno o en un bucket para conservar las voces originales incluso si el proyecto origen desaparece.
- Estudio comparativo de motores TTS: investigadores que analizan ecosistemas TTS pueden inspeccionar los ficheros `safetensors` para caracterizar el formato de voz utilizado por el motor Phonon de Gradium, siempre que dispongan de la documentacion del repositorio de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Los ficheros de voz incluidos pesan 256 136 bytes cada uno; el consumo real de memoria depende del motor TTS que los cargue, que no se documenta en el espejo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles en la model card. El espejo se describe como origen de ficheros que descarga TTSFree4U (https://ttsfree4u.vercel.app) en tiempo de ejecucion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ttsfree/mirror-gradium-phonon-voices` | Espejo de ficheros de voz (safetensors) | no disponible | no disponible | apache-2.0 (origen) | Publico en Hugging Face, 0 descargas y 0 likes en la fecha de la ficha |
| `gradium/phonon-voices` | Repositorio de origen de las voces | no disponible | no disponible | apache-2.0 (segun model card del espejo) | Publico en Hugging Face |
| Otros modelos TTS open source de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros motores TTS queda limitada porque la informacion proporcionada no incluye especificaciones del modelo de origen ni de alternativas. Los resultados de busqueda web devueltos corresponden a servicios TTS comerciales o gratuitos en linea (ttsfree.com, ttsfree.net, tts-free.com, ttsfree.in), no a modelos open source comparables.

## Limitaciones y advertencias

- El repositorio no contiene un modelo en el sentido habitual: es un espejo de artefactos de voz. No debe evaluarse como un LLM ni esperar de el capacidades de generacion de texto, razonamiento o codigo.
- La model card advierte de que los hashes permiten verificar los ficheros, pero no se documenta el procedimiento de carga ni las dependencias del motor TTS que los consume.
- Clase de derechos: aunque la licencia declarada es Apache 2.0, la propia model card indica que en TTSFree4U estas voces se clasifican como "no comercial" y que las voces no comerciales o de estatus poco claro se eliminan antes de cualquier uso comercial del sitio. Antes de usar las voces en un producto comercial hay que verificar la licencia en el repositorio de origen.
- El espejo declara que "todos los derechos siguen siendo de los autores originales" y que no anade ninguna licencia nueva.
- No hay informacion sobre sesgos, riesgo de alucinacion (no aplica a un sintetizador TTS en el sentido habitual), idiomas soportados ni limitaciones de contexto.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 27 de diciembre de 2026, con ultima actualizacion el 30 de diciembre de 2026; no hay evidencia de uso ni de mantenimiento continuado.
- No se ha publicado informacion sobre calidad de sintesis, latencia, soporte de idiomas ni compatibilidad con motores concretos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ttsfree/mirror-gradium-phonon-voices
- Repositorio de origen: https://huggingface.co/gradium/phonon-voices
- Servicio TTSFree4U: https://ttsfree4u.vercel.app
- Servicios TTS relacionados encontrados en la busqueda web (no son modelos open source): https://ttsfree.com/, https://ttsfree.net/en, https://www.tts-free.com/, https://ttsfree.in/
