# yaseralabbasi1/smart-accounting-agent-model

## Resumen

`yaseralabbasi1/smart-accounting-agent-model` es un repositorio de Hugging Face publicado por el desarrollador Yaser Al Abbasi (usuario `yaseralabbasi1`) el 25 de diciembre de 2026 que describe un "sistema contable inteligente" orientado a la contabilidad financiera en arabe e ingles. Mas que un modelo de lenguaje autocontenido, el repositorio documenta un sistema compuesto por tres piezas: un clasificador Bi-LSTM entrenado con TensorFlow para clasificar operaciones contables, un motor de traduccion de lenguaje natural a SQL compatible con SQL Server y un LLM externo (`llama-3.3-70b-versatile` servido via la API de Groq) que actua como capa conversacional.

El problema que aborda es la consulta y automatizacion contable sobre bases de datos relacionales: el sistema conoce un esquema de 16 tablas (usuarios, permisos, diario general, auditoria, presupuestos, almacenes, etc.) y aplica barreras de seguridad para restringir las consultas a operaciones `SELECT` de solo lectura y a un dominio estrictamente contable. Su relevancia actual es limitada pero ilustrativa: es un ejemplo de arquitectura RAG/SQL-agent de bajo coste que combina un clasificador neuronal pequeno con un LLM alojado externamente, en lugar de un modelo fundacional propio.

Conviene advertir que la model card no publica arquitectura detallada del Bi-LSTM, numero de parametros, longitud de contexto ni licencia, y que el repositorio no incluye pesos en formato estandar (safetensors o GGUF). La unica referencia externa localizada en la busqueda web (`ethanplusai/harvey`, un agente de ventas autonomo) no guarda relacion con este modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador Bi-LSTM (TensorFlow) combinado con un LLM externo (`llama-3.3-70b-versatile` via Groq API) y un motor text-to-SQL |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Arabe (`ar`) e ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | no disponible (libreria declarada: `tensorflow`) |

Metadatos adicionales del repositorio: 200 descargas, 1 like, etiquetas `accounting`, `bi-lstm`, `rag`, `sql-agent`, `financial-advisor`, `smart-accounting`, region `us`. Dataset asociado: `yaseralabbasi1/smart-accounting-agent-dataset`. Fecha de creacion: 2026-12-25; ultima actualizacion: 2026-12-26.

## Arquitectura y entrenamiento

El sistema se presenta como una combinacion de tres componentes. En primer lugar, un clasificador de aprendizaje profundo Bi-LSTM construido con TensorFlow, cuyo objetivo es categorizar operaciones contables e inferir asientos (partida doble) de forma automatica. En segundo lugar, un LLM generico de terceros, `llama-3.3-70b-versatile`, accedido mediante la API de Groq, que aporta la comprension del lenguaje natural y la generacion de respuestas. En tercer lugar, un "motor de consultas inteligente" que traduce lenguaje natural a SQL compatible con SQL Server.

La model card detalla el esquema de base de datos soportado, que actua como contexto del agente: tablas `Users`, `UserAccessProfileDetails` (permisos con columnas `CanShow`, `CanOpen`, `CanAdd`, `CanEdit`, `CanDelete`, `CanPrint`), `UserLog`, `CustomersAndVendors` (con columna `IsCustomer`), `Accounts`, `AccountOpeningBalances`, `AccountingPeriods`, `AccountingAuditChecks`, `AccountingAuditFindings`, `AccountingAuditRuns`, `BankAccounts`, `Budgets`, `JournalEntries`, `Product`, `Stores` y `UintNames`.

No se especifican datos de entrenamiento: ni volumen de tokens, ni composicion del dataset, ni si existio ajuste fino con RLHF o DPO. Las salvaguardas declaradas son tres: alcance de dominio restringido al sistema contable, una politica `READ_ONLY_SELECT_WITH` que prohibe operaciones de modificacion o borrado, y `STRICT_GROUNDING` para mitigar alucinaciones evitando responder fuera de los datos disponibles. No se describe ninguna innovacion tecnica como decodificacion especulativa ni atencion lineal.

## Capacidades

- Clasificacion de operaciones contables mediante el Bi-LSTM: categorizacion de movimientos y propuesta de asientos de partida doble.
- Consulta en lenguaje natural sobre la base de datos contable, resuelta mediante traduccion a SQL de solo lectura.
- Razonamiento y generacion de texto en conversacion a traves del LLM externo `llama-3.3-70b-versatile`.
- Dominio funcional restringido: usuarios, permisos, clientes y proveedores, cuentas, saldos de apertura, periodos, presupuestos, diario general, productos, almacenes y auditoria.
- Auditoria contable: existencia de tablas de reglas (`AccountingAuditChecks`), hallazgos (`AccountingAuditFindings`) y ejecuciones (`AccountingAuditRuns`) que el agente puede consultar.
- Capacidad de solo lectura garantizada por politica (`READ_ONLY_SELECT_WITH`): no se permite modificar ni eliminar registros.
- Multilingue: arabe e ingles segun las etiquetas del repositorio.
- No se describe soporte de vision, audio, tool calling generico ni agentes multi-paso mas alla del flujo text-to-SQL descrito.

## Casos de uso

