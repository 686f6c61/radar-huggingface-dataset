# niruai/Nanbeige4-3B-Thinking-2510-GGUF

## Resumen

Nanbeige4-3B-Thinking-2510-GGUF es la version cuantizada en formato GGUF del modelo de razonamiento Nanbeige4-3B-Thinking-2510, publicado por el usuario niruai. Se trata de una conversion comunitaria de los pesos originales de Nanbeige (cuarta generacion de su familia de modelos de lenguaje) a cuantizaciones K-quant de llama.cpp, pensada para ejecutar el modelo en local en CPU, moviles Android mediante Termux, portatiles y equipos de gama baja. El modelo base tiene 3.933.637.120 parametros y esta orientado a matematicas, logica y programacion mediante razonamiento paso a paso.

Su relevancia radica en que permite desplegar un modelo de razonamiento de casi 4B parametros en hardware muy limitado (desde 2 GB de fichero con Q3_K_M hasta 4,18 GB con Q8_0), sin necesidad de forks ni parches de llama.cpp, ya que emplea la arquitectura `llama` estandar. El modelo soporta ingles y chino, se distribuye bajo licencia Apache 2.0 y genera cadenas de razonamiento explicitas antes de la respuesta final.

El repositorio ocupa 11,9 GB e incluye cuatro niveles de cuantizacion (Q3_K_M, Q4_K_M, Q6_K y Q8_0). La recomendacion del autor es Q4_K_M (2,44 GB) como opcion por defecto por su equilibrio entre tamano y calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | llama (transformer denso) |
| Parametros totales | 3.933.637.120 (~3,9B, etiquetado como 3B/4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Tamanos de fichero por cuantizacion:

| Fichero | Cuantizacion | Tamano |
|---|---|---|
| Nanbeige4-3B-Thinking-2510-Q8_0.gguf | Q8_0 | 4,18 GB |
| Nanbeige4-3B-Thinking-2510-Q6_K.gguf | Q6_K | 3,23 GB |
| Nanbeige4-3B-Thinking-2510-Q4_K_M.gguf | Q4_K_M | 2,44 GB |
| Nanbeige4-3B-Thinking-2510-Q3_K_M.gguf | Q3_K_M | 2,02 GB |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `llama` estandar, lo que garantiza compatibilidad directa con llama.cpp, Ollama, LM Studio y Termux sin personalizaciones. Segun la model card, el preentrenamiento se realizo sobre un corpus de 23 billones de tokens (textos web, libros, codigo, articulos cientificos y datos sinteticos de Long-CoT y QA) usando un planificador Fine-Grained Warmup-Stable-Decay (FG-WSD).

El postentrenamiento consta de varias etapas: SFT sobre mas de 30 millones de muestras Long-CoT verificadas, seguido de destilacion on-policy y off-policy desde el modelo de razonamiento insignia de Nanbeige, y finalmente RL on-policy en multiples etapas. El modelo produce razonamiento explicito paso a paso entre etiquetas think antes de emitir la respuesta final, lo que incrementa el numero de tokens generados respecto a un modelo de chat convencional.

La version publicada por niruai es exclusivamente una cuantizacion comunitaria mediante llama.cpp, sin fine-tuning ni entrenamiento adicional.

## Capacidades

- Generacion de texto con razonamiento explicito paso a paso (modo thinking).
- Resolucion de problemas matematicos, logicos y de programacion mediante cadenas de razonamiento.
- Conversacion multi-turno orientada a chat.
- Soporte bilingue: ingles y chino.
- Ejecucion local en CPU y con offloading a GPU.
- Compatible con servidor OpenAI-compatible mediante `llama-server`.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Capacidades de agentes y razonamiento multi-paso con herramientas: no disponible en la informacion.
- Vision, audio y otras modalidades: no disponible (es un modelo solo de texto).

## Casos de uso

- Tutoria de matematicas en dispositivos de bajos recursos: el modelo resuelve ecuaciones y problemas mostrando los pasos intermedios, lo que lo hace adecuado para uso educativo offline en portatiles o moviles Android mediante Termux con la cuantizacion Q3_K_M (2,02 GB).
- Asistencia de programacion local: genera codigo y explica el razonamiento en entornos sin acceso a la nube, integrable en editores o scripts mediante el servidor OpenAI-compatible de `llama-server`.
- Prototipado de agentes de razonamiento en edge: permite validar pipelines de chain-of-thought en hardware restringido antes de escalar a modelos mayores, gracias a su formato GGUF y arquitectura llama estandar.
- Procesamiento de texto en chino e ingles: util para traduccion asistida o generacion de contenido bilingue en entornos locales donde no es viable desplegar modelos mayores.
- Despliegue en entornos air-gapped: al ejecutarse completamente en local con llama.cpp, permite usar un modelo de razonamiento sin conexion a internet, adecuado para entornos con requisitos de privacidad estrictos.
- Filtrado y clasificacion con justificacion: el modelo puede explicar su decision paso a paso, util para tareas de evaluacion o moderacion que requieren trazabilidad del razonamiento.
- Integracion en pipelines de CI/CD para revisiones sencillas de codigo: las cuantizaciones Q4_K_M o Q6_K corren en CPU de servidores de build sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente el tamano del fichero mas 1-2 GB para la ventana de contexto. Q3_K_M ~2 GB + contexto; Q4_K_M ~2,4 GB + contexto; Q6_K ~3,2 GB + contexto; Q8_0 ~4,2 GB + contexto.
- GPU recomendadas: no disponible en la informacion; el modelo esta disenado para CPU y funciona con offloading a GPU si el build de llama.cpp lo soporta.
- Cabe en hardware consumer: si; el autor cita ejecucion en moviles Android via Termux, portatiles y equipos de baja memoria. No se especifican modelos concretos de GPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/niruai/Nanbeige4-3B-Thinking-2510-GGUF:Q4_K_M`), LM Studio y Termux en Android.
- Ajuste de memoria: la model card recomienda `--no-repack` en CPU de baja memoria para reducir el pico de RAM a costa de algo de velocidad.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4-3B-Thinking-2510-GGUF (niruai) | ~3,9B | No disponible | GGUF (Q3-Q8) | Apache 2.0 | Cuantizacion comunitaria para edge y CPU |
| Nanbeige4-3B-Thinking-2510 (base) | ~3,9B | No disponible | Pesos originales HF | Apache 2.0 | Modelo original sin cuantizar |
| Otras alternativas de ~3B con thinking | No disponible | No disponible | No disponible | No disponible | No hay datos suficientes en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Cuantizacion comunitaria: no se realizo fine-tuning ni entrenamiento adicional; la calidad depende enteramente de la conversion GGUF.
- Salidas mas largas: al generar razonamiento explicito antes de la respuesta, es necesario configurar un limite de tokens (`-n`) suficiente para evitar respuestas truncadas a mitad del razonamiento.
- Perdida de precision en Q3_K_M: la cuantizacion de 3 bits puede degradar el rendimiento en matematicas multi-paso y programacion frente a Q4_K_M.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto no documentada en la informacion disponible, lo que dificulta planificar cargas de trabajo con entradas largas.
- Posible alucinacion en tareas de razonamiento complejo, inherente a modelos de este tamano; se recomienda verificacion en produccion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card del modelo base para condiciones adicionales.
- No hay datos publicados de benchmarks que respalden el rendimiento declarado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/niruai/Nanbeige4-3B-Thinking-2510-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4-3B-Thinking-2510
- Instagram de NIRU AI: https://www.instagram.com/niruailab
