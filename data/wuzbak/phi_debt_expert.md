# Wuzbak/phi_debt_expert

## Resumen

`Wuzbak/phi_debt_expert` no es un modelo de lenguaje con pesos entrenados: es el repositorio que publica la definicion textual de un agente de la plataforma AxiomZero, identificado como "PsiCat domain expert for the Phi-Debt Early Warning console", un monitor de capacidad, descarga y deuda con carriles de aviso. El autor (Wuzbak) lo describe explicitamente como una "constitucion y carta" del agente, no como un checkpoint, y lo versiona en Hugging Face para que su existencia no dependa de que el espacio web de AxiomZero siga en linea.

El artefacto principal es `agent.jsonc`, copiado literalmente desde la fuente que ejecuta el agente, acompanado de `MANIFEST.json` con su hash SHA-256 para verificar la integridad de la copia. No se publican parametros, arquitectura, contexto ni dataset de entrenamiento, porque el repositorio no contiene un modelo entrenado.

Su relevancia es metodologica mas que de rendimiento: documenta un patron de agentes definidos por texto auditable (sistema de "cinco hebras" con autoridades deliberadamente asimetricas) y una licencia propia, `defensive-public-commons`, dentro de la categoria `license:other`. Cualquier evaluacion como modelo de IA convencional debe concluir que no aplica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: agente definido por texto (`agent.jsonc`), no modelo neuronal |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | defensive-public-commons (etiquetada como `license:other`) |
| Formato de pesos | no aplica: no hay pesos; el artefacto es JSONC mas MANIFEST con SHA-256 |

## Arquitectura y entrenamiento

El repositorio no contiene entrenamiento ni arquitectura de red neuronal. Su "arquitectura" es un sistema de agentes basado en una trenza de cinco hebras con autoridad desigual: la hebra que fundamenta no puede bloquear y la que bloquea no puede fundamentar; los acuerdos entre hebras se cuentan pero no se acreditan, y una hebra ausente reduce el techo en lugar de interpretarse como consenso. El agente se describe como experto de dominio PsiCat para la consola Phi-Debt Early Warning, un monitor agnositico al dominio de capacidad, descarga y deuda, con carriles de aviso y lectura honesta de senales de deuda fuera de la fisica.

No hay datos sobre tokens de entrenamiento, composicion de dataset, RLHF, DPO ni innovaciones de inferencia (decodificacion especulativa, atencion lineal, etc.) porque el artefacto no es un modelo. La autenticidad del contenido se garantiza por copia literal desde la fuente en ejecucion y por verificacion SHA-256 mediante `MANIFEST.json`.

## Capacidades

- Definicion de agente en texto versionado (`agent.jsonc`), auditable y con hash de integridad.
- Monitorizacion de capacidad, descarga y deuda (Phi-Debt Early Warning console) con carriles de aviso.
- Razonamiento por trenza de cinco hebras con autoridades asimetricas y conteo de acuerdos sin acreditacion.
- Lectura de senales de deuda en dominios no fisicos de forma honesta (segun la propia model card).
- Dependencia de compuertas de recibo ("receipt-gated"): cada afirmacion producida en ejecucion requiere recibo.
- No ejecuta por si mismo: requiere el webspace o el gemelo divergente citados por el autor.

## Casos de uso

- Auditoria de integridad de agentes: verificar `agent.jsonc` contra `MANIFEST.json` para confirmar que la copia publicada coincide con la que se ejecuto.
- Archivado duradero de definiciones de agentes: preservar la constitucion textual aunque el espacio web de AxiomZero deje de estar disponible.
- Revision de diseno de sistemas multi-hebra: estudiar el patron de autoridades asimetricas (fundamentar vs. bloquear) aplicable a pipelines de evaluacion.
- Monitorizacion temprana de deuda tecnica o de capacidad en dominios no fisicos, usando los carriles de aviso de la consola Phi-Debt.
- Investigacion sobre agentes con compuertas de recibo: documentar un caso de cada afirmacion ligada a un recibo verificable.
- Formacion y referencia tecnica: usar el repositorio como ejemplo de versionado de comportamiento de agentes separado de los pesos.
- Trazabilidad de licencias: evaluar el uso de `defensive-public-commons` en publicaciones derivadas dentro de la comunidad AxiomZero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no existir pesos ni codigo de inferencia en el repositorio, no hay metricas de MMLU, HumanEval, GSM8K ni equivalentes aplicables.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el repositorio no contiene pesos que cargar.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica.
- Despliegue: el agente no se ejecuta desde este repositorio; requiere el webspace (https://axiomzerospc.org) o el gemelo en Hugging Face Spaces (https://huggingface.co/spaces/Wuzbak/axiomzero-webspace) y la libreria `axiomzero-agent`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo o artefacto | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wuzbak/phi_debt_expert | Definicion textual de agente | no aplica | no disponible | defensive-public-commons | Hugging Face (repo de solo lectura) |
| Wuzbak/axiomzero-webspace | Gemelo en Space | no disponible | no disponible | no disponible en esta ficha | Hugging Face Spaces |
| Wuzbak/axiomzero-ledger | Dataset de registro | no aplica | no disponible | no disponible en esta ficha | Hugging Face Datasets |
| Modelos LLM convencionales del mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos comparables de la misma categoria (agentes definidos por texto) fuera del propio ecosistema AxiomZero.

## Limitaciones y advertencias

- Este repositorio es un registro, no un servicio: no ejecuta ni carga pesos.
- La ejecucion requiere el webspace o el gemelo, y todas las afirmaciones producidas estan condicionadas a recibo ("receipt-gated").
- No hay informacion sobre sesgos, alucinacion o cobertura idiomatica, porque no hay modelo de lenguaje en el repositorio.
- Licencia `defensive-public-commons` etiquetada como `license:other`: las condiciones concretas de uso comercial no estan detalladas en la informacion disponible y deben consultarse en la fuente.
- Cero descargas y cero likes en el momento de la consulta; no hay historial de uso ni validacion comunitaria.
- La definicion del agente depende del texto de `agent.jsonc`; cambios en la fuente original o en las compuertas de recibo del webspace pueden afectar el comportamiento sin cambiar este repositorio.
- El tag `region:us` y la ausencia de pipeline o idiomas en los metadatos no permiten inferir capacidades adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Wuzbak/phi_debt_expert
- Webspace del autor: https://axiomzerospc.org
- Gemelo divergente (Space): https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Registro duradero (dataset): https://huggingface.co/datasets/Wuzbak/axiomzero-ledger
