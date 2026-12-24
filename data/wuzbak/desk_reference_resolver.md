# Wuzbak/desk_reference_resolver

## Resumen

`desk_reference_resolver` es un agente publicado por Wuzbak dentro del ecosistema AxiomZero, etiquetado con las claves `axiomzero-agent`, `agent` y `braid`. No se trata de un modelo con pesos entrenados: segun la propia model card, es una «definicion de agente», es decir, un charter textual versionado en el repositorio junto con un manifiesto de integridad. Su proposito declarado es realizar busquedas simbolicas, terminologicas y de indice cruzado exactas sobre cinco estantes de referencia: diccionario, tesauro, enciclopedia, mecanica y cuerpo/biologia/quimica.

El artefacto es relevante como ejemplo de una categoria emergente de repositorios en Hugging Face: agentes definidos por configuracion y prompt en lugar de por pesos, con trazabilidad criptografica del fichero que se ejecuta. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 24 de diciembre de 2026. La informacion disponible no incluye arquitectura, tamano de parametros, longitud de contexto, idiomas ni resultados de evaluacion.

La libreria declarada es `axiomzero-agent`, no estandar en el ecosistema de Hugging Face, y la licencia se identifica como `defensive-public-commons`, una licencia de tipo «other» cuyos terminos no aparecen detallados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (agente definido por charter textual, no pesos entrenados) |
| Parametros totales | No disponible (no es un modelo neuronal con parametros publicados) |
| Parametros activos | No disponible (no aplica: no hay indicacion de MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | defensive-public-commons (etiqueta `license: other`) |
| Formato de pesos | No hay pesos: `agent.jsonc` (definicion del agente) y `MANIFEST.json` (hash SHA-256) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre arquitectura neuronal, datos de entrenamiento, numero de tokens, composicion del corpus ni fases de ajuste como RLHF o DPO. La model card indica explicitamente que el artefacto es una definicion de agente y no un conjunto de pesos, por lo que no existe un proceso de entrenamiento aplicable al repositorio.

Lo unico verificable es la estructura del paquete: dos ficheros, `agent.jsonc` con la definicion extraida textualmente de la fuente que la ejecuta, y `MANIFEST.json` con el SHA-256 de ese contenido, lo que permite comprobar que la copia publicada coincide con la copia ejecutada. La ejecucion se delega en la plataforma externa AxiomZero (https://axiomzerospc.org) y su espacio gemelo en Hugging Face Spaces.

## Capacidades

- Busqueda simbolica exacta sobre un dominio acotado de referencias.
- Busqueda terminologica sobre diccionario y tesauro.
- Consulta de indice cruzado entre los cinco estantes declarados (diccionario, tesauro, enciclopedia, mecanica y cuerpo/biologia/quimica).
- Resolucion de referencias dentro de un dominio descriptivo.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el artefacto se declara como agente, pero no se detalla el bucle de planificacion ni si soporta pasos multiples.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Resolucion de definiciones en documentacion tecnica: el agente consulta diccionario y tesauro para normalizar terminos antes de indexarlos, evitando duplicidades por sinonimos.
- Desambiguacion de referencias cruzadas en enciclopedias internas: permite mapear una entrada a su termino canonico y a sus equivalentes en el tesauro mediante busqueda de indice cruzado.
- Consulta de terminologia mecanica en manuales de mantenimiento: el estante de mecanica actua como fuente acotada para resolver nombres de piezas y procesos.
- Soporte a sistemas de preguntas y respuestas de dominio cerrado: al restringirse a cinco estantes, reduce el espacio de busqueda frente a recuperacion abierta en web.
- Auditoria de cobertura terminologica: el propio charter menciona que esta superficie se identifico como carente de experto dedicado, lo que sugiere su uso para detectar huecos en la cobertura de referencia.
- Verificacion de integridad de la definicion desplegada: el `MANIFEST.json` con SHA-256 permite contrastar la copia en produccion con la publicada en el repositorio.
- Integracion en pipelines de agentes AxiomZero: la libreria `axiomzero-agent` sugiere carga directa desde la plataforma que ejecuta el charter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplicable, al no existir pesos del modelo en el repositorio. El consumo depende del modelo que la plataforma AxiomZero asocie al charter.
- GPU recomendadas: no disponibles.
- Encaje en GPU consumer: no determinado por la informacion disponible.
- Opciones de despliegue: ejecucion en la plataforma AxiomZero (https://axiomzerospc.org) y despliegue gemelo en el Hugging Face Space https://huggingface.co/spaces/Wuzbak/axiomzero-webspace. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wuzbak/desk_reference_resolver | No disponible (sin pesos) | No disponible | defensive-public-commons | Repositorio con 0 descargas, 0 likes |
| No disponible | - | - | - | - |

No se dispone de modelos comparables en la informacion proporcionada; las alternativas de la categoria «agente definido por charter» no aparecen documentadas.

## Limitaciones y advertencias

- No es un modelo de lenguaje desplegable: el repositorio contiene una definicion de agente, no pesos, por lo que su comportamiento real depende de la plataforma anfitriona y del modelo subyacente no especificado.
- Los terminos de la licencia `defensive-public-commons` no estan detallados en la informacion proporcionada; debe revisarse el texto completo antes de cualquier uso comercial o de redistribucion.
- Cobertura limitada a cinco dominios (diccionario, tesauro, enciclopedia, mecanica y biologia/quimica); fuera de ellos no hay garantia de respuesta correcta.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones publicadas.
- Idiomas soportados no especificados, lo que impide asumir cobertura multilingue.
- Estado del repositorio recien creado, sin descargas ni likes ni historial de versiones, lo que implica ausencia de validacion por la comunidad.
- Etiquetas internas como `Slot Z74[73]` y el identificador `axiomzero` no tienen documentacion publica en la informacion disponible.
- Dependencia de infraestructura externa: la ejecucion reside en dominio propio y en un Space, sin garantias de disponibilidad documentadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/desk_reference_resolver
- Space gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Plataforma de ejecucion: https://axiomzerospc.org
