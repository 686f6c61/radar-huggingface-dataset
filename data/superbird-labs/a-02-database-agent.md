# superbird-labs/a-02-database-agent

## Resumen

A-02 Database Agent es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por superbird labs dentro de su "Agent unit". Su proposito es responder preguntas en lenguaje natural sobre una base de datos relacional conduciendo un servidor MCP (Model Context Protocol) real: el modelo no recibe el esquema por adelantado, sino que debe descubrirlo invocando herramientas de lectura (`list_tables`, `describe_table`, `read_query`), escribir el SQL adecuado y formular la respuesta final.

El modelo se entrena mediante GRPO (Group Relative Policy Optimization) con un reward binario que premia unicamente la respuesta correcta, sin importar el fraseo, y penaliza las respuestas con listas de conjeturas. El resultado es un agente de 2B parametros que pasa del 48,4% al 81,5% de acierto en un conjunto de 184 preguntas retenidas sobre la base de datos de ejemplo Chinook, en solo 30 pasos de entrenamiento (55 minutos en una L40S).

Su relevancia radica en dos factores: demuestra que el RL con GRPO puede ensenar a un modelo pequeno a "comprometerse" con una respuesta en lugar de divagar, y todo el kit (configuraciones, entorno, reward y walkthrough) es abierto, de modo que puede replicarse o redirigirse a una base de datos propia. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 hybrid: 18 capas gated DeltaNet (memoria rapida) + 6 capas de atencion completa, ritmo 3:1, 24 capas, ancho 2048; adaptador LoRA r16 sobre el base |
| Parametros totales | 2B (modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa hasta 8 turnos de 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; cuantizacion del base segun Qwen3.5-2B) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura hibrida con 24 capas dispuestas en un ritmo 3:1: 18 capas gated DeltaNet, que actuan como memoria rapida en ejecucion, y 6 capas de atencion completa para la "mirada profunda" al contexto. El ancho oculto es de 2048. Sobre este base se aplica un adaptador LoRA de rango 16 entrenado con GRPO.

El entrenamiento consistio en 30 pasos de GRPO en una unica GPU L40S durante 55 minutos. La receta: LoRA r16, learning rate 5e-5 con decaimiento coseno hasta una decima parte, 16 preguntas por paso con 8 rollouts cada una, y hasta 8 turnos de 512 tokens por episodio. El dataset es Chinook (MIT) servido a traves de la referencia mcp-server-sqlite con herramientas de solo lectura. El reward otorga 1 por la respuesta correcta en cualquier fraseo (numeros al centimo, nombres como palabra completa) y 0 en caso contrario; una respuesta que lista conjeturas no recibe nada, de modo que el hedging no compensa. El conjunto de evaluacion son 184 preguntas retenidas (20% de albums, artistas y clientes no vistos en entrenamiento).

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a la resolucion de preguntas sobre bases de datos.
- Tool calling / function calling mediante el protocolo MCP: invoca `list_tables`, `describe_table` y `read_query`.
- Descubrimiento dinamico de esquema: no necesita el esquema por adelantado, lo obtiene a traves de las herramientas.
- Escritura de SQL de lectura (consultas SELECT) a partir de lenguaje natural.
- Razonamiento agente con bucle de herramientas gestionado externamente (hasta 8 turnos de 512 tokens en entrenamiento).
- Capacidad multilingue: solo ingles (en).
- No soporta vision ni audio.
- Modo thinking desactivado en el uso recomendado (`enable_thinking=False`).

## Casos de uso

- Consultas en lenguaje natural sobre bases de datos propias: apuntar el modelo a un servidor MCP sobre SQLite, PostgreSQL o una API interna y reentrenar con preguntas propias; el kit esta disenado exactamente para ese intercambio.
- Asistente de analitica auditable: cada respuesta proviene de llamadas a herramientas registrables y reproducibles, no de memoria del modelo, lo que permite auditar y repetir el razonamiento.
- Plantilla para RL de agentes: ejemplo limpio de como GRPO ensena a un modelo pequeno a dejar de explorar y comprometerse con una respuesta, util como referencia para experimentos propios.
- Automatizacion de informes sobre datos de negocio: preguntas como duraciones, totales o listados de entidades resueltas mediante SQL generado y ejecutado en tiempo real.
- Integracion en pipelines de CI/CD o backends de agentes: el adaptador se carga con PEFT sobre el base y puede servirse con `surogate serve Qwen/Qwen3.5-2B --enable-auto-tool-choice` con el adaptador cargado en tiempo de ejecucion.
- Despliegue en dispositivo (on-device): al ser un modelo de 2B con adaptador LoRA, es viable en entornos con recursos limitados frente a alternativas de mayor tamano.
- Prototipado rapido de agentes de bases de datos: el entrenamiento completo cabe en una sola GPU L40S en menos de una hora, lo que permite iterar sobre el reward y el conjunto de preguntas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Modelo / checkpoint | Respuesta correcta (184 retenidas) | Sin respuesta |
|---|---|---|
| Base Qwen3.5-2B | 48,4% | 0,0% |
| step 10 | 69,0% | 0,0% |
| step 20 | 78,8% | 1,1% |
| step 30 (A-02) | 81,5% | 0,5% |
| step 40 | 77,7% | 4,9% |

