# Wuzbak/twelve_braid_expert

## Resumen

`Wuzbak/twelve_braid_expert` es un repositorio de la organizacion Wuzbak que, segun su propia model card, **no contiene pesos entrenados**: es la definicion textual de un agente ("constitucion" o "carta") que se ejecuta dentro del framework propietario AxiomZero, bajo la libreria `axiomzero-agent`. El artefacto versionado es un fichero `agent.jsonc` acompanado de un `MANIFEST.json` con su SHA-256, de modo que el contenido publicado sea exactamente el que se ejecuto.

El agente se presenta como "PsiCat domain expert for The Twelve", un "cognitive braid" compuesto por cinco maestros y siete arquetipos que forma el motor (5,7). Su proposito declarado es explicar el plantel de roles, como se selecciona una "strand" (hebra) para una tarea concreta y como la aritmetica del braid se relaciona con el "sector" del framework.

Por su naturaleza, no es un modelo de lenguaje evaluable con benchmarks ni desplegable con vLLM, llama.cpp o Ollama: es un registro de configuracion de agente para un ecosistema cerrado. La fecha de creacion y ultima actualizacion es el 24 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal: definicion de agente en texto (`agent.jsonc`) para el framework AxiomZero; se describe un "cognitive braid" de 5 maestros y 7 arquetipos, motor (5,7) |
| Parametros totales | No disponible (no hay pesos entrenados) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no hay pesos) |
| Idiomas soportados | No disponibles |
| Licencia | `defensive-public-commons` (campo `license: other`, `license_name: defensive-public-commons`) |
| Formato de pesos | No hay pesos; artefactos `agent.jsonc` y `MANIFEST.json` (SHA-256 del anterior) |

## Arquitectura y entrenamiento

El repositorio no documenta ninguna arquitectura de red neuronal ni proceso de entrenamiento. La model card afirma explicitamente que AxiomZero "agents are constitutions and charters, not checkpoints": el artefacto que define al agente es el texto de `agent.jsonc`, copiado literalmente de la fuente que lo ejecuta, sin parafrasear ni editar. `MANIFEST.json` incluye el SHA-256 de ese fichero para que un lector pueda verificar que la copia publicada coincide con la que se ejecuto.

La unica descripcion estructural disponible es conceptual: un "braid" de cinco hebras con autoridad deliberadamente desigual, donde "la hebra que fundamenta no puede bloquear y la hebra que bloquea no puede fundamentar". El acuerdo entre hebras se cuenta pero no se acredita, y la ausencia de una hebra reduce el techo en lugar de interpretarse como consenso. El agente concreto se define como experto de dominio "PsiCat" para "The Twelve", el conjunto de cinco maestros y siete arquetipos del motor (5,7). No se proporcionan datos sobre corpus de entrenamiento, tokens, RLHF, DPO ni innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Explicar el plantel de "The Twelve": los cinco maestros y los siete arquetipos que componen el braid (5,7).
- Explicar el criterio de seleccion de una "strand" para una tarea dada.
- Relacionar la aritmetica del braid con el "sector" del framework AxiomZero.
- Operar dentro del marco de "receipt-gating": la model card indica que toda afirmacion que produce el agente en su entorno de ejecucion queda sujeta a recibo.
- No consta soporte de tool calling, function calling, agentes multi-paso, capacidades multilingues, vision, audio ni modos de razonamiento extendido.
- No ejecuta nada por si mismo: el repositorio es un registro, no un servicio, y solo corre en el webspace o en su gemelo.

## Casos de uso

- **Versionado y auditoria de la definicion del agente**: el repositorio permite fijar una version concreta de `agent.jsonc` y verificar con `MANIFEST.json` que el SHA-256 coincide con el del fichero que se ejecuto, lo que facilita trazar cambios de comportamiento entre despliegues.
- **Consultas de dominio sobre el roster de The Twelve**: un operador del framework puede preguntar al agente por la composicion del braid (5 maestros, 7 arquetipos) y obtener explicaciones del plantel desde la propia definicion del agente.
- **Seleccion de hebra para una tarea**: el agente documenta como se elige una strand concreta para una tarea, util como referencia para quien disena flujos de evaluacion dentro de AxiomZero.
- **Integracion con el twin en Hugging Face Spaces**: el gemelo `Wuzbak/axiomzero-webspace` sirve como punto de ejecucion duplicado cuando el webspace principal `axiomzerospc.org` no esta disponible.
- **Analisis del diseno de autoridad del braid**: investigadores interesados en evaluacion de afirmaciones con roles de autoridad asimetrica (fundamentar frente a bloquear) pueden usar la definicion publicada como caso de estudio, recordando que el marco completo es propietario.
- **Trazabilidad en el ledger**: el registro durable `Wuzbak/axiomzero-ledger` puede combinarse con esta definicion para auditar que version del agente produjo cada recibo, si bien el ledger es un dataset separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El objeto publicado no es un modelo de lenguaje con pesos evaluables, por lo que no existen MMLU, HumanEval, GSM8K ni metricas equivalentes asociadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No hay pesos, por lo que no se puede estimar memoria de GPU para el modelo en si.
- GPU recomendadas: no disponibles. El agente se ejecuta en el webspace `https://axiomzerospc.org` o en su gemelo en Hugging Face Spaces, cuyas especificaciones de infraestructura no se publican.
- Cabe en GPU consumer: no aplica, al no existir checkpoint que cargar.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI. La unica via de ejecucion mencionada es el webspace de AxiomZero o el Space gemelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria: el artefacto es una definicion de agente en texto para un framework propietario, no un checkpoint de pesos abierto, por lo que la comparacion con LLM abiertos de tamano o tarea similar no seria homogenea.

## Limitaciones y advertencias

- **No contiene pesos entrenados**: la propia model card lo advierte; no se puede descargar ni inferir con el.
- **No se ejecuta de forma autonoma**: es un registro, no un servicio. Requiere el webspace o el twin, y las afirmaciones producidas alli estan sujetas a "receipt-gating".
- **Dependencia de un ecosistema propietario**: el agent.jsonc esta pensado para el framework AxiomZero; fuera de el carece de interprete documentado.
- **Licencia restrictiva**: `defensive-public-commons` bajo `license: other`; no se detallan en la informacion disponible los terminos concretos de uso comercial, por lo que deben consultarse antes de cualquier reutilizacion.
- **Sin informacion de idiomas**: no se declara cobertura linguistica; la model card esta redactada en ingles.
- **Sin datos de evaluacion**: no hay benchmarks, evaluaciones de sesgo ni medidas de alucinacion. Todas las capacidades descritas son afirmaciones del autor, no verificadas de forma independiente en la informacion disponible.
- **Metricas de adopcion nulas en el momento de la consulta**: 0 descargas y 0 likes, lo que implica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Wuzbak/twelve_braid_expert
- Webspace del proyecto: https://axiomzerospc.org
- Gemelo en Hugging Face Spaces: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Registro durable (dataset): https://huggingface.co/datasets/Wuzbak/axiomzero-ledger
