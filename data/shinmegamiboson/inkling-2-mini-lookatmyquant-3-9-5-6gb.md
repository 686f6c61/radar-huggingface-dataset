# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9-5.6GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-3.9-5.6GB es una cuantizacion extrema del modelo base thinkingmachines/Inkling-2-Mini, un transformer de tipo Mixture-of-Experts con 26,4 mil millones de parametros totales y 5,4 mil millones activos. El autor de la cuantizacion, shinmegamiboson, empaqueta los pesos nativos de texto (18,89 GB, 52,8 GB en BF16) en un formato dividido de 9,46 GB que separa 3,9 GB residentes en memoria y 5,6 GB en disco, con streaming bajo demanda de los expertos "frios".

El objetivo es claro: ejecutar un modelo de 26B con calidad cercana al BF16 en hardware de consumo, concretamente en un iPhone Air con 11,46 GB de RAM fisica y un limite de 5,99 GB por aplicacion. La build alcanza 8,5-11,0 tokens por segundo en decodificacion con un pico de memoria de 3,84 GB, lo que la situa en la frontera de la inferencia local en dispositivos moviles.

La relevancia actual radica en dos factores: por un lado, demuestra que el offloading selectivo de expertos MoE a almacenamiento NVMe permite retener el 96,5% del rendimiento del modelo BF16 original; por otro, la infraestructura (runtime MLX propio, paquete Swift nativo para iOS/macOS) reduce la barrera de entrada para desplegar modelos de razonamiento en entornos sin GPU dedicada. La licencia no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), cuantizacion con split memoria/disco (formato `inkling2-split-v2`) |
| Parametros totales | 26,4 B |
| Parametros activos | 5,4 B |
| Longitud de contexto | No disponible de forma explicita; se han validado prompts de hasta 20.243 tokens en pruebas de recall multi-needle a 16K |
| Tipos de cuantizacion | Cuantizacion propietaria LookAtMyQuant con split 3,9 GB RAM + 5,6 GB disco; tabla de embeddings en int8; routers duales conmutados por modo (`effort = 0` y Stage-2) |
| Idiomas soportados | Ingles y multilingue (segun tags del repositorio) |
| Licencia | No disponible |
| Formato de pesos | safetensors empaquetados por capa (`layer_XX_packed.safetensors`), binarios de expertos frios (`layer_XX_cold.bin`), `embed_int8.bin`, `routers_effort0.safetensors`, `l18_memory_flash.bin`, `l18_memory_ram.safetensors` y `split.json` |
| Tamano del repositorio | 9,5 GB |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Libreria / runtime | trellis; runtime MLX propio (LookAtMyQuant) y paquete Swift `LookAtMyQuantInkling` |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con 26,4B parametros totales y 5,4B activos por token. La cuantizacion LookAtMyQuant no reentrena el modelo base en su totalidad, sino que aplica un proceso en dos etapas sobre B200: aproximadamente 0,66 horas-B200 para la cuantizacion base de 8,9 GB y alrededor de 1,00 hora-B200 adicional para la destilacion Stage-2 de routers, el entrenamiento de la memoria flash de la capa 18 y la verificacion completa sobre 1.526 items. El tiempo total de build es de aproximadamente 1,66 horas-B200.

