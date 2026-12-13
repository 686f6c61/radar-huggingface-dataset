# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-17.1GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-3.5-17.1GB es una cuantizacion extrema del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. La publica el usuario shinmegamiboson bajo el ecosistema LookAtMyQuant, una herramienta de compresion con streaming desde disco que permite ejecutar el modelo con un pico de RAM de 3,5 GB y un checkpoint en disco de 17,1 GB. El objetivo declarado es caber en un movil de 8 GB de RAM o un portatil de 8 GB, incluyendo iPhone y Apple Silicon.

La innovacion central no es una cuantizacion clasica de pesos, sino una division del checkpoint en pesos calientes residentes en memoria (capas densas, cabeza de salida, routers y 644 expertos enrutados mas usados, unos 2,79 GB) y expertos frios almacenados en ficheros `layer_XX_cold.bin` alineados a 4096 bytes (9,20 GB) que se leen bajo demanda con `os.pread`. Ademas, la tabla de embeddings de tokens (1,02 GB en BF16) y una tabla n-gram de 6,88 GB se transmiten desde disco sin ocupar RAM.

La relevancia actual radica en que demuestra inferencia de un MoE de 35B en hardware de consumo con calidad de razonamiento medida: el modo `stock` alcanza un 83,50 % de media en el benchmark interno `GSQ-RCO-eval` xhigh (1.419 completaciones), superando segun el autor a cuantizaciones de 11,88 GB y 16,16 GB en solo 3,5 GB de RAM. Es, por tanto, un experimento de compresion agresiva orientado a despliegue movil, no un checkpoint de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (Qwen4 MoE), con MTP (Multi-Token Prediction) opcional |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (modelo base A3B) |
| Longitud de contexto | 128K (cap usado en la evaluacion `xhigh`) |
| Tipos de cuantizacion | Split packed propietario LookAtMyQuant v3 (base 11,8 GB), tabla n-gram comprimida de 6,88 GB, vision en tiers 2.5bpw / 4.0bpw / 5.5bpw / bf16, MTP companion a 3 bits |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors + ficheros `layer_XX_cold.bin` + `steering.safetensors`; runtime propio `lookatmyquant` (MLX y CUDA) |
| Tamano del repo | 19,9 GB (checkpoint en disco 17,1 GB) |
| Pico de RAM | 3,50 GB (2,79 GB pesos calientes + 256 MB cache LRU de expertos frios + ~0,45 GB KV cache y overhead) |
| Memoria activa (Metal) | 2,39 GB |
| Libreria | trellis / lookatmyquant >= 0.6.2 (>= 0.7.0 para MTP y vision) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos por token, disenado por el equipo Qwen. Esta ficha no dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion del corpus ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo base, no incluida en la informacion proporcionada.

