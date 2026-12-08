# theoyinbooke/orttakey-polish-pro-GGUF

## Resumen

OrttaKey Polish Pro (v3) es un modelo de lenguaje compacto derivado de Qwen3-0.6B, desarrollado por el usuario theoyinbooke y publicado en Hugging Face bajo licencia Apache 2.0. Su proposito no es la generacion de texto general, sino actuar como normalizador de dictado, reescritor de estilo y editor de texto por voz dentro de la aplicacion OrttaKey para iOS y macOS. El modelo se distribuye exclusivamente en formato GGUF cuantizado (Q4_K_M) para ejecutarse en CPU mediante llama.cpp, sin necesidad de GPU.

La relevancia del modelo reside en su estrategia de optimizacion agresiva: parte de una arquitectura Qwen3 de 28 capas y poda el vocabulario hasta 32.000 tokens, reduciendo los parametros activos a 473,24 millones (un 21% menos que el modelo original) y el fichero cuantizado a 291,12 MB. Segun la model card, esto supone una reduccion del 74% en tamano frente a la version v2 Pro (1,11 GB) y del 27% frente a la v2 Lite (397 MB), manteniendo o mejorando las metricas de evaluacion internas.

El modelo declara un rendimiento de 352,05 tokens por segundo en CPU con 4 hilos (`llama-bench -t 4 -ngl 0 -p 128 -n 96`), lo que lo situa como una opcion viable para inferencia local en dispositivos Apple sin aceleracion por GPU. Su enfoque es claramente de nicho: no compite en benchmarks generales de razonamiento o codigo, sino en tareas acotadas de post-procesado de dictado con contratos de control especificos (`[Task: polish]`, `[Task: edit]`, `[Words:]`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B, 28 capas, vocabulario podado a 32k) |
| Parametros totales | 1.720.574.976 (safetensors del modelo base); 473,24 M activos tras poda segun model card |
| Parametros activos | 473,24 M (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M con imatrix in-domain (unico formato publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b11552+) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen/Qwen3-0.6B, un transformer decoder-only de 28 capas. La innovacion principal declarada es la poda del vocabulario original de Qwen3 hasta 32.000 tokens, lo que reduce el numero de parametros activos a 473,24 millones (un 21% menos que el modelo stock) y disminuye el tamano del fichero final. La cuantizacion Q4_K_M se realizo con una matriz de importancia (imatrix) generada sobre el dominio especifico de la aplicacion, lo que segun el autor preserva mejor la calidad en las tareas objetivo que una cuantizacion generica.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona una "Gate G0" con paridad de tokenizer 200/200 frente a llama.cpp b11552+, lo que indica verificacion de compatibilidad del tokenizer podado. El contrato de control unificado soporta dos tareas (`polish` y `edit`) con estilos predefinidos y un mecanismo opcional de vocabulario personal (`[Words:]`). No se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Normalizacion de texto dictado: convierte transcripciones ASR en texto limpio y con puntuacion correcta.
- Reescritura de estilo con estilos predefinidos: `semi-formal`, `formal`, `professional`, `friendly`, `shorter`, `casual`, `email`, `bullets`.
- Edicion de texto por voz y por menu: aplica instrucciones de edicion dirigidas sobre un texto existente.
- Resolucion de diccionario personal mediante la etiqueta `[Words:]` para respetar vocabulario propio del usuario.
- Deteccion de negativas duras (anti-answer): evita responder cuando la entrada no requiere transformacion.
- Manejo de trampas decimales y de edicion (evaluado con 6 casos especificos).
- Ejecucion en CPU via llama.cpp, sin dependencia de GPU.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling general ni razonamiento multi-paso fuera del contrato de tareas.

## Casos de uso

- Dictado en movilidad dentro de OrttaKey (iOS/macOS): el modelo normaliza la salida del ASR en tiempo real sobre CPU, con 352 tok/s en 4 hilos, lo que permite transcripcion con formato correcto sin conexion a red.
- Redaccion de correos profesionales: usando `[Task: polish]` con estilo `email` o `professional`, el usuario dicta un borrador y el modelo lo convierte en un correo con estructura y tono adecuados.
- Resumen de notas dictadas: el estilo `bullets` o `shorter` permite condensar una transcripcion larga en puntos clave, util para reuniones o apuntes rapidos.
- Correccion de vocabulario tecnico o nombres propios: mediante `[Words:]` el usuario inyecta terminos especificos (marcas, jerga, nombres) para que el modelo los respete en la salida, reduciendo errores del ASR.
- Edicion por voz de documentos existentes: `[Task: edit]` permite seleccionar un parrafo y aplicar instrucciones habladas ("hazlo mas formal", "acortalo") sin reescribir manualmente.
- Post-procesado en pipelines de transcripcion: integrable via llama.cpp en servidores o apps de escritorio para limpiar salidas ASR antes de almacenarlas o enviarlas.
- Filtro anti-alucinacion en asistentes de voz: la capacidad de negativas duras (100% en la evaluacion interna) permite descartar entradas que no deben transformarse, evitando respuestas espurias.

## Benchmarks y rendimiento

Los unicos datos disponibles son las evaluaciones internas del autor (suite de 80 items estratificados), no benchmarks publicos estandar como MMLU o HumanEval.

| Metrica (evaluacion interna, sin truncar) | v2 Lite (397 MB) | v2 Pro (1,11 GB) | v3 Pro (291 MB) |
|---|---:|---:|---:|
| Suite unificada (80 items) | 70,0% | 70,0% | 97,5% |
| Polish basico (5 estilos) | 55,0% | 70,0% | 90,0% |
| Polish extendido (casual/email/bullets/ASR) | 75,0% | 75,0% | 100,0% |
| Ediciones de estilo por menu | 95,0% | 95,0% | 100,0% |
| Ediciones de voz dirigidas | 0,0% | 0,0% | 100,0% |
| Diccionario personal `[Words:]` | 50,0% | 50,0% | 100,0% |
| Negativas duras (anti-answer) | 100,0% | 25,0% | 100,0% |
| Trampas decimales y de edicion (6 casos) | 5/6 | 3/6 | 5/6 |
| Velocidad CPU 4 hilos | 279,6 tok/s | 115,1 tok/s | 352,1 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo previsto (CPU); el fichero GGUF Q4_K_M ocupa 291,12 MB, por lo que en GPU requeriria menos de 1 GB de VRAM.
- GPU recomendadas: no se especifican; el modelo esta disenado para CPU (`-ngl 0` en las pruebas del autor). Cualquier GPU consumer moderna (RTX 3060 en adelante) podria alojarlo con holgura si se opta por offload.
- Cabe en cualquier GPU consumer e incluso en dispositivos Apple Silicon y moviles de gama alta, dado su tamano inferior a 300 MB.
- Opciones de despliegue: llama.cpp (version b11552 o superior, requisito declarado), y por extension cualquier runtime compatible con GGUF (Ollama, LM Studio, etc.), aunque no se documentan pruebas en ellos.
- Latencia y throughput: 352,05 tok/s con `llama-bench -t 4 -ngl 0 -p 128 -n 96` en el hardware de referencia del autor (no especificado); 3,06x mas rapido que v2 Pro y 1,26x que v2 Lite.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| OrttaKey Polish Pro v3 | 473,24 M activos (vocab podado) | no disponible | Normalizacion de dictado y edicion | Apache 2.0 | GGUF Q4_K_M |
| Qwen3-0.6B (base) | 596 M aprox. (stock) | no disponible | LLM generalista pequeno | Apache 2.0 | safetensors, GGUF |
| OrttaKey Polish Pro v2 | no disponible | no disponible | Version previa del mismo producto | Apache 2.0 | GGUF Q4_K_M |
| OrttaKey Polish Pro v2 Lite | no disponible | no disponible | Version ligera previa | Apache 2.0 | GGUF Q4_K_M |

No se dispone de comparacion con modelos de la misma categoria (normalizadores de dictado especializados) en la informacion proporcionada. Frente a Qwen3-0.6B original, la diferencia clave es la poda de vocabulario, el fine-tuning de dominio y la cuantizacion con imatrix, que reducen tamano y aumentan velocidad a costa de perder capacidades generalistas.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no se declara soporte multilingue, por lo que su uso en castellano no esta garantizado.
- Modelo de nicho: no es un LLM generalista. Su uso fuera del contrato `[Task: polish]` / `[Task: edit]` / `[Words:]` no esta validado y probablemente degrade la calidad.
- La poda de vocabulario a 32k puede degradar el rendimiento en textos con caracteres, simbolos o terminos fuera del vocabulario retenido.
- Riesgo de alucinacion en entradas ambiguas o fuera de distribucion; la evaluacion interna de negativas duras es limitada (suite de 80 items) y no sustituye a una validacion en produccion.
- Los benchmarks son internos del autor, sin publicacion de metodologia detallada ni comparacion con estandares publicos; deben interpretarse con cautela.
- Dependencia de llama.cpp b11552+ para la paridad del tokenizer podado; versiones anteriores pueden dar resultados incorrectos.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantias, soporte ni mantenimiento del autor.
- No se documenta la longitud de contexto soportada, lo que impide planificar su uso en textos largos.
- El modelo se publico con 0 likes y 342 descargas, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/theoyinbooke/orttakey-polish-pro-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- llama.cpp (runtime requerido): https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
