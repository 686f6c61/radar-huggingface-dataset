# vural6634/gpt-oss-120b-biome-hibernation

## Resumen

`gpt-oss-120b-biome-hibernation` es un experimento de poda de expertos (expert pruning) sobre el modelo MoE `openai/gpt-oss-120b`, publicado por el usuario vural6634 (VuralAI) en formato GGUF MXFP4 para llama.cpp. El objetivo es reducir el peso de un modelo de ~120.000 millones de parámetros (59,03 GB en MXFP4) hasta un rango de 23,45-37,69 GB, de modo que pueda ejecutarse en una GPU de 12 GB de VRAM (RTX 3060) acompañada de 32 GB de RAM, sin caer en el swap de disco.

La técnica consiste en perfilar con `imatrix` la distribución de activaciones de los 128 expertos por capa y retirar (hibernar) los expertos fríos: la variante Biome-80 conserva los 80 expertos más activos (~62,5 %) a precisión MXFP4 original, y la variante Biome-48 conserva 48, reduciendo el tamaño a 23,45 GB. Además, el autor documenta ajustes de `ubatch`, cuantización Q8_0 del KV cache y ampliación del caché MoE (`--moe-cache-mib`) para maximizar el throughput en VRAM limitada.

Su relevancia es metodológica: es una demostración reproducible de que la poda selectiva de expertos en MoE puede ofrecer un punto intermedio entre cuantizar agresivamente a 1-2 bits y depender de swap en disco. El modelo es experimental, la licencia es Polyform Noncommercial 1.0.0 (uso no comercial) y los datos publicados son mediciones del propio autor, no evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (derivada de openai/gpt-oss-120b), 128 expertos por capa, 4 activos por token |
| Parametros totales | ~120.000 millones en el modelo base; 45.132.360.192 parametros de pesos completos segun metadatos del Hub para este repositorio |
| Parametros activos | ~5.100 millones por token (4 de 128 expertos por capa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 (experto activo a precision original), Q8_0 para KV cache; GGUF |
| Idiomas soportados | Turco y ingles (segun etiquetas y model card); no disponibles como lista oficial |
| Licencia | polyform-noncommercial-1.0.0 (uso no comercial) |
| Formato de pesos | GGUF (llama.cpp); repo de 65,6 GB; variantes Biome-80 (37,69 GB) y Biome-48 (23,45 GB) |

## Arquitectura y entrenamiento

El modelo base, `openai/gpt-oss-120b`, es un transformer de mezcla de expertos (MoE) con 128 expertos por capa y 4 activos por token, almacenado en formato nativo MXFP4. Este repositorio no reentrena el modelo: aplica una poda estructurada de expertos guiada por perfiles de activación obtenidos con `imatrix`. La observación central del autor es que la frecuencia de activación de los expertos sigue una distribución de Pareto marcada: los 80 expertos más usados concentran de media el 95,2 % de las activaciones en tareas de código y razonamiento en turco.

La innovación es la "hibernación" frente a la cuantización destructiva: en lugar de comprimir todos los expertos a 1-2 bits, los expertos activos se mantienen a precisión MXFP4 intacta y los expertos fríos se eliminan o se degradan. El autor también documenta que la decodificación especulativa con un draft `eagle3-gpt-oss-120b-Q8_0` (0,79 GB) empeoró el rendimiento en el límite de 12 GB de VRAM (1,92 t/s, aceptación 109/344 tokens) porque el draft desplaza al caché MoE; ampliar ese caché resultó más eficaz que el borrador especulativo. Las fases 3 y 4 planteadas (MPO/SVD entre expertos y early-exit por entropía baja) están anunciadas como trabajo futuro, no implementadas.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con modo de pensamiento heredado del modelo base (una nota de la model card menciona un reintento con `--reasoning-budget 0` que desactivó el canal de razonamiento y provocó un error en un acertijo lógico; con el razonamiento activo la variante Biome-80 resolvió el problema).
- Generación y depuración de código, evaluada en las tareas FastAPI, PostgreSQL y bug fixing de las mediciones del autor.
- Resumen de texto en turco (tarea "Turkish Summary" incluida en el conjunto de pruebas).
- Ejecución local en hardware de consumo mediante llama.cpp.
- Capacidades de tool calling y soporte de agentes: derivadas del modelo base, sin verificación independiente en este repositorio.
- Soporte multilingüe limitado al turco y el inglés segun las etiquetas del repositorio.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Asistente de programación local en una RTX 3060: la variante Biome-48 (23,45 GB) cabe en 12 GB de VRAM más 32 GB de RAM sin swap y reporta 22,59 t/s en tareas de corrección de errores, lo que la hace viable para autocompletado y revisión de código sin enviar datos a la nube.
- Atención al cliente en turco e inglés: el modelo base está etiquetado como conversacional y las capacitaciones multilingües declaradas cubren turco e inglés; la ventana de contexto exacta no está publicada, por lo que habría que verificarla antes de producción.
- Prototipado de informes y resúmenes documentales en turco: la tarea de resumen medida reporta 25,51 t/s con Biome-48, lo que permite procesar lotes de documentos en local en una estación de trabajo no comercial.
- Investigación reproducible sobre poda de MoE: los scripts `biome_hibernate.py`, los datos de calibración y los informes de benchmark se publican en GitHub, así que otro equipo puede reproducir la poda con su propio `imatrix` y su propio conjunto de tareas.
- Laboratorio de evaluación de técnicas de memoria para LLM: los datos negativos sobre decodificación especulativa en VRAM limitada (EAGLE-3) sirven de referencia para diseñar configuraciones de llama.cpp con `--moe-cache-mib`, `ubatch` reducido y KV cache Q8_0.
- Educación y demostración: con 45.132 millones de parámetros de pesos y un único servidor llama-server en localhost con interfaz web, el modelo sirve para enseñar cómo funcionan los MoE reducidos sin depender de una GPU de centro de datos.

## Benchmarks y rendimiento

Los únicos datos disponibles son mediciones del autor en una RTX 3060 de 12 GB, 32 GB de RAM y Ryzen 7 5700X, con un conjunto propio de 20 tareas. No son resultados comparables con MMLU, HumanEval o GSM8K.

Comparativa por variante (media de 20 tareas):

| Variante | Tamano | Tiempo de carga | Prompt (t/s) | Generacion (t/s) | Notas |
|---|---:|---:|---:|---:|---|
| MXFP4 original (fase 0) | 59,03 GB | 15,16 s | 4,02 | 2,51 | Desbordamiento a disco/pagefile |
| Biome-80 + cache MoE de 7,5 GB | 37,69 GB | 12,18 s | 6,91 | 4,30 | 18 de 20 tareas a "calidad completa"; mejora de 1,71x en generacion |

Rendimiento por tarea (tokens por segundo):

| Modelo / metodo | Tam. | FastAPI | PostgreSQL | Bug Fix | Turkish Summary |
|---|---:|---:|---:|---:|---:|
| MXFP4 original | 59,03 GB | 2,02 | 2,91 | 2,82 | 1,55 |
| Biome-80 + Top-3 | 37,69 GB | 4,10 | 6,61 | - | - |
| Biome-48 ("Bukalemun") | 23,45 GB | 11,61 (5,75x) | 22,39 (7,69x) | 22,59 (8,01x) | 25,51 (16,46x) |

No se han publicado metricas independientes de MMLU, HumanEval, GSM8K ni de decodificacion especulativa con EAGLE-3: el autor reporta un caso negativo (1,92 t/s, aceptacion 109/344) sin detalle de la tarea. Tampoco se especifica el hardware exacto ni la version de llama.cpp en todas las filas, aunque la model card indica RTX 3060 de 12 GB y 32 GB de RAM.

## Requisitos de hardware

- VRAM: la variante Biome-80 (37,69 GB) se ejecuta con 12 GB de VRAM y 32 GB de RAM; la variante Biome-48 (23,45 GB) cabe sin desbordamiento a disco en el mismo perfil. El ajuste documentado es `ubatch` de 4096 a 1024, KV cache Q8_0 (libera unos 2,5 GB de buffer de computo) y `--moe-cache-mib` ampliado de 4,9 GB a aproximadamente 7,55 GB.
- GPU probada: NVIDIA RTX 3060 de 12 GB. No hay pruebas publicadas en A100, H100, RTX 4090 ni otros modelos.
- RAM: 32 GB en el sistema de referencia; inferior probablemente cause swap y degradacion severa.
- Despliegue: llama.cpp con `llama-server` y un lanzador `.bat` para Windows; el repositorio incluye scripts Python para generar la variante podada a partir del GGUF MXFP4 original y un `imatrix` propio. No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput medidos: carga 12,18 s y generacion de 4,30 t/s para Biome-80; hasta 25,51 t/s en resumen en turco para Biome-48.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-120b-biome-hibernation (Biome-80) | ~120B totales, ~5,1B activos; 37,69 GB en disco | No disponible | 4,30 t/s en 20 tareas (RTX 3060 12 GB), sin benchmark publico de MMLU/HumanEval | Polyform Noncommercial 1.0.0 | Hugging Face (2.280 descargas) |
| gpt-oss-120b original MXFP4 | ~120B totales, ~5,1B activos; 59,03 GB | No disponible | 2,51 t/s en el mismo sistema | Referir a la licencia de openai/gpt-oss-120b | Hugging Face |
| Variante Biome-48 | ~120B totales con 48 expertos por capa; 23,45 GB | No disponible | 11,61-25,51 t/s segun tarea | Polyform Noncommercial 1.0.0 | Incluida en el mismo repositorio |

No se han publicado comparativas con otros MoE podados ni con cuantizaciones GGUF alternativas de gpt-oss-120b. Cualquier comparacion fuera de los datos anteriores estaria sin verificar.

## Limitaciones y advertencias

- Licencia Polyform Noncommercial 1.0.0: prohibido el uso comercial; esto invalida la mayor parte de los estados de produccion empresarial.
- Modelo experimental y de autor individual: no hay evaluacion independiente; los numeros de rendimiento y las afirmaciones de calidad (18 de 20 tareas a "calidad completa") proceden del propio autor y de un conjunto de pruebas propio.
- Poda de expertos: perder 48 o 80 de los 128 expertos por capa puede degradar tareas fuera del dominio de calibracion (codigo y turco); la model card no publica evaluaciones en otros idiomas ni dominios.
- El aviso sobre `--reasoning-budget 0` indica que desactivar el modo de razonamiento produce errores en tareas logicas; un despliegue mal configurado puede dar resultados incorrectos sin avisar.
- Contexto no documentado: no se puede confirmar la ventana maxima ni el comportamiento con prompts largos.
- Uso de 32 GB de RAM como requisito implicito: con menos memoria la variante Biome-80 vuelve a swap y pierde las ganancias.
- Riesgo de alucinacion y sesgos: no evaluados en esta ficha; heredados del modelo base y de los datos de entrenamiento de openai/gpt-oss-120b.
- Idiomas declarados solo turco e ingles; no hay informacion sobre espanol u otros idiomas.
- La model card esta mezclada en turco e ingles y describe fases futuras (MPO, early-exit) no implementadas; no deben considerarse funcionalidades presentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vural6634/gpt-oss-120b-biome-hibernation
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- GitHub del autor (scripts Python, calibracion, benchmarks, documentacion; citado en la model card, URL exacta no disponible): no disponible
- Paper asociado: no disponible
- Demo o blog oficial: no disponible
