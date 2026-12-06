# WithinUsAI/GOD.Agent.147m

## Resumen

GOD.Agent.147m es un modelo de lenguaje denso de tipo decoder-only con 147 millones de parametros, desarrollado por WithinUsAI (diseno original de Guy E. DuGan II). Se construye sobre la arquitectura Granite de IBM y reutiliza el tokenizador, los identificadores de tokens especiales y el vocabulario de `ibm-granite/granite-4.2-30b`, lo que facilita la compatibilidad con el ecosistema Granite. Su proposito no es el conocimiento generalista, sino actuar como un agente autonomo que sigue un protocolo estricto de razonamiento y llamada a herramientas.

El modelo emite exactamente un bloque por turno con el formato `THOUGHT` + `ACTION` (con argumentos JSON) o `FINAL` cuando se alcanza el objetivo, y el entorno responde con `OBSERVATION`. Incorpora cuatro modos de intensidad de pensamiento (LOW, MED, HYPER y GOD) que ajustan temperatura, top_p y longitud de generacion, asi como el comportamiento de memoria episodica y verificacion.

Es relevante como referencia ligera y reproducible para investigar bucles de tool calling y razonamiento multi-paso en un tamano que cabe en hardware muy modesto. Los pesos se inicializan desde cero (semilla limpia) y estan pensados para preentrenamiento continuado y ajuste fino de comportamiento agente; por si solo, sin ese ajuste, el modelo no ofrece conocimiento de dominio abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, base Granite (SiLU/SwiGLU, RMSNorm, GQA, embeddings atados, RoPE theta 1.000.000) |
| Parametros totales | 146.819.200 (~147 M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (repo solo con safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | WithInUsAI Non-Commercial Research License (tokenizador bajo Apache 2.0) |
| Formato de pesos | safetensors (libreria transformers) |

Otras especificaciones de arquitectura: hidden size 640, 14 capas, 10 cabezas de atencion, 2 cabezas KV (GQA), intermediate size 2560, vocabulario de 100.352 tokens (Granite). Tamano del repositorio: 0,6 GB.

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only denso con los componentes tipicos de la familia Granite: activacion SiLU con SwiGLU, normalizacion RMSNorm, atencion con grouped-query attention (10 cabezas de consulta y 2 de clave/valor) y embeddings de entrada/salida atados. El vocabulario y los tokens especiales coinciden con `ibm-granite/granite-4.2-30b`, lo que permite reutilizar herramientas y plantillas del ecosistema Granite.

Los pesos se inicializan de forma aleatoria con semilla limpia, es decir, no hay un preentrenamiento masivo documentado en la informacion disponible. El modelo esta disenado para recibir preentrenamiento continuado y ajuste fino sobre trazas de uso de herramientas (bucles THOUGHT/ACTION/OBSERVATION). La model card no detalla numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron RLHF o DPO; esos datos figuran como no disponibles. La innovacion principal es el protocolo de agente con cuatro modos de esfuerzo y un entorno de ejecucion de herramientas con validacion de argumentos y timeouts.

## Capacidades

- Generacion de texto en ingles con formato conversacional y tokens especiales de sistema, usuario y asistente.
- Razonamiento multi-paso mediante bloques THOUGHT encadenados con observaciones del entorno.
- Llamada a herramientas (tool calling) con argumentos en JSON estricto dentro del bloque ACTION.
- Conjunto de herramientas por defecto: `read_lines`, `search_lines`, `calc_expr`, `store_fact`, `delegate_subtask` y `finish`.
- Cuatro modos de pensamiento (LOW, MED, HYPER, GOD) que ajustan temperatura, top_p, max_new_tokens y comportamiento de memoria/verificacion.
- Memoria episodica: recuperacion de recuerdos rankeados en el bloque de sistema y escritura de resultados en los modos MED y superiores.
- Calculo aritmetico delegado a la herramienta `calc_expr` (no se documenta capacidad matematica nativa).
- Sin capacidades de vision, audio ni otros modalidades documentadas.
- Multilingue limitado: solo ingles declarado.

## Casos de uso

- Investigacion de agentes con tool calling: el modelo sirve como banco de pruebas de bajo coste para estudiar bucles THOUGHT/ACTION/OBSERVATION y protocolos de un bloque por turno en un entorno controlado.
- Automatizacion de tareas sobre ficheros de texto: usando `read_lines` y `search_lines`, puede localizar y extraer lineas concretas de documentos estructurados dentro de su contexto de 8192 tokens.
- Calculo verificable en pipelines: la herramienta `calc_expr` permite delegar operaciones aritmeticas y validar resultados sin depender de la capacidad de calculo del propio modelo.
- Orquestacion de subtareas: `delegate_subtask` permite dividir un objetivo en pasos y encadenar observaciones, util para prototipos de agentes jerarquicos.
- Memoria de sesion en asistentes: el almacenamiento de hechos con `store_fact` y la recuperacion episodica en modo MED o superior permiten mantener contexto entre turnos en tareas acotadas.
- Evaluacion de plantillas y prompts de agentes: al compartir tokenizador con Granite, sirve para validar plantillas y formatos antes de escalar a modelos mayores de la misma familia.
- Educacion y demostraciones: su tamano (147 M) y su licencia de investigacion lo hacen adecuado para ensenar arquitecturas de agentes y protocolos de herramientas en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 0,6 GB de pesos; en bf16/fp16, aproximadamente 0,3 GB. Con overhead de activaciones y cache KV para 8192 tokens, el consumo real sera algo superior pero sigue siendo muy bajo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior ofrece margen amplio. En entornos de servidor, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, incluidas GPU con 4-8 GB de VRAM, e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: transformers (pipeline documentado), y por compatibilidad de arquitectura con Granite podria adaptarse a llama.cpp u Ollama si se generan pesos GGUF, aunque no se documentan en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera baja latencia en GPU consumer, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GOD.Agent.147m | ~147 M | 8192 | Agente con tool calling y modos de pensamiento | WithInUsAI Non-Commercial Research | Hugging Face (transformers, safetensors) |
| IBM Granite (familia, p. ej. 4.2-30b) | ~30 B (referencia de tokenizador) | no disponible en esta ficha | LLM generalista | Apache 2.0 | Hugging Face |
| Modelos pequenos tipo SmolLM/TinyLlama | 135 M - 1,1 B | variable | LLM generalista | variable (Apache 2.0 en varios) | Hugging Face |

La comparacion con alternativas de la misma categoria es limitada porque la informacion proporcionada solo detalla el tokenizador de Granite y no incluye datos de rendimiento de terceros. No se dispone de benchmarks que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo de 147 M inicializado desde cero: conocimiento de dominio abierto muy debil; su utilidad depende del ajuste fino posterior sobre trazas de agente.
- Riesgo alto de alucinacion en preguntas factuales y en razonamiento no soportado por herramientas.
- Solo ingles declarado; no se garantiza comportamiento en castellano ni en otros idiomas.
- Contexto limitado a 8192 tokens; tareas con documentos largos requieren troceado.
- Licencia no comercial: prohibida la venta, el rebranding y la reclamacion de autoria; las versiones modificadas deben etiquetarse con WithInUsAI y enlazar al modelo original.
- El protocolo exige exactamente un bloque por turno; desviaciones del formato pueden romper el bucle del agente.
- Las herramientas deben ejecutarse siempre tras las compuertas de verificacion inmutables recomendadas por el autor; no se debe confiar en el modelo para acciones sin sandbox.
- La fecha de creacion y actualizacion del repositorio (diciembre de 2026) y el reducido numero de descargas indican un modelo muy reciente y sin validacion comunitaria.
- No se documentan cuantizaciones oficiales ni pesos GGUF, lo que limita opciones de despliegue fuera de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WithinUsAI/GOD.Agent.147m
- Tokenizador de referencia (IBM Granite): https://huggingface.co/ibm-granite/granite-4.2-30b
- Repositorio de transformers: https://github.com/huggingface/transformers
- No se han encontrado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales del modelo.