La contribucion de esta cuantizacion es un esquema de particion en tres niveles. Primero, los pesos calientes (capas densas, cabeza de salida, routers conmutables y los 644 expertos mas solicitados) residen en memoria. Segundo, los 9.596 expertos restantes se almacenan en ficheros frios alineados a 4096 bytes y se leen bajo demanda con una cache LRU de 256 MB. Tercero, la tabla de embeddings de 1,02 GB y la tabla n-gram de 6,88 GB se transmiten con `os.pread` sin ocupar RAM. Se incluyen tres modos de router en `steering.safetensors` (`stock`, `balanced`, `fast`) que intercambian tasa de acierto de cache por precision de razonamiento. Ademas, hay decodificacion especulativa nativa mediante un companion MTP de 373,6 MB a 3 bits (3,054 tokens por paso de verificacion) y vision multimodal opcional con tiers de precision.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos con modo de pensamiento largo (benchmark `xhigh`).
- Razonamiento matematico de competicion (AIME 2025) y cientifico de posgrado (GPQA Diamond).
- Generacion de codigo (LiveCodeBench v6).
- Vision multimodal opcional mediante `--image`, con tiers de precision 2.5bpw, 4.0bpw, 5.5bpw y bf16, y modos de memoria `auto`, `offload`, `stream`, `resident` y `cpu`.
- Decodificacion especulativa nativa (MTP) opcional con `--mtp`, sin perdida en greedy y muestreo por temperatura.
- Conmutacion instantanea de router entre modos `stock`, `balanced` y `fast`.
- Streaming de pesos desde disco con `os.pread`, sin coste de RAM para embeddings y tabla n-gram.
- Soporte de Apple Silicon (Metal/MLX) y NVIDIA CUDA.
- Capacidades multilingues: solo ingles declarado.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Inferencia de razonamiento en movil: el checkpoint cabe en un presupuesto de 8 GB de RAM con 3,50 GB de pico, lo que permite ejecutar un MoE de 35B en un iPhone o portatil de 8 GB usando el modo `fast` a 13,2 tokens/s en un M5 Max.
- Evaluacion de matematicas y ciencia en local: los modos `stock` (95,33 % AIME 2025, 86,03 % GPQA) permiten reproducir pruebas de razonamiento sin GPU de datacenter, con la penalizacion de velocidad que impone el streaming desde disco.
- Asistente de codigo en portatil: LiveCodeBench v6 del 69,14 % en modo `stock` lo hace util para autocompletado y explicacion de fragmentos en entornos sin GPU dedicada.
- Analisis de imagenes en dispositivo: con `--image` y el tier `2.5bpw` (139,6 MB), se puede consultar graficos o capturas con vision en movil, usando `--vision-mode offload` o `stream` para no ocupar RAM durante la decodificacion de texto.
- Prototipado de agentes con contexto largo: los 128K tokens de contexto permiten mantener historiales extensos en tareas de varios pasos, aunque el throughput limitado (2,4-13,2 tok/s) lo hace mas adecuado para prototipos que para produccion interactiva.
- Investigacion en compresion y cuantizacion: sirve como referencia reproducible para medir el impacto de la seleccion de expertos calientes y los modos de router en la calidad, comparando contra cuantizaciones estandar de 11,88 GB y 16,16 GB.
- Despliegue edge en CUDA: en una H100 con 3,28 GB de VRAM y 3,4 tok/s en modo `fast`, puede usarse para servir el modelo en entornos con memoria muy restringida por GPU.

## Benchmarks y rendimiento

Resultados del benchmark interno `GSQ-RCO-eval` xhigh (1.419 completaciones, cap de 128K) segun el autor:

