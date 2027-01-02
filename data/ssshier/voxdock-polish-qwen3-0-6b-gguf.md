# ssshier/VoxDock-Polish-Qwen3-0.6B-GGUF

## Resumen

VoxDock-Polish-Qwen3-0.6B-GGUF es un ajuste fino del modelo Qwen/Qwen3-0.6B publicado por el usuario ssshier para la correccion posterior de transcripciones ASR y el pulido de dictado por voz en el cliente VoxDock. El modelo resuelve un problema muy concreto: las transcripciones de reconocimiento de voz contienen muletillas, repeticiones, correcciones a mitad de frase, terminos tecnicos transliterados al chino y homofonos, y este modelo los normaliza sin reescribir el contenido.

Con 596.049.920 parametros (unos 0,6 mil millones), arquitectura heredada de la familia Qwen3 y licencia Apache-2.0, el modelo se distribuye unicamente en formato GGUF cuantizado Q6_K (aproximadamente 472 MB), lo que lo hace apto para ejecucion local y sin conexion. Su interes actual reside en que ocupa menos de 0,5 GB y permite latencias de unos 124 ms en Apple Silicon con llama-server, por lo que encaja en flujos de dictado en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal, familia Qwen3 (heredada del modelo base Qwen/Qwen3-0.6B); detalles internos de capas y atencion no disponibles |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (GGUF); no se publican otras cuantizaciones en el repositorio |
| Idiomas soportados | chino (zh) e ingles (en), con enfasis en dictado chino y bilinguo ZH/EN |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (voxdock-polish-qwen3-0.6b-Q6_K.gguf, ~472 MB) y tokenizer.json incluido |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer causal denso de 596.049.920 parametros, y ha sido ajustado especificamente para tareas de post-procesado de dictado: eliminacion de muletillas, resolucion de autocorrecciones habladas y reparacion de terminos tecnicos y homofonos. El autor no publica el numero de tokens de entrenamiento ni la composicion del dataset, por lo que esos datos figuran como no disponibles.

La innovacion tecnica destacable no esta en la arquitectura, sino en su comportamiento entrenado: el modelo mantiene una conducta estricta de no-chatbot, de modo que preserva literalmente numeros, unidades y rutas, y devuelve intactas las entradas limpias sin responder preguntas ni anadir comentarios. La model card recomienda ademas desactivar el modo de razonamiento de Qwen3 mediante el prefijo de asistente con etiquetas think vacias, y emplear decodificacion determinista (temperatura 0.0, top_k 1) junto con reutilizacion de prefijo KV y n-gram lookup en llama-server, que son las tecnicas que explican la latencia reportada.

## Capacidades

- Eliminacion de muletillas y repeticiones del habla en chino (por ejemplo, partículas de relleno del tipo de las que se mencionan en la model card) sin alterar la intencion original.
- Resolucion de autocorrecciones habladas a mitad de frase: una correccion pronunciada como "a las 3 de la tarde, no, mejor a las 10:30 de la manana" se consolida en un solo resultado.
- Reparacion de terminos tecnico y homofonos: restaura palabras inglesas de desarrollo transliteradas al chino (por ejemplo, transcripciones foneticas de nombres como Rust, Nginx, Prometheus o Docker) y homofonos habituales de ASR.
- Comportamiento estricto de no-chatbot: preserva numeros, unidades, rutas y entradas ya limpias de forma literal, sin responder preguntas ni anadir comentarios.
- Correccion de texto chino y bilinguo ZH/EN orientada a dictado y entrada de voz.
- Generacion de texto en general (pipeline text-generation), sujeta a la unica finalidad para la que fue ajustado.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Dictado de notas en escritorio: el modelo recibe la transcripcion bruta del ASR y devuelve el texto limpio sin muletillas ni repeticiones, con el manteniendo el formato original de numeros, unidades y rutas en menos de un segundo en Apple Silicon.
- Edicion de correos y mensajes dictados: cuando el usuario corrige en voz alta ("el viernes, no, el lunes") el modelo consolida la frase en una sola y evita reescribir todo el mensaje.
- Transcripcion de reuniones tecnicas: elimina muletillas y repara nombres de herramientas transliteradas al chino, con lo que las notas de ingenieria resultan legibles y buscas.
- Flujos de programacion por voz: preserva rutas de ficheros y fragmentos de codigo literalmente gracias a su conducta de no-chatbot, evitando que el modelo reformule comandos o identificadores.
- Integracion local y sin conexion en VoxDock: con un GGUF Q6_K de ~472 MB y carga de modelo en ~360 ms, cabe en un cliente de escritorio con descarga unica desde un solo repositorio (incluye tokenizer.json).
- Preprocesado de datos ASR para entrenamiento: el modelo puede usarse como normalizador en un pipeline que limpie transcripciones etiquetadas antes de reintroducirlas en un corpus, dado su modo determinista.
- Ayuda a la accesibilidad: entrada de voz para usuarios que dictan en chino o en ingles en un contexto bilinguo, con salida limpia lista para copiar en cualquier campo de texto.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| CER con guardarrail (conjunto V3 held-out, 1500 filas) | 3,61 % | Mejora relativa del -74,0 % frente al ASR bruto |
| Precision de autocorreccion | 100,0 % | Mismo conjunto de evaluacion |
| Tiempo de carga del modelo | ~360 ms | Apple Silicon con Metal y llama-server |
| Latencia P50 en caliente | ~124 ms | Primera llamada ~144 ms; FlashAttention, reutilizacion de prefijo KV y n-gram lookup |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las unicas metricas publicadas son las del conjunto de evaluacion propio descrito arriba.

