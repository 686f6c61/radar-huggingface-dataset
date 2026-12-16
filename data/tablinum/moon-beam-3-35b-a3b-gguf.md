# tablinum/Moon-Beam-3-35B-A3B-GGUF

## Resumen

Moon-Beam 3 · 35B-A3B · GGUF es una distribucion cuantizada en formato GGUF de un modelo de lenguaje vision-lenguaje de tipo mezcla de expertos (MoE) con 35B parametros totales y aproximadamente 3B activos por token. Lo publica el usuario tablinum y los pesos derivan del checkpoint de expedient-ai/CTRL-35B-A3B (a su vez post-entrenado sobre Qwen4-35B-A3B); el autor indica que los ficheros son byte-identicos a los GGUFs de CTRL-35B-A3B de la misma cuantizacion, renombrados, sin entrenamiento nuevo.

Su relevancia reside en la extension de contexto: la ventana nativa de 1M tokens se amplia con YaRN x10 hasta 10.485.760 tokens, y se sirve mediante una pila propia llamada terrabeam que combina TurboTerraKV (cache KV cuantizada en 4 o 2 bits en RAM del sistema) y un "session ledger" que recupera pasajes de turnos anteriores. El autor reporta que con un fichero IQ1_S y cache de 2 bits en RAM se puede cargar un contexto de 10M tokens en una GPU RTX A2000 de 12 GB, usando unos 11 GB de VRAM y unos 46 GB de RAM del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) vision-lenguaje, derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (56.376.690.560 parametros en metadatos del Hub) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1M tokens nativa; 10.485.760 tokens con YaRN x10 |
| Tipos de cuantizacion | IQ1_S, IQ2_M, Q4_K_XL, Q8_0 (imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de tipo transformer con capacidad de vision (pipeline image-text-to-text), con 35B parametros totales y unos 3B activos por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamano. Los pesos proceden del checkpoint de expedient-ai/CTRL-35B-A3B, post-entrenado sobre Qwen4-35B-A3B. El autor declara explicitamente que la extension de contexto no implico entrenamiento nuevo: Moon-Beam 3 es una forma de servir el modelo hasta 10M tokens junto con las mediciones asociadas.

Las innovaciones tecnicas destacadas son tres. Primero, la extension de contexto mediante YaRN x10 sobre la ventana nativa de 1M tokens. Segundo, TurboTerraKV, una cache KV cuantizada a 4 o 2 bits almacenada en RAM del sistema, que permite sostener contextos de millones de tokens con VRAM limitada. Tercero, el "session ledger" de terrabeam, un mecanismo de recuperacion de pasajes de turnos anteriores que el autor evalua frente a su desactivacion con los mismos pesos y la misma ventana de 32K.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de imagen y texto (image-text-to-text), con opcion de desactivar vision (`--no-vision`) para liberar recursos en contextos extremos.
- Razonamiento de largo alcance y recuperacion de informacion en conversaciones muy extensas gracias a la ventana de hasta 10M tokens y al session ledger.
- Modo de memoria de sesion con ledger activable o desactivable (`--ledger off`).
- Capacidad de citar y localizar el mensaje concreto que cambio un dato en una conversacion larga (segun el ejemplo de la model card sobre plazos modificados).
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Analisis de hilos de proyecto muy largos: con hasta 10M tokens de contexto y el session ledger, el modelo puede responder preguntas como "cual es el plazo actual y que mensaje lo cambio" sobre conversaciones de meses, citando el turno exacto.
- Asistentes de memoria persistente: el ledger recupera pasajes de turnos anteriores, lo que permite mantener coherencia en sesiones multi-turno extensas sin reenviar todo el historial en cada consulta.
- Procesamiento de documentacion tecnica masiva: la ventana de millones de tokens permite cargar repositorios, especificaciones o manuales completos y hacer preguntas sobre ellos en una sola pasada.
- Revision de imagenes con contexto: al ser un modelo vision-lenguaje, puede analizar capturas, diagramas o documentos escaneados junto a un historial textual largo.
- Despliegue en hardware modesto: con el fichero IQ1_S y cache de 2 bits en RAM, un contexto de 10M tokens cabe en una GPU de 12 GB (RTX A2000) con unos 46 GB de RAM del sistema, lo que habilita casos de uso de contexto extremo en estaciones de trabajo.
- Evaluacion de agentes de memoria: el autor lo usa como banco de pruebas para medir el efecto del ledger en tareas de memoria (LongMemEval-S, Staircase, WorkBench), util para investigadores que comparan arquitecturas de harness.
- Chat conversacional general en ingles con cuantizacion Q4_K_XL o Q8_0 en GPUs de 32-48 GB para maxima fidelidad.

## Benchmarks y rendimiento

Los datos publicados en la model card son mediciones del autor con su harness (terrabeam), no resultados estandar de terceros:

| Benchmark | Ledger off | Ledger on | Notas |
|---|---:|---:|---|
| LongMemEval-S | 93/500 | 272/500 | Mismos pesos, ventana de 32K |
| Staircase (precision) | 45,0% | 86,7% | Run de 8M tokens |
| LongMemEval-S (porcentaje) | 18,6% | 54,4% | Mismos pesos, 32K |
| WorkBench | 73,1% | 87,0% | Mismos pesos, 32K |
| PLE (dev) | 29/29 tareas completadas | 29/29 tareas completadas | Resultados finales parcialmente disponibles en la model card |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar. El autor menciona comparativas con Qwen4 en la seccion "Released weights and upstream Qwen4" y resultados de GPQA Diamond, LoCoMo y AA-LCR v1.1, pero los valores numericos no aparecen en el extracto proporcionado.

## Requisitos de hardware

- VRAM estimada segun fichero: IQ1_S 21,3 GB de pesos (recomendado para GPUs de 12-16 GB), IQ2_M 26,6 GB (GPUs de 24 GB), Q4_K_XL 36,2 GB (GPUs de 32 GB), Q8_0 60,0 GB en dos partes (GPUs de 48 GB o mas).
- Medicion concreta del autor: en una RTX A2000 de 12 GB, el fichero IQ1_S con cache de 2 bits en RAM carga un contexto de 10.485.760 tokens en 48 s, con 10.994 MiB de VRAM y unos 46 GB de RAM del sistema para la cache (mas la tabla de n-gramas).
- GPUs recomendadas: RTX A2000 12 GB (contexto extremo con IQ1_S), GPUs de 24 GB (IQ2_M), GPUs de 32 GB (Q4_K_XL), GPUs de 48 GB o superiores (Q8_0).
- Opciones de despliegue: la model card documenta terrabeam (`terrabeam run tablinum/Moon-Beam-3-35B-A3B-GGUF`) como harness de referencia, con seleccion automatica de GGUF y ventana de contexto hasta 1M tokens segun hardware. No se detalla compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible, aunque el formato GGUF es compatible con el ecosistema llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Moon-Beam 3 35B-A3B GGUF | 35B totales, ~3B activos | 1M nativo, 10,48M con YaRN x10 | Apache 2.0 | GGUF en Hugging Face (tablinum) |
| expedient-ai/CTRL-35B-A3B | 35B totales, ~3B activos | No disponible | No disponible | Hugging Face; pesos identicos a Moon-Beam 3 |
| Qwen4-35B-A3B | 35B totales, ~3B activos | No disponible | No disponible | Hugging Face; modelo base upstream |

Moon-Beam 3 no es un modelo entrenado desde cero sino una distribucion cuantizada y un metodo de servicio de CTRL-35B-A3B; la comparativa con modelos de otros autores de la misma categoria (por ejemplo, otros MoE de ~35B con contexto largo) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta documentado.
- Los pesos son byte-identicos a los GGUFs de CTRL-35B-A3B; cualquier limitacion del modelo base aplica igualmente.
- La extension a 10M tokens depende de YaRN x10 y de TurboTerraKV; no hay entrenamiento nuevo detras, por lo que la degradacion en ventanas extremas debe validarse en la tarea concreta.
- El contexto de 10M tokens exige unos 46 GB de RAM del sistema para la cache en el caso medido, ademas de la VRAM; no es un despliegue de bajo coste en memoria total.
- Las mediciones de benchmarks publicadas usan un harness propio del autor y una sola prueba por tarea en algunos casos, lo que limita la comparabilidad con resultados de terceros.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el caso de uso de citar mensajes concretos debe verificarse con el ledger activado.
- Licencia Apache 2.0: permite uso comercial, pero las obligaciones de atribucion y las condiciones del modelo base upstream deben comprobarse antes de produccion.
- Vision: el modo vision puede desactivarse para ahorrar recursos, lo que implica que en contextos extremos se pierde la capacidad multimodal.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/Moon-Beam-3-35B-A3B-GGUF
- Modelo base: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- GGUFs del modelo base: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF
- Modelo upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper: https://tablinum-memory-belongs-to-the-harness.static.hf.space/paper/index.html
- PDF del paper: https://huggingface.co/spaces/tablinum/memory-belongs-to-the-harness/resolve/main/paper/memory-belongs-to-the-harness.pdf
- Ficheros GGUF: https://huggingface.co/tablinum/Moon-Beam-3-35B-A3B-GGUF/tree/main
- arXiv referenciado en tags: arxiv:2504.19874
