# SharkQuant/Swift-Qwen4-35B-A3B-XeBit4.9

## Resumen

Swift-Qwen4-35B-A3B-XeBit4.9 es una cuantizacion comunitaria del modelo ukisai/Swift-Qwen4-35B-A3B, publicada por SharkQuant con el formato mixto XeBit4.9, especifico del runtime xe-serve. El modelo base es un transformer MoE (Mixture of Experts) de la familia Qwen4, con 35.000 millones de parametros totales y 3.000 millones activos por token, orientado a tareas multimodales (image-text-to-text), razonamiento, generacion de codigo y tool calling. La cuantizacion esta disenada y probada para GPU Intel Arc Xe2 (Battlemage), en concreto una Arc Pro B70 de 32 GB bajo Linux.

La relevancia de esta ficha radica en que el checkpoint no es un cuantizado generico: incluye la cabeza de prediccion multi-token (MTP) nativa y el codificador de vision, y requiere una tabla PLE (n-gram lookup table) INT8 compartida que se sirve desde NVMe. El repositorio ocupa 21,54 GiB y la tabla PLE 19,37 GiB, para un total de 40,91 GiB en disco. No es compatible con Transformers ni con loaders GGUF estandar: solo funciona con xe-serve v0.14.1 y sus kernels asociados.

