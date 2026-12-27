# tera-soft-star/tera-soft-star-v2-GGUF

## Resumen

Tera Soft Star v2 GGUF es una version cuantizada en formato `Q4_K_M` para `llama.cpp` del modelo `tera-soft-star/tera-soft-star-v2`, un ajuste fino de `HuggingFaceTB/SmolLM2-1.7B-Instruct` orientado especificamente a tareas de resumen, reescritura, clasificacion y redaccion de articulos de noticias, con un mecanismo de abstencion reforzado para evitar alucinaciones. Lo publica el usuario `tera-soft-star` y esta pensado para inferencia rapida en CPU con bajo consumo de RAM y sin dependencia de PyTorch.

El modelo base SmolLM2-1.7B-Instruct aporta una arquitectura transformer decoder-only de 1.711.376.384 parametros y una ventana de contexto de 2048 tokens segun la configuracion de ejemplo del propio autor. El cuantizado ocupa 1005,01 MiB (4,93 bits por peso) y reduce el peso en memoria de 3,26 GiB en `f16` a 2,21 GiB de RSS pico.

Su relevancia actual radica en que demuestra un caso de uso muy concreto: un modelo pequeno, con licencia Apache 2.0, capaz de operar en un servidor de 4 nucleos Xeon a 2,30 GHz con AVX2 generando 19,49 tokens por segundo y con una tasa declarada de 20/20 aciertos en la puerta de abstencion. Es una pieza util para pipelines de resumen de noticias en entornos con recursos limitados o sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B-Instruct) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (segun `-c 2048` en la configuracion de ejemplo de `llama-server`) |
| Tipos de cuantizacion | Q4_K_M (4,93 BPW); repo orientado a llama.cpp/GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`tera-soft-star-v2-Q4_K_M.gguf`, 1005,01 MiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `SmolLM2-1.7B-Instruct`, un transformer decoder-only denso de 1.711.376.384 parametros. Sobre ese modelo base se ha realizado un ajuste fino por parte de `tera-soft-star` para producir la version v2, que es la que se cuantiza en este repositorio. El repositorio GGUF no aplica cambios estructurales: es una conversion a `llama.cpp` (build `b13729`) en formato `Q4_K_M` que elimina la dependencia de PyTorch y reduce el peso a 1005,01 MiB con 4,93 BPW.

Segun la model card del autor, el ajuste fino combina un subconjunto publico de `databricks/databricks-dolly-15k` (CC-BY-SA-3.0) con datos propios de Tera News (articulos no reservados de validacion) y pares sinteticos originales bajo CC0-1.0 para identidad, abstencion, reescritura, clasificacion y generacion de JSON. No se indica el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO. Si se documentan pruebas especificas: la auditoria de identidad (n=6) reporta 0/6 fugas del modelo base, con 5 de 6 respuestas coincidentes con la cadena literal "Tera Soft Star" y 1 respuesta con "I was built by Tera for Tera News.". El autor recomienda para la tarea `write_article` usar `repeat_penalty=1.05` y un esquema JSON estricto via `response_format` para evitar JSON incompleto o en bucle.

## Capacidades

- Generacion de texto en ingles con enfoque en resumen (`summarize`), resumen de textos largos (`long_text_summarize`), reescritura (`rewrite`) y clasificacion (`classify`).
- Modo de abstencion (`abstain`) entrenado para declinar cuando no hay informacion suficiente; la model card reporta 20/20 en la puerta dura con n=20.
- Generacion de articulos en JSON validado, pensada para funcionar con gramaticas de esquema estricto en `llama-server`.
- Conduccion conversacional basica heredada de la version instruct del modelo base.
- No se documentan capacidades de vision, audio, razonamiento extendido (etiquetas think), tool calling ni function calling.
- Soporte multilingue limitado al ingles segun los metadatos del repositorio.

## Casos de uso

