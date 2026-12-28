# raj7676/ivy-dictation

## Resumen

Ivy Dictation es un modelo de reconocimiento automático del habla (ASR) en formato GGUF, ajustado por raj7676 a partir de Qwen3-ASR-1.7B de Alibaba Cloud. Su proposito no es solo transcribir, sino aplicar en una sola pasada las autocorrecciones que el hablante introduce de forma espontanea ("me reuno el martes, perdon, mejor el jueves" se convierte en "me reuno el jueves"), eliminando ademas muletillas, tartamudeos y anadiendo puntuacion y mayusculas. Es el motor de la aplicacion de dictado sin conexion Ivy, disponible para Windows y Android.

El modelo cuenta con 1.720.574.976 parametros y se distribuye en dos ficheros GGUF: el modelo de lenguaje en cuantizacion Q8_0 (1,83 GB) y el codificador de audio con proyector en F16 (0,64 GB). La longitud de contexto no esta indicada en la documentacion disponible. Trabaja sobre audio mono a 16 kHz a traves de la API multimodal (mtmd) de llama.cpp.

Su relevancia practica reside en que resuelve el problema del dictado "literal" que obliga al usuario a reescribir el texto a posteriori: el ajuste se hizo con horas de habla real (salas ruidosas, microfonos economicos, acentos variados) y miles de parrafos de dictado guionizados con autocorrecciones, con transcripciones escritas integramente por humanos. El repositorio acumula 2.962 descargas y la aplicacion lo descarga automaticamente en el primer arranque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal ASR (LLM Qwen3-ASR con codificador de audio y proyector) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (modelo de lenguaje); F16 (codificador de audio y proyector) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 con Commons Clause (modelo ajustado); Apache 2.0 estandar para Qwen3-ASR-1.7B |
| Formato de pesos | GGUF para llama.cpp |

Ficheros que componen el modelo:

| Fichero | Contenido | Tamano |
|---|---|---|
| `ivy-Q8_0.gguf` | Modelo de lenguaje, Q8_0 | 1,83 GB |
| `mmproj-ivy-f16.gguf` | Codificador de audio y proyector, F16 | 0,64 GB |

Tamanos adicionales del repositorio (7,1 GB totales):

| Fichero | Origen | Tamano |
|---|---|---|
| `helper/ivy-helper-Q4_K_M.gguf` | Qwen3-ASR-1.7B-dflash2 de wilsonzheng0327, Q4_K_M | 0,21 GB |
| `ivy-rewrite-Q4_K_M.gguf` | og-tone-qwen3.5-4b de OGrammar, Q4_K_M | 2,74 GB |
| `android/` | Modelo de voz 0,6B, codificador de audio y modelo de pulido 0,5B | ~1,5 GB |

## Arquitectura y entrenamiento

Ivy Dictation es un ajuste fino mediante LoRA sobre Qwen3-ASR-1.7B, un modelo de lenguaje multimodal que recibe audio por la API mtmd de llama.cpp: el audio se codifica mediante un codificador y proyector separado (`mmproj-ivy-f16.gguf`) y se inyecta en la secuencia de texto. La adaptacion LoRA se fusiono en los pesos y el resultado se convirtio a GGUF. El contexto de audio se envia con un prompt de sistema especifico ("Write what the speaker means, ready to paste: apply their own corrections, keep every other word") y la respuesta se cierra con la etiqueta de fin de turno `im_end`.

El entrenamiento combino muchas horas de habla real en condiciones adversas (habitaciones ruidosas, microfonos de baja calidad, multiples acentos) con transcripciones humanas, junto con miles de parrafos de dictado guionizados ricos en autocorrecciones, leidos por muchas voces sobre ruido de fondo real. El autor indica que todos los objetivos de entrenamiento fueron escritos por humanos, sin transcripciones generadas por IA. No se documenta el numero total de tokens de audio, la composicion exacta del dataset ni el uso de RLHF o DPO.

Como innovacion operativa, la aplicacion anade un modelo asistente Qwen3-ASR-1.7B-dflash2 (0,21 GB, Q4_K_M) que predice las siguientes palabras y es verificado por el modelo principal, una forma de decodificacion especulativa que acelera la transcripcion manteniendo el mismo texto de salida. Las mejoras solo estan habilitadas en la aplicacion Ivy; el modelo GGUF por si solo produce la transcripcion limpia.

## Capacidades

- Transcripcion de voz a texto en ingles con correccion automatica de autocorrecciones del hablante en una unica pasada ("el martes, perdon, el jueves" -> "el jueves").
- Eliminacion de muletillas y tartamudeos y aplicacion de puntuacion y mayusculas automaticas.
- Entrada de audio mono a 16 kHz mediante la API multimodal (mtmd) de llama.cpp.
- Funcionamiento completamente sin conexion una vez descargados los ficheros.
- Sin necesidad de un segundo modelo de reescritura para el comportamiento principal.
- Opcional: la aplicacion ofrece tres estilos de salida (Original, Grammar, Formal) mediante un modelo reescritor separado que no forma parte del ajuste principal.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni modo de pensamiento.
- No se documenta vision ni audio mas alla del ASR.

## Casos de uso

