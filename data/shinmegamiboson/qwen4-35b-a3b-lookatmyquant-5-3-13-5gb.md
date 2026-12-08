# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB es una cuantizacion extrema del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. La publica el usuario shinmegamiboson bajo el marco LookAtMyQuant, un runtime propio que combina pesos residentes en memoria con expertos en frio almacenados en disco y transmitidos bajo demanda mediante `os.pread`. El resultado es un checkpoint que ocupa 17,07 GB en disco (21,89 GB en total con las tablas auxiliares) pero que en ejecucion mantiene un pico de solo 5,3 GB de RAM.

La innovacion principal es la separacion entre capas densas, cabeza de salida y expertos "calientes" (4,78 GB residentes) frente a expertos "frios" (17,07 GB en flash), junto con cuatro modos de enrutador conmutables que permiten intercambiar precision por trafico de disco sin tocar un solo peso de experto. El modo por defecto (`sweetspot`) lee 78,4 MB por token y alcanza un 84,41% de precision combinada en un conjunto de 263 items; el modo `stock` sube al 88,59% con 160 MB por token.

Es relevante porque demuestra que un MoE de 35B puede servirse en hardware con poca memoria (portatiles Apple Silicon, GPUs consumer con poca VRAM) manteniendo velocidades de decodificacion de decenas de tokens por segundo, a costa de un almacenamiento rapido en disco. El runtime soporta Apple Silicon (MLX) y NVIDIA CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 40 capas segun los ficheros `layer_00` a `layer_39` |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | no disponible (se mencionan pruebas hasta 32K en los benchmarks del autor) |
| Tipos de cuantizacion | Cuantizacion propietaria LookAtMyQuant con split RAM/flash, expertos frios de 4.096 bytes alineados, modo 4-bit para el drafter especulativo |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors empaquetados (`layer_XX_packed.safetensors`, `head_packed.safetensors`, `embed_packed.safetensors`, `steering.safetensors`, `luts.safetensors`) y binarios de expertos frios (`layer_XX_cold.bin`) |
| Tamano en disco | 21,89 GB total (17,07 GB de expertos frios + residentes y tablas) |
| Pico de RAM en inferencia | 5,3 GB (4,78 GB pesos calientes + 0,256 GB cache LRU + ~0,45 GB KV cache y overhead) |
| Runtime | LookAtMyQuant (`lamq`), libreria `trellis` |
| Backends | Apple Silicon MLX y NVIDIA CUDA |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer MoE de 35B parametros totales con 3B activos por token. Esta ficha no dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, si hubo RLHF o DPO); esa informacion corresponde a la model card original de Qwen, no incluida aqui.

