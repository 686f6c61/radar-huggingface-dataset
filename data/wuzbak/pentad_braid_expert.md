# Wuzbak/pentad_braid_expert

## Resumen

`Wuzbak/pentad_braid_expert` es un repositorio de Hugging Face que publica la definicion de un agente de AxiomZero, no un conjunto de pesos entrenados. Segun la model card, sus agentes son "constituciones y cartas", es decir, artefactos textuales versionables en lugar de checkpoints; el fichero `agent.jsonc` reproduce literalmente la definicion que ejecuta el sistema en origen. El agente se presenta como experto de dominio en Pentad Braid y Pentad Governance: cinco hebras con autoridad fija, un motor deterministico que emite el veredicto, recibos encadenados por hash y una ruta degradada sin modelo.

El interes practico no esta en la inferencia de un modelo de lenguaje, sino en la trazabilidad: `MANIFEST.json` incluye el SHA-256 de `agent.jsonc` para que cualquier lector pueda demostrar que la copia publicada coincide con la que se ejecuto. La propuesta encaja en las lineas de trabajo sobre agentes auditables y sistemas de evaluacion con verificacion criptografica de decisiones.

No se dispone de arquitectura, numero de parametros, longitud de contexto ni datos de entrenamiento, porque el repositorio no contiene pesos. La libreria declarada es `axiomzero-agent` y la licencia es `defensive-public-commons` (etiqueta `other`). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: el repositorio publica una definicion de agente (`agent.jsonc`), no pesos de red neuronal |
| Parametros totales | No disponible (sin pesos publicados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `defensive-public-commons` (campo `license` marcado como `other`) |
| Formato de pesos | No disponible; el artefacto es texto JSONC acompanado de `MANIFEST.json` con su SHA-256 |

## Arquitectura y entrenamiento

No hay modelo subyacente publicado: el artefacto es la definicion del agente, escrita en JSONC y ejecutada por el framework `axiomzero-agent`. El mecanismo descrito son cinco hebras con autoridad deliberadamente desigual: la hebra que fundamenta no puede bloquear y la que bloquea no puede fundamentar. Los acuerdos entre hebras se cuentan pero no se acreditan, y la ausencia de una hebra reduce el techo de confianza en lugar de interpretarse como consenso.

El sistema se apoya en un motor deterministico que decide el veredicto y en recibos encadenados por hash, ademas de una ruta degradada que funciona sin modelo. Existe una especificacion legible por maquina en `/braid-spec.json`, servida desde el webspace. No se informa de datos de entrenamiento, tokens, composicion del dataset ni etapas de RLHF o DPO, por el propio caracter no entrenado del repositorio.

## Capacidades

- Evaluacion de afirmaciones segun reglas de dominio del Pentad Braid y Pentad Governance.
- Veredictos emitidos por un motor deterministico, con recibos encadenados por hash para auditoria.
- Ruta degradada sin modelo que permite operar cuando no hay inferencia disponible.
- Especificacion legible por maquina accesible en `/braid-spec.json`.
- Verificacion de integridad del artefacto mediante el SHA-256 de `MANIFEST.json`.
- No se documenta soporte de generacion de texto libre, tool calling, agentes multi-paso, multilingue, vision ni audio.

## Casos de uso

- Auditoria de definiciones de agente: publicar `agent.jsonc` junto al SHA-256 en `MANIFEST.json` permite verificar que la definicion versionada coincide con la que se ejecuta en produccion.
- Gobernanza automatizada: las cinco hebras con autoridad asimetrica sirven para reglas de aprobacion donde quien fundamenta una decision no puede, a la vez, bloquearla o desbloquearla.
- Registro inmutable de decisiones: los recibos encadenados por hash facilitan trazar cada veredicto hasta la afirmacion original, util en entornos con requisitos de auditoria.
- Operacion sin dependencia de modelos: la ruta degradada permite seguir evaluando reglas cuando no hay servicio de inferencia o se quiere evitar coste de GPU.
- Integracion mediante especificacion: consumir `/braid-spec.json` desde otros sistemas que necesiten validar afirmaciones contra la misma logica del braid.
- Conservacion de artefactos: usar el repositorio como archivo duradero de la definicion del agente frente a la disponibilidad del webspace `axiomzerospc.org`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica, ya que el repositorio no distribuye pesos.
- GPU recomendadas: no aplica; la ejecucion requiere el webspace `https://axiomzerospc.org`, el espacio gemelo o el framework `axiomzero-agent`.
- Cabeza en GPU consumer: no aplica por ausencia de pesos.
- Opciones de despliegue: el repositorio no ejecuta por si mismo; la ejecucion pasa por AxiomZero o su gemelo, y de hecho la model card indica explicitamente que "este repositorio es un registro, no un servicio".
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Wuzbak/pentad_braid_expert | Modelos LLM convencionales | Otros agentes basados en definiciones |
|---|---|---|---|
| Naturaleza | Definicion textual de agente (`agent.jsonc`) | Pesos entrenados en safetensors o GGUF | Depende de cada caso: normalmente prompt o configuracion |
| Parametros | No disponibles | Millardos | No disponibles |
| Contexto | No disponible | Miles a millones de tokens | No disponible |
| Inferencia directa | No (se ejecuta en AxiomZero) | Si, local o via API | Habitualmente si, dentro de su framework |
| Verificacion de integridad | SHA-256 en `MANIFEST.json` | Checksum de ficheros de pesos | Raramente documentada |
| Licencia | `defensive-public-commons` | Apache 2.0, Llama, MIT, etc. | Muy variable |

La comparacion con un modelo de texto generico no es directa: aqui no hay pesos ni inferencia, sino una carta ejecutable y un mecanismo de recibos. Otros agentes con enfoque de definicion no se han identificado en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no ejecuta nada por si mismo: requiere el webspace o su gemelo para funcionar.
- No hay pesos, ni informacion de arquitectura, parametros, contexto o entrenamiento; no se puede usar como modelo en frameworks como vLLM, llama.cpp o Ollama.
- La licencia es `defensive-public-commons`, distinta de las licencias abiertas habituales; conviene revisar sus terminos antes de usar el contenido en productos comerciales.
- No se informa de sesgos, tasas de alucinacion ni cobertura linguistica, al no existir un modelo de lenguaje subyacente documentado.
- El repositorio tiene 0 descargas y 0 likes, por lo que la adopcion y el mantenimiento externo no estan contrastados.
- La ruta degradada sin modelo existe, pero no se documenta su cobertura ni sus limites frente a la ruta con modelo.
- Los campos `pipeline` e idiomas no estan disponibles; cualquier integracion debe leer `/braid-spec.json` y `agent.jsonc` para conocer el comportamiento real.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/pentad_braid_expert
- Webspace del proyecto: https://axiomzerospc.org
- Espacio gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Registro duradero: https://huggingface.co/datasets/Wuzbak/axiomzero-ledger
- Libreria del framework: `axiomzero-agent` (no se provides URL en la informacion disponible)
