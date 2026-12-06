# sirfyyn/Kate-Qwen-27B-GGUF-SpedUp-Abliterated

## Resumen

Kate-Qwen-27B-GGUF-SpedUp-Abliterated es una cuantización GGUF de un modelo multimodal de 27.320 millones de parámetros derivado de ukisai/Swift-1.5-Qwen3.8-27b, publicada por el usuario sirfyyn. El autor la describe como una versión de su propio modelo Katy a la que se le ha eliminado la dirección de rechazo (abliteration) de los pesos, porque su agente doméstico rechazaba tareas legítimas de administración del sistema. El resultado es un modelo sin alineamiento de seguridad, orientado a uso conversacional y de agente, con soporte de visión mediante un codificador multimodal separado.

La relevancia técnica de esta ficha no está en el modelo base sino en el proceso de cuantización: el autor publica dos variantes del mismo archivo IQ4_XS de 15,48 GB, una de ellas "curada" (healed) bloque a bloque contra los pesos BF16 originales mediante AdaRound y ajuste de escalas, manteniendo tipos de tensor y velocidad idénticos. Además incluye una cabeza de decodificación especulativa DSpine de 1,17 GiB y un motor propio (FLE) que, según el autor, alcanza 174-187 tok/s en tareas de agente sobre una GPU de 32 GB.

