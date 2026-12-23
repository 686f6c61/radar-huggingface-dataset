# prakharprasad/Muse-Glimmer-1.5-30B-DFlash2-Q2_K_S-MIX-GGUF

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-Q2_K_S-MIX-GGUF es un modelo borrador (*draft model*) de decodificacion especulativa, publicado por el usuario prakharprasad, disenado especificamente para acelerar la inferencia del modelo objetivo Muse-Glimmer-1.5-30B. No es un modelo autonomo: su funcion es proponer tokens que el modelo objetivo verifica mediante muestreo de rechazo, de forma que la salida final es matematicamente equivalente a la del modelo grande. El artefacto es un GGUF de 887,47 MiB cuantizado con imatrix en precision mixta (Q2_K_S como base y capas selectivas en IQ2_XXS), lo que representa un 49,4% del tamano del Q4_K_M oficial y un 30,9% del Q8_0.

Su relevancia practica es inmediata en entornos con VRAM limitada: libera 909 MiB frente al Q4_K_M y 1,93 GiB frente al Q8_0, lo que permite que una unica RTX 4090 de 24 GB mantenga las 13/13 capas de KV global en Q8_0 dentro de la GPU con una ventana de 1M de tokens, en lugar de derramar capas por PCIe. Segun los datos del autor, esto se traduce en 2.606 t/s de prefill y 188,1 t/s de decodificacion a 192K de contexto en Strata 0.2.38, frente a 764,8 / 36,1 t/s con el borrador Q8_0.

El repositorio pesa 1,9 GB y los metadatos del Hub declaran 2.772.159.744 parametros en los pesos completos; no se especifica el numero de parametros del borrador ni la arquitectura interna de DFlash-2 mas alla de que consta de 5 capas con sliding window de 2048.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2 (borrador de decodificacion especulativa); 5 capas con sliding_window = 2048 |
| Parametros totales | No disponible para el borrador; 2.772.159.744 en los pesos completos del modelo asociado segun metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1M (1.048.576) tokens en el modelo objetivo verificado por el autor; 992K (1.015.808) en llama.cpp b13517 |
| Tipos de cuantizacion | GGUF Q2_K_S-MIX con precision mixta e imatrix (incluye IQ2_XXS); comparado con Q4_K_M y Q8_0 del modelo objetivo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (887,47 MiB; repositorio de 1,9 GB) |
| Modelo base | unsloth/Muse-Glimmer-1.5-30B-GGUF |
| Compatibilidad | Strata 0.2.38 (strata-glimmer 0.1.90) y llama.cpp b13517 (075e6c75d9) |
| Descargas / likes | 2.424 descargas, 1 like |
| Fecha de creacion / actualizacion | 2026-12-19 / 2026-12-22 |

## Arquitectura y entrenamiento

El modelo es un borrador DFlash-2 de 5 capas, todas ellas con ventana deslizante (*sliding window*) de 2048 tokens, del que no se publican detalles sobre dimension de hidden, numero de cabezas ni mecanismo de atencion. Su proposito es generar candidatos de varios tokens por paso que el modelo objetivo Muse-Glimmer-1.5-30B evalua en paralelo y acepta o rechaza; el propio autor subraya que el muestreo de rechazo es sin perdidas porque cada token propuesto lo verifica el modelo objetivo. La cuantizacion Q2_K_S-MIX combina una base Q2_K_S con capas en IQ2_XXS calibradas mediante imatrix, y Strata convierte en tiempo de carga los tensores `selector_predecessor` y `selector_successor` de Q8_0 a BF16 para casar con el layout del cuantizador.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni etapas de alineacion (RLHF, DPO) para el borrador. Los parametros de muestreo recomendados por el autor son los oficiales del modelo objetivo: temperatura 1,0, top_p 0,95, top_k 64, min_p 0,0 y esfuerzo de razonamiento xhigh. En llama.cpp se emplea `--spec-type draft-dflash2` con `--spec-draft-n-max 15` y muestreo probabilistico del borrador, con KV del borrador en f16 (coste extra de 0 MiB frente a q4_0 gracias a que todas las capas usan sliding window de 2048).

## Capacidades

- Decodificacion especulativa de tokens para el modelo objetivo Muse-Glimmer-1.5-30B, con aceptacion de hasta 5,57 tokens por paso en la configuracion `n15` y 4,68 tokens por paso con `n7`.
- Verificacion sin perdidas: el modelo objetivo valida cada token propuesto, por lo que la calidad de la salida no depende del borrador.
- Compatible con contextos de hasta 1M de tokens, habilitando tareas de llenado masivo y recuperacion de informacion sobre documentos muy largos.
- Soporte de edicion de codigo con sufijo (`--suffix`) en Strata, donde alcanza 290,40 t/s de decodificacion a 992K de contexto.
- Integracion con llama-server para servir un endpoint de generacion de texto con decodificacion especulativa activada.
- No dispone de capacidades propias de vision, audio, tool calling ni razonamiento autonomo: al no ser un modelo autonomo, esas funciones recaen en el modelo objetivo.

