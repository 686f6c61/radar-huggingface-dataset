# ZedHez/Nemotron-3.5-Super-VL-120B-A12B-Text-Basalt

## Resumen

Nemotron-3.5-Super-VL-120B-A12B-Text-Basalt es un paquete de pesos cuantizados en formato `.basalt`, preparado por ZedHez a partir del checkpoint oficial NVIDIA `nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4`. Empaqueta la variante textual del modelo (sin el codificador de vision RADIO) para el motor de inferencia Basalt, optimizado para GPU Blackwell como la RTX 5090. El modelo base es un transformer hibrido con capas Mamba2 y mezcla de expertos (MoE) de 120B parametros totales y 12B activos.

El objetivo del paquete es reducir huella en disco y acelerar la decodificacion frente a la release oficial GGUF ejecutada con `llama.cpp` sobre el mismo hardware. Incluye un drafter LiLiCorr para decodificacion especulativa, conversion de capas densas a planos NVFP4 y un esquema de reparto de expertos entre GPUs (`peer_split` + `keep_homes`) que paraleliza todas las tarjetas en cada capa MoE.

Es relevante para quienes despliegan modelos MoE grandes en estaciones de trabajo con dos o cuatro GPUs consumer (RTX 5090, RTX 3090) y necesitan throughput alto con consumo de memoria reducido. El paquete pesa 64,28 GiB (variante Ultra-Slim) o 66,70 GiB (variante Balanced MX8-Dense), frente a los 71,64 GiB de la release GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Mamba2 y mezcla de expertos (MoE) |
| Parametros totales | 120B |
| Parametros activos | 12B |
| Longitud de contexto | Hasta 1M tokens en configuracion de tres tarjetas (los benchmarks de velocidad se hicieron a 16K) |
| Tipos de cuantizacion | NVFP4 (planos densos NVFP4_PLANES + expertos NVFP4); variante Balanced con capas densas MXFP8 |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | `.basalt` (Basalt); base oficial en NVFP4 |

## Arquitectura y entrenamiento

El modelo base combina capas Mamba2 (state space model) con capas de atencion y una estructura de mezcla de expertos. El enrutado MoE admite top-22 expertos, lo que obliga a ampliar la capacidad de slots del kernel de 16 a 32 en el motor Basalt. El checkpoint original de NVIDIA esta publicado en precision NVFP4, orientado a las unidades de tensor de cuarta generacion de Blackwell.

Sobre el paquete de ZedHez: las capas densas (`ssm_in`, `ssm_out`, `attn`, `latent`, `output` y el stack de expertos compartido) se convierten a planos FP4 (`NVFP4_PLANES`); los expertos se almacenan en NVFP4 con precision bit-exacta. El drafter LiLiCorr para decodificacion especulativa va integrado, con 22 slots de enrutado. El reparto multigPU usa `peer_split` ponderado por ancho de banda de HBM y `keep_homes` para que la GPU principal conserve expertos locales. No hay informacion en la model card sobre composicion del dataset de entrenamiento, numero de tokens vistas ni fases de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto en seis idiomas (ingles, espanol, frances, aleman, italiano y japones).
- Razonamiento y generacion de codigo y matematicas (evaluados en los benchmarks de fidelidad de salida sobre WikiText, codigo y matematicas).
- Capacidad multimodal del modelo base (vision mediante codificador RADIO), no incluida en este paquete: solo texto.
- Decodificacion especulativa nativa mediante drafter LiLiCorr integrado.
- Servidor HTTP compatible con API de OpenAI (verificado en dos RTX 5090).
- Capacidades de agente y tool calling: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de texto de alta velocidad en estacion de trabajo: con dos RTX 5090 y 16K de contexto el paquete alcanza 215,5 tok/s en prompt canonico y 254,2 tok/s en prompts de dominio, un 1,55x-1,85x sobre la release GGUF, lo que lo hace viable para generacion interactiva local.
- Despliegue en servidor con API OpenAI: el chequeo del servidor HTTP compatible paso en dos RTX 5090; se puede conectar directamente a clientes y frameworks que esperan ese contrato.
- Reduccion de huella en disco: el paquete de 64,28 GiB incluye el drafter, 7,36 GiB menos que el GGUF mas pequeno (71,64 GiB), relevante en entornos de contenedores o maquinas con almacenamiento limitado.
- Procesado de prompts de dominio (prosa, codigo, matematicas) a mayor throughput: los prompts de dominio suben a 254,2 tok/s frente a 137,2 tok/s del GGUF, util para pipelines por lotes donde la lectura de contexto es el cuello de botella.
- Reparto multigPU heterogeneo: el modo `peer_split` ponderado por ancho de banda permite combinar dos RTX 5090 con dos RTX 3090 y paralelizar todas las tarjetas en cada capa MoE, reutilizando hardware mixto.
- Despliegue con contexto extendido: la configuracion de tres tarjetas esta pensada para 1M de tokens, aunque los benchmarks de velocidad se limitaron a 16K.
- Evaluacion de cuantizacion y fidelidad: el paquete se acompana de estudios de KLD de vocabulario completo, perplejidad y acuerdo top-1 sobre WikiText, codigo y matematicas (6.144 tokens cada uno), util como referencia para comparar estrategias de cuantizacion NVFP4.

