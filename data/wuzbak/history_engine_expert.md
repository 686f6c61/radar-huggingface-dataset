# Wuzbak/history_engine_expert

## Resumen

`Wuzbak/history_engine_expert` es un artefacto de configuracion, no un modelo de pesos entrenados. Segun la propia model card, se trata de la definicion de un agente de AxiomZero ("an agent's definition, not trained weights"), un charter en texto que determina el comportamiento del agente y que se versiona como tal. En concreto, se describe como un experto de dominio PsiCat para el "History Engine", un escritorio de investigacion orientado a afirmaciones historicas: datacion y clasificacion de afirmaciones, deteccion de contradicciones entre ellas, planificacion de que evidencia las resolveria, veintitres "research seats", una estanteria de referencia offline y un registro solo para administradores.

El repositorio contiene unicamente dos ficheros: `agent.jsonc` (la definicion literal del agente tal como se ejecuta en origen) y `MANIFEST.json` (su hash SHA-256, para poder demostrar que la copia publicada coincide con la que se ejecuto). No hay pesos, no hay tokenizador, no hay configuracion de arquitectura ni datos de entrenamiento asociados al repositorio.

Su relevancia es conceptual mas que tecnica: ilustra un patron de publicacion donde el "modelo" es una especificacion de agente reproducible y verificable por hash, distribuida bajo la libreria `axiomzero-agent` y la licencia `defensive-public-commons`. Para un desarrollador que evalue el artefacto, la consecuencia practica es que no puede ejecutarse como un LLM autonomo: requiere el runtime de AxiomZero y, presumiblemente, un modelo base subyacente no declarado en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo de pesos; es una definicion de agente en texto, fichero `agent.jsonc`) |
| Parametros totales | No disponible (sin pesos publicados) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no hay pesos que cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | `defensive-public-commons` (etiquetada como `license: other` en Hugging Face) |
| Formato de pesos | No aplica; el artefacto son ficheros de texto: `agent.jsonc` y `MANIFEST.json` |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal declarada en la informacion disponible. El artefacto versionado es un charter de agente: un documento de definicion que, segun el autor, "es lo que hace que el agente sea lo que es", y por tanto es lo que se versiona y se publica. El repositorio usa la libreria `axiomzero-agent` y las etiquetas `axiomzero`, `agent` y `braid`.

No se proporcionan datos de entrenamiento, numero de tokens, composicion del dataset, ni procesos de RLHF, DPO o ajuste fino. Tampoco se describe ninguna innovacion tecnica de inferencia (decodificacion especulativa, atencion lineal, mezcla de expertos, etc.). La unica garantia de integridad ofrecida es el hash SHA-256 en `MANIFEST.json`, que permite verificar que la definicion publicada coincide con la que se ejecuto en produccion.

## Capacidades

- Definicion de un agente experto de dominio ("PsiCat domain expert") para el History Engine, el escritorio de investigacion de afirmaciones historicas de AxiomZero.
- Datacion y clasificacion de afirmaciones historicas.
- Deteccion de contradicciones entre afirmaciones.
- Planificacion de la evidencia o investigacion necesaria para resolver una afirmacion ("planning what would settle it").
- Soporte de veintitres "research seats" (puestos o roles de investigacion) definidos en el charter.
- Uso de una "reference shelf" (estanteria de referencia) disponible offline.
- Registro ("ledger") restringido al rol de steward.
- No se documentan capacidades de generacion de codigo, matematicas, vision, audio, tool calling generico ni modo de razonamiento extendido; cualquier capacidad de ese tipo dependeria del runtime y del modelo base no declarados.
- Soporte multilingue: no disponible.

## Casos de uso