La contribucion tecnica de esta publicacion es el esquema de cuantizacion LookAtMyQuant: las proyecciones densas, la cabeza de salida, el embedding de entrada y los expertos enrutados mas solicitados residen en memoria, mientras que el resto de expertos se almacenan en ficheros `layer_XX_cold.bin` alineados a 4.096 bytes y se transmiten con `os.pread` a traves de una cache LRU de 256 MB. Incluye una tabla n-gram de capa 1 de 100M de tokens (7,07 GB) transmitida con 16 vias paralelas de `os.pread` y fijado opcional de buckets calientes en RAM mediante `--ple-ram-mb`. Los cuatro modos de enrutador (`stock`, `balanced`, `sweetspot`, `turbo`) se empaquetan en `steering.safetensors` (~40 MB cada uno) y permiten elegir entre maxima precision y minimo trafico de flash sin modificar los pesos de los expertos. Tambien se ofrece un drafter especulativo de 4 bits de 51,9 MB que acelera la decodificacion en Apple Silicon con 1,87 tokens por paso de verificacion y perdida nula.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento matematico: los benchmarks del autor incluyen competicion matematica (60 items), MATH-500 nivel 5 (67 items) y ciencia de posgrado (64 items).
- Razonamiento multi-hop con contexto largo: pruebas de 8K a 32K tokens (72 items).
- Modo de pensamiento activable mediante el parametro `thinking=True` en la API Python.
- Decodificacion especulativa opcional con drafter de 4 bits (solo Apple Silicon segun los ejemplos de la model card).
- Conmutacion en caliente de cuatro modos de enrutador para ajustar precision frente a latencia y trafico de disco.
- No se documentan capacidades de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue en portatiles Apple Silicon con memoria unificada limitada: con 5,3 GB de pico de RAM y 17,07 GB en SSD, el modelo cabe en un MacBook con 16 GB de memoria unificada, algo imposible con el checkpoint original de 35B. El modo `sweetspot` ofrece 61 tokens/s en un M5 Max.
- Inferencia en GPUs consumer con poca VRAM: el reparto RAM/flash permite ejecutar el modelo en una RTX 4090 (24 GB) manteniendo los expertos frios en NVMe, con velocidades medidas en H100 de 151-159 tokens/s segun modo.
- Razonamiento matematico asistido: el modo `stock` alcanza un 98,51% en MATH-500 nivel 5 y un 80% en problemas de competicion, adecuado para tutoria o verificacion de calculos paso a paso.
- Analisis de documentos largos: las pruebas de multi-hop de 8K a 32K con hasta un 100% de acierto en los modos `balanced` y `sweetspot` lo hacen util para resumen y pregunta-respuesta sobre contratos, informes o articulos extensos.
- Servicio de chat con presupuesto de memoria ajustado: la API Python con `rt.stream()` permite integrar el modelo en aplicaciones conversacionales con streaming de tokens y control del modo de enrutador segun la carga.
- Experimentacion en investigacion de cuantizacion: la linea LookAtMyQuant publica variantes de 3,5 a 19,1 GB con precisiones y divergencias medidas, lo que permite estudiar el compromiso entre memoria, almacenamiento y calidad de forma reproducible.
- Prototipado en CI/CD o entornos efimeros: al separar pesos residentes y frios en ficheros independientes, es posible cachear los expertos frios en un volumen compartido y mantener solo los 4,78 GB calientes por instancia.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto combinado de 263 items, por modo de enrutador:

| Modo de enrutador | Lectura flash por token | Matematica competicion (60) | MATH-500 L5 (67) | Ciencia posgrado (64) | Multi-hop 8K-32K (72) | Precision combinada (263) | Divergencia 0-16K (nats/token) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `stock` | 160,0 MB | 80,00% | 98,51% | 75,00% | 98,61% | 88,59% | 0,0495 |
| `balanced` | 139,7 MB | 71,67% | 97,01% | 73,44% | 100,00% | 86,31% | 0,0628 |
| `sweetspot` (por defecto) | 78,4 MB | 70,00% | 95,52% | 68,75% | 100,00% | 84,41% | 0,0813 |
| `turbo` | 53,2 MB | 70,00% | 100,00% | 59,38% | 81,94% | 78,33% | 0,1004 |

Velocidad de decodificacion en un solo flujo (suma de kernels GPU medidos mas lecturas NVMe/PCIe solapadas, `bs=1`, no throughput de servidor):

| Modo de enrutador | H100 (tokens/s) | Apple M5 Max (tokens/s) | Apple M5 Max + drafter 4-bit (tokens/s) |
|---|---:|---:|---:|
| `stock` | 151,5 | 57,5 | 54,9 |
| `balanced` | 152,8 | 58,3 | 61,8 |
| `sweetspot` | 157,0 | 61,0 | 71,8 |
| `turbo` | 158,8 | 62,1 | 73,8 |

Comparativa dentro de la propia linea LookAtMyQuant:

