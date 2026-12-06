# richardyoung/Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic

## Resumen

Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic es una variante "abliterated" (decensored) del modelo multimodal Mistral-Small-3.2-24B-Instruct-2506, publicada por el usuario richardyoung en Hugging Face. El modelo base lo desarrolla Mistral AI y esta disenado para tareas de imagen-texto-a-texto y conversacion, con una ventana de contexto amplia y capacidades multilingues que cubren 24 idiomas. Esta version concreta aplica la tecnica conocida como abliteration, que elimina selectivamente la direccion de rechazo en el espacio de activaciones para reducir las negativas del modelo ante peticiones que el modelo original declinaria. La ficha tecnica del autor incluye las etiquetas "heretic", "uncensored" y "decensored", y el proceso se presenta como reproducible.

El modelo conserva la arquitectura Mistral 3 (transformer denso con vision encoder) y los 24.011.361.280 parametros del original, empaquetados en formato safetensors con un repositorio de 48,1 GB. La licencia declarada es Apache 2.0, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face. Su relevancia actual reside en que ofrece un modelo multimodal de 24B con contexto largo y soporte para 24 idiomas, pero sin los filtros de rechazo del modelo original, lo que lo hace atractivo para investigacion sobre alineamiento, red teaming y aplicaciones donde las negativas del modelo base resultan un obstaculo.

La informacion disponible sobre el proceso de entrenamiento, los datos utilizados y los benchmarks es limitada: la model card no detalla el dataset de abliteration ni publica resultados comparativos. Esta ficha se limita a los datos verificables del repositorio y del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Mistral 3) con vision encoder |
| Parametros totales | 24.011.361.280 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion via vLLM/llama.cpp) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn (24 idiomas) |
| Licencia | Apache 2.0 (acceso gated, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Mistral-Small-3.2-24B-Instruct-2506: un transformer denso de aproximadamente 24.000 millones de parametros con un encoder de vision integrado, disenado para tareas image-text-to-text y conversacionales. La variante DiM-heretic se genera mediante abliteration, una tecnica que identifica la direccion de activacion asociada al comportamiento de rechazo y la proyecta fuera de los pesos, reduciendo la tendencia del modelo a negarse a responder. El autor declara el proceso como reproducible, aunque la model card no especifica el numero de tokens de entrenamiento, la composicion del dataset de calibracion ni si se aplico RLHF o DPO adicional tras la abliteration.

No se dispone de informacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla de las propias del modelo base. Tampoco se detalla el conjunto de datos multilingue original ni el proceso de alineamiento del Mistral-Small-3.2-24B-Instruct-2506.

## Capacidades

- Generacion de texto y conversacion multi-turno en 24 idiomas.
- Procesamiento de imagen y texto (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y razonamiento sobre contenido grafico.
- Razonamiento y matematicas: el modelo base esta orientado a tareas de instruccion, incluyendo problemas matematicos y logicos.
- Generacion de codigo: soporta lenguajes de programacion habituales, aunque no se detalla el rendimiento especifico.
- Tool calling / function calling: no confirmado en la informacion proporcionada para esta variante; el modelo base lo soporta segun su model card original.
- Razonamiento multi-paso y uso como agente: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues amplias (24 idiomas, incluyendo arabe, hindi, bengali, nepalí, serbio, etc.).
- Comportamiento decensored: reduce las negativas ante peticiones que el modelo original rechazaria.
- No se menciona modo thinking, audio ni otras capacidades especiales en la informacion disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteration afecta a la distribucion de respuestas y a las metricas de rechazo, comparandolo con el modelo base en experimentos controlados.
- Red teaming y evaluacion de robustez: util para generar respuestas que el modelo original bloquearia y analizar sesgos, toxicidad y riesgos en pipelines de evaluacion automatizada.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o narrativa donde las negativas del modelo base interrumpen el flujo creativo, con la ventaja de sus 24 idiomas.
- Analisis de imagenes en entornos de investigacion: el pipeline image-text-to-text permite describir y razonar sobre imagenes en estudios academicos donde se requiere menor filtrado.
- Traduccion y procesamiento multilingue: con 24 idiomas soportados, puede emplearse en tareas de traduccion, resumen y analisis de texto en lenguas menos representadas (bengali, nepalí, serbio, etc.).
- Prototipado de asistentes conversacionales: para desarrolladores que necesitan un modelo de 24B con vision y contexto conversacional en fase de prototipo, desplegable con vLLM.
- Experimentacion con cuantizacion y despliegue: al estar en safetensors y ser compatible con vLLM, sirve para probar tecnicas de cuantizacion y serving en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo denso de 24B en FP16 se requieren aproximadamente 48 GB de VRAM (coincide con el tamano del repo de 48,1 GB). En cuantizacion de 8 bits, en torno a 24-26 GB; en 4 bits, en torno a 13-15 GB (estimaciones generales, no confirmadas para esta variante).
- GPU recomendadas: A100 80 GB o H100 para FP16 sin cuantizar; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) solo con cuantizacion de 8 bits o inferior.
- Cabe en GPU consumer: si, con cuantizacion (RTX 4090 24 GB en 8 bits; RTX 3090/4090 en 4 bits).
- Opciones de despliegue: vLLM (libreria declarada en el repositorio), llama.cpp/Ollama (previa conversion a GGUF), TGI (si se convierte el formato).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Acceso |
|---|---|---|---|---|---|
| Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic (este) | 24,0B | no disponible | Si (vision) | Apache 2.0 | Gated |
| Mistral-Small-3.2-24B-Instruct-2506 (base) | 24,0B | no disponible | Si (vision) | Apache 2.0 | Abierto |
| Mistral-Small-3.1-24B-Instruct | 24,0B | 128k (segun model card de Mistral AI) | Si (vision) | Apache 2.0 | Abierto |
| Gemma-3-27B-IT | 27B | 128k | Si (vision) | Gemma license | Abierto |

La comparativa se limita a datos estructurales; no se dispone de resultados de benchmarks para esta variante que permitan una comparacion de rendimiento.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo, lo que puede aumentar la probabilidad de generar contenido toxico, sesgado o inseguro; no debe desplegarse en produccion sin filtros externos.
- Riesgo de alucinacion: inherente al modelo base y potencialmente mayor al reducirse las negativas, ya que el modelo puede responder con confianza a preguntas que antes declinaria.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base y los del dataset de calibracion de la abliteration.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica en la informacion disponible; el soporte de 24 idiomas no garantiza calidad uniforme en todos ellos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso es gated y requiere aceptar condiciones; verificar los terminos del modelo base (Mistral AI) antes de uso comercial.
- El proceso de abliteration es reproducible segun el autor, pero no se documentan los datos de calibracion ni las metricas de exito, lo que dificulta la auditoria.
- El repositorio tiene muy pocas descargas (82) y ningun "like", lo que sugiere poca validacion comunitaria.
- No se confirma soporte de tool calling ni de agentes en esta variante concreta.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic
- Modelo base: https://huggingface.co/unsloth/Mistral-Small-3.2-24B-Instruct-2506
- Paper referenciado en tags (arxiv:2611.17846): no disponible en la busqueda web realizada
- Repositorio de Mistral AI: no disponible en la informacion proporcionada