- Resumen automatico de noticias en redaccion: el modelo genera resumenes de 2 frases limpias sobre textos largos (en la verificacion del autor, 2 de 2 casos en 13,2 s y 14,4 s con dos frases y sin relleno), lo que encaja en un pipeline editorial que procesa piezas de Tera News.
- Resumen con control de alucinaciones en un agregador: la muestra de `summarize` reporta 0,9292 de compuesto medio con 12/12 sin detalles inventados y 0 abstenciones falsas, util para portadas de boletines donde no se pueden publicar cifras inventadas.
- Clasificacion de articulos por tematica o encuadre: la muestra de `classify` alcanza 8/10 con 1,6 s de media por peticion, adecuado para etiquetar flujos de entrada en un CMS.
- Reescritura de titulares y aperturas: la muestra de `rewrite` consigue 9/10 en 2,1 s de media, aplicable a la generacion de variantes para pruebas A/B de titulares.
- Redaccion estructurada de articulos en JSON para sistemas de publicacion: con `response_format` estricto se valido un articulo real de Tera News (id 1798276985493) en 22,65 s frente a 89,3 s en PyTorch `bfloat16`, aproximadamente 3,9 veces mas rapido, lo que permite integrarlo en un servicio HTTP con `llama-server`.
- Servicio de abstencion en asistentes sobre corpus propios: el comportamiento de declinar 20 de 20 veces permite usarlo como filtro barato en CPU para detectar consultas fuera de dominio antes de pasar a un modelo mayor.
- Inferencia en CPU sin GPU en entornos on-premise: con 2,21 GiB de RSS pico y 19,49 tok/s de generacion en 4 hilos, cabe en servidores modestos o portatiles de desarrollo sin CUDA.
- Despliegue local en Ollama: la model card incluye el comando `ollama run hf.co/tera-soft-star/tera-soft-star-v2-GGUF:Q4_K_M` para pruebas de prototipado en estacion de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card si aporta metricas de verificacion de tareas propias y de rendimiento en CPU, que se reproducen a continuacion.

| Prueba | Resultado | Notas |
|---|---|---|
| `abstain` hard gate (n=20) | 20/20 | 0 alucinaciones |
| `summarize` (n=12) | 0,9292 compuesto medio | 12/12 sin detalles inventados, 0 abstenciones falsas, 6-16 s cada uno |
| `long_text_summarize` (n=2) | 2/2 | 13,2 s y 14,4 s, 2 frases limpias |
| `rewrite` (n=10) | 9/10 | 2,1 s de media |
| `classify` (n=10) | 8/10 | 1,6 s de media |
| `identity` audit (n=6) | 0/6 fugas del modelo base | 1,5-2,4 s de media |
| `write_article` JSON (n=4 + articulo real) | Correcto con `response_format` y `repeat_penalty=1.05` | Articulo real en 22,65 s frente a 89,3 s en `bfloat16` (3,9x) |

Rendimiento en CPU con `llama-bench` (Xeon de 4 nucleos a 2,30 GHz con AVX2, `-p 512 -n 64`):

| Hilos | Prompt | Generacion |
|---|---:|---:|
| 1 | 15,57 tok/s | 6,06 tok/s |
| 2 | 30,41 tok/s | 11,44 tok/s |
| 4 | 58,22 tok/s | 19,49 tok/s |

Memoria: RSS en reposo de 2,15 GiB y pico de 2,21 GiB con `--cache-ram 0`, frente a 3,26 GiB con pesos `f16`.

## Requisitos de hardware