Comprobacion externa (servido por su cuenta, fuera del entrenamiento, mismas 184 preguntas): base 52,7% → adaptador 89,1%; 67 respuestas corregidas y 0 rotas; 4,7 llamadas a herramientas por pregunta frente a 5,8; 14 preguntas agotaron turnos frente a 68. Decodificacion greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un modelo de 2B en bfloat16 requiere del orden de 4-5 GB para los pesos, mas el adaptador LoRA (muy pequeno).
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA L40S; para inferencia basta con GPUs consumer de gama media-alta.
- Cabe en GPU consumer: si, al tratarse de un modelo de 2B; el adaptador anade una sobrecarga minima.
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el base), `surogate serve` con `--enable-auto-tool-choice`, y en general cualquier stack compatible con modelos PEFT (vLLM, TGI, llama.cpp/Ollama si se fusiona el adaptador y se convierte).
- Latencia y throughput: no disponibles; el autor reporta 4,7 llamadas a herramientas por pregunta en la comprobacion externa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| A-02 Database Agent | 2B (LoRA sobre Qwen3.5-2B) | no disponible | 81,5% (held-out propio, 184 preguntas) | apache-2.0 | Hugging Face |
| A-01 Function Caller (superbird-labs) | no disponible | no disponible | 74,2% → 85,3% (tarea propia) | no disponible | Hugging Face |
| L-01 Document Extractor (superbird-labs) | no disponible | no disponible | 67,6% → 87,8% (tarea propia) | no disponible | Hugging Face |
| Qwen3.5-2B (base) | 2B | no disponible | 48,4% en la misma tarea | segun Qwen3.5-2B | Hugging Face |

Las cifras de rendimiento no son directamente comparables entre tareas distintas; se incluyen como referencia del ecosistema de la misma familia. No se dispone de comparativas con agentes de bases de datos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre una unica base de datos (Chinook) y 15 tipos de pregunta; una base nueva requiere nuevas preguntas y reentrenamiento.
- Los nombres deben coincidir exactamente con los almacenados; una grafia distinta se considera incorrecta.
- Resultados de una sola ejecucion y una sola semilla; el autor advierte de una variabilidad de unos pocos puntos.
- Riesgo de alucinacion: aunque el diseno fuerza el uso de herramientas, el modelo podria formular respuestas sin respaldo si el bucle de herramientas se gestiona mal.
- Idioma limitado al ingles; no se declara soporte multilingue.
- El reward penaliza el hedging, lo que puede hacer que el modelo se comprometa con una respuesta incorrecta en lugar de admitir incertidumbre (0,5% de respuestas sin contestar en el checkpoint publicado).
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-2B para produccion.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- El adaptador requiere cargar el modelo base por separado; no es un modelo autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/superbird-labs/a-02-database-agent
- Publicacion alternativa: https://huggingface.co/cetusian/octorig-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Protocolo MCP: https://modelcontextprotocol.io
- Dataset Chinook: https://github.com/lerocha/chinook-database
- mcp-server-sqlite: https://pypi.org/project/mcp-server-sqlite/
- Motor surogate: https://github.com/invergent-ai/surogate
- Documentacion del kit MCP: https://docs.surogate.ai/engine/examples/kits/mcp/
- Unidades relacionadas: https://huggingface.co/superbird-labs/l-01-document-extractor, https://huggingface.co/superbird-labs/l-02-policy-guard, https://huggingface.co/superbird-labs/l-42-galaxy-guide, https://huggingface.co/superbird-labs/a-01-function-caller
