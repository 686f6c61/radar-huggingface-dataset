# Snapkitty/perplexity-macro-vm

## Resumen

Perplexity Macro VM es un proyecto de investigación publicado en Hugging Face bajo el identificador `Snapkitty/perplexity-macro-vm`. No se trata de un modelo de lenguaje en el sentido habitual, sino de una máquina virtual determinista de 16 bits (65.536 palabras de memoria) diseñada para ejecutar lógica de planificación, búsqueda, verificación de evidencias, crítica y síntesis al estilo de un agente de investigación. El autor es Snapkitty (Ahmad Ali Parr y Jessica Westerhoff, vinculados a BEL ESPRIT D ACCORD TRUST HOLDINGS INC.), y el código fuente se aloja en el repositorio de GitHub `SNAPKITTYWEST/perplexity-macro-vm`.

La propuesta central es separar el control de flujo (propiedad de la VM) de las operaciones costosas o sensibles (búsqueda web, ejecución de código, llamadas a modelos), que se delegan al host a través de capacidades tipadas y tokens de confirmación de un solo uso. La VM compila programas declarativos en un lenguaje propio (`.pqm`) a una ROM con opcodes fijos, y emite una traza por cada instrucción retirada, lo que permite auditar y reproducir el comportamiento del agente. La integración con modelos se realiza vía Ollama, OpenAI u OpenRouter, y con herramientas mediante Pyodide, DuckDuckGo y un terminal simulado.

Es relevante ahora porque aborda un problema candente en agentes autónomos: la falta de determinismo y trazabilidad en la orquestación de llamadas a modelos y herramientas. Al fijar el ciclo fetch/decode/execute/commit y hashear la transcripción, el proyecto apunta a reproducibilidad y a límites de seguridad explícitos. No obstante, la información pública disponible es escasa y no incluye parámetros de modelo, contexto ni benchmarks de un LLM subyacente, ya que el artefacto publicado es la VM y su consola, no unos pesos de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Máquina virtual determinista de 16 bits con compilador de lenguaje macro (.pqm); orquestador de agentes, no un transformer |
| Parametros totales | no disponible (no es un modelo de lenguaje con pesos publicados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del proveedor de modelo externo: Ollama, OpenAI u OpenRouter) |
| Tipos de cuantizacion | no disponible (no aplica a la VM; la cuantización dependería del modelo externo elegido) |
| Idiomas soportados | no disponible |
| Licencia | agpl-3.0 (con aviso adicional de "Sovereign Source License v1.0" en la model card) |
| Formato de pesos | no disponible (se distribuye código Elixir y artefactos .pqr, .pqmap y manifest.json compilados) |

## Arquitectura y entrenamiento

La arquitectura es un intérprete de máquina virtual escrito en Elixir sobre OTP (GenServer), con un frontend Phoenix LiveView que transmite por PubSub cada instrucción retirada a un búfer circular de 50.000 trazas. El contrato de la VM define palabra de 16 bits, ROM en `$0000-$1FFF`, RAM en `$2000-$DFFF`, MMIO en `$E000-$E0FF` y pila descendente respaldada en RAM, con registros A, B, C, D, PC, SP (`0xDFFF`), BP y FLAGS. Cada opcode tiene un coste fijo en ciclos y existe un mecanismo de `fuel` (presupuesto inicial de 128) que provoca una trampa al agotarse, lo que acota la ejecución.

El conjunto de instrucciones incluye operaciones aritméticas y de control clásicas (LDI, LD, ST, ADD, XOR, CMP, JMP, JZ, CALL, RET, DEC, HALT) y un bloque específico de agente: RQ (solicitud de capacidad), POLL, READ, VERIFY (validación de esquema/CRC), EVIDENCE (procedencia), COVERAGE (cobertura de afirmaciones citadas), DISAGREE (banderas de contradicción), HASH (hash de transcripción), FUEL, EMIT (checkpoint) y CONFIRM (autorización de un solo uso para capacidades sensibles). Las capacidades cubren búsqueda, fetch, navegador, código, modelo local, lectura/escritura de ficheros, calendario y correo, con confirmación obligatoria para las sensibles.

No hay información sobre entrenamiento, dataset, RLHF o DPO porque el artefacto no es un modelo entrenado. El compilador de `.pqm` sigue el pipeline lexer, parser, AST tipado, verificador de políticas, CFG, resolución de etiquetas, selección de opcodes y emisión de `.pqr`, `.pqmap` y `manifest.json`. La innovación destacable es el hashing de transcripción y la separación estricta entre control de flujo (VM) y efectos externos (host), lo que facilita auditoría y reproducibilidad.

## Capacidades

- Orquestación determinista de flujos de investigación: planificación, búsqueda, lectura, verificación, crítica y síntesis compilados a ROM.
- Tool calling mediante instrucciones RQ/POLL/READ y un protocolo de capacidades tipadas con tokens de confirmación.
- Integración con modelos locales o en la nube vía Ollama, OpenAI y OpenRouter.
- Ejecución de Python en el navegador mediante Pyodide, sin servidor.
- Búsqueda web en cliente mediante DuckDuckGo y búsqueda de servidor mediante Tavily.
- Automatización de navegador con Playwright y fetch genérico con lista de permitidos.
- Verificación de evidencias: COVERAGE mide cobertura de afirmaciones citadas y DISAGREE marca contradicciones.
- Trazabilidad completa: cada instrucción retirada se emite como traza y se puede hashear la transcripción.
- Presupuesto de ejecución acotado mediante fuel y breakpoints/watches para depuración.
- Consola de agente en vivo con detección de bloques de código (python, search, terminal) y realimentación de resultados al modelo.
- Capacidades multilingües: no disponible (dependen del modelo externo conectado).