- VRAM estimada: no es un modelo orientado a GPU, pero en GPU ocuparia aproximadamente 1,0-1,2 GB de memoria para pesos Q4_K_M mas la cache KV correspondiente a 2048 tokens.
- RAM en CPU: 2,15 GiB en reposo y 2,21 GiB de pico segun la medicion del autor con `--cache-ram 0`.
- GPU recomendadas: no se documentan; el autor lo valida exclusivamente en CPU x86 con AVX2. Cualquier GPU consumer con mas de 2 GB de memoria libre (por ejemplo, GTX 1650 de 4 GB o superior) podria ejecutarlo con `llama.cpp` en modo offload parcial, aunque no hay datos publicados de rendimiento en ese escenario.
- Cabe en GPU consumer: si, segun los calculos de VRAM anteriores, aunque no esta verificado por el autor.
- Opciones de despliegue documentadas: `llama-server` (build `b13729`) y Ollama (`ollama run hf.co/tera-soft-star/tera-soft-star-v2-GGUF:Q4_K_M`). Para el modo `write_article` el autor recomienda `response_format` con esquema JSON estricto y `repeat_penalty=1.05`.
- Latencia y throughput: 19,49 tok/s de generacion y 58,22 tok/s de prompt con 4 hilos en Xeon 2,30 GHz; 6,06 tok/s de generacion con 1 hilo. Para tareas concretas: 1,6 s por clasificacion, 2,1 s por reescritura, 6-16 s por resumen, 22,65 s para un articulo JSON completo en `llama-server`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tera-soft-star-v2-GGUF (Q4_K_M) | 1.711.376.384 | 2048 tokens | apache-2.0 | Hugging Face, GGUF para llama.cpp y Ollama | Ajuste especializado en resumen de noticias, abstencion y JSON |
| HuggingFaceTB/SmolLM2-1.7B-Instruct (base) | 1.711.376.384 | No disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base instruct generalista en ingles; el ajuste de tera-soft-star parte de el |
| tera-soft-star/tera-soft-star-v2 | No disponible | No disponible | apache-2.0 (heredada) | Hugging Face | Version sin cuantizar del mismo modelo; el autor reporta 89,3 s en `bfloat16` frente a 22,65 s del GGUF Q4_K_M |

No se dispone de datos de benchmarks comparativos con otros modelos de tamano similar en la informacion proporcionada, por lo que la comparacion se limita a identidad de parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo especializado en ingles: los metadatos declaran unicamente `en`, por lo que no hay garantia de calidad en castellano ni en otros idiomas.
- Ventana de contexto de 2048 tokens segun la configuracion de ejemplo; los textos largos deben trocearse antes de la inferencia.
- El ajuste fino incluye datos propios del autor (articulos de Tera News y pares sinteticos) cuyas condiciones de reutilizacion no se detallan mas alla de la mencion a CC0-1.0 para los pares sinteticos y CC-BY-SA-3.0 para `databricks-dolly-15k`; conviene revisar la atribucion antes de uso comercial.
- La model card advierte de JSON incompleto o en bucle en la tarea `write_article` si no se aplican `repeat_penalty=1.05` y un esquema JSON estricto.
- Riesgo de alucinacion no eliminado: las metricas de abstencion (20/20) y de resumen sin detalles inventados (12/12) corresponden a conjuntos de prueba pequenos y generados por el propio autor, no a evaluaciones independientes.
- No se documenta comportamiento en tool calling, agentes, razonamiento multi-paso ni modo de pensamiento; no debe asumirse soporte.
- Al ser un cuantizado Q4_K_M existe una perdida de calidad respecto a la version sin cuantizar; la unica verificacion publicada es la del propio autor con su conjunto de pruebas.
- Repositorio sin descargas ni valoraciones en el momento de la consulta (0 descargas, 0 likes), lo que dificulta contrastar la reproducibilidad de los resultados reportados.
- Algunos resultados de busqueda web bajo el termino "tera" corresponden al MMORPG TERA y a una cooperativa francesa homonima; no estan relacionados con este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tera-soft-star/tera-soft-star-v2-GGUF
- Version sin cuantizar: https://huggingface.co/tera-soft-star/tera-soft-star-v2
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Conjunto de datos de ajuste fino publico: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Resultados de busqueda web (no relacionados con el modelo, termino "tera"): https://steamcommunity.com/app/212740/, https://fr.wikipedia.org/wiki/T%C3%A9ra, https://www.jeuxvideo.com/jeux/pc/00029199-tera.htm, https://www.krafton.com/en/games/tera/, https://www.tera.coop/
- Paper, blog del autor, repositorio de codigo y demos: no disponible en la informacion proporcionada.
