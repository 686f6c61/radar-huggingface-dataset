# notfakerv/RV-Cyber-Mini-1

## Resumen

RV Cyber Mini 1 es un ajuste fino orientado a generacion de codigo sobre Inkling 2 Mini, un modelo de mezcla de expertos (MoE) desarrollado originalmente por Thinking Machines Lab. El autor, notfakerv, parte de una variante "abliterated" (WSP v3) del modelo base y aplica un adaptador LoRA de rango 8 sobre las proyecciones de atencion de las capas 18 a 23, con el objetivo de que el modelo devuelva codigo ejecutable dentro de un presupuesto de generacion limitado.

El modelo se distribuye exclusivamente en formato GGUF cuantizado Q4_K_M (17,48 GB), pensado para ejecutarse en llama.cpp y LM Studio, e incluye un proyector de vision opcional en F16 (639 MB). Con 26.070 millones de parametros totales y una arquitectura propietaria denominada `inkling2_loop` (MoE segun los tags del repositorio), el modelo declara una ventana de contexto de 200.000 tokens en el perfil de referencia probado con dos RTX 3090.

La relevancia de esta ficha es acotada: se trata de un modelo con cero descargas y cero likes en el momento de la consulta, con una evaluacion local de solo 32 tareas y un resultado estadisticamente no concluyente (p = 0,065). Es util como ejemplo de ajuste fino de bajo rango sobre un MoE abliterated para tareas de codigo, pero no debe considerarse un modelo validado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (mixture-of-experts segun tags del repositorio; detalles internos no disponibles) |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 200.000 tokens en el perfil de referencia (redondeado a 200.192, repartido en cuatro slots) |
| Tipos de cuantizacion | Q4_K_M (pesos de texto); F16 (proyector de vision) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repositorio de 18,1 GB |
| Modelo base | thinkingmachines/Inkling-2-Mini y notfakerv/Inkling-2-Mini-Abliterated-WSP-GGUF |
| Dataset de ajuste | kaushik-harsh-99/Uncensored-SFT-v2 (subconjunto filtrado) |
| Paso de entrenamiento | 29.691 sobre 475.049 ejemplos supervisados |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base, identificada en el runtime como `inkling2_loop` y etiquetada como mezcla de expertos. No se dispone de informacion publica sobre el numero de expertos, la dimension oculta, el numero de capas ni el mecanismo exacto de enrutamiento. El ajuste fino consistio en un adaptador LoRA de rango 8 dirigido a las proyecciones de atencion de las capas 18 a 23, partiendo de la variante WSP v3 del modelo abliterated. Posteriormente se aplicaron dos ediciones adicionales de pesos: una atenuacion de determinadas direcciones del adaptador y un ajuste de tres filas de la proyeccion de salida para favorecer una respuesta visible acompanada de un bloque de codigo.

El entrenamiento supervisado uso 475.049 ejemplos y alcanzo el paso 29.691. La calibracion para codigo empleo tareas de entrenamiento de MBPP. El autor declara que los 704 tensores del GGUF evaluado y la plantilla de chat son identicos a los del modelo publicado; solo cambiaron el nombre y la descripcion de la release. No se documenta uso de RLHF, DPO ni decodificacion especulativa con modelo borrador: el perfil de referencia emplea prompt lookup por n-gramas (`--spec-type ngram-simple`, tamano n = 12, m = 16, maximo 16 tokens de borrador) sin draft model adicional.

## Capacidades

- Generacion de codigo en Python, JavaScript y SQLite, con enfasis en devolver funciones ejecutables dentro de un presupuesto de generacion acotado (media de 218 tokens generados en la evaluacion del autor).
- Generacion de texto conversacional en ingles.
- Razonamiento previo a la respuesta: el modelo puede emitir etiquetas think antes del codigo, aunque la evaluacion solo califico el codigo visible.
- Vision: se incluye un proyector multimodal F16 opcional (`mmproj-RV-Cyber-Mini-1-F16.gguf`), aunque el autor indica que la vision quedo fuera de la evaluacion de codigo.
- Edicion de ficheros con prompt lookup: el runtime busca una secuencia de 12 tokens coincidente en la peticion y propone hasta 16 tokens siguientes, verificados por el modelo.
- Soporte de tool calling y de agentes multi-paso: no verificado. El autor senala explicitamente que el tool calling quedo fuera de la evaluacion.
- Capacidades multilingues: limitadas al ingles segun la model card y los metadatos.

