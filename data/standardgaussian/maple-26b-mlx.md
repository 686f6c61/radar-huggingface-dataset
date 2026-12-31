# standardgaussian/maple-26b-mlx

## Resumen

Maple for Apple Silicon (`maple-26b-mlx`) es la edicion en formato MLX del modelo `standardgaussian/maple-26b`, un modelo multimodal de texto e imagen de arquitectura Mixture-of-Experts con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token. Lo publica el usuario Standard Gaussian y esta derivado de `google/gemma-4-26B-A4B-it`. Su proposito es ejecutar inferencia local privada sobre hardware Apple Silicon aprovechando la memoria unificada de los chips de Apple.

Su relevancia inmediata radica en el esquema de cuantizacion mixta en una sola pasada desde bfloat16: mantiene los caminos densos (atencion, MLP compartidas, embeddings) en 8 bits, los 30 routers MoE sin cuantizar y los 356 tensores del codificador de vision SigLIP en bfloat16 exacto, mientras comprime los 3.840 expertos enrutados a 4 bits. El resultado ocupa unos 16,6 GB en disco y pico alrededor de 16,5-17,1 GB de memoria unificada con contexto de 8K, lo que permite cargarlo en Macs con 24 GB o mas.

Incluye ademas un borrador de decodificacion especulativa de 66 MiB (`drafter/`) pensado para el motor Metal propio de Standard Gaussian, Spruce, con el que el autor reporta 76-150 tok/s en un Apple M5 Pro de 48 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia Gemma 4) con codificador de vision SigLIP |
| Parametros totales | 26B (segun la model card del autor) |
| Parametros activos | ~4B por token |
| Longitud de contexto | no disponible de forma explicita; el autor reporta mediciones a 8K de contexto |
| Tipos de cuantizacion | Mixta: 4-bit (gs=64) en expertos MoE; 8-bit (gs=64) en atencion, embeddings y MLP compartidas; bfloat16/fp32 en routers y layer norms; bfloat16 en vision; fp16 en el drafter |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (biblioteca `mlx`); incluye subdirectorio `drafter/` |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 26.000 millones de parametros con aproximadamente 4.000 millones activos. Segun la model card, los 30 routers MoE seleccionan entre expertos enrutados (se indica 128 expertos por capa, 3.840 tensores de expertos en total). Los bloques de atencion y las MLP densas compartidas se repiten a lo largo de 30 capas. El modelo es multimodal: incorpora un codificador de vision nativo de 356 tensores, que el autor identifica como SigLIP, y que en esta edicion se preserva en bfloat16 sin cuantizar.

No hay datos disponibles en la informacion proporcionada sobre el numero de tokens de pretraining, la composicion del dataset ni las fases de post-entrenamiento del modelo base `maple-26b`. Si se indica que esta post-entrenado a partir de `google/gemma-4-26B-A4B-it` y cuantizado al formato MLX en una sola pasada desde bfloat16. Como innovacion tecnica destacable, la cuantizacion mixta evita la degradacion de razonamiento, uso de herramientas y codigo multietapa que el autor atribuye a la cuantizacion uniforme a 4 bits, y el repositorio incluye un drafter para decodificacion especulativa optimizada para el motor Spruce.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento de varios pasos con modo `thinking` opcional: el chat template emite el rastreo de razonamiento dentro de etiquetas think (`enable_thinking=True`).
- Generacion de codigo (ejemplos de Python en la model card) y resolucion de problemas matematicos.
- Comprension de imagen y texto (`pipeline_tag: image-text-to-text`) mediante el codificador de vision SigLIP integrado.
- Uso interactivo con `mlx-lm` y `mlx-vlm` para texto y vision respectivamente.
- Decodificacion especulativa de arbol sin perdida con el drafter incluido y Spruce.
- El autor menciona soporte de tool calling y de razonamiento multietapa en la descripcion del modelo, aunque no detalla el esquema de function calling.
- No se declaran capacidades de audio.

## Casos de uso

- Asistente local privado en Mac: carga completa en memoria unificada de 24 GB o mas con `mlx-lm` o Spruce, sin trafico a la nube, adecuado para entornos donde los datos no pueden salir del dispositivo.
- Analisis de capturas y documentos visuales: con `mlx-vlm` se puede pasar una imagen y pedir descripcion, extraccion de texto o resumen de una pantalla, gracias al codificador SigLIP preservado en bfloat16.
- Asistencia de programacion con baja latencia: el modelo mantiene atencion y MLP densas en 8 bits, lo que segun el autor evita el deterioro en codigo; con Spruce y decodificacion especulativa alcanza 107-150 tok/s en tareas de codigo en un M5 Pro.
- Generacion determinista para automatizacion: con temperatura 0.0 el model card recomienda el modelo para codigo y uso de herramientas deterministas, util en pipelines de transformacion de texto o enrutado de peticiones.
- Prototipado de agentes multietapa en portatil: el modo de razonamiento (`enable_thinking=True`) permite trazas intermedias en etiquetas think para depurar cadenas de decision en agentes de prueba.
- Servidor de desarrollo en equipo de investigacion con Macs: el autor mide carga en frio de unos 4 segundos y time-to-first-token en caliente de unos 93 ms a 8K con Spruce, lo que permite ciclos de iteracion cortos en experimentos locales.
- Redaccion de prosa con contexto largo: las mediciones a 8K muestran ~76 tok/s en prosa abierta, suficiente para tareas de resumen o edicion de documentos extensos en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las unicas cifras de rendimiento del repositorio son mediciones de throughput y memoria del autor, no comparaciones con benchmarks academicos:

