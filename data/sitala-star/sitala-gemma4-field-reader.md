# sitala-star/Sitala-Gemma4-Field-Reader

## Resumen

Sitala Gemma 4 Field Reader es un adaptador LoRA entrenado sobre google/gemma-4-E2B-it, orientado especificamente a la lectura extractiva de documentos: responde preguntas formuladas sobre pasajes numerados y cita explicitamente los pasajes que utiliza como evidencia. Lo publica el autor bajo el seudonimo sitala-star, presentandolo como un proyecto asistido por IA. El modelo resuelve un problema concreto: la lectura offline de documentos en ingles con trazabilidad de fuentes, un escenario habitual en entornos sin conectividad o con requisitos de auditoria.

La relevancia tecnica del release esta en que incluye exactamente el adaptador LoRA empleado en las pruebas reportadas, distribuido tanto en formato GGUF para llama.cpp como en safetensors, junto con la base Q4_K_M fijada por hash SHA-256 para reproducir la configuracion evaluada. El entrenamiento combina 144 pasos supervisados iniciales con 240 actualizaciones de preferencia mediante SimPO mas un objetivo supervisado de respuesta.

El adaptador hereda la arquitectura completa del modelo base, que Google describe con 2.3B de parametros efectivos y aproximadamente 5.1B totales incluyendo embeddings. El repositorio del adaptador ocupa practicamente 0 GB y declara 2.400.256 parametros en safetensors, correspondientes unicamente a los pesos del LoRA. La licencia es Apache-2.0, con materiales derivados de SQuAD bajo CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (google/gemma-4-E2B-it) |
| Parametros totales | 2.400.256 en el adaptador; el modelo base reporta unos 5.1B totales incluyendo embeddings |
| Parametros activos | no disponible (el modelo base reporta 2.3B efectivos) |
| Longitud de contexto | 4096 tokens en la configuracion de ejecucion documentada (`-c 4096`) |
| Tipos de cuantizacion | GGUF Q4_K_M para la base; adaptador en GGUF y safetensors |
| Idiomas soportados | ingles (declarado en la model card) |
| Licencia | Apache-2.0 (materiales SQuAD derivados bajo CC BY-SA 4.0) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango aplicado sobre google/gemma-4-E2B-it, revision 4adf15748de9e1a0097b6274cee9c15836c41c37. No modifica la arquitectura del padre: hereda su pila transformer completa y anade los pesos de adaptacion de rango reducido, que suman 2.400.256 parametros. La ejecucion evaluada se realiza con llama.cpp b11046 (revision 60081bb2b5b3294165a4d67c5cbeebe74c868014), cargando la base Q4_K_M de 3.106.738.272 bytes junto al LoRA en GGUF, con temperatura cero, `--jinja` y razonamiento desactivado.

El entrenamiento consta de dos fases: 144 pasos supervisados iniciales y 240 actualizaciones de preferencia que combinan SimPO con un objetivo supervisado de respuesta. El checkpoint se selecciono sobre un conjunto de validacion separado. Los materiales de entrenamiento incluyen archivos ficticios originales y tareas de lectura con atribucion, mientras que el conjunto publico de desarrollo se reservo exclusivamente para evaluar las salidas. El archivo ZIP del release contiene scripts de entrenamiento, identificadores de ejemplos seleccionados, resultados por pregunta y la atribucion de fuentes.

## Capacidades

- Generacion de texto en ingles con formato de respuesta extractiva sobre pasajes numerados.
- Citacion explicita de los pasajes utilizados como evidencia en cada respuesta.
- Reconocimiento y declaracion de informacion ausente en los pasajes proporcionados.
- Lectura de documentos largos y preguntas de comprension sobre los mismos.
- Respuesta a preguntas emparejadas estilo SQuAD sobre articulos fuente disjuntos.
- Ejecucion offline en llama.cpp, sin dependencia de servicios externos.
- Compatibilidad con el modo de razonamiento del modelo base, desactivable mediante `--reasoning off`.
- No se documentan capacidades de tool calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Lectura de documentacion offline en dispositivos sin conectividad: el modelo responde preguntas sobre pasajes numerados y cita la fuente, lo que permite desplegarlo en un telefono Android de 6 GB fisicos (aun pendiente de probar segun el autor) o en portatiles modestos con llama.cpp.
- Auditoria documental con trazabilidad: al citar los pasajes empleados y declarar cuando la informacion no aparece, encaja en flujos donde cada respuesta debe poder verificarse contra el texto fuente.
- Asistencia a lectura de informes y articulos: con 4096 tokens de contexto puede procesar secciones completas y responder preguntas de comprension sobre ellas.
- Extraccion de respuestas en pipelines de procesamiento por lotes: la configuracion con temperatura cero y el binario llama-server permiten servir peticiones reproducibles sobre documentos presegmentados.
- Prototipado de asistentes de lectura en ingles: el adaptador es pequeno (2.4M parametros) y se carga sobre una base cuantizada de unos 3.1 GB, lo que reduce el coste de experimentacion frente a modelos mayores.
- Evaluacion de tecnicas de alineacion: el release incluye scripts de entrenamiento, resultados por pregunta y el LoRA exacto, lo que sirve como referencia reproducible para estudiar SimPO combinado con objetivos supervisados en tareas extractivas.