El contexto, los idiomas soportados y los detalles del entrenamiento original del modelo base no están documentados en la información disponible. El modelo se distribuye con licencia swift-open-license-1.0 y pipeline image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje Qwen3.8 con torre de visión separada); detalles internos no disponibles |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS con imatrix (v1 y v2), Q4_K_M (cabeza DSpine), BF16 (mmproj e imatrix) |
| Idiomas soportados | no disponible (la model card incluye la etiqueta "german" entre los tags) |
| Licencia | swift-open-license-1.0 (etiqueta "other" en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 33,2 GB |
| Tamano del archivo principal | 15.475.951.648 B (15,48 GB) por variante IQ4_XS |
| Modelo base | ukisai/Swift-1.5-Qwen3.8-27b |
| Fecha de publicacion | 2026-11-16 (actualizado 2026-12-05) |
| Descargas | 4.525 |

## Arquitectura y entrenamiento

El modelo base es ukisai/Swift-1.5-Qwen3.8-27b, un finetune de la familia Qwen3.8 con capacidad multimodal (pipeline image-text-to-text). La información disponible no detalla la arquitectura interna del transformer, el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card menciona tensores de atención y "DeltaNet" en el proceso de curación, lo que sugiere componentes de atención lineal en la arquitectura, pero no se aportan más detalles.

Sobre este base, el autor aplica dos transformaciones. Primero, abliteration: elimina la dirección de rechazo de los pesos del modelo de lenguaje, de modo que deja de negarse a peticiones que el original rechazaba por seguridad. Segundo, cuantización IQ4_XS con una importance matrix propia (27,3 MB) calculada sobre texto público de calibración. La variante v2 ("healed") ajusta, bloque a bloque, las escalas fp16 de superbloque y las decisiones de redondeo AdaRound de cada código de 4 bits, minimizando el error cuadrático medio normalizado de salida frente al BF16, con 600 pasos Adam por grupo de tensores y 28 horas en una RTX PRO 2000 Blackwell de 16 GB; el error de salida bajó un 11,3 % de media (entre −4,8 % y −24,5 %) y ningún bloque empeoró. El codificador de visión se distribuye aparte como mmproj BF16 (931 MB) y, según el autor, es idéntico byte a byte al de Katy porque la abliteration y la curación solo afectaron al modelo de lenguaje.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada de imágenes mediante el codificador mmproj (flag `-mm` en llama.cpp); el autor reporta 85,8-87,0 % de acierto en 900 preguntas públicas sobre imágenes.
- Razonamiento y tareas de agente: el autor lo ejecuta como agente doméstico que gestiona su propia máquina.
- Decodificación especulativa mediante la cabeza DSpine block-16 incluida, que acelera la inferencia.
- Capacidad multilingüe: no documentada; la etiqueta "german" aparece en los tags.
- Sin alineamiento de rechazo: no declina peticiones por motivos de seguridad.
- Tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Agente de administración de sistemas: el autor lo usa para gestionar su propia máquina las 24 horas; la abliteration elimina los rechazos ante tareas rutinarias de sistema que el modelo original bloqueaba.
- Automatización local con GPU de consumo alta: al ocupar 15,48 GB en IQ4_XS más 931 MB de visión, cabe en tarjetas de 24-32 GB y permite desplegar un asistente multimodal sin depender de la nube.
- Procesamiento de documentos con imágenes: con el mmproj se pueden enviar capturas, diagramas o formularios y obtener descripciones o extracciones en texto.
- Investigación sobre cuantización: las dos variantes (v1 y v2) del mismo archivo permiten comparar el efecto de la curación bloque a bloque con tipos de tensor idénticos.
- Evaluación de decodificación especulativa: la cabeza DSpine incluida sirve para medir la ganancia de throughput frente a decodificación estándar en llama.cpp o en el fork FLE.
- Prototipado de asistentes sin restricciones de contenido: útil en entornos controlados donde se necesita que el modelo no rechace peticiones, asumiendo la responsabilidad del contenido generado.
- Benchmarking de hardware: el autor ofrece el comando `flelink bench --task pagoda` para medir el rendimiento en equipos propios.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Throughput en tareas de agente | 174,0 tok/s | FLE Link 0.1.21, GPU de 32 GB |
| Throughput en produccion del autor | 187,0 tok/s | Misma GPU, setup propio |
| Acierto en preguntas sobre imagenes | 85,8-87,0 % | 900 preguntas publicas |
| Divergencia KL (v2 vs v1) | −4,0 % | Texto held-out |
| Reduccion de error de salida por bloque | −11,3 % de media (−4,8 % a −24,5 %) | Curacion v2 frente a BF16 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para el modelo de lenguaje en IQ4_XS: aproximadamente 15,5 GB, más overhead de contexto y KV cache.
- VRAM adicional para visión: 931 MB del mmproj BF16.
- VRAM adicional para decodificación especulativa: 1,17 GiB de la cabeza DSpine.
- El autor lo ejecuta en una RTX PRO 4500 Blackwell de 32 GB; también cita una RTX PRO 2000 Blackwell de 16 GB para el proceso de curación (sin decodificación especulativa).
- Cabe en GPU de consumo de 24 GB (RTX 3090, 4090) si se prescinde de visión o se reduce el contexto; en 32 GB (RTX 5090) con todas las piezas.
- Despliegue: llama.cpp y el fork FLE del autor (FLE Link); no se mencionan vLLM, TGI ni Ollama.
- El autor indica que el ancho de banda de memoria permitiría unos 50 tok/s y que la decodificación especulativa más DSpine elevan la cifra a 174-187 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kate-Qwen-27B-GGUF-SpedUp-Abliterated | 27,3 B | no disponible | swift-open-license-1.0 | Abliterated, IQ4_XS curado, visión, DSpine |
| Katy-27B-GGUF (sirfyyn) | 27,3 B | no disponible | no disponible | Mismo base sin abliteration; origen de Kate |
| ukisai/Swift-1.5-Qwen3.8-27b | 27,3 B | no disponible | no disponible | Modelo base original, con alineamiento de seguridad |
| tencent/Qwen3.8-27B-DSpine-b16 | no disponible | no disponible | Apache-2.0 | Cabeza de decodificación especulativa, no modelo completo |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad: el modelo puede generar contenido dañino o inapropiado. El propio autor advierte que no debe ponerse delante de personas que esperan un asistente alineado.
- Riesgo de alucinación: no evaluado ni documentado.
- Sesgos: no documentados; el modelo base y el proceso de abliteration pueden introducir o amplificar sesgos.
- Idiomas y contexto: no disponibles, lo que impide garantizar comportamiento multilingüe o conversaciones largas.
- Licencia swift-open-license-1.0: es una licencia "other" no estándar; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- Proyecto privado publicado tal cual: sin garantías de mantenimiento, soporte ni estabilidad de los artefactos.
- La curación de cuantización solo se validó con métricas internas del autor (KL y error de bloque), no con benchmarks públicos.
- El rendimiento de 174-187 tok/s depende del fork FLE y de la cabeza DSpine; en llama.cpp estándar no se garantiza.
- El mmproj se distribuye aparte y requiere el flag `-mm`; sin él no hay capacidad de visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sirfyyn/Kate-Qwen-27B-GGUF-SpedUp-Abliterated
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Modelo Katy: https://huggingface.co/sirfyyn/Katy-27B-GGUF
- Cabeza DSpine original: https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16
- Repositorio FLE: https://github.com/sirfyyn/FastLocalExperts
- FLE Link: https://flelink.run
- Video sobre velocidad y decodificación especulativa: https://youtu.be/6BXT-xaonhU
- Video del informe de curación v2: https://youtu.be/C-rdeBlBsNo
- Paper AdaRound (referencia del método): https://arxiv.org/abs/2004.10568
- Paper citado en los tags (arxiv:2406.11717): https://arxiv.org/abs/2406.11717
