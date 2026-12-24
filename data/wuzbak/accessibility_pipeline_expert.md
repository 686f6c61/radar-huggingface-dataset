# Wuzbak/accessibility_pipeline_expert

## Resumen

`Wuzbak/accessibility_pipeline_expert` es un repositorio de Hugging Face que no contiene pesos entrenados, sino la definicion textual de un agente del ecosistema AxiomZero. Segun la propia model card, el artefacto versionado es `agent.jsonc`, el fichero que define la "constitucion" del agente, acompanado de un `MANIFEST.json` con su hash SHA-256 para verificar la integridad de la copia publicada.

El agente se presenta como un "PsiCat domain expert for the Accessibility Pipeline product", es decir, un experto de dominio orientado a un pipeline de accesibilidad que integra lectura de segmentos, los visuales de Product 17 y el enrutado de claims de Product 19. No es un modelo de lenguaje con parametros propios: es una definicion de comportamiento que se ejecuta en la webspace de AxiomZero o en su "gemelo divergente" alojado como Space en Hugging Face.

Su relevancia actual es limitada desde el punto de vista de evaluacion tecnica de modelos: no hay pesos, no hay arquitectura declarada, ni datos de entrenamiento, ni benchmarks. Resulta relevante como ejemplo de una aproximacion alternativa (agentes como documentos versionados y verificables criptograficamente) dentro del ecosistema AxiomZero, con la libreria `axiomzero-agent` y el patron de "braid" de cinco hebras descrito en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo de pesos; definicion de agente en `agent.jsonc`) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Defensive Public Commons (`license: other`, `license_name: defensive-public-commons`) |
| Formato de pesos | No disponible (el artefacto es texto: `agent.jsonc` + `MANIFEST.json`) |

## Arquitectura y entrenamiento

No hay informacion sobre arquitectura de red neuronal, datos de entrenamiento, numero de tokens ni tecnicas de ajuste (RLHF, DPO u otras). El repositorio declara explicitamente que "carries an agent's definition, not trained weights": el artefacto que define al agente es el texto de su constitucion o charter, no un checkpoint.

La unica innovacion tecnica descrita es el mecanismo de "braid" de AxiomZero: un claim se lee a traves de cinco hebras con autoridad deliberadamente desigual, donde la hebra que fundamenta no puede bloquear y la hebra que bloquea no puede fundamentar. El acuerdo entre hebras se cuenta y nunca se acredita, y una hebra ausente reduce el techo en lugar de interpretarse como consenso. No se especifica el algoritmo, los pesos ni la implementacion de este mecanismo.

## Capacidades

- Definicion de un agente experto de dominio para un "Accessibility Pipeline" (lectura de segmentos, visuales de Product 17 y enrutado de claims de Product 19).
- Versionado de la definicion del agente con verificacion de integridad mediante SHA-256 en `MANIFEST.json`.
- Evaluacion de claims mediante el mecanismo de cinco hebras ("braid") con autoridad asimetrica entre hebras.
- Claims "receipt-gated": segun la model card, cada claim producido por el agente en ejecucion requiere un recibo.
- Ejecucion delegada: el agente no se ejecuta desde el repositorio, sino en la webspace de AxiomZero o en su gemelo en Hugging Face Spaces.
- Generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, capacidades multilingues, agentes multi-paso: no disponibles como capacidades declaradas de este repositorio.

## Casos de uso

- Auditoria de integridad de definiciones de agentes: un equipo puede descargar `agent.jsonc` y `MANIFEST.json` y comprobar con SHA-256 que la copia publicada coincide con la version que se ejecuto, lo que resulta util en procesos de trazabilidad y cumplimiento.
- Versionado y distribucion de constituciones de agentes: el repositorio sirve como punto de publicacion independiente de la webspace de AxiomZero, de modo que la definicion del agente sobrevive si la webspace deja de estar disponible.
- Documentacion de dominio para el Accessibility Pipeline: el texto del agente actua como especificacion legible de que aporta cada etapa del pipeline (lectura de segmentos, visuales de Product 17, enrutado de claims de Product 19).
- Investigacion sobre evaluacion de claims con autoridad asimetrica: el patron de cinco hebras donde la hebra que fundamenta no bloquea y la que bloquea no fundamenta es un objeto de estudio para diseno de sistemas de verificacion.
- Referencia para desarrolladores del ecosistema AxiomZero: el repositorio ilustra el uso de la libreria `axiomzero-agent` y del formato `agent.jsonc` para definir agentes.
- Replicacion en un gemelo: el agente puede ejecutarse en el Space `Wuzbak/axiomzero-webspace`, lo que permite comparar el comportamiento del gemelo con el de la webspace original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no contiene pesos y no se ejecuta localmente).
- GPU recomendadas: no disponibles; el repositorio declara que "does not execute" y que la ejecucion requiere la webspace o el gemelo en Hugging Face Spaces.
- Cabe en GPU de consumo: no aplica segun la informacion disponible.
- Opciones de despliegue: ejecucion mediante la webspace https://axiomzerospc.org o el Space https://huggingface.co/spaces/Wuzbak/axiomzero-webspace; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria; el repositorio no es un modelo de pesos y no hay datos de rendimiento para establecer comparaciones.

## Limitaciones y advertencias

- El repositorio no contiene pesos entrenados ni un modelo ejecutable: es un registro documental de la definicion de un agente.
- La model card indica explicitamente que el repositorio "is a record, not a service" y que "does not execute"; cualquier uso que asuma inferencia local es incorrecto.
- La ejecucion depende de la webspace de AxiomZero o de su gemelo en Hugging Face Spaces, por lo que la disponibilidad del agente esta sujeta a esos servicios.
- Los claims producidos por el agente en ejecucion estan "receipt-gated", lo que condiciona su uso en produccion a la gestion de recibos.
- La licencia es "Defensive Public Commons" (`license: other`), una licencia no estandar: no se detallan en la informacion disponible los terminos de uso comercial, por lo que deben revisarse antes de cualquier despliegue en produccion.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto ni idiomas soportados.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni validacion externa.
- Los tags incluyen `region:us` y terminos del ecosistema AxiomZero (`axiomzero-agent`, `braid`, `unitary-manifold`) sin documentacion tecnica adicional en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/accessibility_pipeline_expert
- Webspace de AxiomZero: https://axiomzerospc.org
- Gemelo divergente (Space): https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Registro duradero (dataset): https://huggingface.co/datasets/Wuzbak/axiomzero-ledger