## Casos de uso

- Auditoría de agentes de investigación: compilar un flujo `.pqm` con presupuesto de fuel y ejecutarlo en la VM para obtener una traza instrucción a instrucción y un hash de transcripción reproducible, útil en entornos donde se exige justificar cada paso.
- Investigación con verificación de fuentes: usar el programa `research_loop.pqm`, que exige un mínimo de fuentes (`min_sources=3`), calcula cobertura de citas y detecta contradicciones antes de sintetizar una respuesta citada.
- Ejecución segura de código generado por un modelo: delegar en la capacidad `04=code` con sandbox y confirmación, de modo que la VM mantenga el control de flujo y el host ejecute Python o JS aislado.
- Automatización de navegación web con límites: emplear la capacidad `03=browser` con Playwright y lista de permitidos para tareas de extracción, con confirmación explícita para acciones sensibles.
- Prototipado de asistentes con herramientas locales: conectar Ollama para inferencia local y usar Pyodide y DuckDuckGo en el navegador, sin infraestructura de servidor, para demos y pruebas de concepto.
- Integración con APIs externas normalizadas: usar `ResearchBroker` y sus adaptadores (Tavily, Wikipedia, WolframAlpha, diccionario, fetch) que devuelven mapas compatibles con TLV y `source_hash`, facilitando pipelines de evidencia.
- Docencia y experimentación con máquinas virtuales: el conjunto de 16 bits y el compilador `.pqm` sirven para ilustrar compiladores, CFG y políticas de capacidades en un contexto aplicado a agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica a la VM; depende del modelo externo conectado (Ollama local, OpenAI u OpenRouter). No se especifican requisitos de VRAM para el modelo subyacente.
- GPU recomendadas: no disponibles. Para el backend Elixir y Phoenix no se requiere GPU; para inferencia local con Ollama se necesitaría hardware acorde al modelo elegido, no indicado en la información.
- ¿Cabe en GPU de consumo? No disponible para el modelo; la consola del navegador (Pyodide, DuckDuckGo) funciona en cliente sin GPU dedicada.
- Opciones de despliegue: backend Elixir con `mix deps.get`, `mix test` e `iex -S mix` (Phoenix en `http://localhost:4000`); consola estática abriendo `docs/agent-console/index.html` o sirviéndola con `python -m http.server 8080`; integración con Ollama, LM Studio, OpenAI y OpenRouter.
- Latencia y throughput: no disponibles. Los ciclos por opcode son fijos (por ejemplo, RQ 4, VERIFY 6, HASH 8+, DISAGREE 5), pero no se publican medidas de rendimiento extremo a extremo.

## Comparativa con modelos similares

| Proyecto | Naturaleza | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Perplexity Macro VM | VM determinista de orquestación de agentes | no aplica | no disponible | agpl-3.0 | Hugging Face y GitHub |
| LangGraph (referencia) | Framework de grafos de agentes en Python | no aplica | depende del LLM | MIT | open source |
| AutoGen (referencia) | Framework multiagente | no aplica | depende del LLM | MIT | open source |
| Semantic Kernel (referencia) | SDK de orquestación con plugins | no aplica | depende del LLM | MIT | open source |

La comparación es aproximada porque no se dispone de datos de benchmarks ni de parámetros de un modelo propio. Frente a frameworks de agentes convencionales, la propuesta de Snapkitty se distingue por el determinismo a nivel de instrucción, el hashing de transcripción y un modelo de capacidades con confirmación de un solo uso; en cambio, carece de ecosistema, documentación madura y métricas publicadas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no hay pesos, parámetros, contexto ni benchmarks de un LLM; la calidad de las respuestas depende del proveedor externo conectado.
- Información pública muy escasa: cero descargas y cero likes en Hugging Face, sin pipeline declarado ni idiomas especificados.
- Advertencia de licencia ambigua: la model card menciona "Sovereign Source License v1.0" y "Patent Pending" además de la etiqueta agpl-3.0, lo que puede generar incertidumbre sobre el uso comercial y la redistribución. Conviene revisar los términos antes de producción.
- Riesgo de alucinación: la VM verifica esquemas, CRC y cobertura de citas, pero no garantiza la veracidad del contenido generado por el modelo externo.
- Dependencia de servicios de terceros: Tavily, WolframAlpha, DuckDuckGo, OpenAI y OpenRouter introducen latencia, costes y posibles cambios de API.
- Superficie de seguridad: las capacidades de escritura de ficheros, correo y calendario requieren confirmación, pero su implementación práctica y el aislamiento del host no están documentados en detalle.
- Madurez: proyecto de investigación con fecha de creación en 2026, sin evidencia de adopción, pruebas de carga ni mantenimiento a largo plazo.
- Idiomas: no se especifican; el soporte multilingüe queda supeditado al modelo externo.
- La consola de agente es principalmente cliente y simula algunas herramientas (terminal), lo que limita su uso directo en producción sin backend.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/perplexity-macro-vm
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/perplexity-macro-vm
- Consola de agente en vivo: https://snapkittywest.github.io/perplexity-macro-vm/
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