## Casos de uso

- Generacion de funciones utilitarias en Python: el modelo esta calibrado para producir una funcion completa en un unico bloque de codigo con un limite de 768 tokens, lo que encaja en tareas como parseo de logs, validacion de datos o transformacion de ficheros.
- Edicion incremental de codigo existente: el perfil de referencia usa prompt lookup por n-gramas, que acelera la reescritura de ficheros donde la mayor parte del contenido se repite; en la prueba del autor, una edicion JavaScript alcanzo 111,6 tokens/s y coincidio exactamente con el fichero esperado.
- Generacion de consultas y esquemas SQLite: el modelo fue evaluado en tareas de SQLite (4 de 8 superadas), por lo que es adecuado para prototipado de consultas, no para migraciones criticas sin revision.
- Asistencia de codigo en local con LM Studio: el repositorio incluye un perfil de configuracion JSON para dos RTX 3090, lo que permite desplegar el modelo en estaciones de trabajo sin conexion a servicios externos.
- Tareas de refactorizacion acotada en JavaScript: con 8 de 8 tareas superadas en la evaluacion del autor, es el lenguaje con mejor resultado declarado dentro de un conjunto pequeno de pruebas.
- Analisis de imagenes con el proyector opcional: al incluir un `mmproj` F16, el modelo puede procesar entradas visuales en llama.cpp, aunque sin garantias de calidad al no haberse evaluado esa capacidad.
- Experimentacion e investigacion sobre ajuste fino de MoE abliterated: el repositorio documenta el proceso (LoRA rango 8, edicion de pesos, calibracion con MBPP) y facilita reproducir o auditar el pipeline.

## Benchmarks y rendimiento

El autor publica una evaluacion local propia de 32 tareas (16 de Python, 8 de JavaScript, 8 de SQLite), con una respuesta greedy por tarea, limite de 768 tokens incluyendo razonamiento y calificacion solo del codigo visible. Cada solucion debia superar todas las comprobaciones de la tarea.

| Variante | Python | JavaScript | SQLite | Total | Tokens generados (media) |
|---|---:|---:|---:|---:|---:|
| Antes de la segunda edicion | 7/16 | 4/8 | 5/8 | 16/32 | 561 |
| RV Cyber Mini 1 | 11/16 | 8/8 | 4/8 | 23/32 | 218 |

Nueve tareas mejoraron y dos empeoraron (preservacion del caso en cabeceras HTTP y seleccion de las columnas SQL solicitadas). El test exacto pareado bilateral dio p = 0,065, por lo que el resultado no es estadisticamente concluyente. El autor advierte que la suite es pequena, sensible al presupuesto de tokens y que no establece rendimiento en repositorios grandes ni en tareas de ciberseguridad.

Rendimiento de inferencia declarado en el perfil de referencia (dos RTX 3090, runtime CUDA 12 de llama.cpp 2.86.1 en Linux, flash attention desactivado, cache KV en F16, batch 512, microbatch 64):