La innovacion tecnica central es el split memoria/disco: 3,36 GB de pesos residentes mas 0,52 GB de espacio de trabajo en RAM, mientras que 5,37 GB de expertos frios y 0,23 GB de memoria flash de la capa 18 permanecen en disco y se transmiten bajo demanda mediante `mmap` y lecturas `F_NOCACHE`. Un cache LRU de 256 MB para expertos frios alcanza una tasa de acierto del 96,83%, reduciendo el trafico de flash de 100,7 MB/token a 33,8 MB/token (3,0x menos) con un coste de 11,3 ms/token a 3 GB/s de NVMe. Ademas, se incluyen routers duales conmutados por modo: en prompts con `reasoning_effort = 0` se usan los routers `effort0` y se evita la memoria L18, mientras que en prompts de razonamiento se emplean los routers Stage-2 (3,0x mas rapidos). El runtime permite forzar el modo mediante `LAMQ_SPLIT_ROUTER_MODE`.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`).
- Razonamiento de alta esfuerzo mediante `reasoning_effort` configurable (evaluado a 0,9 en los benchmarks).
- Matematicas: evaluado en MATH-500 dentro del suite de 762 items.
- Generacion de codigo: evaluado en HumanEval (164 items).
- Razonamiento cientifico y de conocimiento: evaluado en MMLU-Pro (200 items) y GPQA (198 items).
- Recall de contexto largo: 100% (16/16) en pruebas multi-needle a profundidades de 4K, 8K, 12K y 15K, con prompts de hasta 20.243 tokens.
- Soporte multilingue segun los tags del repositorio (ingles y multilingue).
- Inferencia en dispositivo movil: runtime Swift nativo para iOS 18+ y macOS 15+ con MLX.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, vision o audio en la informacion proporcionada.

## Casos de uso

- Asistente de razonamiento en iPhone o iPad: el modelo cabe en 3,84 GB de pico de memoria en un iPhone Air, por lo que se puede integrar como asistente local de matematicas y razonamiento sin conexion a la nube, usando el paquete Swift `LookAtMyQuantInkling` y los entitlements de memoria extendida.
- Analisis de documentos largos en escritorio: con recall verificado al 100% hasta 20.243 tokens, es adecuado para resumir o extraer informacion de contratos, articulos o informes extensos en un Mac con Apple Silicon, donde el split de 3,9 GB en RAM libera recursos para otras aplicaciones.
- Generacion de codigo asistida en portatiles sin GPU dedicada: el modelo evalua HumanEval dentro de su suite y puede ejecutarse via `lamq chat` o `lamq serve` en un Mac, sirviendo como autocompletado o revisor de codigo en local.
- Servicio HTTP local de generacion de texto: `lamq serve --port 8080 --ui` expone el modelo como API en red local, util para prototipar aplicaciones que necesitan un LLM privado sin coste de API y con datos que no salen del dispositivo.
- Investigacion en tecnicas de offloading MoE: el repositorio documenta el split, los routers duales y las metricas de trafico de flash, lo que lo convierte en una referencia reproducible para estudiar el equilibrio entre RAM, disco y calidad en modelos MoE.
- Evaluacion de cuantizaciones en movilidad: con 762 items de benchmark y paridad exacta 304/304 tokens frente al runtime MLX de macOS, sirve como banco de pruebas para comparar estrategias de cuantizacion en hardware de consumo.
- Despliegue en entornos con restricciones de memoria: en dispositivos con 12 GB o mas, se puede aumentar `LAMQ_SPLIT_CACHE_MB` para reducir lecturas de disco y mejorar el throughput, lo que lo hace util en kioscos o terminales de punto de venta con Apple Silicon.

## Benchmarks y rendimiento

Resultados del suite de 762 items con alto esfuerzo (`reasoning_effort = 0.9`, temperatura 1,0, hasta 4.096 tokens nuevos):

| Build | Disco total | RAM activa | Macro-4 alto esfuerzo | Delta vs BF16 |
|---|---|---|---|---|
| Referencia BF16 intacta | 52,8 GB | No disponible | 81,66% | - |
| Esta build (3,9+5,6 GB) | 9,46 GB | 3,88 GB | 78,78% | -2,88 pp (96,5% retenido) |
| Cuantizacion todo-en-RAM 3,9 GB | 3,9 GB | No disponible | 46,68% | -34,98 pp |
| Routing sin modificar 8,9 GB | 8,9 GB | No disponible | 79,16% | -2,50 pp |

La build esta estadisticamente empatada con el routing sin modificar de 8,9 GB (McNemar pareado, p = 0,92) y supera en 32,10 puntos porcentuales a la cuantizacion todo-en-RAM de 3,9 GB.

Rendimiento en iPhone Air (A19 Pro, 11,46 GB RAM, decodificacion greedy serial):

| Prompt | Tokens nuevos | Velocidad | TTFT | Acierto RAM+cache | Lectura flash fria/token | Pico RAM | Paridad vs Mac |
|---|---:|---:|---:|---:|---:|---:|---:|
| Matematicas alto esfuerzo | 64 | 10,98 tok/s | 1,59 s | 98,3% | 18,3 MB | 3,81 GB | 64/64 |
| Razonamiento alto esfuerzo | 64 | 10,26 tok/s | 2,60 s | 97,1% | 31,2 MB | 3,83 GB | 64/64 |
| Matematicas (`effort = 0`) | 32 | 10,19 tok/s | 1,88 s | 97,7% | 23,2 MB | 3,83 GB | 32/32 |
| Razonamiento (`effort = 0`) | 48 | 8,98 tok/s | 2,83 s | 95,9% | 46,7 MB | 3,84 GB | 48/48 |
| Codigo (`effort = 0`) | 48 | 8,90 tok/s | 3,56 s | 91,6% | 81,8 MB | 3,81 GB | 48/48 |
| Prosa (`effort = 0`) | 48 | 8,52 tok/s | 2,53 s | 93,0% | 78,7 MB | 3,83 GB | 48/48 |

Recall multi-needle de contexto largo: 100,0% (16/16) en profundidades de 4K, 8K, 12K y 15K. La memoria flash de la capa 18 lee 8,3 KB/token (1,41-1,90 ms/token) y los expertos frios se leen a 2,64-2,97 GB/s sostenidos.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 3,88 GB de RAM activa (3,36 GB residentes + 0,52 GB de trabajo) mas 5,37 GB en disco para expertos frios y 0,23 GB de memoria flash L18.
- Dispositivos validados: iPhone Air (A19 Pro, 11,46 GB de RAM fisica, limite de 5,99 GB por app), con pico medido de 3,84 GB.
- macOS con Apple Silicon: runtime MLX con paridad exacta 304/304 tokens frente al runtime Swift en 6 prompts.
- GPU dedicadas: no se ha validado en A100, H100 ni RTX 4090; el runtime es especifico de MLX (Apple Silicon) y Swift (iOS/macOS). El entrenamiento se realizo en B200 (aproximadamente 1,66 horas-B200).
- Almacenamiento: se recomienda NVMe de al menos 3 GB/s sostenidos para el streaming de expertos frios; el rendimiento de decodificacion depende directamente de esta velocidad.
- Opciones de despliegue: runtime LookAtMyQuant (MLX) via `pip install git+https://github.com/ShinMegamiBoson/lookatmyquant.git`, CLI `lamq generate`, `lamq chat` y `lamq serve --port 8080 --ui`, API Python `runtime_mlx.Runtime`, y paquete Swift `LookAtMyQuantInkling`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Ajuste de rendimiento: `LAMQ_SPLIT_CACHE_MB` (por defecto 256 MB) para aumentar el cache LRU en dispositivos de 12 GB o mas; `LAMQ_SPLIT_NOCACHE=0` para permitir page cache del sistema operativo; `LAMQ_SPLIT_ROUTER_MODE` (`auto`, `he`, `effort0`) para controlar el routing.
- Latencia y throughput medidos: 8,52-10,98 tok/s de decodificacion y 1,59-3,56 s de TTFT en iPhone Air; 11,3 ms/token de coste de lectura de flash a 3 GB/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-LookAtMyQuant (esta build) | 26,4B totales / 5,4B activos | Hasta 20.243 tokens validados | 78,78% macro-4 alto esfuerzo | No disponible | Hugging Face, runtime MLX/Swift |
| Inkling-2-Mini BF16 (referencia) | 26,4B totales / 5,4B activos | No disponible | 81,66% macro-4 alto esfuerzo | No disponible | Hugging Face (52,8 GB) |
| Cuantizacion todo-en-RAM 3,9 GB | 26,4B totales / 5,4B activos | No disponible | 46,68% macro-4 alto esfuerzo | No disponible | No disponible |
| Routing sin modificar 8,9 GB | 26,4B totales / 5,4B activos | No disponible | 79,16% macro-4 alto esfuerzo | No disponible | No disponible |

