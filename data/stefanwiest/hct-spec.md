# stefanwiest/hct-spec

## Resumen

`stefanwiest/hct-spec` no es un modelo de lenguaje con pesos entrenados, sino una especificación de protocolo y un conjunto de librerías de coordinación para sistemas multiagente. Lo publica Stefan Wiest, arquitecto de sistemas de IA y gobernanza, bajo el paraguas de la Harmonic Coordination Theory (HCT), y define la semántica de coordinación en tiempo de ejecución que se sitúa por encima de capas de transporte (MCP, A2A) y de orquestación (LangGraph, CrewAI, AutoGen).

El problema que aborda es la coordinación determinista entre agentes LLM: define siete señales (CUE, FERMATA, ATTACCA, VAMP, CAESURA, TACET y DOWNBEAT) que mapean a controles de ingeniería y gobernanza concretos, como aprobaciones humanas bloqueantes (FERMATA), reintentos acotados por verificador (VAMP), interruptores de emergencia (CAESURA) o barreras de sincronización entre pools de workers (DOWNBEAT). Cada señal se asocia explícitamente a controles de riesgo del EU AI Act y del OWASP Agentic Top 10.

Su relevancia actual es de tipo normativo y de integración: no compite en capacidad de razonamiento con modelos fundacionales, sino que propone un contrato de coordinación portable entre lenguajes (Python, TypeScript, Rust y Go) para despliegues de agentes en producción con requisitos de auditoría y cumplimiento. Al ser una especificación con licencia MIT y librería `hct-spec`, se integra como dependencia en stacks de agentes existentes, no como un modelo a servir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: especificación de protocolo de coordinación multiagente (no es un modelo neuronal con pesos) |
| Parametros totales | No disponible (no procede) |
| Parametros activos | No disponible (no procede) |
| Longitud de contexto | No disponible (no procede) |
| Tipos de cuantizacion | No disponible (no procede) |
| Idiomas soportados | No disponible (la documentación y los ejemplos están en inglés) |
| Licencia | MIT |
| Formato de pesos | No aplica; se distribuye como paquetes: PyPI (`hct-mcp-signals`), npm (`@hct-mcp/signals`), crates.io (`hct-mcp-signals`) y módulo Go (`github.com/stefanwiest/hct-mcp-signals/go`) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento: el artefacto es una especificación formal más implementaciones de referencia de las señales de coordinación. El diseño se organiza en capas: transporte (MCP y A2A), orquestación (LangGraph, CrewAI, AutoGen) y, por encima, la semántica HCT, que aporta determinismo a la despacho de tareas, las pausas de aprobación humana, los reintentos acotados, el corte de emergencia y la sincronización de barreras.

Las siete señales definidas y su correspondencia con controles de gobernanza son: CUE (despacho determinista de tareas con prioridad y límites de latencia), FERMATA (retención bloqueante para aprobación humana, alineada con el artículo 14 del EU AI Act y OWASP ASI02), ATTACCA (traspaso inmediato entre etapas sin bloqueo), VAMP (bucle de reintento acotado con AST, esquema o verificador antes de mutar estado), CAESURA (interruptor de emergencia ante deriva o anomalías de gasto, OWASP ASI04/ASI08), TACET (supresión explícita de workers bajo backpressure) y DOWNBEAT (checkpoint de estado unificado entre pools paralelos).

Como material asociado, el autor publica los papers "Harmonic Coordination Theory (2025)", que describe una pila de coordinación de seis capas y su semántica formal, y "Architectural Convergence (2026)", que afirma un isomorfismo con microarquitectura de hardware con un 2,6x de aceleración y coherencia de estado del 100 %. Estos datos son afirmaciones del autor y no se han verificado de forma independiente en la información disponible.

## Capacidades

- Definición de siete señales de coordinación con semántica determinista: CUE, FERMATA, ATTACCA, VAMP, CAESURA, TACET y DOWNBEAT.
- Extensión de señales para el Model Context Protocol (MCP) mediante el paquete `hct-mcp-signals`.
- Extensión de señales para el protocolo Agent-to-Agent (A2A) de Google mediante el repositorio `hct-a2a`.
- Implementaciones en Python, TypeScript, Rust y Go con API equivalente (`cue`, `fermata` y tipos asociados como `Urgency`, `Tempo` y `HoldType`).
- Mapeo explícito de cada señal a controles de gobernanza y riesgo: EU AI Act Art. 14 y OWASP Agentic Top 10 (ASI02, ASI04, ASI08).
- Soporte para aprobaciones humanas bloqueantes (`hold_type="human"`), reintentos acotados por verificador y barreras de sincronización.
- Compatibilidad declarada con capas de orquestación como LangGraph, CrewAI y AutoGen.
- No incluye generación de texto, razonamiento, visión, audio ni tool calling propio: esas capacidades dependen de los modelos LLM sobre los que se aplique la especificación.

## Casos de uso