## Benchmarks y rendimiento

| Metrica | GGUF oficial (mejor medido) | Este paquete Basalt (mejor medido) | Mejora |
|---|---|---|---|
| Decodificacion de prompt canonico nuevo (256 tokens greedy) | 138,7 tok/s | 215,5 tok/s | 1,55x |
| Decodificacion en prompts de dominio (prosa / codigo / matematicas) | 137,2 tok/s | 254,2 tok/s | 1,85x |
| Tamano minimo en disco | 71,64 GiB (GGUF) | 64,28 GiB (drafter incluido) | 7,36 GiB menos |
| Memoria del proceso servidor | 10,11 GiB | 2,11 GiB | -7,99 GiB |

Condiciones: dos RTX 5090 o cuatro GPUs (2x RTX 5090 + 2x RTX 3090), contexto de 16K, decodificacion greedy, prompts nuevos sin reutilizacion de cache de prefijo. El chequeo de servidor HTTP compatible con OpenAI paso en dos RTX 5090. No se ejecutaron la recuperacion de aguja en contexto largo (requiere tercera tarjeta), los benchmarks de capacidad frente al GGUF oficial, la variante Balanced MX8-Dense ni el reparto de carga sostenido de 120 s (este si se ejecuto en cuatro GPUs segun la tabla de cobertura).

## Requisitos de hardware

- VRAM estimada: el paquete Ultra-Slim ocupa 64,28 GiB en disco (71,64 GiB el GGUF de referencia); requiere al menos dos RTX 5090 para el contexto de 16K, o cuatro GPUs (2x RTX 5090 + 2x 3090) para el modo heterogeneo.
- Configuracion de contexto extendido: 1M de tokens en un montaje de tres tarjetas, segun la model card.
- GPU recomendadas: RTX 5090 (Blackwell, NVFP4 nativo); RTX 3090 como segunda tarjeta en configuracion mixta. No hay datos para A100/H100 en la informacion disponible.
- Consumer GPU: cabe en dos RTX 5090 (64,28 GiB frente a 32 GiB por tarjeta) para texto a 16K; no cabe en una sola GPU consumer de 24-32 GiB con los pesos completos.
- Despliegue: motor Basalt con archivo `.basalt`, `basalt_config.json` y `SHA256SUMS` incluidos; tambien existe release GGUF oficial ejecutable bajo `llama.cpp` (con `--cpu-moe`, layer-split, MTP y LiLiCorr como configuraciones medidas).
- Latencia y throughput: 215,5 tok/s (prompt canonico) y 254,2 tok/s (dominio) en dos RTX 5090 a 16K; memoria de proceso 2,11 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Super-VL-120B-A12B-Text-Basalt (este) | 120B totales / 12B activos | Hasta 1M (3 tarjetas); benchmarks a 16K | 215,5-254,2 tok/s (2x RTX 5090) | OpenMDW-1.1 | HF ZedHez |
| NVIDIA Nemotron-3.5-Super-VL-120B-A12B-NVFP4 (oficial GGUF) | 120B totales / 12B activos | Mismo modelo base | Mejor GGUF: 137,2-138,7 tok/s | OpenMDW-1.1 (segun la model card del paquete) | HF nvidia / ggml-org |
| Variante Balanced MX8-Dense del mismo paquete | 120B totales / 12B activos | Igual | No benchmarkeada | OpenMDW-1.1 | HF ZedHez (66,70 GiB) |
| Modelos comparables de otra familia | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos de benchmarks con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete es solo texto: el codificador de vision RADIO no esta incluido, por lo que las capacidades de vision del modelo base no estan disponibles.
- La recuperacion de aguja en contexto largo no se ha probado; requiere una tercera tarjeta y el montaje de 1M de tokens no esta benchmarkeado en velocidad.
- La variante Balanced MX8-Dense no esta benchmarkeada; el rendimiento declarado corresponde a la variante Ultra-Slim NVFP4-Dense.
- Los benchmarks de capacidad frente al GGUF oficial no se ejecutaron en esta tarjeta; solo velocidad, memoria, fidelidad de salida y servidor HTTP.
- Requiere GPU Blackwell (RTX 5090) para el formato NVFP4; no hay datos de funcionamiento en A100/H100.
- Licencia OpenMDW-1.1: hay que revisar los terminos del modelo base de NVIDIA antes de uso comercial; la model card no detalla restricciones adicionales.
- No hay informacion sobre sesgos, datos de entrenamiento ni riesgo de alucinacion especifica decorregido en la informacion disponible.
- El drafter LiLiCorr y el enrutado top-22 dependen del motor Basalt; otros motores no pueden cargar estos archivos directamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZedHez/Nemotron-3.5-Super-VL-120B-A12B-Text-Basalt
- Checkpoint oficial NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4
- Coleccion Basalt Blackwell: https://huggingface.co/collections/ZedHez/nemotron-35-on-basalt-blackwell-6b33e9706259c1510fa60581
- Benchmarks y motor: https://huggingface.co/datasets/ZedHez/Nemotron-3.5-Basalt-Benchmarks
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Release GGUF oficial: https://huggingface.co/models?search=Nemotron-3.5