No se dispone de datos de benchmarks de otros modelos de la misma categoria en la informacion proporcionada, por lo que no se incluyen comparaciones con alternativas externas.

## Limitaciones y advertencias

- La licencia no esta disponible en la informacion proporcionada; no se puede confirmar el uso comercial sin consultar el repositorio del modelo base y del autor de la cuantizacion.
- El rendimiento depende criticamente de la velocidad de almacenamiento: los expertos frios se transmiten desde disco y a 3 GB/s el coste es de 11,3 ms/token; un NVMe mas lento degradara el throughput de forma proporcional.
- La cuantizacion retiene el 96,5% del rendimiento BF16, pero pierde 2,88 puntos porcentuales en el macro-4 de alto esfuerzo; en tareas que requieran la maxima precision, el modelo BF16 sigue siendo superior.
- El runtime es especifico de Apple Silicon (MLX) e iOS/macOS (Swift); no hay soporte documentado para CUDA, vLLM, llama.cpp, Ollama o TGI, lo que limita el despliegue en servidores con GPU NVIDIA.
- En iOS es necesario habilitar los entitlements `com.apple.developer.kernel.increased-memory-limit` y `com.apple.developer.kernel.extended-virtual-addressing`; sin ellos el modelo no podra cargarse.
- El cache LRU por defecto es de 256 MB; en dispositivos con menos memoria, reducirlo aumentara las lecturas de disco y la latencia.
- Los benchmarks se han realizado con decodificacion greedy serial y una temperatura de 1,0 en el suite de 762 items; el comportamiento en otros regimenes de muestreo no esta documentado.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion, limitaciones idiomaticas mas alla de los tags "en" y "multilingual", ni sobre soporte de tool calling o agentes.
- El modelo base es de noviembre de 2026 segun la fecha de creacion del repositorio, por lo que su ecosistema y validacion externa son limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9-5.6GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime LookAtMyQuant (GitHub): https://github.com/ShinMegamiBoson/lookatmyquant
- Paquete Swift `LookAtMyQuantInkling`: https://github.com/ShinMegamiBoson/lookatmyquant/tree/main/runtime_swift
- Documentacion de entitlements iOS: https://github.com/ShinMegamiBoson/lookatmyquant/blob/main/runtime_swift/README.md