- Orquestación de agentes en producción con puntos de control humano: usar FERMATA para bloquear la ejecución de herramientas de alto impacto hasta que un operador apruebe, cumpliendo con el requisito de supervisión humana del EU AI Act Art. 14 en flujos de decisión automatizada.
- Pipelines multiagente con reintentos controlados: aplicar VAMP para limitar los bucles de reintento a un número acotado de iteraciones con validación por AST, esquema o verificador antes de permitir mutaciones de estado, evitando bucles infinitos y gasto descontrolado.
- Interruptores de emergencia ante deriva de agentes: emitir CAESURA cuando se detecten anomalías de gasto o desviaciones de comportamiento en un enjambre de agentes, deteniendo de forma inmediata la ejecución (control OWASP ASI04/ASI08).
- Coordinación de pools de workers paralelos: usar DOWNBEAT para crear checkpoints de estado unificados entre workers paralelos, garantizando coherencia antes de continuar con la siguiente fase del pipeline.
- Gestión de backpressure y cuotas: emplear TACET para suprimir explícitamente workers cuando el sistema esté bajo presión de recursos o se haya alcanzado una cuota, evitando saturación y costes innecesarios.
- Integración de agentes heterogéneos vía MCP y A2A: desplegar la extensión de señales sobre servidores MCP y agentes A2A para que agentes de distintos proveedores compartan una semántica de coordinación común en flujos de trabajo empresariales.
- Auditoría y cumplimiento normativo: usar el mapeo de señales a controles de gobernanza como base documental para auditorías de sistemas de IA, registrando qué señales se emitieron y qué aprobaciones humanas se produjeron.
- Transiciones entre etapas sin latencia: aplicar ATTACCA para traspasos inmediatos entre etapas de un pipeline, reduciendo el tiempo de espera entre agentes en cadenas de procesamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona en el paper "Architectural Convergence (2026)" un isomorfismo con microarquitectura de hardware con 2,6x de aceleración y 100 % de coherencia de estado, pero no se proporcionan metodología ni datos reproducibles en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el artefacto es una librería de protocolo sin pesos, por lo que no requiere GPU para funcionar.
- GPU recomendadas: no aplica.
- Cabe en cualquier máquina: al ser paquetes de código (Python, TypeScript, Rust, Go), se ejecuta en CPU y en entornos de contenedor estándar.
- Opciones de despliegue: instalación vía `pip install hct-mcp-signals`, `npm install @hct-mcp/signals`, `cargo add hct-mcp-signals` o `go get github.com/stefanwiest/hct-mcp-signals/go`. Se integra en servidores MCP y en orquestadores como LangGraph, CrewAI o AutoGen.
- Latencia y throughput: no disponibles; dependen del orquestador y de los modelos LLM subyacentes, no de la especificación en sí.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada especificaciones o librerías comparables de coordinación multiagente con las que establecer una comparación cuantitativa. Como referencias conceptuales del ecosistema se pueden citar los propios protocolos sobre los que opera (MCP y A2A) y los orquestadores (LangGraph, CrewAI, AutoGen), pero no son alternativas equivalentes a HCT sino capas complementarias.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona ni ejecuta tareas cognitivas por sí mismo; su utilidad depende de los agentes LLM sobre los que se aplique.
- Madurez y adopción: el repositorio registra 0 descargas y 0 likes en Hugging Face, lo que indica una adopción muy limitada y ausencia de validación comunitaria.
- Afirmaciones no verificadas: los datos de rendimiento del paper "Architectural Convergence" (2,6x de aceleración, 100 % de coherencia) son afirmaciones del autor sin metodología reproducible en la información disponible.
- Dependencia de estándares externos: la especificación se apoya en MCP, A2A, LangGraph, CrewAI y AutoGen; cambios en esos protocolos o frameworks pueden afectar a la compatibilidad.
- Cobertura de idiomas no documentada: la documentación y los ejemplos están en inglés; no hay información sobre soporte multilingüe.
- Licencia MIT: permisiva para uso comercial, pero sin garantías ni soporte; conviene revisar el archivo LICENSE del repositorio y evaluar el riesgo de depender de un proyecto mantenido por un único autor.
- Cumplimiento normativo: el mapeo a EU AI Act y OWASP Agentic Top 10 es una propuesta del autor; no constituye una certificación ni garantiza el cumplimiento por sí mismo.
- Sin benchmarks ni pruebas de producción publicadas: no hay evidencia pública de comportamiento en cargas reales ni de latencia en escenarios de alta concurrencia.

## Enlaces

- Hugging Face: https://huggingface.co/stefanwiest/hct-spec
- Repositorio HCT-MCP Signals: https://github.com/stefanwiest/hct-mcp-signals
- Repositorio HCT-A2A: https://github.com/stefanwiest/hct-a2a
- Repositorio hct-patterns: https://github.com/stefanwiest/hct-patterns
- PyPI: https://pypi.org/project/hct-mcp-signals/
- npm: https://www.npmjs.com/package/@hct-mcp/signals
- crates.io: https://crates.io/crates/hct-mcp-signals
- Paper Harmonic Coordination Theory (2025): https://www.stefanwiest.de/research/papers/harmonic-coordination-theory/
- Paper Architectural Convergence (2026): https://www.stefanwiest.de/research/papers/architectural-convergence/
- Ensayo The 97% Problem: https://www.stefanwiest.de/writing/essays/97-percent-problem/
- The Genesis Framework: https://www.stefanwiest.de/research/papers/genesis-framework/
- Advisory y auditorías: https://stefanwiest.de/advisory/
- Web del autor: https://stefanwiest.de
- GitHub del autor: https://github.com/stefanwiest
- GitHub alternativo: https://github.com/skew202
- LinkedIn: https://linkedin.com/in/stefanwiest
- SeekingSota House: https://seekingsota.com
- Substack: https://seekingsota.substack.com
