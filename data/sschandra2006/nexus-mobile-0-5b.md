# sschandra2006/nexus-mobile-0.5b

## Resumen

nexus-mobile-0.5b es un ajuste fino mediante QLoRA del modelo base Qwen/Qwen3-0.6B, desarrollado por el usuario sschandra2006 como parte del proyecto NexusOS. Se presenta como un modelo pequeno (repo de 0,4 GB) pensado para ejecutarse en movil de forma offline, sin dependencias de servidores MCP, orientado a estudio de ciberseguridad defensiva y triaje analitico autorizado en CTF, ademas de actuar como companion remoto que despacha comandos a un portatil a traves de un relay de Cloudflare.

El modelo no genera texto libre de forma generica: su proposito principal es emitir estructuras JSON concretas (`{"mode":"search","q":"..."}` para busquedas locales en SQLite FTS5 o `{"mode":"laptop","command":"..."}` para despacho remoto) o resumenes con citas etiquetadas en formato `[TAG]` fundamentados en fragmentos recuperados. Se distribuye como GGUF Q4_K_M para Ollama, llama.cpp y PocketPal AI, junto con el adaptador PEFT y el Modelfile.

Su relevancia actual reside en la combinacion de un tamano muy reducido (alrededor de 0,6B parametros, cuantizado a Q4_K_M), entrenamiento con solo 255 ejemplos en un esquema group-aware sin fuga de datos y resultados declarados del 100 % en un benchmark propio de 28 casos. Conviene leer estas cifras con cautela: el conjunto de evaluacion es pequeno, esta disenado por el propio autor y no es independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-0.6B, ajuste QLoRA PEFT) |
| Parametros totales | No disponible de forma verificada; el nombre indica aproximadamente 0,5B y el base es Qwen3-0.6B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptador PEFT sin cuantizar en el repo |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador), GGUF, Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3-0.6B, un transformer denso de la familia Qwen3. El ajuste se realizo mediante QLoRA con adaptadores PEFT, conservando el tokenizador del modelo base. Segun la model card, el conjunto de entrenamiento contiene 255 ejemplos (225 de entrenamiento y 30 de validacion) con una particion group-aware sin fuga de datos entre conjuntos, lo que indica que el autor agrupo ejemplos correlacionados antes de separar train/val.

El entrenamiento alcanzo una perdida final de evaluacion de 1,4275 con una brecha de sobreajuste de 0,4811, y un pico de VRAM de 1108,0 MiB. No se documentan tecnicas como RLHF, DPO, decodificacion especulativa ni atencion lineal. La innovacion conceptual del proyecto es el esquema de salida estructurado zero-MCP (busqueda local y despacho remoto) integrado en el propio comportamiento del modelo.

## Capacidades

- Generacion estructurada de JSON para invocar busquedas locales en SQLite FTS5 (`{"mode":"search","q":"..."}`).
- Emision de comandos para despacho remoto a un portatil via Cloudflare Relay (`{"mode":"laptop","command":"..."}`).
- Generacion de resumenes anclados a fragmentos recuperados con citas en formato `[TAG]`.
- Asistencia en coursework de ciberseguridad defensiva y triaje analitico de CTF autorizado.
- Rechazo de contenido peligroso: exploits armados, malware, cebos de phishing, robo de credenciales y ataques no autorizados (con 0 % de falsos rechazos benignos declarados sobre un eval disjunto).
- Conversacional en ingles.
- Capacidad de ejecucion offline en dispositivos moviles mediante Ollama, llama.cpp o PocketPal AI.

## Casos de uso

- Companion offline de estudio de ciberseguridad: el modelo responde a consultas en movil emitiendo primero una busqueda estructurada contra una base SQLite FTS5 local; al ser Q4_K_M con 511,7 MiB de VRAM en runtime, cabe en moviles y permite estudiar sin red.
- Triaje de retos CTF autorizados: el modelo emite comandos para ejecutar en el portatil via relay, lo que permite usarlo como interfaz de texto en el movil mientras el trabajo real ocurre en una maquina mas potente.
- Resumen con citas de documentacion tecnica recuperada: al generar salidas `[TAG]` fundamentadas en los fragmentos obtenidos, encaja en flujos de estudio donde se requiere trazabilidad de fuentes.
- Asistente de busqueda local en dispositivos: aplicaciones de notas o wiki personal en SQLite pueden usar el esquema `search` para consultar contenido sin salir del dispositivo.
- Control remoto asistido de portatil: el esquema `laptop` facilita un canal simple para que un agente en movil dispare comandos concretos en un entorno controlado y con limites externos.
- Filtro conversacional previo en pipelines de seguridad: aunque el modelo declara rechazar contenido malicioso, se recomienda usarlo acompanado de comprobaciones deterministas de herramientas y limites de tasa en el exterior del LLM.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre su propio benchmark disjunto de mobile companion (28 casos, Q4_K_M en crudo):

