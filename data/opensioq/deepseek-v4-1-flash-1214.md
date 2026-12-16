# OpenSiOQ/DeepSeek-V4.1-Flash-1214

## Resumen

OpenSiOQ/DeepSeek-V4.1-Flash-1214 es una redistribución cuantizada del modelo DeepSeek-V4.1-Flash-1214 publicada por el usuario OpenSiOQ bajo el formato propietario SIOQ0001 v0.9.6. No se trata de un entrenamiento nuevo, sino de un empaquetado optimizado para inferencia en hardware de memoria unificada (Apple Silicon con Metal 4.1 NAX) y en sistemas NVIDIA DGX Spark GB10 con paralelismo de tensor TP=2. El repositorio ocupa 1.160 GB e incluye cinco packs con recetas de cuantización distintas, desde 2,1 bpw hasta 2,9 bpw, más un adaptador LoRA de rango 8.

La propuesta técnica se centra en DynaMoE, un esquema de dos niveles que combina un nivel frío en CPT-I8 de solo lectura con un pool caliente de expertos en MXFP4 promovidos de forma asíncrona, y en una calibración por curvatura denominada 2.8bpw-nax con asignación MCKP entre down, gate y up, más ROW_U4_G128 y SHARED_MOE_SEED. El objetivo es reducir la huella de memoria de un modelo MoE de gran tamaño hasta unos 150-195 GiB sin pérdida apreciable de calidad según la suite interna de 228 ítems del autor.

Es relevante porque demuestra que es viable servir un modelo de la clase DeepSeek-V4.1-Flash en equipos de escritorio o estaciones compactas con 256 GiB de memoria unificada, con velocidades de decodificación de decenas de tokens por segundo y de prefill de miles de tokens por segundo, algo impensable con los pesos originales sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según la nomenclatura DynaMoE del autor); arquitectura base no detallada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se evalúa prefill hasta pp32K con NIAH PASS) |
| Tipos de cuantizacion | CPT-I8 (2,9 bpw y 2,8 bpw-nax), MXFP4 (pool caliente DynaMoE), ROW_U4_G128, ROT_H128, SHARED_MOE_SEED; LoRA rango 8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (packs SIOQ0001 v0.9.6) y adaptador LoRA |

## Arquitectura y entrenamiento

La model card describe una arquitectura MoE servida mediante DynaMoE: un nivel frío CPT-I8 con rate_q4=10 y state=12b, y un pool caliente de expertos en MXFP4 con 4.078 expertos calientes que alcanzan una tasa de acierto del 70,8 % con HOT_GIB=72. La receta estática 2.8bpw-nax aplica una asignación MCKP con prioridad down (3,35 bit, 19,05 dB) > gate (2,64 bit, 15,26 dB) > up (2,31 bit, 13,34 dB), más ROW_U4_G128, ROT_H128 y SHARED_MOE_SEED, con 177,33 GiB para el bloque MoE y 17,48 GiB para el tronco sin pérdida.

