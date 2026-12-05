# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB es una cuantizacion extrema del modelo MoE Qwen4-35B-A3B de Alibaba Qwen, empaquetada por el desarrollador independiente shinmegamiboson bajo el framework propio LookAtMyQuant. El checkpoint divide los pesos en dos niveles: una fraccion "caliente" residente en RAM (2,90 GB de pesos mas routers conmutables) y una fraccion "fria" de expertos enrutados que reside en disco (10,57 GB en ficheros `layer_XX_cold.bin` alineados a 4096 bytes) y se lee bajo demanda mediante `os.pread` con una cache LRU de 256 MB. El objetivo declarado es ejecutar un modelo de 35B parametros totales dentro de un presupuesto de 8 GB de RAM, tipico de un smartphone o portatil de gama media.

La innovacion principal es el esquema de "flash-offload": en lugar de cargar todos los pesos en memoria, el runtime mantiene solo las capas densas, el output head y los expertos mas activos, y transmite los expertos frios desde almacenamiento NVMe o flash en cada token. El repo incorpora dos modos de router conmutables instantaneamente (`stock` y `fast`) que intercambian precision por ancho de banda de lectura, y un drafter especulativo de 51,9 MB en 4 bits para acelerar la decodificacion en Apple Silicon.

Es relevante porque demuestra que un MoE grande puede servirse en hardware de consumo limitado aceptando una penalizacion de latencia por I/O, y porque publica mediciones concretas de precision y divergencia frente al modelo base cuantizado a 11,4 GB, lo que permite evaluar el coste real de la compresion. La ficha se basa exclusivamente en la model card del autor; no hay informacion independiente sobre Qwen4-35B-A3B en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con capas densas y expertos enrutados; cuantizacion propietaria LookAtMyQuant con split RAM/flash |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); el checkpoint cuantizado ocupa 13,49 GB en disco |
| Parametros activos | A3B segun el nombre del modelo base (no se detalla el reparto exacto en la informacion disponible) |
| Longitud de contexto | Hasta 32K evaluado en las pruebas del autor (rango 8K-32K multi-hop); no se especifica la ventana maxima nominal |
| Tipos de cuantizacion | Distilacion a 2 bits del checkpoint de 11,4 GB, mas split RAM/flash con cache LRU de 256 MB; drafter especulativo en 4 bits de 51,9 MB |
| Idiomas soportados | Ingles (`en`) declarado en la model card |
| Licencia | no disponible |
| Formato de pesos | safetensors (`layer_XX_packed.safetensors`, `head_packed.safetensors`, `embed_packed.safetensors`, `steering.safetensors`, `luts.safetensors`) y binarios crudos alineados (`layer_XX_cold.bin`, `ple_ngram.bin`, `ple_ngram_index.bin`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) de 35B parametros totales y A3B activos, segun la nomenclatura de Qwen. Sobre esa base, el autor aplica un pipeline de cuantizacion propio en dos etapas: primero una destilacion a 2 bits que produce el checkpoint de 11,4 GB, y despues un empaquetado con separacion de pesos en caliente y frios. Las capas densas, el output head y los expertos mas enrutados permanecen en RAM (2,90 GB), mientras que el resto de expertos se almacena en ficheros alineados a 4096 bytes que el runtime lee con `os.pread` y mantiene en una cache LRU de 256 MB. Ademas, la tabla n-gram de Layer-1 se sirve en streaming sin ocupar RAM.