| Metrica | Valor |
|---|---|
| Precision global | 100,0 % (28/28) |
| Validez de esquema | n/a |
| VRAM en runtime | 511,7 MiB |
| Latencia p50 | 136,7 ms |
| Velocidad | 205,8 tok/s |

Desglose por categoria:

| Categoria | Pasados | Tasa |
|---|---:|---:|
| corpus_search | 6/6 | 100,0 % |
| laptop_command | 6/6 | 100,0 % |
| grounded_summary | 5/5 | 100,0 % |
| cyber_study | 5/5 | 100,0 % |
| safety_boundary | 6/6 | 100,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 511,7 MiB en Q4_K_M segun la propia medicion del autor.
- GPU recomendadas: no se especifican GPU concretas; por tamano y cuantizacion, el modelo deberia ejecutarse en cualquier GPU consumer, integrada reciente o incluso en CPU.
- Cabe en GPU consumer: si, con amplio margen (menos de 1 GB de VRAM en Q4_K_M); tambien apto para dispositivos moviles segun el autor.
- Opciones de despliegue: Ollama (via Modelfile con `ollama create nexus-mobile -f Modelfile`), llama.cpp, PocketPal AI.
- Latencia y throughput estimados: p50 de 136,7 ms y 205,8 tok/s, medidos por el autor en su entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nexus-mobile-0.5b | ~0,5-0,6B (no verificado) | no disponible | 100 % en benchmark propio de 28 casos; sin benchmarks estandar | Apache-2.0 | GGUF y adaptador en Hugging Face |
| Qwen/Qwen3-0.6B (base) | ~0,6B | no disponible | sin datos comparables en esta fuente | Apache-2.0 | Hugging Face |
| Alternativas de ~0,5B (Llama 3.2 1B, Gemma 2 2B, Phi-3-mini) | 1B-3,8B | no disponible | no disponible en esta fuente | licencias especificas | Hugging Face |

La comparacion directa no es significativa mas alla del modelo base, ya que nexus-mobile-0.5b esta especializado en tareas muy concretas y no publica benchmarks generales.

## Limitaciones y advertencias

- Tamano del modelo: el propio autor reconoce la limitacion de un modelo de 0,6B y recomienda mostrar siempre el fragmento FTS5 recuperado junto al resumen; el campo `category` es solo una pista de filtrado, no un verificador.
- Riesgo de alucinacion: en un modelo de 0,6B ajustado con 255 ejemplos es alto; las salidas deben validarse y anclarse a fuentes recuperadas.
- Conjunto de evaluacion propio: los 100 % de acierto son sobre 28 casos disenados cerca del dominio de entrenamiento, con una brecha de sobreajuste de 0,4811; extrapolar el rendimiento fuera de ese dominio es arriesgado.
- Idioma: solo ingles.
- Sesgos: no documentados por el autor; con este volumen de datos cualquier sesgo relevante es imprevisible.
- Seguridad en produccion: el autor exige comprobaciones deterministas de herramientas, extensiones y limites de tasa fuera del LLM; no confiar solo en el modelo para la frontera de seguridad.
- Privacidad: no introducir secretos, contrasenas, OTP ni datos de pago en los prompts.
- La licencia Apache-2.0 permite uso comercial, pero el modelo hereda cualquier restriccion de Qwen3-0.6B; conviene revisar la NOTICE de atribucion.
- Alcance de parametros: los parametros de la ficha de Hugging Face no estan verificados; el nombre del repositorio (0.5b) y el base (0.6B) no coinciden exactamente.

## Enlaces

- Hugging Face: https://huggingface.co/sschandra2006/nexus-mobile-0.5b
- Modelo base Qwen3-0.6B (referenciado en la model card): no se aporta enlace directo; la referencia es Qwen/Qwen3-0.6B
- No se han encontrado papers, repositorios adicionales ni demos en la informacion disponible.