| Medicion | Valor |
|---|---|
| Memoria unificada pico (contexto 8K) | 16,5-17,1 GB |
| Carga en frio con `mlx-lm` | ~4 s |
| Throughput con `mlx-lm` en M5 Pro (48 GB) | ~62-65 tok/s |
| Throughput con Spruce + drafter en M5 Pro (48 GB) | ~76-150 tok/s |
| Throughput en prosa abierta a 4K con Spruce | ~76 tok/s |
| Time-to-first-token en caliente a 8K con Spruce | ~93 ms |

## Requisitos de hardware

- Memoria unificada pico estimada: 16,5-17,1 GB a contexto de 8K, segun la model card.
- Macs Apple Silicon con 24 GB o mas; el autor recomienda 32, 48 o 64 GB o superiores para mayor comodidad.
- No es compatible con GPU NVIDIA ni AMD: formato MLX y motor Metal exclusivamente para Apple Silicon.
- Tamaño del repositorio: 16,6 GB en disco.
- Despliegue: `mlx-lm >= 0.32.2` para texto, `mlx-vlm` para vision y Spruce (motor Metal propio con UI de chat y decodificacion especulativa) como via mas rapida.
- Throughput reportado en un Apple M5 Pro de 48 GB: 62-65 tok/s con `mlx-lm` y 76-150 tok/s con Spruce; latencia de primer token en caliente de 93 ms a 8K.
- No hay informacion sobre despliegue en vLLM, TGI, llama.cpp u Ollama, que no son formatos o motores compatibles con los pesos MLX de este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| standardgaussian/maple-26b-mlx (este) | 26B | ~4B | no detallado; mediciones a 8K | Apache-2.0 | MLX para Apple Silicon |
| standardgaussian/maple-26b | 26B | ~4B | no disponible | Apache-2.0 | Pesos completos en bfloat16 |
| google/gemma-4-26B-A4B-it | 26B | ~4B | no disponible | Apache-2.0 | Modelo original; cuantizacion y motores no detallados |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada. Las diferencias verificables son de formato y precision: `maple-26b` contiene los pesos en bfloat16 y `maple-26b-mlx` aplica la cuantizacion mixta y anade el drafter para Apple Silicon.

## Limitaciones y advertencias

- Idioma: solo ingles declarado en la metadata; el rendimiento en castellano no se ha validado y no esta soportado oficialmente.
- Contexto: la longitud maxima de contexto no se indica; las mediciones del autor llegan a 8K y no hay garantia del comportamiento mas alla.
- Alucinacion: no se publican evaluaciones de fidelidad; todo modelo generativo en modo conversacional puede fabricar contenido y el modo de razonamiento genera trazas intermedias que requieren revision.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; hay que mantener el aviso de licencia y la atribucion a Standard Gaussian y a Google (modelo base Gemma 4).
- Dependencia de hardware: los pesos MLX solo funcionan en Apple Silicon con Metal; no se pueden cargar en GPU NVIDIA, CPU x86 ni en la mayoria de servidores cloud.
- Cuantizacion mixta: la model card afirma que preserva calidad frente a la cuantizacion uniforme de 4 bits, pero no se presentan benchmarks publicos que lo cuantifiquen; la calidad tras cuantizar debe validarse en el caso de uso concreto.
- Modelo recien publicado: 0 descargas y 1 me gusta en el momento de la ficha, sin historial de produccion ni evaluaciones independientes.
- El borrador `drafter/` solo lo aprovecha Spruce; con `mlx-lm` se ignora y se pierde el beneficio de la decodificacion especulativa.
- No hay datos sobre sesgos, contenido dañino ni filtros de seguridad aplicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/standardgaussian/maple-26b-mlx
- Modelo base en bfloat16: https://huggingface.co/standardgaussian/maple-26b
- Modelo original Gemma 4: https://huggingface.co/google/gemma-4-26B-A4B-it
- Motor Spruce (de Standard Gaussian): https://github.com/Standard-Gaussian/spruce
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