No se proporcionan datos sobre el entrenamiento original del modelo base: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO. Las innovaciones destacadas son de inferencia y compresión: promoción asíncrona adaptativa de expertos, decodificación cero-copia, árboles de borrador en sombra paralelos (#8021) para decodificación especulativa en sm_121a, y decodificación CUDA sin spill. El adaptador DERISKED-lora aplica 26 módulos de rango 8 con 5,4 MiB en GPU.

## Capacidades

- Generación de texto y razonamiento: la suite de calidad interna incluye MMLU, GSM8K y tareas de instrucción.
- Matemáticas: GSM8K 96/100 en los packs DynaMoE y 2.8bpw-nax; 94/100 en 2.9bpw-nax.
- Generación de código: se reportan velocidades específicas para código (c1_code hasta 102,0 tok/s en M5 Ultra) y para JSON.
- Modo de razonamiento: la suite incluye ítems de instrucción y de razonamiento lógico (LC 8/8).
- Contexto largo: prefill verificado hasta 32K tokens con NIAH PASS.
- Multilingüe: no disponible.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible explícitamente; la suite incluye instrucciones y lógica, pero no se detalla soporte de agentes.
- Visión y audio: no disponible.
- Adaptación ligera: soporte de LoRA rango 8 (DERISKED-lora) verificado en inferencia concurrente con el modelo base.

## Casos de uso

- Inferencia local en estaciones Apple Silicon de 256 GiB o más: el pack 2.8bpw-nax ocupa 194,82 GiB (192,9 GiB cableados) y se carga en 18,4 s en un M5 Ultra de 80 núcleos, con 65,85 tok/s a c=1 y 921,6 tok/s de prefill a 4K, lo que permite servir el modelo en una máquina de sobremesa sin GPU dedicada.
- Servicio de alto rendimiento en clúster compacto NVIDIA: el pack DynaMoE-2.1bpw-sm12x en 2× DGX Spark GB10 con TP=2 alcanza 86,8-89,2 tok/s agregados a c=8 y 2.070 tok/s de prefill a 32K, adecuado para equipos pequeños con cargas concurrentes moderadas.
- Procesamiento de documentos largos: el soporte verificado de NIAH hasta 32K tokens permite resumir, extraer y responder preguntas sobre contratos, informes o código de gran extensión en una sola pasada.
- Generación de código asistida en IDE: las velocidades específicas de código (c1_code 102,0 tok/s en M5 Ultra, 53-55 tok/s en 2× GB10 con árbol de borrador) hacen viable la autocompletación interactiva con latencia de un dígito de segundos por respuesta.
- Evaluación e investigación de técnicas de cuantización: el repositorio incluye cinco recetas comparables (2,1 a 2,9 bpw) con manifiestos SHA256SUMS, útil para reproducir estudios sobre DynaMoE, CPT-I8 y MXFP4.
- Despliegue con adaptadores por dominio: el LoRA DERISKED de 11 MiB (5,4 MiB en GPU) permite especializar el modelo base sin duplicar los pesos, verificado a c=8 con 187,9 tok/s en M5 Ultra y sin errores en TP=2.
- Razonamiento matemático y lógico en entornos con restricciones de memoria: con GSM8K 96/100 y MMLU 87-88/100 en los packs de 2,1-2,8 bpw, es una alternativa para tareas de razonamiento cuando no hay acceso a GPUs de centro de datos.

## Benchmarks y rendimiento

Resultados de la suite interna de 228 ítems del autor (no son benchmarks públicos independientes):

| Pack | 228-item | GSM8K | MMLU | Instr | LC | Sin puntuar |
|---|---:|---:|---:|---:|---:|---:|
| 2.8bpw-nax | 211/228 (92,5 %) | 96/100 | 87/100 | 20/20 | 8/8 | 0 |
| DynaMoE-2.1bpw-nax (HOT_GIB=72) | 211/228 (92,5 %) | 96/100 | 87/100 | 20/20 | 8/8 | 0 |
| 2.9bpw-nax | 210/228 (92,1 %) | 94/100 | 88/100 | 20/20 | 8/8 | 0 |
| DynaMoE-2.1bpw-sm12x | 212/228 (93,0 %) | 96/100 | 88/100 | 20/20 | 8/8 | 0 |

Rendimiento de inferencia reportado:

| Plataforma | Pack | Decodificación | Prefill |
|---|---|---|---|
| M5 Ultra (80 núcleos) | 2.8bpw-nax | 65,85 tok/s c=1; 73,04 tok/s c=4 | 921,6 tok/s pp4K |
| M5 Ultra (80 núcleos) | DynaMoE-2.1bpw-nax | 44,6 tok/s plano; 102,0 c1_code; 115,5 c1_json; 198,3 c=8; 252,3 tok/s c=16 | 2.137 tok/s pp8K; 1.893 tok/s pp32K |
| M5 Ultra (80 núcleos) | 2.9bpw-nax | 167,9 tok/s c=16 | 2.142 tok/s pp8K; 1.902 tok/s pp32K |
| 2× DGX Spark GB10 (TP=2) | DynaMoE-2.1bpw-sm12x | 53,25-55,2 tok/s c=1 (pico 64,4); 90,7-91,5 c=4; 86,8-89,2 tok/s c=8 | 1.905,5-1.967 tok/s pp8K; 2.070 tok/s pp32K |

No hay comparación con modelos externos publicada en la información disponible.

## Requisitos de hardware

- Memoria: los packs estáticos requieren unos 195 GiB cableados; el pack DynaMoE-2.1bpw-nax necesita 151 GiB fríos más un pool caliente de 288 GiB (223 GiB cableados con HOT_GIB=72). En conjunto, se recomienda un mínimo de 256 GiB de memoria unificada.
- Apple Silicon: requiere Metal 4.1 NAX y 256 GiB o más de memoria unificada; el M5 Ultra de 80 núcleos es la referencia medida.
- NVIDIA: 2× NVIDIA DGX Spark GB10 con arquitectura sm_121a y TP=2 sobre RoCE para el pack sm12x.
- GPU de consumo (RTX 4090, etc.): no cabe; la huella mínima supera ampliamente la VRAM de cualquier GPU de consumo.
- Opciones de despliegue: servidor cero-copia gilby/TensorFold (rama sioq); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks; la latencia por token a c=1 es de 22,4 ms en M5 Ultra con DynaMoE y de 24,0 ms con 2.9bpw-nax.
- Almacenamiento: el repositorio completo ocupa 1.160 GB; cada pack se descarga por separado con inclusión selectiva de subcarpetas.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible. Las únicas comparaciones son internas entre los packs del propio repositorio:

| Pack | Huella | 228-item | Decodificación c=16 (M5 Ultra) | Licencia |
|---|---:|---:|---:|---|
| 2.8bpw-nax | 194,82 GiB | 92,5 % | no reportado | MIT |
| DynaMoE-2.1bpw-nax | 151 GiB + pool | 92,5 % | 252,3 tok/s | MIT |
| 2.9bpw-nax | 195 GiB | 92,1 % | 167,9 tok/s | MIT |
| DynaMoE-2.1bpw-sm12x | 153 GiB + pool (TP=2) | 93,0 % | no aplica (86,8-89,2 tok/s c=8) | MIT |

## Limitaciones y advertencias

- Los benchmarks son una suite interna de 228 ítems del autor, no evaluaciones públicas independientes; el tamaño reducido de MMLU (100 ítems) y GSM8K (100 ítems) limita la significancia estadística.
- No hay información sobre el modelo base: parámetros totales y activos, contexto máximo nominal, idiomas y datos de entrenamiento son desconocidos.
- El formato SIOQ0001 v0.9.6 y el servidor TensorFold son propietarios del autor; no hay soporte documentado en ecosistemas estándar como vLLM, llama.cpp u Ollama, lo que incrementa el riesgo de dependencia de un único proveedor.
- Los packs DynaMoE requieren gestionar un pool caliente de 288 GiB adicionales; el rendimiento depende fuertemente de HOT_GIB y de la tasa de acierto de expertos (70,8 % con HOT_GIB=72).
- La cuantización a 2,1-2,9 bpw implica pérdida de precisión; aunque la suite reporta 92-93 %, no se han medido tareas fuera de esa suite (razonamiento largo, código complejo, multilingüe).
- La licencia MIT cubre el empaquetado, pero no se aclara la licencia de los pesos originales de DeepSeek-V4.1-Flash-1214 ni sus restricciones de uso comercial; conviene verificar la licencia del modelo base antes de producción.
- Riesgo de alucinación no evaluado en la información disponible.
- La fecha de creación del repositorio (2026-12-16) y el número de descargas (19) sugieren un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OpenSiOQ/DeepSeek-V4.1-Flash-1214
- Servidor TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