| Escenario | Throughput |
|---|---:|
| Tres prompts cortos de codigo tras recargar el perfil | 80,0 tokens/s agregados |
| Edicion JavaScript que preserva la mayor parte de la entrada | 111,6 tokens/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa 17,48 GB y el autor advierte que el tamano excluye buffers del runtime y la cache de contexto. Con 200.000 tokens de contexto y cache KV en F16, el requisito crece de forma significativa; para GPUs de 24 GB conviene reducir contexto.
- GPU recomendadas: el perfil de referencia usa dos RTX 3090 de 24 GB con reparto 6:43 entre ambas. No se documenta soporte verificado en A100 ni H100.
- GPU de consumo: no cabe en una unica GPU de 24 GB con contexto largo; en configuracion de dos GPU de 24 GB si. Para una sola GPU de 24 GB habria que reducir drasticamente el contexto o la cuantizacion (no se publican otras cuantizaciones).
- Opciones de despliegue: llama.cpp (runtime CUDA 12 2.86.1 probado), LM Studio (perfil incluido), y cualquier runtime que soporte la arquitectura `inkling2_loop`. vLLM, TGI y Ollama no estan verificados en la informacion disponible.
- Latencia y throughput: 80,0 tokens/s agregados en tres prompts cortos y 111,6 tokens/s en una edicion JavaScript con prompt lookup, medidos en el hardware de referencia.
- Almacenamiento: repositorio de 18,1 GB; el modelo de texto son 17,48 GB y el proyector de vision 639 MB.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables en la informacion proporcionada. El propio modelo base (thinkingmachines/Inkling-2-Mini) es el unico punto de referencia documentado, y el autor solo compara contra una variante intermedia del mismo ajuste (16/32 frente a 23/32 en la suite local). Cualquier comparacion con modelos de codigo de tamano similar requeriria ejecutar la misma suite, algo que no se ha hecho.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Resultado en suite local |
|---|---|---|---|---|---|
| RV Cyber Mini 1 | 26,07 mil millones | 200.000 | Apache 2.0 | GGUF en HF | 23/32 |
| Variante previa (antes de la segunda edicion) | 26,07 mil millones | 200.000 | Apache 2.0 | no publicada | 16/32 |
| Inkling 2 Mini (base) | no disponible | no disponible | no disponible | HF | no evaluado en la suite |

## Limitaciones y advertencias

- El modelo base fue modificado para reducir rechazos (variante abliterated); puede producir respuestas inseguras o incorrectas. El autor recomienda revisar y probar el codigo generado en un entorno aislado.
- Riesgo de alucinacion en codigo: la evaluacion solo califico el codigo visible y exigio superar todas las comprobaciones, pero 9 de 32 tareas fallaron en la version publicada.
- Regresiones documentadas: perdida del caso en cabeceras HTTP y seleccion incorrecta de columnas SQL solicitadas.
- El resultado de la evaluacion no es estadisticamente significativo (p = 0,065) y la suite es pequena (32 tareas, una respuesta greedy por tarea).
- Sensibilidad al presupuesto de tokens: el autor advierte que el resultado depende del limite de 768 tokens; con otros limites el comportamiento puede variar.
- Comportamientos no verificados en esta release: formato de respuesta, recall multi-turno, vision y tool calling. El autor senala que pruebas de entrenamiento anteriores encontraron fallos en formato de respuesta y recall multi-turno.
- Idioma: solo ingles declarado. No hay soporte documentado de castellano.
- Contexto: los 200.000 tokens del perfil de referencia se probaron con entradas mas cortas; no hay validacion de rendimiento con contextos realmente largos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de un base abliterated y de un dataset denominado "Uncensored-SFT-v2"; conviene revisar el fichero NOTICE y las obligaciones de atribucion antes de desplegarlo.
- Madurez: cero descargas y cero likes en el momento de la consulta; sin validacion independiente por terceros.
- No apto para tareas de ciberseguridad pese al nombre "Cyber": el autor lo declara explicitamente fuera del alcance de la evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/notfakerv/RV-Cyber-Mini-1
- Fichero de pesos Q4_K_M: https://huggingface.co/notfakerv/RV-Cyber-Mini-1/resolve/main/RV-Cyber-Mini-1-Q4_K_M.gguf
- Proyector de vision F16: https://huggingface.co/notfakerv/RV-Cyber-Mini-1/resolve/main/mmproj-RV-Cyber-Mini-1-F16.gguf
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante WSP v3 (abliterated): https://huggingface.co/notfakerv/Inkling-2-Mini-Abliterated-WSP-GGUF/tree/82c333ed4824530898389d62477fbfec535cf85d
- Dataset de ajuste: https://huggingface.co/datasets/kaushik-harsh-99/Uncensored-SFT-v2
- Licencia Apache 2.0: https://huggingface.co/notfakerv/RV-Cyber-Mini-1/blob/main/LICENSE
- Atribucion y cambios: https://huggingface.co/notfakerv/RV-Cyber-Mini-1/blob/main/NOTICE
- Detalles de build: https://huggingface.co/notfakerv/RV-Cyber-Mini-1/blob/main/provenance.json
- Sumas de verificacion SHA-256: https://huggingface.co/notfakerv/RV-Cyber-Mini-1/blob/main/SHA256SUMS
