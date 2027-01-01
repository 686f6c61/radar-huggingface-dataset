# ProprietaryLegal/Volta-4X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4xV100-SXM2-TP4

## Resumen

Volta-4X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4xV100-SXM2-TP4 es un empaquetado cuantizado y rediseñado de DeepSeek-V4.1-Flash-1214, un modelo MoE de DeepSeek, publicado por el usuario ProprietaryLegal (PLI Labs). Su particularidad es que permite servir los 15.360 expertos enrutados del modelo base desde un único nodo con cuatro Tesla V100-SXM2 de 32 GB (arquitectura Volta, sm70, de 2018), mediante una combinación de cuantización NVFP4/MXFP4, offload a RAM del host y tensor parallelism a 4 vías.

El reto técnico que resuelve es de memoria: los expertos ocupan 260 GiB y las cuatro tarjetas suman 128 GiB, de modo que todos los expertos residen en memoria del sistema, aproximadamente dos quintas partes se mantienen también en GPU y el resto lo calcula la CPU allí donde reside. El repo pesa 421 GB e incluye un drafter DSpark para decodificación especulativa. Es relevante como prueba de concepto de inferencia de modelos MoE de frontera sobre hardware antiguo, pero **no es un checkpoint de propósito general**: los ficheros están troceados y dispuestos para un motor concreto y no se pueden cargar con Transformers, llama.cpp, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer) con expertos enrutados, tablas Engram y drafter DSpark para decodificación especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (15.360 expertos enrutados) |
| Longitud de contexto | 524.288 tokens (hasta 3 chats concurrentes de esa longitud) |
| Tipos de cuantizacion | NVFP4/MXFP4 (4 bits) en expertos; FP8 en seis matrices por capa; copias en 4 bits de tablas Engram |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF (dense.gguf), binarios propios (experts/*.bin, engram.bin) y drafter propio |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek (deepseek-ai/DeepSeek-V4.1-Flash-1214) con 40 capas y 15.360 expertos enrutados. Este paquete no entrena nada: redistribuye los pesos del checkpoint NVFP4 de LibertAIDAI, manteniendo los valores de los expertos con una potencia de dos por cada 32 elementos en lugar de una escala FP8 por cada 16 (sin redondeo), copia las seis matrices por capa en FP8 de DeepSeek y reorganiza las dos tablas Engram (capas 1 y 14) en filas de 144 bytes. Los expertos se reparten en 160 ficheros (40 capas × 4 tarjetas).

El despliegue es híbrido GPU-CPU: los pesos densos (atención, routers, embedding y cabeza) van en `dense.gguf` (7,47 GB); los expertos se enrutan por capa y tarjeta; y la fracción que no cabe en VRAM se ejecuta en CPU con offload. Se incluye un drafter DSpark de 7,93 GB para decodificación especulativa y una tabla de ranking (`coarse-head/`, 55 MB) que el servidor ya no usa desde el 29 de diciembre de 2026.

## Capacidades

- Generación de texto y razonamiento en inglés (tareas de chat multi-turno, código y contexto largo).
- Modo de razonamiento desactivable (la model card reporta tiempos de primera palabra con "thinking off").
- Decodificación especulativa mediante el drafter DSpark incluido.
- Soporte de contexto largo de hasta 524.288 tokens por chat.
- Capacidad de concurrencia: hasta 3 chats simultáneos de 524.288 tokens.
- No incluye la torre de visión: el modelo es solo texto.
- No disponible: soporte de tool calling, agentes o capacidades de audio no documentados en la información disponible.

## Casos de uso

- **Análisis de repositorios completos en un solo prompt**: con 524.288 tokens de contexto, permite cargar el código fuente de un proyecto mediano y hacer preguntas cruzadas sobre él sin trocear en RAG.
- **Chat de atención técnica con coherencia a largo plazo**: la ventana de contexto permite mantener conversaciones de soporte muy extensas (manuales, históricos de incidencia) sin perder el hilo.
- **Generación de código en pipelines locales**: la velocidad medida (132,6 tokens/s en código) y el drafter especulativo permiten usar el modelo como asistente de código en un entorno aislado sin GPU moderna.
- **Razonamiento documental extenso (legal, contractual)**: el modo thinking permite respuestas razonadas sobre documentos largos, aunque en inglés.
- **Evaluación de cuantización NVFP4 en Volta**: el repo sirve como banco de pruebas para investigar la viabilidad de MXFP4/NVFP4 en sm70 y el offload de expertos a CPU.
- **Reproducción de resultados de inferencia híbrida GPU-CPU**: útil para investigación sobre enrutado de expertos y planificación de memoria en sistemas con VRAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos de rendimiento de inferencia reportados por el autor, medidos el 2026-12-26 sobre 4× V100-SXM2 32 GB a 200 W con un Threadripper PRO de 12 núcleos y temperatura 0:

| Metrica | Valor |
|---|---|
| Escritura tras prompts cortos (mediana) | 114–133 tokens/s (132,6 en código) |
| Lectura de prompt de 128K tokens | 6.804 tokens/s (19,1–19,5 s) |
| Primera palabra en follow-up de chat largo (thinking off) | 0,33 s |
| Chats concurrentes (hasta 524.288 tokens cada uno) | 3 |

## Requisitos de hardware

- **GPU**: exactamente 4× Tesla V100-SXM2 de 32 GB en una placa NVLink (protocolo TP4). No es portable a otras tarjetas.
- **Memoria del host**: mínimo 308 GiB de RAM (411 GiB recomendado); 8 núcleos de CPU con AVX2.
- **Almacenamiento**: unos 455 GB en SSD, preferiblemente NVMe.
- **Driver NVIDIA**: entre 550 y 580; entorno Ubuntu 24.04.
- **Cabe en GPU consumer**: no; los ficheros están troceados para este motor concreto y no son compatibles con llama.cpp, Ollama, LM Studio ni Transformers.
- **Despliegue**: exclusivamente con el motor y los kernels del repositorio de GitHub, instalados mediante `scripts/install.sh`.
- **Latencia y throughput**: ver la tabla de benchmarks (de 114 a 133 tokens/s en generación y 0,33 s de latencia al primer token en chat largo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Volta-4X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4xV100-SXM2-TP4 | no disponible (15.360 expertos) | 524.288 | 132,6 tokens/s en código sobre 4×V100 | MIT | Solo motor propio (repo 421 GB) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | no disponible | Checkpoint oficial HF |
| LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4 | no disponible | no disponible | no disponible | no disponible | Pack NVFP4 en HF |

## Limitaciones y advertencias

- **No es un checkpoint estándar**: los ficheros solo los carga el motor del repositorio del autor; incompatible con Transformers, llama.cpp, Ollama y LM Studio.
- **Solo texto**: no incluye la torre de visión del modelo original.
- **Solo inglés**: la tarjeta declara únicamente el idioma `en`.
- **Hardware obligatorio**: requiere 4× V100-SXM2 en placa NVLink y más de 300 GiB de RAM; no es portable a otras configuraciones.
- **Caveats de cuantización**: los expertos usan NVFP4/MXFP4 y las tablas Engram una copia en 4 bits, lo que puede degradar la calidad respecto al checkpoint original en FP8.
- **Riesgo de alucinación**: no documentado; sin benchmarks públicos no es posible cuantificar la pérdida de calidad.
- **Licencia MIT**: permite uso comercial, pero el modelo hereda las condiciones del checkpoint base de DeepSeek (no detalladas en la información disponible).
- **Etiqueta "megaspeed-honeypot"**: el propio autor describe el proyecto como honeypot; conviene verificar el código del motor antes de usarlo en producción.

## Enlaces

- [Hugging Face: modello](https://huggingface.co/ProprietaryLegal/Volta-4X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4xV100-SXM2-TP4)
- [GitHub: motor y scripts](https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-4-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4x32GB-TP4)
- [Checkpoint base DeepSeek](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- [Pack NVFP4 de LibertAIDAI](https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4)
- [PLI Labs](https://proprietarylegal.ai/labs.html)
- [proprietarylegal.ai](https://proprietarylegal.ai)