El modelo se publica bajo licencia Apache 2.0, lo que facilita su uso comercial, y esta pensado para despliegues locales en hardware Intel Arc con contexto configurable de hasta 524.288 tokens (32K en el ejemplo de arranque documentado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP nativa y codificador de vision |
| Parametros totales | 35B (35.000 millones, segun el nombre del modelo) |
| Parametros activos | 3B (A3B, segun el nombre del modelo) |
| Longitud de contexto | Hasta 524.288 tokens configurados; 32.768 en el ejemplo de arranque documentado |
| Tipos de cuantizacion | XeBit4.9 (formato mixto propietario de xe-serve); KV cache en INT8, k8v4 o BF16; tabla PLE en INT8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados (81 shards indexados), formato XeBit4.9 |

## Arquitectura y entrenamiento

El modelo base es un transformer de arquitectura MoE de la familia Qwen4, con 35B de parametros totales y 3B activos por token. El checkpoint cuantizado conserva la cabeza de prediccion multi-token (MTP) nativa, que permite decodificacion especulativa con K=2 y mejora el throughput de generacion, y el codificador de vision, lo que habilita la modalidad image-text-to-text. La cuantizacion XeBit4.9 es un formato mixto de precision especifico de xe-serve que empaqueta los tensores en un layout que solo ese runtime sabe interpretar.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card tampoco detalla innovaciones de atencion mas alla de la MTP y del uso de una tabla PLE (n-gram lookup table) INT8 que se sirve desde NVMe para reducir la huella en VRAM. El estado GDN (Gated DeltaNet) se menciona como componente del runtime, con opcion de almacenarse en BF16.

## Capacidades

- Generacion de texto conversacional y razonamiento con niveles de esfuerzo configurables (off, low, high, xhigh).
- Generacion y depuracion de codigo, con buen rendimiento documentado en Rust (20/20 en el grupo Rust con esfuerzo Low y High).
- Matematicas y logica: 24/24 en el grupo de math and logic en todos los niveles de esfuerzo.
- Vision: el checkpoint incluye el codificador de vision y la pipeline es image-text-to-text.
- Tool calling / function calling: soportado, con 21/22 en el grupo Hermes tools para los niveles off, low y high.
- Razonamiento multi-paso y agentes: el modelo expone niveles de reasoning effort y se ha evaluado en tareas de codigo, finanzas y herramientas.
- Recuerdo en contexto largo: 20/20 en long-context recall con los 524.288 tokens configurados.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: la API expone reasoning_effort (off, low, high, xhigh; medium se mapea a high en el puente Hermes).

## Casos de uso

- Asistente de codigo local en Rust y otros lenguajes: con 20/20 en tareas Rust y 77/82 en el grupo de coding con esfuerzo High, el modelo es adecuado para autocompletado, revision y correccion de codigo en un entorno de desarrollo local sobre una Arc Pro B70, sin depender de la nube.
- Atencion al cliente automatizada multi-turno: el contexto configurable de hasta 524.288 tokens y el recuerdo en contexto largo (20/20) permiten mantener conversaciones extensas con historial completo y documentos de referencia.
- Agentes con tool calling en pipelines internos: el soporte de function calling (21/22 en Hermes tools) y los niveles de reasoning effort permiten integrar el modelo en flujos de automatizacion donde el coste por tarea importa; el nivel Low ofrece un 70,5% mas de tareas resueltas por minuto que High.
- Analisis de documentos e imagenes: la modalidad image-text-to-text con codificador de vision incluido permite extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Razonamiento matematico y financiero: con 24/24 en math and logic y 20/20 en finance, es util para calculos, validacion de formulas y analisis de datos estructurados en entornos donde no se permite enviar datos a servicios externos.
- Despliegue en hardware Intel Arc para prototipado y evaluacion: el formato XeBit4.9 y xe-serve permiten ejecutar un MoE de 35B en una unica GPU de 32 GB, lo que sirve para evaluar modelos grandes en estaciones de trabajo con hardware Intel.
- Generacion de codigo en produccion con CI/CD: el modelo puede integrarse como servicio local (endpoint compatible con /v1/chat/completions) para tareas de revision de codigo, generacion de tests o documentacion tecnica dentro de pipelines internos.

## Benchmarks y rendimiento

Rendimiento de servicio medido en una Arc Pro B70 con xe-serve 0.14.1 estandar, vision desactivada, PLE en NVMe y muestreo de la model card:

| Escenario | Tokens de prompt | Prefill (tok/s) | Decode (tok/s) |
|---|---:|---:|---:|
| Serial | 73 | 1.263,5 | 131,63 |
| MTP nativo K=2 | 73 | 1.178,5 | 186,66 |
| Serial, KV INT8 | 9.522 | 9.537,4 | 127,10 |
| Serial, KV k8v4 | 9.522 | 9.574,1 | 121,06 |
| Serial, KV INT8 con estado GDN BF16 | 9.522 | 9.556,1 | 128,94 |

Evaluacion de reasoning effort en 220 tareas (build optimizado, cabeza MTP externa 1207, decodificacion greedy, limite de 4.096 tokens por turno):

| Esfuerzo | Resueltas | Precision | Tiempo de peticion | Resueltas/min | Decode tok/s | GPU J/resuelta | Limites alcanzados |
|---|---:|---:|---:|---:|---:|---:|---:|
| Off | 196/220 | 89,1% | 187,0 s | 62,88 | 286,5 | 215,3 | 0 |
| Low | 199/220 | 90,5% | 261,7 s | 45,63 | 259,0 | 292,6 | 1 |
| High | 204/220 | 92,7% | 457,3 s | 26,77 | 248,2 | 483,2 | 2 |
| XHigh | 200/220 | 90,9% | 522,2 s | 22,98 | 245,4 | 558,2 | 3 |

Desglose por grupo de tareas:

| Grupo | Off | Low | High | XHigh |
|---|---:|---:|---:|---:|
| Coding | 71/82 | 73/82 | 77/82 | 75/82 |
| Rust (dentro de coding) | 14/20 | 20/20 | 20/20 | 19/20 |
| Math and logic | 24/24 | 24/24 | 24/24 | 24/24 |
| Finance | 19/20 | 20/20 | 20/20 | 20/20 |
| Hermes tools | 21/22 | 21/22 | 21/22 | 20/22 |
| Long-context recall | 20/20 | 20/20 | 20/20 | 20/20 |

Nota: la diferencia entre High y Low es de 2,27 puntos porcentuales a favor de High, con intervalo bootstrap del 95% de −0,91 a +5,45 puntos; una sola pasada deja incertidumbre sobre el tamano real de la ventaja. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 21,54 GiB en disco; la tabla PLE INT8 (19,37 GiB) puede residir en NVMe, por lo que la VRAM necesaria para pesos es de aproximadamente 22 GiB, mas KV cache y estado GDN. Con KV INT8 y 32K de contexto cabe en una GPU de 32 GB.
- GPU recomendadas: Intel Arc Pro B70 de 32 GB (probada oficialmente). El formato XeBit4.9 esta disenado para Intel Arc Xe2 (Battlemage).
- Cabe en GPU consumer: no hay datos de pruebas en GPUs consumer; el formato depende de xe-serve y de kernels para Intel Arc, por lo que no es compatible con GPUs NVIDIA o AMD en el estado actual.
- Opciones de despliegue: exclusivamente xe-serve v0.14.1 con sus kernels asociados. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ni con Transformers o loaders GGUF estandar.
- Latencia y throughput: con MTP K=2, 186,66 tok/s de decode y 1.178,5 tok/s de prefill en prompts cortos; con prompts de 9.522 tokens y KV INT8, 127,10 tok/s de decode y 9.537,4 tok/s de prefill. El nivel de esfuerzo Off alcanza 286,5 tok/s de decode en la evaluacion con build optimizado.
- Almacenamiento: 40,91 GiB totales (21,54 GiB del repositorio + 19,37 GiB de la tabla PLE), mas espacio temporal para descargas.
- Requisito adicional: descargar la tabla PLE compartida SergiioB/Qwen4-35B-A3B-PLE (archivo ngram_int8_row128.bin, revision 7bccf9854a0c670cd7e57d70567c0c19d7538c52) y verificar su hash SHA-256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-XeBit4.9 | 35B totales / 3B activos | Hasta 524.288 tokens | 92,7% en 220 tareas (High); 186,66 tok/s decode con MTP K=2 | Apache 2.0 | Hugging Face, requiere xe-serve |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | No disponible | No disponible | Hugging Face |
| Qwen4-35B-A3B (familia Qwen4) | 35B totales / 3B activos | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto y licencia. El modelo base ukisai/Swift-Qwen4-35B-A3B es la referencia directa, pero no se han publicado sus resultados de evaluacion en esta ficha.

## Limitaciones y advertencias

- Compatibilidad restringida: el formato XeBit4.9 solo funciona con xe-serve v0.14.1 y kernels para Intel Arc Xe2; no es portable a Transformers, GGUF, vLLM, llama.cpp ni Ollama.
- Dependencia de la tabla PLE: sin la tabla INT8 compartida (19,37 GiB) el modelo no funciona; es necesario descargarla y verificar su hash.
- Hardware limitado: solo se ha probado en una Arc Pro B70 de 32 GB; no hay datos de rendimiento en otras GPUs.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad; como todo modelo generativo, puede producir contenido incorrecto, especialmente en dominios no cubiertos por los benchmarks.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingue fuera del ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y la tabla PLE tienen sus propias condiciones que deben verificarse antes de produccion.
- Incertidumbre estadistica: la ventaja de High sobre Low (2,27 puntos) tiene un intervalo de confianza que incluye valores negativos; una sola pasada no es concluyente.
- Errores de API: en la evaluacion se registraron nueve respuestas HTTP 400 por palabras clave de JSON Schema no soportadas, lo que indica limitaciones en la validacion de esquemas de tool calling.
- Cabeza MTP externa: la evaluacion de reasoning effort uso una cabeza MTP externa (1207) que no esta incluida en el repositorio; el rendimiento con la cabeza incluida puede diferir.
- Contexto: aunque se configuran 524.288 tokens, el ejemplo de arranque usa 32.768; el rendimiento con contextos muy largos no esta cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-XeBit4.9
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Tabla PLE compartida: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE
- Runtime xe-serve: https://github.com/SergiioB/xe-serve
- Quick start de xe-serve v0.14.1: https://github.com/SergiioB/xe-serve/tree/v0.14.1#quick-start
- Benchmark oficial: https://github.com/SergiioB/xe-serve/issues/143#issuecomment-7677000046
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