- Consulta de saldos y movimientos en lenguaje natural: un contable pregunta por el saldo de un cliente o de una cuenta del diario general y el sistema traduce la consulta a un `SELECT` sobre `JournalEntries`, `Accounts` o `CustomersAndVendors`, ejecutandolo en modo solo lectura.
- Clasificacion automatica de asientos: el Bi-LSTM categoriza operaciones entrantes (facturas, pagos, cobros) y propone la cuenta contable y la direccion del movimiento, reduciendo la introduccion manual.
- Auditoria interna asistida: el agente consulta `AccountingAuditChecks`, `AccountingAuditFindings` y `AccountingAuditRuns` para responder que reglas se han incumplido en un periodo o cuando se ejecuto una comprobacion determinada.
- Analisis de periodos y presupuestos: mediante consultas sobre `AccountingPeriods` y `Budgets` se puede pedir una comparativa de desviacion presupuestaria por cuenta o por clientes y proveedores filtrados con `IsCustomer`.
- Control de permisos y trazas: consulta de `UserAccessProfileDetails` y `UserLog` para responder que usuarios pueden editar o borrar registros, o que acciones se ejecutaron en una fecha concreta.
- Informes de existencias y valoracion: el agente accede a `Product`, `Stores` y `UintNames` para responder sobre inventario, unidades de medida y existencias por almacen, con soporte de consultas comparativas en arabe.
- Integracion con ERP propio en SQL Server: el motor text-to-SQL esta disenado contra un esquema concreto, por lo que puede embeberse en un ERP de contabilidad existente como interfaz conversacional de lectura sin exposicion a escritura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no incluye pesos ni tamano del Bi-LSTM. El LLM principal (`llama-3.3-70b-versatile`) se consume como API alojada, por lo que no requiere GPU local.
- GPU recomendadas: no aplica en local para el LLM (Groq API); el clasificador Bi-LSTM de TensorFlow puede ejecutarse en CPU para inferencia de una sola muestra.
- Cabe en GPU consumer: si para el componente Bi-LSTM por su naturaleza de modelo secuencial pequeno, aunque no se publica el tamano exacto para confirmarlo.
- Opciones de despliegue: no se documentan. El LLM depende de la API externa de Groq; el clasificador requeriria un servidor TensorFlow Serving o un script Python de inferencia.
- Latencia y throughput estimados: no disponible.
- Requisito adicional no hardware: acceso a un servidor SQL Server con el esquema contable descrito, ademas de conectividad saliente hacia la API de Groq.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yaseralabbasi1/smart-accounting-agent-model` | Bi-LSTM + LLM externo + text-to-SQL | no disponible | no disponible | no disponible | Hugging Face, 200 descargas |
| `llama-3.3-70b-versatile` (componente LLM) | Transformer denso | 70.000 M (segun nombre del modelo) | no disponible | Llama 3.3 Community License | Groq API |
| `ethanplusai/harvey` | Agente de ventas autonomo en Claude Code/Codex | no aplica (agente) | no disponible | no disponible | GitHub |
| Otros SQL-agents de codigo abierto en Hugging Face | no disponible | no disponible | no disponible | no disponible | no disponible |

Advertencia sobre la comparativa: el unico resultado encontrado en la busqueda web (`ethanplusai/harvey`) es un agente de ventas autonomo, no un modelo contable, por lo que la comparacion se limita a senalar la ausencia de alternativas equivalentes documentadas en la informacion disponible.

## Limitaciones y advertencias

- El repositorio describe un sistema completo, no un modelo fundacional: el LLM principal es de terceros (`llama-3.3-70b-versatile`) y toda su capacidad depende de la disponibilidad y condiciones de la API de Groq.
- No se publica licencia: el uso comercial queda sujeto a la licencia de Hugging Face por defecto del repo y a la licencia del modelo Llama 3.3 subyacente, que no se detalla.
- No hay pesos descargables en formatos estandar: no se ofrecen checkpoints en safetensors, GGUF ni TensorFlow SavedModel; el repositorio no garantiza reproducibilidad de inferencia.
- No se documentan metadatos de entrenamiento: dataset, volumen de tokens, composicion, tecnicas de ajuste y metricas del Bi-LSTM son desconocidos.
- Riesgo de alucinacion: aunque la model card declara `STRICT_GROUNDING` y `READ_ONLY_SELECT_WITH`, no hay evaluacion empirica publicada de estas salvaguardas; el componente de generacion depende de un LLM externo que podria generar SQL invalido o incorrecto.
- Cobertura de idiomas limitada a arabe e ingles segun las etiquetas; sin evaluacion de calidad en otros idiomas.
- Dependencia del esquema: el motor text-to-SQL esta acoplado a las 16 tablas descritas y no es portable sin adaptacion a otros ERPs.
- Sesgos: al ser un modelo pequeno entrenado con un dataset propio no publicado, no se conocen sesgos sobre nombres, regiones o tipos de empresas del mundo arabe.
- En produccion, la traduccion de lenguaje natural a SQL debe pasar por validacion adicional (parsar, whitelist de tablas y columnas y ejecucion en replica de solo lectura) porque la garantia de solo lectura es una politica declarada, no un control tecnico verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yaseralabbasi1/smart-accounting-agent-model
- Dataset asociado: https://huggingface.co/datasets/yaseralabbasi1/smart-accounting-agent-dataset
- Repositorio de terceros encontrado en la busqueda sin relacion directa: https://github.com/ethanplusai/harvey
