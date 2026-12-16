# oaica/oaica-35b-a3b-malay

## Resumen

oaica-35b-a3b-malay es un modelo de lenguaje publicado por la organizacion oaica en Hugging Face, etiquetado con los identificadores `oaica`, `oqm` y `k4h`, y marcado explicitamente como `superseded` (sustituido). El nombre sugiere un modelo de arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones de parametros activos, orientado al idioma malayo, aunque la model card disponible no confirma ninguno de estos datos de forma explicita. El repositorio ocupa 79,7 GB y contiene un unico artefacto de pesos en formato propietario `.pqm` (fichero `malay35b.pqm`, verificado por sha256).

El interes de esta ficha es principalmente documental: el repositorio se conserva unicamente por trazabilidad para que no se rompan enlaces ya distribuidos, y su contenido es byte a byte identico al del repositorio canonico `oaica/oaica-35b-a3b-malay`, que ademas incluye una compilacion en bf16 que este identificador no ofrece. La licencia es un arreglo compuesto: los pesos base se distribuyen bajo Apache-2.0, mientras que el formato de contenedor `.oqm`, el empaquetado y el motor de inferencia `oaica` son propiedad de BizTransit Sdn Bhd y no estan cubiertos por Apache-2.0.

No hay informacion publicada sobre arquitectura detallada, datos de entrenamiento, benchmarks ni requisitos de hardware en la informacion disponible, por lo que los apartados tecnicos correspondientes se completan con la indicacion de "no disponible" en lugar de estimaciones no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador `a3b` sugiere Mixture-of-Experts, sin confirmar) |
| Parametros totales | no disponible (el identificador sugiere 35B, sin confirmar) |
| Parametros activos | no disponible (el identificador sugiere 3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; se distribuye un artefacto `.pqm` y, en el repo canonico, una build bf16 |
| Idiomas soportados | no disponible (el sufijo `malay` sugiere malayo, sin confirmar) |
| Licencia | compuesta: pesos base Apache-2.0; contenedor `.oqm`, empaquetado y motor `oaica` propietarios (BizTransit Sdn Bhd, 891234-X) |
| Formato de pesos | `.pqm` (contenedor propietario oqm); bf16 solo en el repositorio canonico |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El unico dato tecnico verificable es la nomenclatura del repositorio: `35b-a3b` es la convencion habitual para modelos Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, y `malay` indica el idioma objetivo. Esta interpretacion debe tratarse como una hipotesis razonable y no como especificacion confirmada.

Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. La unica peculiaridad relevante es el uso de un contenedor de pesos propietario (`.pqm`) y de un motor de inferencia propio (`oaica`), lo que implica que el modelo no se carga con las herramientas estandar del ecosistema (llama.cpp, vLLM, transformers) sin una capa de conversion o soporte especifico del proveedor.

## Capacidades

- Generacion de texto en malayo: el sufijo del identificador apunta a un modelo especializado o ajustado para ese idioma, aunque no hay evaluacion publicada que lo confirme.
- Razonamiento y generacion de codigo: no disponible; no hay evidencia en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declara lista de idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion mediante motor propietario `oaica`: implicita en el empaquetado `.oqm`/`.pqm`.

## Casos de uso

- Archivado y trazabilidad de artefactos: el repositorio existe para que enlaces historicos sigan resolviendose; un equipo que mantenga una dependencia fijada a este identificador puede seguir descargando `malay35b.pqm` con la garantia de que su sha256 coincide con el del repo canonico.
- Verificacion de integridad en pipelines de datos: el hash sha256 publicado permite comprobar que el artefacto descargado no ha sido alterado antes de alimentar un motor de inferencia interno.
- Evaluacion comparativa de motores propietarios: sirve como caso de estudio de un modelo distribuido exclusivamente en un formato cerrado (`.oqm`), util para analizar costes de dependencia de proveedor frente a formatos abiertos como GGUF o safetensors.
- Migracion a la version canonica: cualquier despliegue que apunte a este identificador deberia redirigirse a `oaica/oaica-35b-a3b-malay`, que ademas ofrece la build bf16, evitando quedarse en un artefacto congelado y sin mantenimiento.
- Investigacion sobre modelos para malayo: si se confirma que el modelo esta orientado a ese idioma, podria emplearse en tareas de generacion y comprension en malayo, siempre que se acepten los terminos de la licencia compuesta y el uso del motor propietario.
- Analisis legal de licencias compuestas: el caso ilustra un esquema poco comun donde los pesos son Apache-2.0 pero el formato de empaquetado y el runtime son propietarios, lo que condiciona el uso comercial y la redistribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia puramente orientativa, un modelo de 35B en bf16 requiere del orden de 70 GB solo para pesos, y en cuantizacion de 4 bits alrededor de 18-20 GB, pero estos calculos no estan confirmados por el autor y dependen de la arquitectura real.
- GPU recomendadas: no disponible. No hay indicacion del autor sobre A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: no disponible; no se puede confirmar sin conocer el formato `.pqm` y el motor `oaica`.
- Opciones de despliegue: el modelo se distribuye en un contenedor propietario `.pqm` asociado al motor `oaica`; no hay evidencia de soporte para vLLM, llama.cpp, Ollama o TGI. El repositorio canonico ofrece ademas una build bf16, que si podria cargarse con frameworks estandar si la arquitectura es compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| oaica-35b-a3b-malay (este repo) | no disponible (sugiere 35B totales / 3B activos) | no disponible | Apache-2.0 en pesos + propietaria en contenedor y motor | repo congelado, `superseded` |
| oaica/oaica-35b-a3b-malay (canonico) | no disponible | no disponible | misma licencia compuesta | repo activo, incluye bf16 |
| Alternativas abiertas de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa tecnica con modelos de la misma categoria; la unica comparacion documentada es con el propio repositorio canonico del mismo autor, del que este es una copia byte a byte sin la build bf16.

## Limitaciones y advertencias

- Repositorio sustituido: no recibira actualizaciones y no es la ubicacion canonica; cualquier uso nuevo debe apuntar al repositorio canonico.
- Ausencia total de documentacion tecnica: no se publican arquitectura, contexto, idiomas, datos de entrenamiento ni benchmarks, lo que impide evaluar su idoneidad para produccion.
- Licencia compuesta restrictiva: aunque los pesos base son Apache-2.0, el contenedor `.oqm`, el empaquetado y el motor `oaica` son propietarios de BizTransit Sdn Bhd; el uso comercial y la redistribucion deben revisarse contra el fichero NOTICE del repo canonico.
- Dependencia de proveedor: el formato `.pqm` puede impedir el uso con herramientas estandar y dificultar la portabilidad y la auditoria del modelo.
- Riesgo de alucinacion y sesgos: no disponible; no hay evaluaciones publicadas.
- Cobertura idiomatica: no se declara lista de idiomas soportados, por lo que no se puede asumir un rendimiento fiable fuera del idioma sugerido por el identificador.
- Cero adopcion publica: 0 descargas y 0 likes en el momento de la consulta, sin senales de uso o validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oaica/oaica-35b-a3b-malay
- Repositorio canonico: https://huggingface.co/oaica/oaica-35b-a3b-malay
- Aviso de licencia y atribucion (NOTICE): https://huggingface.co/oaica/oaica-35b-a3b-malay/blob/main/NOTICE
