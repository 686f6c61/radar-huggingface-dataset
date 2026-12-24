# Wuzbak/data_infrastructure_expert

## Resumen

`Wuzbak/data_infrastructure_expert` no es un modelo con pesos entrenados, sino la definicion de un agente del ecosistema AxiomZero publicado en Hugging Face. El autor, Wuzbak, lo describe en la model card como "an agent's definition, not trained weights" y explica que el artefacto versionado es el texto del charter (el JSONC) y un manifiesto con su hash SHA-256. Su proposito declarado es actuar como experto de dominio PsiCat para superficies de datos: procedencia y rastro de auditoria, centro de rastreo (crawl center), indice legible por maquina de rutas y articulos, escritorio de crawler y busqueda web, y explorador de ficheros que lee un volumen montado byte a byte.

Por tanto, no existe un transformer, un MoE ni un pipeline de generacion asociado al repositorio: la libreria declarada es `axiomzero-agent` y las etiquetas apuntan a `axiomzero`, `agent` y `braid`. El repositorio contiene unicamente `agent.jsonc` (definicion tal cual la ejecuta la fuente) y `MANIFEST.json` (SHA-256 para verificar correspondencia entre la copia publicada y la que se ejecuto). La licencia declarada es `defensive-public-commons` bajo `license: other`.

El interes practico actual es de trazabilidad: publicar la definicion y su hash permite reproducir y auditar el comportamiento del agente sin redistribuir pesos, en la linea de los agentes definidos por charter. El repositorio no registra descargas ni likes, y no hay datos sobre idiomas, arquitectura o parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: agent definition (charter en `agent.jsonc`), no un modelo neuronal |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no existen pesos que cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (`license: other`) |
| Formato de pesos | No hay pesos; el repositorio contiene `agent.jsonc` y `MANIFEST.json` |

Datos adicionales del repositorio: ID `Wuzbak/data_infrastructure_expert`, libreria `axiomzero-agent`, pipeline no disponible, 0 descargas, 0 likes, creado y actualizado el 2026-12-24T06:33:49.000Z.

## Arquitectura y entrenamiento

No hay arquitectura de red ni proceso de entrenamiento documentado. El artefacto es una definicion de agente ("charter") cuyo texto es la fuente de verdad y lo que se versiona. El autor indica que `agent.jsonc` se copia literalmente desde la fuente que ejecuta el agente y que `MANIFEST.json` contiene su SHA-256 para poder demostrar que la copia publicada coincide con la que se ejecuto.

La otra pieza nombrada es `braid`, que aparece como etiqueta del repositorio; la model card no detalla que es ni como interactua con el charter. Tampoco se documentan datos de entrenamiento, dataset, tokens, ni tecnicas de RLHF o DPO, lo cual es coherente con la ausencia de pesos.

## Capacidades

- No se documenta ninguna capacidad generativa propia: el agente actua como "PsiCat domain expert" sobre superficies de datos.
- Procedencia y rastro de auditoria (provenance and audit trail).
- Centro de rastreo (crawl center) y un indice legible por maquina de rutas y articulos.
- Escritorio de crawler y busqueda web.
- Explorador de ficheros que lee un volumen montado byte a byte.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: el agente esta declarado como tal, pero sin especificacion tecnica de su bucle de ejecucion.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo think, vision, audio): no disponible.

## Casos de uso

- Auditoria de procedencia de datos: usar el charter como definicion versionada del agente encargado de rastrear el origen de cada superficie de datos; el `MANIFEST.json` permite verificar que la definicion desplegada coincide con la auditada.
- Construccion y mantenimiento de un indice legible por maquina de rutas y articulos del sitio: el agente puede encargarse de inventariar y mantener actualizado ese indice expuesto en `axiomzerospc.org`.
- Supervision del crawler y del indice de busqueda: definir un agente que coordine el rastreo web y valide los resultados antes de incorporarlos al indice.
- Inspeccion de un volumen montado byte a byte: definir las politicas del explorador de ficheros que recorre el volumen y reporta discrepancias entre ficheros y metadatos.
- Reproducibilidad de despliegue: publicar `agent.jsonc` y `MANIFEST.json` permite reconstruir el agente y verificar su hash en procesos de integracion.
- Integracion con la "twin" en Hugging Face Spaces (`Wuzbak/axiomzero-webspace`) para desplegar y probar la definicion en un entorno alojado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible; el repositorio no contiene pesos.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no hay requisitos de inferencia que satisfacer, al no existir pesos.
- Opciones de despliegue: el autor indica que el agente se ejecuta en `https://axiomzerospc.org` y en el Space gemelo `https://huggingface.co/spaces/Wuzbak/axiomzero-webspace`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wuzbak/data_infrastructure_expert | Agent definition (charter JSONC) | no disponible | no disponible | defensive-public-commons | Repo HF + Space twin |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay modelos similares identificados en la informacion proporcionada, ya que el artefacto es una definicion de agente y no un modelo con pesos.

## Limitaciones y advertencias

- No es un modelo entrenado: no incluye pesos, tokenizador, configuracion de arquitectura ni pipeline; no puede cargarse con bibliotecas de inferencia habituales.
- Ligado a la libreria `axiomzero-agent` y al ecosistema AxiomZero; la ejecucion depende de esa fuente y de la infraestructura del autor (`axiomzerospc.org`).
- La calidad y el comportamiento del agente dependen del modelo subyacente que AxiomZero ejecute con el charter, dato que no se publica en el repositorio.
- La licencia `defensive-public-commons` se declara como `license: other`; las condiciones de uso comercial no se detallan en la model card y deben consultarse con el autor antes de produccion.
- Repositorio con 0 descargas y 0 likes, creado y actualizado en la misma fecha: no hay evidencia publica de uso, pruebas ni versionado previo.
- No hay informacion sobre idiomas, contexto, sesgos, alucinacion ni latencia, por lo que la evaluacion de calidad no es posible con los datos disponibles.
- El comportamiento de "defensive" en el nombre de la licencia sugiere clausulas de proteccion del autor; no asumir permisos de redistribucion o modificacion sin revision legal.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/data_infrastructure_expert
- Space gemelo (twin): https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio de despliegue: https://axiomzerospc.org