## Casos de uso

- Servicio de codigo con contexto de 1M en una unica GPU de 24 GB: combinando este borrador con Muse-Glimmer-1.5-30B en UD-Q4_K_XL, llama.cpp b13517 mantiene todas las capas en GPU de forma estatica a 992K de contexto, con 2.112,7 t/s de prefill y 157,35 t/s de decodificacion en una base de codigo C++ real de 191.871 tokens.
- Edicion asistida de repositorios (code completion con sufijo): la configuracion `--suffix` de Strata alcanza 290,40 t/s a 992K de contexto, apta para herramientas de autocompletado sobre repositorios completos.
- Analisis y recuperacion sobre documentos de casi un millon de tokens: a 969.178 tokens el autor reporta acierto tanto en numero de seccion como en checksum hexadecimal (`True/True`), con 713 MiB de VRAM y 56.933 MiB de RAM libres despues del proceso, lo que permite ejecutar tareas de QA documental junto con otros servicios.
- Despliegue de endpoints conversacionales en produccion: llama-server con `--jinja` y `--spec-type draft-dflash2` expone un endpoint compatible con el modelo objetivo; el repositorio figura con la etiqueta endpoints_compatible.
- Reduccion del coste de conmutacion de capas por PCIe al liberar 909 MiB (frente a Q4_K_M) y 1,93 GiB (frente a Q8_0): util en estaciones de trabajo con una sola RTX 4090 destinadas a contexto largo, donde el derrame de capas penaliza gravemente la latencia.
- Evaluacion y benchmarking de configuraciones de especulacion: los scripts de arranque y las tablas comparativas del autor sirven como referencia reproducible para medir techo de prefill y decodificacion en 24 GB de VRAM.
- Agentes de razonamiento de varios pasos a traves del modelo objetivo: el borrador no aporta razonamiento propio, pero acelera la generacion con esfuerzo de razonamiento xhigh, lo que reduce la latencia percibida en cadenas largas de pensamiento.

## Benchmarks y rendimiento

Datos publicados por el autor en una RTX 4090 de 24.108 MiB de VRAM y 60,7 GiB de RAM, con KV global elastico q8_0, KV SWA y de borrador en fp16, y muestreo temp=1,0, top_p=0,95, top_k=64, min_p=0,0, xhigh.

Strata 0.2.38 (strata-glimmer 0.1.90):

| Borrador | Contexto / chunk | KV global en VRAM | Corto (10 ejecuciones) | Code Edit (`--suffix`) | Codigo 192K (PP / TG) | Llenado 969K (PP / TG) |
|---|---|---|---|---|---|---|
| Q2_K_S-MIX | 1M, chunk=1024 | 13/13 (0 MiB host) | No disponible | No disponible | 2.606,0 / 188,1 t/s | 1.001,3 / 94,0 t/s |
| Q8_0 | 1M, chunk=1024 | 9/13 (2.176 MiB host) | No disponible | No disponible | 764,8 / 36,1 t/s | No disponible |
| Q2_K_S-MIX | 992K, chunk automatico 256 | 13/13 (0 MiB host) | 121,27 t/s | 290,40 t/s | 1.576,8 / 163,45 t/s | No disponible |
| Q8_0 | 262K, chunk automatico 1024 | 13/13 (0 MiB host) | 117,62 t/s | 261,20 t/s | 2.605,1 / 157,85 t/s | No disponible |

llama.cpp b13517 (modelo objetivo UD-Q4_K_XL, base de codigo C++ de 191.871 tokens, 2 tareas x 2 semillas, 512 tokens por ejecucion, contexto 992K salvo indicacion):

| Borrador (contexto) | Configuracion | Decodificacion | Aceptacion (da/dn) | tok/step | ms/step | VRAM libre |
|---|---|---|---|---|---|---|
| Q2_K_S-MIX (992K) | gopt + bs + prob, n15, p_min=0,0 | 157,35 t/s | 31,24% (1.680/5.378) | 5,57 | 35,44 | 225 MiB |
| Q2_K_S-MIX (992K) | gopt + bs + prob, n7, p_min=0,0 | 147,92 t/s | 53,47% (1.610/3.011) | 4,68 | 31,73 | 227 MiB |
| Q2_K_S-MIX (992K) | Base (n7, borrador voraz) | 131,19 t/s | 44,92% (1.549/3.448) | No disponible | No disponible | 233 MiB |

Otros datos reportados: a 961K de contexto en llama.cpp con temperatura 0,0 se obtienen 895,9 / 83,8 t/s (PP / TG); con Q4_K_M el contexto maximo cae a 864K y con Q2_K_S-MIX el modelo rinde 2.112,7 / 157,35 t/s a 192K. El autor no publica resultados de MMLU, HumanEval o GSM8K para este borrador, y no procede comparar calidad de salida porque la verificacion es del modelo objetivo.

## Requisitos de hardware