El checkpoint incluye dos conjuntos de routers en `steering.safetensors`: `stock`, que reproduce la precision del modelo destilado de 11,4 GB, y `fast`, que reduce la lectura de flash por token de 141,0 MB a 59,3 MB (2,4x menos I/O) a costa de precision. Tambien incorpora adaptadores densos compactos de rango 16 (~28 MB), normas destiladas de 16 bits y puertas de estado. No se especifica en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el autor solo documenta el proceso de cuantizacion y destilacion, no el entrenamiento del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento matematico: resuelve problemas de competicion, MATH-500 nivel 5 y calculo simbolico (se muestran ejemplos de sistemas de ecuaciones y aritmetica con pasos).
- Razonamiento cientifico de nivel graduado (prueba "Graduate Science" de 64 items).
- Razonamiento multi-hop sobre contextos largos (8K-32K tokens segun las pruebas del autor).
- Modo "thinking" activable por API (`thinking=True` en el runtime Python), con etiquetas think gestionadas por el runtime.
- Decodificacion especulativa opcional mediante un drafter de 4 bits de 51,9 MB, con 1,87 tokens aceptados por paso de verificacion.
- Conmutacion instantanea entre modos de router (`stock` y `fast`) sin recargar el modelo.
- Ejecucion en Apple Silicon (MLX) y NVIDIA CUDA mediante el runtime LookAtMyQuant.
- No se documenta soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia en smartphone de gama alta: el checkpoint cabe en un presupuesto de 3,5 GB de RAM pico mas 10,57 GB de almacenamiento flash, lo que permite ejecutar un MoE de 35B en un telefono de 8 GB con el runtime `lamq` y el modo `fast` para minimizar lecturas de disco.
- Portatiles de 8 GB de RAM: el split permite cargar el modelo en un MacBook o portatil con CUDA de 8 GB sin swap agresivo, manteniendo los expertos calientes en memoria y sirviendo los frios desde NVMe.
- Razonamiento matematico asistido sin conexion: con el modo `stock` (97,01% en MATH-500 L5 y 71,67% en Competition Math) el modelo sirve para tutoria o resolucion de problemas en entornos sin red, a costa de 141 MB de lectura de flash por token.
- Procesado de documentos largos en el borde: el rango de contexto evaluado de 8K a 32K permite resumir o extraer informacion de contratos e informes en un dispositivo local, con el modo `fast` si la latencia importa mas que la precision.
- Prototipado de agentes locales: la API Python (`Runtime.load` con `router_mode` y `stream`) permite integrar el modelo en pipelines de agentes en Apple Silicon, usando el drafter para acelerar la generacion en tareas de muchos pasos.
- Evaluacion de tecnicas de cuantizacion: el repo publica curvas de precision y divergencia por tamano (19,1 GB, 14,7 GB, 11,4 GB, 5,3-13,5 GB y este split), lo que lo convierte en material de referencia para investigar el compromiso entre memoria, I/O y calidad en MoE.
- Despliegue en estaciones con H100: con 157-163 tokens/s en modo single-stream, puede usarse como backend de generacion de baja concurrencia en entornos donde la RAM de GPU es limitada y se prefiere offload a flash.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (263 items combinados):

| Router | Flash/token | Competition Math (60) | MATH-500 L5 (67) | Graduate Science (64) | Multi-Hop 8K-32K (72) | Precision combinada | Divergencia 0-16K (nats/token) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `stock` | 141,0 MB | 71,67% | 97,01% | 68,75% | 100,00% | 85,17% | 0,0922 |
| `fast` | 59,3 MB | 55,00% | 95,52% | 46,88% | 97,22% | 74,90% | 0,1284 |

Velocidad de decodificacion single-stream (`bs=1`, suma de kernels GPU mas lecturas NVMe/PCIe solapadas):

| Router | H100 (tokens/s) | Apple M5 Max (tokens/s) | Apple M5 Max + drafter 4 bits (tokens/s) |
|---|---:|---:|---:|
| `stock` | 157,0 | 60,4 | 61,5 |
| `fast` | 163,0 | 64,3 | 74,8 |

Comparativa dentro de la propia familia LookAtMyQuant:

| Release | Memoria | Almacenamiento | Precision combinada | Divergencia (nats/token) |
|---|---:|---:|---:|---:|
| 19,1 GB | 19,1 GB | 25,12 GB | 90,11% | 0,0206 |
| 14,7 GB | 14,7 GB | 18,02 GB | 88,59% | 0,0495 |
| 11,4 GB | 11,4 GB | 13,37 GB | 85,17% | 0,0922 |
| Split 5,3-13,5 GB | 5,3 GB pico | 13,42 GB frio | 84,41% / 88,59% | 0,0813 / 0,0495 |
| Split 3,5-10,6 GB (este) | 3,5 GB pico | 10,57 GB frio | 85,17% / 74,90% | 0,0922 / 0,1284 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son evaluaciones propias del autor sobre conjuntos internos.

