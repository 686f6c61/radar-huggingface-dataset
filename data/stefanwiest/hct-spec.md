# stefanwiest/hct-spec

## Resumen

`stefanwiest/hct-spec` no es un modelo de lenguaje con pesos entrenados, sino un repositorio que contiene la especificacion canonica de Harmonic Coordination Theory (HCT): un protocolo de senales de coordinacion para sistemas multiagente construido sobre capas de transporte existentes (MCP y A2A) y de orquestacion (LangGraph, CrewAI, AutoGen). Lo publica Stefan Wiest, arquitecto de sistemas de IA y gobernanza, con licencia MIT y fecha de creacion en enero de 2026.

El problema que aborda es la coordinacion en tiempo de ejecucion entre agentes: define siete senales deterministas (CUE, FERMATA, ATTACCA, VAMP, CAESURA, TACET y DOWNBEAT) que se mapean a controles de gobernanza empresarial como aprobacion humana bloqueante (articulo 14 del Reglamento europeo de IA), circuit breakers ante deriva o anomalias de gasto (OWASP ASI04/ASI08), reintentos acotados con gates de calidad y sincronizacion por barrera entre pools de workers paralelos.

Su relevancia actual radica en que propone una semantica formal y verificable de gobernanza para despliegues agénticos en produccion, con implementaciones de referencia publicadas en Python (PyPI: `hct-mcp-signals`), TypeScript (npm: `@hct-mcp/signals`), Rust (crates.io) y Go. No aporta parametros, contexto ni pesos: es un artefacto de especificacion y libreria, no un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (protocolo de coordinacion multiagente, no un modelo de red neuronal) |
| Parametros totales | no disponible (sin pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la especificacion y la documentacion estan en ingles) |
| Licencia | MIT |
| Formato de pesos | no disponible (sin pesos; librerias y especificacion en Python, TypeScript, Rust y Go) |

Datos del repositorio en Hugging Face: ID `stefanwiest/hct-spec`, creado el 2026-01-02, actualizado el 2026-12-20, 0 descargas, 0 likes, `library_name: hct-spec`, pipeline no disponible, region US.

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni entrenamiento asociado. El artefacto es una especificacion de protocolo: define semantica de senales de coordinacion en tiempo de ejecucion sobre capas de transporte (MCP, A2A) y de orquestacion (LangGraph, CrewAI, AutoGen). Cada senal tiene una correspondencia determinista con un equivalente de ingenieria empresarial y con un control de gobernanza concreto:

| Senal | Equivalente de ingenieria | Control de gobernanza | Origen musical |
|---|---|---|---|
| CUE | Despacho determinista de tareas | Activacion de worker con prioridad y cotas de latencia | Batida del director |
| FERMATA | Retencion para aprobacion humana | Bloqueo de herramientas de alto impacto segun art. 14 del Reglamento europeo de IA y OWASP ASI02 | Nota sostenida |
| ATTACCA | Transicion inmediata de etapa | Cambio de etapa del pipeline sin bloqueos | Transicion directa |
| VAMP | Gate de reintento con calidad determinista | Bucle acotado de AST, esquema o verificador antes de mutar estado | Repeticion hasta la senal |
| CAESURA | Circuit breaker de emergencia | Parada inmediata del enjambre ante deriva o anomalias de gasto (OWASP ASI04/ASI08) | Silencio dramatico |
| TACET | Espera y conservacion de cuota | Supresion explicita de workers bajo backpressure | Instrumento en reposo |
| DOWNBEAT | Sincronizacion por barrera | Checkpoint de estado unificado entre pools de workers | Entrada unificada |

El autor documenta material de investigacion asociado, como un stack de coordinacion de seis capas, un articulo sobre convergencia arquitectonica que cita un speedup de 2,6x y 100 % de coherencia de estado, y un ensayo titulado "The 97% Problem" sobre por que los sistemas multiagente se atascan en las capas 3 a 5.

## Capacidades

- Definicion formal de siete senales de coordinacion deterministas entre agentes.
- Extensiones de protocolo para MCP (HCT-MCP Signals) y para el protocolo A2A de Google (HCT-A2A).
- API en Python (`hct_mcp_signals`), TypeScript (`@hct-mcp/signals`), Rust (`hct-mcp-signals`) y Go (`github.com/stefanwiest/hct-mcp-signals/go`).
- Primitivas de control que combinan prioridad, urgencia y tempo (por ejemplo, `urgency=9`, `tempo="presto"`).
- Retencion bloqueante de aprobacion humana (`fermata(..., hold_type="human")`) antes de mutaciones de estado de alto impacto.
- Circuit breaker y mecanismos de supresion de workers para entornos con backpressure.
- Compatibilidad declarada con marcos de orquestacion como LangGraph, CrewAI y AutoGen.
- Mapeo documentado a controles OWASP Agentic Top 10 y a requisitos del Reglamento europeo de IA.

## Casos de uso

