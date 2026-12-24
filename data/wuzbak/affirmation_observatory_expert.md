# Wuzbak/affirmation_observatory_expert

## Resumen

`Wuzbak/affirmation_observatory_expert` no es un modelo de lenguaje con pesos entrenados, sino la definicion de un agente publicada como repositorio de Hugging Face bajo el autor Wuzbak. El artefacto principal es un archivo `agent.jsonc` con la definicion literal del agente, acompanado de un `MANIFEST.json` que incluye su hash SHA-256 para verificar la integridad de la copia. La model card indica explicitamente que el repositorio "carries an agent's definition, not trained weights".

El agente se describe como un "PsiCat expert for the Affirmation Observatory", el contrapunto del "Integrity Observatory" dentro del ecosistema AxiomZero. Su funcion declarada es responder sobre seis angulos de observacion, una escala de graduacion (grade ladder), los criterios de transferencia entre resultados externos y el marco, y los valores nulos que acotan cualquier alineacion. Responde "from the register rather than from enthusiasm", es decir, con un registro formal frente a respuestas entusiastas.

Su relevancia es acotada y poco convencional: se publica para garantizar que la definicion del agente sobreviva independientemente de que el espacio web de AxiomZero (axiomzerospc.org) siga en linea. No es evaluable como modelo de IA en terminos de parametros, contexto o benchmarks, por lo que todas esas filas quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (definicion de agente en `agent.jsonc`, sin pesos entrenados) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no hay pesos que cuantizar) |
| Idiomas soportados | No disponibles |
| Licencia | defensive-public-commons (etiquetada como `other`) |
| Formato de pesos | No disponible; incluye `agent.jsonc` y `MANIFEST.json` con SHA-256 |

## Arquitectura y entrenamiento

No se describe una arquitectura de red neuronal. El repositorio contiene la definicion de un agente (constitucion y carta) en un archivo `agent.jsonc` copiado literalmente de la fuente que lo ejecuta, junto con un manifiesto con el SHA-256 de ese archivo para que un lector pueda comprobar que la copia coincide con la version ejecutada. No hay informacion sobre datos de entrenamiento, tokens, dataset, RLHF o DPO.

El marco AxiomZero se describe mediante un "braid" de cinco hebras con autoridad deliberadamente desigual: la hebra que fundamenta no puede bloquear y la que bloquea no puede fundamentar. El acuerdo entre hebras se cuenta y nunca se acredita, y una hebra ausente reduce el techo en lugar de leerse como consenso. La libreria asociada es `axiomzero-agent` y las etiquetas incluyen `axiomzero`, `agent`, `braid` y `unitary-manifold`.

## Capacidades

- No es un modelo generativo autonomo: el repositorio no ejecuta el agente, solo aporta su definicion. La model card indica expresamente que "It does not execute".
- Funcion declarada: responder sobre los seis angulos de observacion y la grade ladder de Affirmation Observatory.
- Determinar que transfiere entre un resultado externo y el marco de evaluacion (criterios de transferencia).
- Acotar con valores nulos las afirmaciones de alineacion.
- No hay informacion sobre generacion de texto, codigo, matematicas, vision, tool calling, agentes multi-paso ni multilingue.
- El soporte de "thinking mode" no aparece mencionado en la model card.

## Casos de uso

- Trazabilidad de la definicion de un agente: versionar el texto normativo que define al agente para que su identidad no dependa de un servicio web activo, gracias a la copia literal en `agent.jsonc` y al hash en `MANIFEST.json`.
- Verificacion de integridad: comparar el SHA-256 del manifiesto con la fuente que ejecuta el agente para asegurar que la copia publicada coincide con la version en produccion.
- Replicacion en un gemelo divergente: desplegar la misma definicion en el espacio twin (`Wuzbak/axiomzero-webspace`) para mantener disponibilidad si el espacio principal cae.
- Auditoria de respuestas: cuando el agente se ejecuta en el webspace o en el gemelo, cada afirmacion queda "receipt-gated", lo que permite revisar el rastro de cada salida.
- Documentacion de marcos de evaluacion: usar los seis angulos de observacion y la grade ladder como referencia para clasificar resultados externos y decidir que es transferible.
- Archivado en el registro duradero: guardar definiciones de agentes junto al ledger de AxiomZero (`Wuzbak/axiomzero-ledger`) para conservar historial de versiones.
- Investigacion sobre agentes basados en constituciones: material de estudio para quien trabaja en agentes definidos por texto normativo en lugar de checkpoints, con autoridad asimetrica entre hebras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; no hay pesos que cargar.
- GPU recomendadas: no disponible; el repositorio no ejecuta inferencia.
- Cabe en GPU de consumo: no disponible; el artefacto es texto, no pesos.
- Despliegue: no existen opciones como vLLM, llama.cpp, Ollama o TGI; la ejecucion requiere el webspace (https://axiomzerospc.org) o el gemelo (https://huggingface.co/spaces/Wuzbak/axiomzero-webspace). La libreria es `axiomzero-agent`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo de artefacto | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wuzbak/affirmation_observatory_expert | Definicion de agente (`agent.jsonc`) | No disponible | No disponible | defensive-public-commons | Repositorio HF; ejecucion solo en webspace o gemelo |
| Wuzbak/axiomzero-webspace | Espacio ejecutable (divergent twin) | No disponible | No disponible | No disponible | HF Spaces |
| Wuzbak/axiomzero-ledger | Registro duradero (dataset) | No aplica | No aplica | No disponible | HF Datasets |

No se identifican modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado ni ejecutable desde el repositorio: sin acceso al webspace o al gemelo, el agente no funciona.
- No hay pesos, parametros, contexto ni idiomas declarados; cualquier evaluacion en terminos de rendimiento de modelo es inaplicable.
- Toda afirmacion producida por el agente cuando se ejecuta esta sujeta a "receipt-gated"; el propio autor advierte que el repositorio es un registro, no un servicio.
- La licencia es `other` con nombre `defensive-public-commons`: no constan los terminos exactos para uso comercial, por lo que se requiere revisar el texto completo de la licencia.
- El enfoque metodologico (braid de cinco hebras con autoridad asimetrica, conteo de acuerdo no acreditado, techo reducido ante hebra ausente) no esta validado por benchmarks publicados.
- Riesgo de sesgo y de alucinacion: no evaluable por falta de datos; el autor reclama respuestas "from the register rather than from enthusiasm" y valores nulos que acotan las alineaciones, pero no hay evidencia externa.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni mantenimiento por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/affirmation_observatory_expert
- Webspace: https://axiomzerospc.org
- Gemelo divergente (Space): https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Registro duradero (dataset): https://huggingface.co/datasets/Wuzbak/axiomzero-ledger