## Benchmarks y rendimiento

| Modelo | Conjunto publico de desarrollo | Sondas de documentos largos originales | Pares de preguntas SQuAD reservados | Items que citan un pasaje anotado |
|---|---:|---:|---:|---:|
| Gemma 4 E2B original | 39/60 | 8/24 | 40/48 | 38/42 |
| Sitala Gemma 4 SimPO | 40/60 | 20/24 | 35/48 | 37/42 |

Una de las 60 respuestas del modelo SimPO introdujo un numero ausente en la pregunta y los pasajes proporcionados. El conjunto de 48 pares usa articulos fuente disjuntos y puntua evidencia, citas y reconocimiento de informacion ausente. El benchmark se ejecuto con llama.cpp b11046, temperatura cero y una NVIDIA L4. Los archivos del benchmark incluyen todas las salidas, incluidas las fallidas.

## Requisitos de hardware

- VRAM estimada: la base Q4_K_M ocupa 3.106.738.272 bytes (unos 2.9 GiB) mas el LoRA de 2.4M parametros; el conjunto cabe holgadamente en 4 GB de VRAM con contexto de 4096 tokens.
- GPU recomendadas: NVIDIA L4 es la empleada en la evaluacion; cualquier GPU con al menos 4-6 GB de memoria libre deberia ser suficiente.
- GPU de consumo: si, cabe en tarjetas consumer con 6 GB o mas, como RTX 3060, RTX 4060 o superiores; el autor menciona un dispositivo Android fisico de 6 GB aun sin probar con este release.
- Opciones de despliegue: llama.cpp (llama-server con `--lora`, `-c 4096`, `-np 1`, `--jinja`, `--reasoning off`); no se documentan otras opciones como vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles; la unica referencia de hardware es la NVIDIA L4 usada en el benchmark, sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en el benchmark del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sitala Gemma 4 Field Reader | 2.4M en LoRA sobre base de ~5.1B totales | 4096 tokens (configuracion evaluada) | 40/60 desarrollo; 20/24 documentos largos; 35/48 SQuAD | Apache-2.0 | Hugging Face (46 descargas) |
| Gemma 4 E2B original | ~5.1B totales, 2.3B efectivos | no disponible en la informacion | 39/60 desarrollo; 8/24 documentos largos; 40/48 SQuAD | Apache-2.0 | Hugging Face (Google) |
| Alternativas de lectura extractiva de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa solo es posible frente al modelo base, que es el unico con el que el autor publica resultados en el mismo benchmark. El adaptador mejora notablemente en documentos largos (20/24 frente a 8/24) y ligeramente en el conjunto de desarrollo (40/60 frente a 39/60), pero empeora en los pares SQuAD reservados (35/48 frente a 40/48) y en la tasa de citacion de pasajes anotados (37/42 frente a 38/42).

## Limitaciones y advertencias

- El adaptador hereda la arquitectura completa del padre y supera un limite estricto de cuatro mil millones de parametros totales, segun advierte el propio autor.
- Solo soporta ingles; no se declaran otros idiomas.
- Una de las 60 respuestas evaluadas introdujo un numero inexistente en la pregunta y los pasajes, lo que indica riesgo de alucinacion numerica.
- El rendimiento en los pares SQuAD reservados es inferior al del modelo base (35/48 frente a 40/48), por lo que la mejora no es uniforme entre tareas.
- El dispositivo Android de 6 GB y las preguntas selladas del organizador aun no se han probado con este release.
- La licencia Apache-2.0 cubre los pesos, pero los materiales derivados de SQuAD conservan CC BY-SA 4.0 con obligaciones de atribucion que deben respetarse en redistribuciones.
- El repositorio tiene un tamano de 0.0 GB y solo 46 descargas, sin likes, lo que limita la evidencia externa sobre su comportamiento en produccion.
- La configuracion evaluada depende de una base Q4_K_M fijada por hash SHA-256; usar otra cuantizacion o revision puede alterar los resultados reportados.
- No hay datos publicados de latencia, throughput ni comportamiento con tool calling o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sitala-star/Sitala-Gemma4-Field-Reader
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Base Q4_K_M fijada (unsloth): https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF/resolve/0314792d7f1f7e229411f620751375812bb9faf2/gemma-4-E2B-it-Q4_K_M.gguf
- Benchmark oficial del lector: https://github.com/0x94t3z/fieldatlas/tree/08f74c98a0ec0124d434dec7f41ba94fb0f3722b/docs/fieldtest/reader
- SQuAD: https://rajpurkar.github.io/SQuAD-explorer/