| Modo de router | Acierto RAM+LRU (%) | Lectura fria por token (MB) | KL de pensamiento (nats/tok) | AIME 2025 (%) | GPQA Diamond (%) | LiveCodeBench v6 (%) | Media 3 tareas (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `stock` (por defecto) | 38,9 | 195,4 | 0,0176 | 95,33 | 86,03 | 69,14 | **83,50** |
| `balanced` | 60,5 | 128,0 | 0,0400 | no disponible | no disponible | no disponible | no disponible |
| `fast` | 76,4 | 78,1 | 0,0470 | 85,00 | 70,20 | 60,76 | **71,99** |

Memoria y velocidad medidas por el autor:

| Hardware | Modo | Memoria activa (GB) | Pico (GB) | Carga en caliente (s) | Decodificacion (tok/s) |
|---|---|---:|---:|---:|---:|
| Apple M5 Max (MLX) | `stock` | 2,39 | 3,08 Metal (3,25 RSS) | 1,48 | 9,8 |
| Apple M5 Max (MLX) | `balanced` | 2,39 | 3,13 Metal (3,34 RSS) | 1,09 | 11,1 |
| Apple M5 Max (MLX) | `fast` | 2,39 | 3,10 Metal (3,34 RSS) | 1,00 | 13,2 |
| NVIDIA H100 (CUDA) | `stock` | no disponible | 3,28 VRAM | 3,31 | 2,4 |
| NVIDIA H100 (CUDA) | `balanced` | no disponible | 3,28 VRAM | no disponible | 2,8 |
| NVIDIA H100 (CUDA) | `fast` | no disponible | 3,28 VRAM | no disponible | 3,4 |

No se han publicado resultados de benchmarks independientes en la informacion disponible; todas las cifras proceden de la model card del autor.

## Requisitos de hardware

- VRAM/RAM de inferencia: 3,50 GB de pico en Apple Silicon (2,39 GB activos en Metal) y 3,28 GB de VRAM en NVIDIA CUDA.
- GPU recomendadas: Apple M5 Max (medido), NVIDIA H100 (medido); el runtime soporta CUDA en general, pero no se especifican otras GPUs.
- Cabe en GPU de consumo: el diseno apunta a moviles y portatiles de 8 GB; no se detallan modelos concretos de RTX ni de moviles probados.
- Almacenamiento: 17,1 GB de checkpoint en disco, mas 19,9 GB de tamano total del repo; requiere disco rapido porque el rendimiento depende de lecturas `os.pread` (195,4 MB/token en modo `stock`).
- Opciones de despliegue: runtime propietario `lookatmyquant >= 0.6.2` (>= 0.7.0 para MTP y vision), instalable como `pip install --upgrade git+https://github.com/ShinMegamiBoson/lookatmyquant.git` o `lookatmyquant[cuda]`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 9,8-13,2 tok/s en M5 Max segun modo; 2,4-3,4 tok/s en H100. Carga en caliente entre 1,00 y 3,31 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria | Calidad (segun autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este checkpoint (3,5-17,1 GB) | 35B totales / 3B activos | 128K | 3,50 GB pico | 83,50 % medio (modo `stock`) | no disponible | Hugging Face, runtime propio |
| LookAtMyQuant v3 11,8 GB (mismo autor) | 35B / 3B | 128K | 11,8 GB | por debajo del modo `stock` (+4,58 pp) | no disponible | Hugging Face |
| ISTA-DASLab IQ2_S | 35B / 3B | 128K | 11,88 GB | inferior al modo `stock` segun el autor | no disponible | Hugging Face |
| Unsloth UD-Q2_K_XL | 35B / 3B | 128K | 16,16 GB | inferior al modo `stock` segun el autor | no disponible | Hugging Face |

La comparativa se basa exclusivamente en las afirmaciones de la model card; no se aportan cifras independientes de los modelos alternativos.

## Limitaciones y advertencias

- El rendimiento depende criticamente de la velocidad de disco: el modo `stock` lee 195,4 MB por token, por lo que un almacenamiento lento degrada drasticamente los tokens por segundo.
- Solo declara soporte de ingles; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- El modo `fast` reduce la calidad de razonamiento de forma notable: 71,99 % frente a 83,50 % de media, con caidas de 95,33 % a 85,00 % en AIME 2025.
- Los benchmarks son internos (`GSQ-RCO-eval`) y autoinformados por el autor; no hay validacion independiente.
- Riesgo de alucinacion inherente a un modelo de 35B cuantizado de forma agresiva; la KL de pensamiento (0,0176-0,0470 nats/tok) indica divergencia respecto al modelo sin cuantizar.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; debe verificarse en el modelo base Qwen4-35B-A3B antes de cualquier despliegue productivo.
- El runtime `lookatmyquant` es propietario y no se integra con stacks estandar (vLLM, llama.cpp, TGI), lo que limita su adopcion en produccion.
- La vision y el MTP son opcionales y requieren repositorios companion adicionales y versiones >= 0.7.0 del runtime.
- El throughput en H100 (2,4-3,4 tok/s) es bajo para servir multiples usuarios; el checkpoint esta optimizado para un solo flujo en dispositivos con poca memoria, no para batch.

## Enlaces

- Hugging Face: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-17.1GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint v3 11,8 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.8GB
- Variante con tabla completa 51,2 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-51.2GB-FullTable
- Companion MTP: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-mtp
- Companion de vision: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-vision
- Repositorio del runtime: https://github.com/ShinMegamiBoson/lookatmyquant