- Escritura de correos y mensajes con dictado: el modelo transcribe y aplica las correcciones del hablante en una sola pasada, de modo que el texto queda listo para pegar en cualquier campo de texto (como muestra la captura de la aplicacion de un correo electronico).
- Entrada de texto en escritorio y movil: la aplicacion Ivy permite mantener una tecla, hablar y soltar para que el texto limpio aparezca en el cursor; util en entornos donde escribir a mano es lento.
- Notas en entornos ruidosos o con microfonos economicos: el ajuste se realizo con horas de habla real en salas ruidosas y microfonos de baja calidad, lo que lo hace adecuado para reuniones o grabaciones caseras.
- Procesamiento por lotes de grabaciones: las cifras de rendimiento (24 grabaciones con 443 s de voz en 10,0 s en RTX 4060 Laptop) lo hacen viable para transcribir lotes de clips.
- Prototipado offline de aplicaciones ASR: al estar en GGUF para llama.cpp, puede integrarse en herramientas locales sin depender de servicios en la nube.
- Uso en dispositivos con recursos limitados mediante la variante Android de la aplicacion (modelo de voz 0,6B, codificador de audio y modelo de pulido 0,5B, ~1,5 GB), que funciona sin internet tras la primera descarga.
- Eliminacion de versiones reescritas a mano: cuando el dictado exige un registro formal, la aplicacion puede aplicar un modelo reescritor opcional (og-tone-qwen3.5-4b) sobre el texto transcrito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni WER en la model card).

Se documentan, en cambio, tiempos de inferencia medidos en la aplicacion Ivy (llama.cpp, mediana de ejecuciones) en un portatil con RTX 4060 Laptop GPU e Intel Core i7:

| Duracion del clip | GPU (Vulkan) | Solo CPU |
|---|---|---|
| 5 s | 0,22 s | 1,95 s |
| 15 s | 0,33 s | 3,20 s |
| 30 s | 0,34 s | 4,88 s |

Con el modelo asistente (Ivy 0.4.1), en el mismo portatil: 24 grabaciones (443 s de habla) en 10,0 s frente a 15,9 s sin asistente en GPU; 8 grabaciones (151 s) en 17,7 s frente a 50,8 s en CPU. La mejora en CPU requiere VNNI (Intel desde 2021, AMD desde Ryzen 7000).

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5 GB para el modelo principal (1,83 GB Q8_0 + 0,64 GB F16). Con el modelo asistente se anaden ~0,21 GB; con el reescritor opcional, ~2,74 GB.
- GPU recomendadas: la medicion publicada usa una RTX 4060 Laptop con Vulkan; cualquier GPU consumer con 3 GB o mas de VRAM es suficiente para el modelo principal.
- Cabe en GPU consumer: si, incluidas GPUs de gama media y portatiles con al menos 3 GB de VRAM.
- Despliegue: llama.cpp con la API multimodal (mtmd); la aplicacion Ivy lo integra en Windows y Android (variante lite con modelo de voz 0,6B).
- Latencia y throughput: 0,22-0,34 s por clip en GPU y 1,95-4,88 s en CPU para clips de 5-30 s; con asistente, 443 s de habla en 10,0 s en GPU.
- CPU: requiere VNNI para la mejora de rendimiento con el asistente; funciona sin el asistente en CPUs mas antiguas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ivy Dictation (este modelo) | 1,72B | no disponible | 0,22-0,34 s por clip en GPU | Apache 2.0 + Commons Clause | GGUF en Hugging Face |
| Qwen3-ASR-1.7B (base) | 1,7B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen3-ASR-1.7B-dflash2 (asistente) | 1,7B | no disponible | no disponible (modelo asistente, requiere verificacion por el principal) | no disponible | GGUF en Hugging Face |
| og-tone-qwen3.5-4b (reescritor opcional) | ~4B (derivado de Qwen3.5-4B) | no disponible | no disponible | Apache 2.0 | GGUF en Hugging Face |

La comparativa se limita a los modelos referenciados en la model card; no hay datos de benchmarks para comparar el rendimiento ASR con alternativas.

## Limitaciones y advertencias

- Idioma: el modelo fue entrenado unicamente en ingles; no se documenta soporte de otros idiomas.
- Longitud de contexto no disponible: no se puede verificar el maximo de audio procesable; las pruebas publicadas llegan a 30 s por clip.
- Licencia comercial restringida en el modelo ajustado: Apache 2.0 con Commons Clause; no se permite vender un producto o servicio cuyo valor provenga principalmente del modelo. El modelo base Qwen3-ASR-1.7B mantiene Apache 2.0 estandar, y el reescritor opcional `ivy-rewrite-Q4_K_M.gguf` queda bajo Apache 2.0 sin la Commons Clause.
- Componentes de terceros: el asistente dflash2 y el reescritor og-tone-qwen3.5-4b no fueron creados por el autor; sus licencias y garantias deben revisarse en sus paginas originales.
- La mejora con el modelo asistente solo existe dentro de la aplicacion Ivy; fuera de ella no hay decodificacion especulativa.
- Riesgo de alucinacion no documentado: la model card no reporta tasas de error (WER) ni pruebas de robustez ante audio de baja calidad o dominios tecnicos.
- Sesgos no documentados.
- El ajuste aplica correcciones del hablante de forma automatica; en contextos donde las correcciones son intencionadas (por ejemplo, reformular ideas), el texto puede perder matices eliminados.
- No hay soporte documentado de function calling ni de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raj7676/ivy-dictation
- Ficheros Android: https://huggingface.co/raj7676/ivy-dictation/tree/main/android
- Fichero asistente: https://huggingface.co/raj7676/ivy-dictation/tree/main/helper
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Modelo asistente original: https://huggingface.co/wilsonzheng0327/Qwen3-ASR-1.7B-dflash2
- Modelo reescritor original: https://huggingface.co/zazzn/og-tone-qwen3.5-4b
- Aplicacion web: https://raj-7676.github.io/ivy-dictation/
- Repositorio: https://github.com/raj-7676/ivy-dictation
- Microsoft Store: https://apps.microsoft.com/detail/9P420N80LXQJ
- APK Android: https://github.com/raj-7676/ivy-dictation/releases/download/android-v1.0.5-64bit/Ivy-Dictation-1.0.5.apk
- llama.cpp: https://github.com/ggml-org/llama.cpp
