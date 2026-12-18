# sovthpaw/Qwen3.8-TurboFit-Flash-Next

## Resumen

TurboFit — Qwen3.8-Flash-Next es un paquete de despliegue publicado por el usuario sovthpaw sobre el modelo base Qwen/Qwen3.8-Flash-Next. No contiene pesos: el repositorio (0,0 GB) incluye el instalador, el manifiesto y el cableado del motor TurboFit, un runtime adaptativo que escanea el hardware disponible, elige el motor y la cuantizacion adecuados y sirve el modelo sin configuracion manual. El instalador descarga las cuantizaciones verificadas del modelo base, que en precision completa ocupa 360 GB.

El modelo base es un transformer hibrido de Qwen con atencion lineal Gated DeltaNet en 30 de sus 40 capas y atencion completa con cache KV en las 10 restantes. Esa estructura reduce el coste de la cache KV a 25,28 KiB por token en q8, lo que permite ventanas de 262.144 tokens en 24 GB de VRAM y de hasta 1M de tokens con 25,9 GiB de cache. TurboFit fija un suelo de 65.536 tokens de contexto en cualquier hardware, incluidos equipos de 4 GB o solo RAM, y sube desde ahi segun la memoria disponible.

La relevancia del paquete es de infraestructura mas que de modelado: propone un flujo de un solo comando (escaneo, descarga de solo lo que falta, configuracion y prueba real de completado) para servir un modelo de gran tamano en hardware heterogeneo. El autor lo posiciona como sustituto de Qwen4-35B-A3B en los niveles altos de hardware, nunca en niveles que no puedan servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 30 capas de atencion lineal Gated DeltaNet con estado recurrente de tamano fijo y 10 capas de atencion completa con cache KV |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Suelo de 65.536 tokens en todos los niveles; 262.144 tokens medidos en RTX 3090 de 24 GB con cuantizacion EXL3; hasta 1M de tokens con 25,9 GiB de cache KV |
| Tipos de cuantizacion | EXL3 (medida en 24 GB); cuantizaciones strata de terceros (p. ej. NVFP4-Strata); cuantizacion de cache KV a q8; el instalador selecciona la cuantizacion segun el hardware |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No incluidos en el repo; el instalador descarga cuantizaciones verificadas del modelo base (pesos completos: 360 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura hibrida en la que la mayoria de las capas (30 de 40) usan Gated DeltaNet, una atencion lineal con estado recurrente de tamano fijo, y solo 10 capas mantienen atencion completa con cache KV convencional. El efecto practico es una cache KV de 25,28 KiB por token en q8, frente al crecimiento lineal mucho mayor de un transformer denso estandar, lo que hace viables ventanas de cientos de miles de tokens en GPUs de consumo.

El paquete TurboFit anade sobre el modelo base un runtime adaptativo que detecta el hardware, planifica el nivel de servicio, aplica optimizaciones (offloading de expertos y cuantizacion de la cache KV cuando la memoria es escasa) y verifica el servicio con una peticion de completado real, no solo con un health check. Incluye el binario del motor colibri en Rust para x86_64 Linux (carril strata), un manifiesto con la receta exacta de compilacion y hashes SHA-256 de todos los ficheros. El paquete no incluye adaptador de harness ni adaptador de bucle porque no existe ninguno upstream para esta familia; el autor documenta como alternativa el entrenamiento de un LoRA de harness mediante scripts/harness-adapter/train-harness-lora.py. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con ventanas de contexto de 65.536 a 262.144 tokens (hasta 1M con cache de 25,9 GiB).
- Decodificacion con MTP (multi-token prediction): 65,6 tok/s frente a 45,5 tok/s sin MTP en RTX 3090 con EXL3.
- Servicio local en hardware heterogeneo: GPUs de 4, 8, 16 y 24 GB, memoria unificada de Mac y equipos solo RAM, siempre con el suelo de 65.536 tokens.
- Offloading de expertos y cuantizacion de cache KV automatizados por el runtime cuando la memoria es escasa.
- Modelo auxiliar (Maple 20B-A1B) mantenido a 0 MiB de VRAM y transmitido desde SSD a RAM del sistema.
- Instalacion de un solo comando con modo `--dry-run` para previsualizar decisiones sin cambios.
- Soporte de tool calling, function calling, modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio local en estaciones de trabajo con RTX 3090: el modelo sirve 262.144 tokens de contexto a 45,5 tok/s (65,6 tok/s con MTP) con cuantizacion EXL3, adecuado para analisis de documentos largos y repositorios completos sin salir de la maquina.
- Despliegue en portatiles o equipos de 4 a 8 GB: el suelo de 65.536 tokens permite ejecutar tareas de resumen y chat sobre documentos extensos en hardware que no podria cargar el modelo a precision completa.
- Procesamiento de corpus extensos: con 1M de tokens de contexto y 25,9 GiB de cache KV, el modelo puede analizar libros tecnicos completos o historiales de incidencias en una sola pasada, evitando estrategias de troceado y recuperacion.
- Entornos solo RAM o memoria unificada: el runtime adaptativo y el offloading de expertos permiten servir el modelo sin GPU dedicada, util para laboratorios con servidores de CPU y Mac de memoria unificada.
- Sustitucion de Qwen4-35B-A3B en niveles altos: el autor indica que este paquete desplaza al modelo de 35B-A3B cuando el hardware puede servirlo, lo que permite consolidar un unico despliegue con mayor contexto en maquinas de 24 GB o mas.
- Integracion en pipelines de CI/CD y pruebas automatizadas: el instalador termina con una prueba de completado real y el modo `--dry-run` permite validar la planificacion de recursos antes de aprovisionar una maquina.
- Evaluacion comparativa de hardware: la herramienta `scripts/turbofit-audition` mide la mediana de tres muestras en caliente por nivel, util para decidir que GPU comprar o alquilar para un servicio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son mediciones de inferencia del propio paquete:

| Hardware | Cuantizacion | Contexto servido | Decodificacion | Notas |
|---|---|---|---|---|
| RTX 3090 24 GB | EXL3 | 262.144 tokens | 45,5 tok/s (65,6 tok/s con MTP) | Mediana de tres muestras en caliente; fuente: docs/model-engine-research.md |
| Otros niveles (4/8/16/48 GB, memoria unificada, solo RAM) | segun hardware | 65.536 tokens (suelo) | no medida para Flash-Next | El autor retira unas cifras previas que provenian por error de Qwen4-35B-A3B |

## Requisitos de hardware

- VRAM: el paquete declara funcionamiento desde 4 GB de VRAM (con el suelo de 65.536 tokens) y 262.144 tokens en 24 GB con EXL3. El modelo base a precision completa ocupa 360 GB, por lo que en la practica siempre se sirve una cuantizacion.
- GPUs recomendadas: RTX 3090 de 24 GB es la unica configuracion con mediciones publicadas para este modelo. Niveles declarados sin medir: 4, 8, 16 y 48 GB, memoria unificada de Mac y equipos solo RAM.
- Cabe en GPU de consumo: si, desde 4 GB de VRAM segun el diseno del runtime, con contexto limitado al suelo de 65.536 tokens en los niveles bajos.
- Opciones de despliegue: instalador propio `./install.sh` (y `turbofit-up` desde GitHub), motor colibri en Rust para x86_64 Linux (carril strata), scripts `turbofit-stack` y `turbofit-audition`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 45,5 tok/s de decodificacion en RTX 3090 con EXL3 y 65,6 tok/s con MTP, mediana de tres muestras en caliente. La primera peticion tras el arranque es considerablemente mas lenta porque los pesos aun se estan cargando desde almacenamiento.
- Memoria de cache KV: 25,28 KiB por token en q8; una ventana de 1M de tokens requiere 25,9 GiB de cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TurboFit — Qwen3.8-Flash-Next (este paquete) | no disponible | Suelo 65.536; 262.144 medidos en 24 GB; hasta 1M | 45,5 tok/s (65,6 con MTP) en RTX 3090 EXL3 | Apache 2.0 | Hugging Face, repo de 0,0 GB con instalador |
| Qwen4-TurboFit-35B-A3B | 35B totales, A3B activos | no disponible | no disponible para este paquete | Apache 2.0 (segun la ficha del pack) | Hugging Face; funciona desde 2 GB de VRAM o solo RAM |
| DeepSeek-V4.1-TurboFit-Flash-1017 | no disponible | no disponible | no disponible | no disponible | Hugging Face; nivel superior del proyecto TurboFit |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face; pesos completos de 360 GB |

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin conexion al instalador o sin acceso a las cuantizaciones verificadas del modelo base, el paquete no es utilizable.
- No existe adaptador de harness ni adaptador de bucle upstream para esta familia; el paquete no los incluye y el autor propone entrenar un LoRA como alternativa.
- El motor C para esta familia no esta incluido en el paquete; solo se incluye el binario colibri en Rust para x86_64 Linux.
- Solo hay mediciones publicadas para RTX 3090 de 24 GB con EXL3; el resto de niveles declara el suelo de contexto sin datos de rendimiento, y el propio autor etiqueta como desconocido lo no medido.
- El autor corrigio una tabla previa que contenia cifras de Qwen4-35B-A3B atribuidas por error a este modelo; conviene desconfiar de cifras de rendimiento no acompanadas de la fuente y del hardware exacto.
- La primera peticion tras el arranque es mucho mas lenta que las cifras en regimen por la carga de pesos desde almacenamiento.
- El modelo auxiliar Maple 20B-A1B se transmite desde SSD a RAM, lo que introduce dependencia del rendimiento del almacenamiento.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni evaluaciones de seguridad del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el paquete depende de cuantizaciones de terceros (p. ej. NVFP4-Strata) cuyas condiciones deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes, y la fecha de creacion es de diciembre de 2026; se trata de un paquete muy reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/sovthpaw/Qwen3.8-TurboFit-Flash-Next
- Proyecto TurboFit en GitHub: https://github.com/SouthpawIN/turbofit
- Script de instalacion remoto: https://raw.githubusercontent.com/SouthpawIN/turbofit/main/scripts/turbofit-up
- Pack Qwen4-TurboFit-35B-A3B: https://huggingface.co/sovthpaw/Qwen4-TurboFit-35B-A3B
- Pack DeepSeek-V4.1-TurboFit-Flash-1017: https://huggingface.co/sovthpaw/DeepSeek-V4.1-TurboFit-Flash-1017
- Cuantizacion de terceros NVFP4-Strata: https://huggingface.co/Maximilian228/Qwen3.8-Flash-Next-NVFP4-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
