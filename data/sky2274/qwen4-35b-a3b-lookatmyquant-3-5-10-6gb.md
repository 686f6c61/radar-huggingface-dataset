# sky2274/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB es una cuantizacion extrema del modelo MoE Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos) desarrollada por el usuario sky2274 bajo el marco LookAtMyQuant. El checkpoint empaqueta los pesos en un formato dividido que permite ejecutar el modelo con un pico de 3,5 GB de RAM y 10,6 GB de almacenamiento flash, pensado para caber en un smartphone de 8 GB o en un portatil con 8 GB de memoria. Se construye directamente a partir de la variante destilada de 2 bits de 11,4 GB del mismo autor.

La relevancia tecnica esta en el esquema de offload: las capas densas, la cabeza de salida y los expertos enrutados "calientes" residen en memoria (2,90 GB), mientras que los expertos "frios" se almacenan en ficheros binarios alineados a 4.096 bytes y se transmiten bajo demanda mediante `os.pread` con una cache LRU de 256 MB. Incluye dos modos de enrutador conmutables (`stock` y `fast`) que intercambian precision por reduccion de trafico de almacenamiento (141,0 MB frente a 59,3 MB de lectura flash por token).

El modelo base Qwen4-35B-A3B es una arquitectura MoE de Qwen; esta ficha describe la cuantizacion, no el modelo original. La licencia no esta disponible en la informacion proporcionada, lo que supone un riesgo para uso comercial. El repo ocupa 18,5 GB en disco (15,62 GB en frio mas pesos calientes y tablas n-gram).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), cuantizacion LookAtMyQuant con split RAM/flash |
| Parametros totales | 35.000 millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | destilado 2 bits con cola de 2-3 bits; pesos empaquetados en safetensors + binarios frios alineados |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (capas empaquetadas), `.bin` (expertos frios), `steering.safetensors`, `ple_ngram.bin` |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo MoE Qwen4-35B-A3B, con 35.000 millones de parametros totales y 3.000 millones activos por token. La cuantizacion aplica un esquema de destilacion a 2 bits sobre las proyecciones densas y los expertos enrutados, con una cola de precision de 2-3 bits que, segun el autor, recupera +6,4 puntos porcentuales en recall factual sobre PopQA y SimpleQA sin coste adicional de RAM. El split divide el modelo en 40 capas: cada capa tiene un fichero `layer_XX_packed.safetensors` (proyecciones densas y expertos calientes) y un `layer_XX_cold.bin` (expertos frios transmitidos bajo demanda).

La innovacion principal es el esquema de offload con dos modos de enrutador conmutables incluidos en `steering.safetensors`: `stock` (precision completa, 85,17% de acierto combinado, 141,0 MB de lectura flash por token) y `fast` (59,3 MB por token, reduccion de 2,4x en trafico de almacenamiento, 74,90% de acierto). Tambien incluye una tabla n-gram/embedding de 100 millones de tokens (7,07 GB) con lectura paralela de 16 vias, adaptadores densos compactos de rango 16 (~28 MB) y un drafter especulativo de 4 bits opcional de 51,9 MB. El runtime LookAtMyQuant soporta Apple Silicon (MLX) y NVIDIA CUDA.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation).
- Razonamiento matematico: 71,67% en Competition Math (60 items) y 97,01% en MATH-500 nivel 5 (67 items) en modo `stock`.
- Razonamiento cientifico de posgrado: 68,75% en Graduate Science (64 items, modo `stock`).
- Razonamiento multi-hop en contextos de 8K a 32K: 100,00% en modo `stock` (72 items).
- Modo thinking: la API Python expone `thinking=True` en `rt.stream()`.
- Soporte de decodificacion especulativa con drafter de 4 bits (1,87 tokens por paso de verificacion, sin perdida).
- Capacidades multilingues limitadas al ingles segun la model card.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Inferencia en movil sin conexion: el checkpoint cabe en un smartphone de 8 GB (3,5 GB de pico de RAM) y permite ejecutar un MoE de 35B en local, util para asistentes personales con privacidad de datos.
- Razonamiento matematico en dispositivo: con 97,01% en MATH-500 nivel 5 en modo `stock`, sirve para tutoria de matematicas o verificacion de calculos sin enviar datos a la nube.
- Analisis de documentos largos en portatil: el rendimiento del 100% en multi-hop de 8K a 32K permite resumir y cruzar informacion de contratos o informes tecnicos en un portatil de 8 GB.
- Prototipado de agentes con razonamiento multi-paso: el modo thinking y el drafter especulativo (74,8 tokens/s en M5 Max con drafter y modo `fast`) permiten iterar rapidamente en local antes de desplegar en servidor.
- Despliegue en GPU de gama alta con offload: en H100 alcanza 157,0 tokens/s en modo `stock` y 163,0 en `fast`, adecuado para servir un modelo grande con huella de VRAM reducida en entornos con NVMe rapido.
- Educacion e investigacion en cuantizacion: el repo documenta el esquema de split, la cache LRU y los modos de enrutador, por lo que sirve como referencia reproducible para estudiar tecnicas de offload de MoE.
- Evaluacion de robustez de cuantizacion: la comparativa de la lineup (19,1 GB, 14,7 GB, 11,4 GB, 5,3-13,5 GB y 3,5-10,6 GB) permite medir la degradacion de precision segun el presupuesto de memoria.

## Benchmarks y rendimiento