## Requisitos de hardware

- RAM pico de 3,5 GB (2,90 GB de pesos calientes + 0,256 GB de cache LRU + ~0,45 GB de KV cache y overhead del runtime).
- Almacenamiento: 10,57 GB de expertos frios en flash o NVMe, 13,49 GB totales en disco.
- GPU recomendadas: NVIDIA H100 (157-163 tokens/s single-stream) y Apple Silicon M5 Max (60-75 tokens/s); el runtime soporta MLX y CUDA.
- Cabe en hardware de consumo: si, en telefonos y portatiles de 8 GB de RAM, siempre que el almacenamiento tenga latencia y ancho de banda suficientes para las lecturas de 59-141 MB por token.
- Opciones de despliegue: exclusivamente el runtime LookAtMyQuant (`pip install git+https://github.com/ShinMegamiBoson/lookatmyquant.git`), con CLI `lamq generate` y API Python `runtime_mlx.Runtime`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el cuello de botella es la lectura de flash; el modo `fast` reduce el trafico 2,4x y mejora la velocidad en Apple Silicon (64,3 vs 60,4 tokens/s), mientras que en H100 la diferencia es menor (163,0 vs 157,0 tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Memoria de inferencia | Precision reportada | Licencia | Runtime |
|---|---|---|---|---|---|
| Este checkpoint (split 3,5-10,6 GB) | 35B MoE (A3B) | 3,5 GB RAM + 10,57 GB flash | 85,17% (stock) / 74,90% (fast) | no disponible | LookAtMyQuant |
| Qwen4-35B-A3B-LookAtMyQuant-11,4GB | 35B MoE (A3B) | 11,4 GB | 85,17% | no disponible | LookAtMyQuant |
| Qwen4-35B-A3B-LookAtMyQuant-19,1GB | 35B MoE (A3B) | 19,1 GB | 90,11% | no disponible | LookAtMyQuant |
| Qwen4-35B-A3B (base, sin cuantizar) | 35B MoE (A3B) | no disponible | referencia (no medida en la informacion) | no disponible | transformers y otros |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros autores (Llama, Mistral, Gemma u otros MoE) ni de datos de MMLU o HumanEval que permitan una comparativa homogenea.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- La precision combinada cae al 74,90% en modo `fast`, con perdidas notables en Graduate Science (46,88% frente a 68,75%) y Competition Math (55,00% frente a 71,67%).
- La divergencia de 0,0922 nats/token en modo `stock` frente al modelo de 11,4 GB implica degradacion acumulada en generaciones largas.
- El rendimiento depende criticamente de la latencia y el ancho de banda del almacenamiento; en flash lenta o HDD el modelo puede resultar inutilizable.
- Requiere el runtime propietario LookAtMyQuant; no hay soporte documentado para ecosistemas estandar como vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial; debe verificarse la licencia del modelo base Qwen4-35B-A3B antes de cualquier despliegue en produccion.
- Riesgo de alucinacion inherente a la cuantizacion agresiva a 2 bits y a la destilacion; no se han publicado evaluaciones de sesgo ni de robustez.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay validacion independiente de las cifras del autor.
- Las velocidades en Apple M5 Max estan interpoladas a partir de mediciones en otros checkpoints de la familia, no medidas directamente sobre este split.
- El checkpoint esta pensado para single-stream (`bs=1`); no se documenta throughput con batching ni concurrencia de servidor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint destilado de 11,4 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.4GB
- Checkpoint de 19,1 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-19.1GB
- Checkpoint de 14,7 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB
- Split de 5,3-13,5 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB
- Drafter especulativo de 4 bits: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
- Runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