- VRAM del borrador: 887 MiB en disco; el autor indica que el KV del borrador en f16 no anade VRAM frente a q4_0 porque las 5 capas usan sliding window de 2048.
- Configuracion de referencia: 1x RTX 4090 (24.108 MiB) con 60,7 GiB de RAM del sistema; a 969K de contexto el proceso deja 713 MiB de VRAM libre con chunk=1024 y borrador Q2_K_S-MIX.
- Con el borrador Q8_0 (2.867 MiB) a 1M de contexto solo caben 9/13 capas de KV global en VRAM y 2.176 MiB pasan a host, con lo que el rendimiento a 192K cae a 764,8 / 36,1 t/s.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GB siempre que se combine con el modelo objetivo en UD-Q4_K_XL; no hay datos para GPUs de 16 GB o menos.
- Motores de despliegue: `strata-glimmer` 0.1.190 sobre Strata 0.2.38 (recomendado para 1M) y `llama-server` de llama.cpp b13517 o superior con `--spec-type draft-dflash2`; tambien figura como compatible con endpoints.
- Ajuste recomendado: pasar `--prefill-chunk 1024` de forma explicita en Strata, ya que el prefill automatico elige chunk=256 a 992K/1M y baja el prefill de ~2.606 a ~1.577 t/s; en llama.cpp usar `-c 1048576 -b 128 -ub 64` para 1M, y dejar sin definir `GGML_CUDA_DISABLE_GRAPHS`.
- Throughput observado: 188,1 t/s de decodificacion en Strata a 192K, 121,27 t/s en ejecuciones cortas a 992K, 157,35 t/s en llama.cpp a 992K con n15; la latencia por paso ronda 31,73-35,44 ms.

## Comparativa con modelos similares

| Modelo borrador / configuracion | Tamano | Contexto maximo | KV global en VRAM | Codigo 192K (PP / TG) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Q2_K_S-MIX (este repositorio) | 887 MiB | 1M (1.048.576) en Strata; 992K en llama.cpp | 13/13 | 2.606,0 / 188,1 t/s | Apache 2.0 | GGUF en Hugging Face |
| Q8_0 del mismo modelo | 2.867 MiB | 1M (1.048.576) en Strata | 9/13 (2.176 MiB en host) | 764,8 / 36,1 t/s | Apache 2.0 | GGUF en el modelo base |
| Q4_K_M del mismo modelo | 1.797 MiB (908 MiB mas que este) | 864K en llama.cpp | Todas en GPU (estatico, llama.cpp) | No disponible | Apache 2.0 | GGUF en el modelo base |

No hay otros borradores DFlash-2 comparables en la informacion proporcionada; la unica referencia de terminos es un borrador SLM de 4,5 B mencionado en la model card como caso de despliegue dual, del que no se dan parametros, contexto, rendimiento ni licencia, por lo que se considera no disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: sin Muse-Glimmer-1.5-30B como objetivo no genera resultados; su uso aislado no tiene sentido.
- La calidad y la seguridad de la salida dependen integramente del modelo objetivo; el borrador no aporta alineacion propia.
- La cuantizacion Q2_K_S-MIX es muy agresiva (Q2_K_S con capas IQ2_XXS); la tasa de aceptacion medida ronda el 31-53% en llama.cpp, de modo que el beneficio neto depende del hardware y de la tarea.
- Requiere versiones muy concretas de motor: Strata 0.2.38 con strata-glimmer 0.1.190 o llama.cpp b13517 (075e6c75d9); el soporte de `--spec-type draft-dflash2` no esta garantizado en versiones anteriores.
- En llama.cpp el contexto maximo verificado con seguridad cae a 992K con `-c 1015808 -b 256 -ub 128`; para 1M hay que usar `-b 128 -ub 64` y conviene no definir `GGML_CUDA_DISABLE_GRAPHS`.
- El margen de VRAM es minimo: 225-713 MiB libres en la RTX 4090 a contextos de 969K, por lo que otros procesos en GPU pueden provocar derrame a host.
- Los datos de rendimiento proceden de una unica RTX 4090; no se hayan mediciones en A100, H100 u otras consumer GPUs.
- No se documentan idiomas soportados; la ficha del repositorio no proporciona datos multilingues del modelo objetivo.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero exige atribucion y conservacion del aviso de licencia; los pesos base de unsloth deben verificarse por su cuenta.
- No hay advertencias sobre etiquetas think en la informacion disponible; el autor recomienda el parametro `--reasoning-effort xhigh`, que se aplica al modelo objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prakharprasad/Muse-Glimmer-1.5-30B-DFlash2-Q2_K_S-MIX-GGUF
- Modelo base GGUF: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Script de descarga referenciado en la model card (mismo autor, nombre sin el sufijo MIX): https://huggingface.co/prakharprasad/Muse-Glimmer-1.5-30B-DFlash2-Q2_K-GGUF
- Imagen de benchmarks Strata a 1M: `./benchmarks-strata-1m.png` (relativa al repositorio)
- Imagen de benchmarks comparativos con Q4_K_M: `./benchmarks.png` (relativa al repositorio)