| Variante | Memoria | Almacenamiento | Precision combinada (263) | Divergencia (nats/token) |
|---|---:|---:|---:|---:|
| 19,1 GB | 19,1 GB | 26,13 GB | 90,11% | 0,0206 |
| 14,7 GB | 14,7 GB | 21,69 GB | 88,59% | 0,0495 |
| 11,4 GB | 11,4 GB | 18,45 GB | 85,17% | 0,0922 |
| 5,3-13,5 GB (esta ficha) | 5,3 GB pico | 17,07 GB frio | 84,41% / 88,59% | 0,0813 / 0,0495 |
| 3,5-10,6 GB movil | 3,5 GB pico | 15,62 GB frio | 85,17% / 74,90% | 0,0922 / 0,1284 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM de inferencia: 5,3 GB de pico (4,78 GB de pesos calientes, 0,256 GB de cache LRU de expertos frios, ~0,45 GB de KV cache y overhead).
- Almacenamiento: 21,89 GB totales en disco; se recomienda SSD NVMe por el streaming de expertos frios (medido a 12,51 GB/s en un M5 Max).
- GPU recomendadas: NVIDIA H100 (151-159 tokens/s segun modo); Apple Silicon M5 Max (57-74 tokens/s). No se documentan medidas en A100 ni RTX 4090, aunque el reparto RAM/flash esta disenado para GPUs con poca VRAM.
- GPU consumer: el pico de 5,3 GB de RAM/VRAM hace que quepa en cualquier GPU con 8 GB o mas, siempre que el almacenamiento frio sea rapido. No hay cifras publicadas para RTX 4090.
- Despliegue: runtime LookAtMyQuant (`pip install git+https://github.com/ShinMegamiBoson/lookatmyquant.git`), comando `lamq generate` con `--router-mode`, `--drafter`, `--device cuda` o `--ple-ram-mb`; API Python `runtime_mlx.Runtime` en Apple Silicon. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de velocidad de decodificacion; son medidas de un solo flujo, no throughput agregado de servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB | 35B totales / 3B activos | no disponible | 84,41% (sweetspot) / 88,59% (stock) en 263 items | no disponible | Hugging Face, runtime propio |
| Qwen4-35B-A3B-LookAtMyQuant-14.7GB | 35B totales / 3B activos | no disponible | 88,59% en 263 items | no disponible | Hugging Face, runtime propio |
| Qwen4-35B-A3B-LookAtMyQuant-19.1GB | 35B totales / 3B activos | no disponible | 90,11% en 263 items | no disponible | Hugging Face, runtime propio |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks estandar para comparar con alternativas de otros autores (por ejemplo, otros MoE de 30-40B). La comparacion se limita a variantes de la misma linea LookAtMyQuant y al modelo base.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta documentado.
- La licencia no esta disponible en la informacion proporcionada; no puede asumirse uso comercial sin verificar la licencia del modelo base Qwen/Qwen4-35B-A3B.
- La cuantizacion introduce perdida de precision medible: la divergencia de next-token frente al modelo de referencia va de 0,0495 nats/token (`stock`) a 0,1004 (`turbo`), y la precision combinada cae del 88,59% al 78,33% entre esos modos.
- El modo por defecto (`sweetspot`) sacrifica precision en ciencia de posgrado (68,75% frente a 75,00% en `stock`) y en matematica de competicion (70,00% frente a 80,00%).
- El rendimiento depende criticamente de la velocidad del almacenamiento: los expertos frios se transmiten desde disco en cada token (53-160 MB por token segun modo), por lo que un SSD lento degrada gravemente la latencia.
- Requiere un runtime propio (LookAtMyQuant) y no es compatible con ecosistemas estandar como llama.cpp, vLLM u Ollama, lo que limita su integracion en infraestructura existente.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Las cifras de velocidad son medidas de un solo flujo y suma de kernels, no throughput end-to-end de servidor; no deben extrapolarse a cargas concurrentes.
- El drafter especulativo de 4 bits solo se documenta para Apple Silicon MLX.
- El repositorio tiene solo 3 likes y 11.945 descargas en el momento de la consulta; es un artefacto de autor individual, no una publicacion oficial de Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 14.7 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB
- Variante 19.1 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-19.1GB
- Variante 11.4 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.4GB
- Variante movil 3.5-10.6 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB
- Drafter especulativo 4-bit: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
- Repositorio del runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