- Gobernanza de agentes con herramientas de alto impacto: insertar una senal FERMATA antes de cualquier operacion que modifique estado critico (por ejemplo, pagos o escrituras en bases de datos) para exigir aprobacion humana bloqueante, con trazabilidad del senal y del revisor.
- Orquestacion determinista de pipelines multiagente: usar CUE con prioridad y cotas de latencia para despachar tareas a workers concretos, y ATTACCA para transiciones de etapa sin paradas muertas.
- Control de costes y deriva en enjambres: emitir CAESURA cuando el gasto o la desviacion semantica supere umbrales definidos, deteniendo de forma inmediata todos los workers activos.
- Reintentos acotados con verificacion: aplicar VAMP para ejecutar bucles limitados de validacion de AST, esquemas JSON o verificadores antes de permitir la mutacion de estado, evitando reintentos ilimitados.
- Gestion de backpressure en sistemas con cuotas: combinar TACET con colas de tareas para suspender explicitamente workers que han agotado cuota o no reciben trabajo.
- Sincronizacion de pools paralelos: emplear DOWNBEAT para garantizar checkpoints de estado coherentes entre varios workers antes de continuar un grafo de orquestacion en LangGraph o CrewAI.
- Integracion de agentes heterogeneos sobre MCP y A2A: las extensiones HCT-MCP y HCT-A2A permiten enviar las mismas senales entre clientes y servidores MCP o entre agentes que hablan A2A, manteniendo una semantica comun.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica cifra de rendimiento mencionada es el dato del articulo "Architectural Convergence (2026)", que atribuye al modelo de microarquitectura de hardware descrito un speedup de 2,6x y un 100 % de coherencia de estado. No se aportan mediciones de latencia, throughput ni evaluaciones formales de las senales HCT en entornos de produccion en la informacion disponible.

## Requisitos de hardware

- No aplica GPU ni VRAM: el repositorio contiene especificaciones y librerias, no pesos de modelo.
- Ejecucion en cualquier entorno con Python, Node.js, Rust o Go instalado para usar las implementaciones de referencia.
- Coste de computo bajo (emision y recepcion de senales y control de flujo), sin necesidad de aceleradores.
- Integrable en despliegues que ya ejecuten orquestadores (LangGraph, CrewAI, AutoGen) y servidores MCP o A2A, incluido vLLM o llama.cpp si esos orquestadores consumen modelos locales.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible: no se han identificado en la informacion proporcionada otros proyectos comparables de especificacion de senales de coordinacion para multiagente. Si se compara con alternativas habituales de protocolo u orquestacion, se observa lo siguiente:

| Proyecto | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| stefanwiest/hct-spec | Especificacion y librerias de senales HCT | MIT | Hugging Face, GitHub, PyPI, npm, crates.io, pkg.go.dev | Enfoque en gobernanza y control deterministico |
| Model Context Protocol (MCP) | Protocolo de transporte y contexto | no disponible en la informacion | no disponible | HCT-MCP extiende MCP con senales |
| Agent-to-Agent (A2A), Google | Protocolo de comunicacion entre agentes | no disponible en la informacion | no disponible | HCT-A2A extiende A2A con senales |
| LangGraph / CrewAI / AutoGen | Frameworks de orquestacion | no disponible en la informacion | no disponible | HCT se declara compatible con ellos |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni razonamiento; solo define semantica de coordinacion y aporta librerias.
- Sin datos publicados de evaluacion, pruebas de carga ni benchmarks: el rendimiento real de las senales en produccion no esta cuantificado.
- El repositorio tiene 0 descargas y 0 likes, por lo que el ecosistema y la validacion externa son minimos.
- La documentacion y la especificacion estan solo en ingles; no hay version documentada en castellano.
- No hay indicacion de compatibilidad con versiones concretas de MCP, A2A, LangGraph, CrewAI o AutoGen; la compatibilidad declarada es generica.
- El mapeo a articulos del Reglamento europeo de IA y al OWASP Agentic Top 10 es una propuesta del autor, no una certificacion regulatoria.
- Los articulos academicos y el material de investigacion citados no han sido revisados por pares segun la informacion disponible.
- Aunque la licencia MIT permite uso comercial, la adopcion en produccion dependera de asegurar el comportamiento determinista de las senales, al no existir pruebas externas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stefanwiest/hct-spec
- libreria Python: https://pypi.org/project/hct-mcp-signals/
- libreria TypeScript: https://www.npmjs.com/package/@hct-mcp/signals
- libreria Rust: https://crates.io/crates/hct-mcp-signals
- HCT-MCP Signals (GitHub): https://github.com/stefanwiest/hct-mcp-signals
- HCT-A2A (GitHub): https://github.com/stefanwiest/hct-a2a
- hct-patterns (GitHub): https://github.com/stefanwiest/hct-patterns
- Harmonic Coordination Theory (2025): https://www.stefanwiest.de/research/papers/harmonic-coordination-theory/
- Architectural Convergence (2026): https://www.stefanwiest.de/research/papers/architectural-convergence/
- The 97% Problem: https://www.stefanwiest.de/writing/essays/97-percent-problem/
- The Genesis Framework: https://www.stefanwiest.de/research/papers/genesis-framework
- Advisory y auditorias: https://stefanwiest.de/advisory/
- Web del autor: https://stefanwiest.de
- GitHub del autor: https://github.com/stefanwiest
- GitHub alternativo: https://github.com/skew202
- LinkedIn: https://linkedin.com/in/stefanwiest
