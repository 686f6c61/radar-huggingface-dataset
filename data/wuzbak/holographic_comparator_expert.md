# Wuzbak/holographic_comparator_expert

## Resumen

`Wuzbak/holographic_comparator_expert` es un repositorio de Hugging Face que no contiene pesos entrenados, sino la definicion de un agente del sistema AxiomZero, publicado por el autor Wuzbak. El artefacto principal es un fichero `agent.jsonc` con la constitucion y el charter del agente, acompanado de un `MANIFEST.json` que incluye el SHA-256 del fichero para verificar que la copia coincide con la version ejecutada.

El agente se presenta como un experto de dominio PsiCat para el "Holographic Comparator": la relacion de espaciado de la torre de Kaluza-Klein, los benchmarks ilustrativos con los que se compara y la distincion entre un benchmark y una medicion real. El modelo no tiene parametros, contexto ni pesos en el sentido habitual de un LLM; la libreria declarada es `axiomzero-agent` y el pipeline no esta disponible.

Es relevante ahora como ejemplo de un patron emergente de publicacion de agentes basados en definiciones textuales versionadas en lugar de checkpoints, con verificabilidad criptografica del artefacto. No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y no ejecuta nada por si mismo: requiere el webspace de AxiomZero o su gemelo en Spaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (agente definido por texto, sin arquitectura de red neuronal declarada) |
| Parametros totales | no disponible (sin pesos entrenados) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Defensive Public Commons (`license: other`, `license_name: defensive-public-commons`) |
| Formato de pesos | no disponible (artefactos `agent.jsonc` y `MANIFEST.json`, sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento documentado. El repositorio contiene la definicion del agente (`agent.jsonc`, copiado literalmente de la fuente que lo ejecuta) y un manifiesto (`MANIFEST.json`) con el hash SHA-256 del fichero para prueba de integridad. La libreria asociada es `axiomzero-agent`.

La innovacion declarada por el autor es el "braid" de AxiomZero: un mecanismo que evalua una afirmacion a traves de cinco hebras con autoridad deliberadamente desigual, de modo que la hebra que fundamenta no puede bloquear y la que bloquea no puede fundamentar. El acuerdo entre hebras se cuenta pero no se acredita como evidencia, y la ausencia de una hebra rebaja el techo en lugar de leerse como consenso. No se proporcionan detalles sobre datos de entrenamiento, RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Razonamiento experto de dominio sobre la relacion de espaciado de la torre de Kaluza-Klein.
- Analisis de benchmarks ilustrativos y distincion entre benchmark y medicion.
- Evaluacion de afirmaciones mediante el mecanismo braid de cinco hebras con autoridad desigual.
- Generacion de afirmaciones con control por recibos ("receipt-gated"), segun el autor.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Revision de afirmaciones fisicas sobre espaciado de la torre de Kaluza-Klein: el agente puede aplicarse como experto de dominio para contrastar afirmaciones sobre la relacion de espaciado, siempre que se ejecute a traves del webspace o del gemelo en Spaces.
- Auditoria de integridad de artefactos: el `MANIFEST.json` con SHA-256 permite verificar que la definicion del agente publicada coincide con la version que se ejecuto, util en flujos de trazabilidad.
- Versionado de constituciones de agentes: sirve como referencia para equipos que quieran versionar definiciones textuales de agentes en lugar de checkpoints.
- Analisis critico de benchmarks: el agente esta orientado a distinguir un benchmark ilustrativo de una medicion, por lo que encaja en revisiones metodologicas de resultados publicados.
- Estudio del patron braid: investigadores que evalúen esquemas de evaluacion con fuentes de autoridad desigual pueden usar la definicion como caso de estudio.
- Reproduccion de la evaluacion en el webspace: las afirmaciones producidas son receipt-gated, lo que permite auditar cada salida con su recibo asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos que cargar).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: el repositorio no ejecuta; el autor indica que requiere el webspace (https://axiomzerospc.org) o el gemelo en Spaces (https://huggingface.co/spaces/Wuzbak/axiomzero-webspace).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (definiciones de agente versionadas tipo `axiomzero-agent`).

## Limitaciones y advertencias

- El repositorio es un registro, no un servicio: no ejecuta y no contiene pesos entrenados.
- Ejecutar el agente requiere el webspace de AxiomZero o su gemelo en Spaces; sin ellos, la definicion no es operativa.
- Todas las afirmaciones generadas en el webspace estan gateadas por recibos, lo que condiciona la salida y su auditabilidad.
- Licencia Defensive Public Commons (`license: other`): no se detallan en la informacion proporcionada las condiciones para uso comercial.
- Idiomas soportados: no disponibles.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible.
- Repositorio sin traccion (0 descargas, 0 likes) y sin pipeline declarado en Hugging Face.
- No se especifica el proceso de evaluacion de las cinco hebras ni datos empiricos que respalden el mecanismo braid.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wuzbak/holographic_comparator_expert
- Webspace de AxiomZero: https://axiomzerospc.org
- Gemelo en Spaces: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Registro duradero (dataset): https://huggingface.co/datasets/Wuzbak/axiomzero-ledger