Resultados publicados por el autor para los dos modos de enrutador (263 items combinados):

| Benchmark | `stock` (default) | `fast` |
|---|---:|---:|
| Competition Math (60) | 71,67% | 55,00% |
| MATH-500 L5 (67) | 97,01% | 95,52% |
| Graduate Science (64) | 68,75% | 46,88% |
| Multi-Hop 8K-32K (72) | 100,00% | 97,22% |
| Precision combinada (263) | 85,17% | 74,90% |
| Divergencia next-token 0-16K (nats/token) | 0,0922 | 0,1284 |
| Lectura flash fria por token | 141,0 MB | 59,3 MB |

Velocidad de decodificacion (single-stream, bs=1, suma de kernels GPU y lecturas NVMe/PCIe solapadas):

| Modo | H100 (tokens/s) | Apple M5 Max (tokens/s) | M5 Max + drafter 4 bits (tokens/s) |
|---|---:|---:|---:|
| `stock` | 157,0 | 60,4 | 61,5 |
| `fast` | 163,0 | 64,3 | 74,8 |

Comparativa dentro de la lineup LookAtMyQuant (263 items):

| Release | Memoria | Almacenamiento | Precision combinada | Divergencia (nats/token) |
|---|---:|---:|---:|---:|
| 19,1 GB | 19,1 GB | 26,13 GB | 90,11% | 0,0206 |
| 14,7 GB | 14,7 GB | 21,69 GB | 88,59% | 0,0495 |
| 11,4 GB | 11,4 GB | 18,45 GB | 85,17% | 0,0922 |
| 5,3-13,5 GB split | 5,3 GB pico | 17,07 GB frio | 84,41% / 88,59% | 0,0813 / 0,0495 |
| 3,5-10,6 GB (este repo) | 3,5 GB pico | 15,62 GB frio | 85,17% / 74,90% | 0,0922 / 0,1284 |
| Drafter 4 bits | 51,9 MB | 51,9 MB | sin perdida (1,87 tok/paso) | 0,0000 |

## Requisitos de hardware

- RAM: 3,5 GB de pico en inferencia (2,90 GB de pesos calientes, 0,256 GB de cache LRU de expertos frios, ~0,45 GB de cache KV y overhead del runtime).
- Almacenamiento: 15,62 GB de flash frio; 18,5 GB totales en disco. Se recomienda NVMe por la latencia de `os.pread` (141,0 MB o 59,3 MB por token segun modo).
- GPU recomendadas: NVIDIA H100 (157,0-163,0 tokens/s), Apple Silicon M5 Max via MLX (60,4-74,8 tokens/s). El runtime soporta CUDA y MLX.
- Consumer GPU: el diseno esta orientado a equipos de 8 GB de memoria (smartphone o portatil), no a GPUs de consumo con VRAM dedicada; no se documenta soporte para RTX 4090.
- Opciones de despliegue: runtime LookAtMyQuant (`pip install git+https://github.com/ShinMegamiBoson/lookatmyquant.git`), CLI `lamq generate` y API Python `runtime_mlx.Runtime`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de velocidad de decodificacion; el drafter de 4 bits mejora el modo `fast` en M5 Max de 64,3 a 74,8 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (263 items) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (3,5-10,6 GB) | 35B totales / 3B activos | no disponible | 85,17% (stock) / 74,90% (fast) | no disponible | Hugging Face, runtime LookAtMyQuant |
| LookAtMyQuant 11,4 GB | 35B / 3B | no disponible | 85,17% | no disponible | Hugging Face |
| LookAtMyQuant 19,1 GB | 35B / 3B | no disponible | 90,11% | no disponible | Hugging Face |
| Qwen4-35B-A3B (base) | 35B / 3B | no disponible | no disponible | no disponible | Hugging Face (Qwen) |

No se dispone de datos de benchmarks de modelos de otros autores para una comparacion cruzada; la comparativa se limita a la propia lineup del autor y al modelo base.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial; verificar con el autor y con la licencia del modelo base Qwen4-35B-A3B antes de produccion.
- Solo ingles: la model card declara `language: en`; el rendimiento en castellano no esta evaluado.
- Precision degradada frente al modelo completo: divergencia de 0,0922 nats/token en modo `stock` y 0,1284 en `fast`; el modo `fast` cae a 55,00% en Competition Math y 46,88% en Graduate Science.
- Dependencia critica de almacenamiento: el rendimiento depende de la latencia de `os.pread` y del NVMe; en almacenamiento lento el throughput se degrada de forma severa.
- Riesgo de alucinacion: inherente a la cuantizacion a 2 bits; el autor reporta recuperacion de +6,4 pp en recall factual con la cola de 2-3 bits, lo que implica que sin ella el recall es menor.
- Repo con 0 descargas y 0 likes: sin validacion externa de la comunidad; los benchmarks son autoinformados por el autor.
- Runtime propietario: requiere el paquete LookAtMyQuant; no hay soporte documentado para vLLM, llama.cpp u Ollama, lo que limita la integracion en pipelines estandar.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento mas alla de los 32K evaluados en multi-hop.
- Fecha de creacion futura (2026-12-10) en los metadatos: inconsistencia que conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sky2274/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint origen 11,4 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.4GB
- Variante 19,1 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-19.1GB
- Variante 14,7 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB
- Variante split 5,3-13,5 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB
- Drafter especulativo 4 bits: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
- Runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