- Verificacion de afirmaciones historicas en un flujo editorial: el agente clasifica y data una afirmacion entrante, y el charter define el criterio con el que debe hacerlo, lo que permite auditar la decision revisando `agent.jsonc`.
- Deteccion de contradicciones en un corpus documental: el agente compara afirmaciones y senala incompatibilidades, util en la revision de articulos, tesis o informes antes de publicacion.
- Planificacion de investigacion archivistica: dado un conjunto de afirmaciones sin resolver, el agente propone que fuentes o comprobaciones las resolverian, usando los veintitres research seats como marco de asignacion de tareas.
- Operacion en entornos con conectividad limitada o nula: la "reference shelf" offline permite que el agente trabaje contra un conjunto de referencia local sin depender de acceso a red.
- Trazabilidad y reproducibilidad de un despliegue: al publicar `agent.jsonc` junto a su SHA-256 en `MANIFEST.json`, un equipo puede demostrar que la version auditada es exactamente la que se ejecuto, algo relevante en contextos de cumplimiento.
- Integracion en el sitio de AxiomZero: el agente esta pensado para ejecutarse en https://axiomzerospc.org y en su gemelo en Hugging Face Spaces, por lo que su caso de uso natural es servir como experto de dominio dentro de esa aplicacion web.
- Registro de auditoria en entornos con roles: el "steward-only ledger" permite que solo determinados usuarios escriban en el registro de decisiones del agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no existir pesos ni evaluaciones asociadas al repositorio, no hay metricas de MMLU, HumanEval, GSM8K ni de ninguna otra tarea que reportar.

## Requisitos de hardware

- VRAM para inferencia: no disponible. El repositorio no contiene pesos, por lo que no hay requisito de memoria asociado al artefacto en si.
- GPU recomendadas: no disponible. El consumo de GPU dependera del runtime de AxiomZero y del modelo base que utilice, ninguno de los cuales se especifica.
- Compatibilidad con GPU de consumo: no determinable con la informacion disponible.
- Opciones de despliegue: el artefacto se distribuye bajo la libreria `axiomzero-agent` y se ejecuta en https://axiomzerospc.org y en el Space gemelo https://huggingface.co/spaces/Wuzbak/axiomzero-webspace. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la informacion proporcionada, ya que el artefacto no es un modelo de lenguaje con pesos, sino una definicion de agente especifica de la plataforma AxiomZero. Compararlo con LLM de parametros equivalentes no seria metodologicamente correcto.

| Modelo | Tipo de artefacto | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wuzbak/history_engine_expert | Definicion de agente (`agent.jsonc`) | No disponible | No disponible | defensive-public-commons | Publico en Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo ejecutable de forma autonoma: sin el runtime de AxiomZero y sin el modelo base subyacente, el fichero `agent.jsonc` no produce inferencia por si mismo.
- La model card no declara que modelo de lenguaje utiliza el agente, ni su tamano, contexto o licencia, lo que impide evaluar el coste y las restricciones reales de despliegue.
- La licencia `defensive-public-commons` esta etiquetada como `license: other` en Hugging Face; no se detallan en la informacion disponible los terminos exactos de uso comercial, redistribucion ni obligaciones derivadas.
- Riesgo de alucinacion: no evaluable con la informacion disponible; al tratarse de un agente de investigacion historica, la verificacion de fuentes y la trazabilidad de las afirmaciones son criticas y no se documentan mecanismos de citacion en esta ficha.
- Idiomas soportados no declarados: no se puede asumir soporte de castellano ni de ningun otro idioma concreto.
- Ausencia total de benchmarks, evaluaciones y datos de entrenamiento: cualquier afirmacion sobre su calidad es verificable solo ejecutando el agente en la plataforma del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en la misma fecha (2026-12-24), lo que indica un artefacto muy reciente y sin validacion externa observada.
- La integridad del artefacto depende de verificar manualmente el SHA-256 de `MANIFEST.json` contra `agent.jsonc`; no se publica un proceso automatizado de comprobacion.
- Los "veintitres research seats", la "reference shelf offline" y el "steward-only ledger" se mencionan sin especificacion tecnica en la informacion disponible, por lo que su comportamiento real no puede auditarse a partir de esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/history_engine_expert
- Space gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio de AxiomZero: https://axiomzerospc.org