## Requisitos de hardware

- VRAM estimada para inferencia: el unico peso publicado es Q6_K de ~472 MB, por lo que el modelo cabe en memorias muy reducidas; no se da una cifra oficial de VRAM.
- GPU recomendadas: no disponibles; el autor solo documenta mediciones en Apple Silicon con Metal.
- GPU de consumo: con ~472 MB en Q6_K, cabria en practicamente cualquier GPU de consumo, aunque no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: llama.cpp / llama-server (parametros recomendados en la model card: cache_prompt activado, --cache-reuse 32 y --spec-type ngram-simple); no se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: P50 de ~124 ms en caliente y carga de ~360 ms en Apple Silicon con Metal; el throughput en tokens por segundo no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| VoxDock-Polish-Qwen3-0.6B-GGUF | 596.049.920 | no disponible | Apache-2.0 | Post-correccion ASR y pulido de dictado ZH/EN | GGUF Q6_K en Hugging Face |
| Qwen/Qwen3-0.6B (base) |<｜place▁holder▁no▁25｜> 0,6 mil millones | no disponible | Apache-2.0 | Modelo generalista de texto con modo de razonamiento | Pesos en Hugging Face |
| Otros modelos de correccion ASR (p. ej. ajustes sobre Whisper o modelos de post-procesado) | no disponible | no disponible | no disponible | Correccion de transcripciones | no disponible |

La unica comparacion documentada es con su modelo base Qwen/Qwen3-0.6B: misma licencia y mismo numero de parametros, pero el ajuste fino sustituye la generacion conversacional generalista por una tarea de correccion determinista. No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un ajuste especifico para ZH/EN, el comportamiento fuera de esos idiomas no esta documentado.
- Riesgo de alucinacion: la model card insiste en la conducta de no-chatbot, pero no se detalla el comportamiento del modelo ante entradas ambiguas o no reconocidas por el entrenamiento.
- Limitaciones de contexto e idioma: solo se declaran chino e ingles; la longitud de contexto no esta publicada, lo que impide garantizar dictados largos sin trocear.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo hereda la licencia de Qwen/Qwen3-0.6B, por lo que conviene revisar las condiciones del modelo base.
- Ajuste sesgado a VoxDock: la evaluacion se hace con el considerado "guardarrail" del propio cliente, de modo que las cifras publicadas (CER 3,61 %, autocorreccion 100,0 %) no son directamente comparables con benchmark abiertos.
- Modo de razonamiento: si no se desactiva el prefijo de asistente con etiquetas think vacias, el modelo puede emitir contenido de razonamiento no deseado en un uso de latencia baja.
- Repositorio nuevo y sin validacion de la comunidad: 0 descargas y 0 likes en el momento de la ficha, por lo que la calidad del ajuste solo esta respaldada por la evaluacion del propio autor.
- Recomendaciones de inferencia: la model card indica temperatura 0.0 y top_k 1; usar otros parametros puede degradar la fidelidad de la correccion.

## Enlaces

- Hugging Face: https://huggingface.co/ssshier/VoxDock-Polish-Qwen3-0.6B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
