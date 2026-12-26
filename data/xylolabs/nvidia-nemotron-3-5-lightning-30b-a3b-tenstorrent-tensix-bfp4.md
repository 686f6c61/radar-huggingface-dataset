# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

`Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4` es una cuantizacion en punto flotante de bloques (BFP) de los pesos BF16 del modelo `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, empaquetada como mosaicos Tensix (`bfp4-packed/`) para su ejecucion en NPUs Tensix de Tenstorrent (Wormhole y Blackhole). El trabajo lo publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent.

El modelo base es un transformer hibrido con mezcla de expertos (MoE) de 30B de parametros totales y 3B activos, orientado a generacion de texto con soporte multilingue en ingles, espanol, frances, aleman, italiano y japones. La cuantizacion aplica `bfloat4_b` a los expertos enrutados, `bfloat8_b` a atencion, Mamba-2 y experto compartido, y deja el resto en `bf16`/`fp32`, con una fuga KL media de 0,0377 frente a la referencia BF16 medida sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano.

Su relevancia es practica: permite desplegar un MoE de 30B sobre hardware de inferencia no GPU con el stack `tt-metal`/`ttnn`/`tt-forge`, con un repositorio empaquetado de 19,6 GB y un runner propio (`tensix-runner`) en lugar de los formatos habituales (GGUF, AWQ, GPTQ de llama.cpp o vLLM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con MoE (atención, Mamba-2 y mezcla de expertos) segun la model card |
| Parametros totales | Modelo base 30B-A3B (30B totales); recuento de parametros del repo sin verificar |
| Parametros activos | 3B (segun el identificador 30B-A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en expertos enrutados, `bfloat8_b` en atencion, Mamba-2 y experto compartido, `bf16`/`fp32` en el resto); desempaquetado a BF16 via `tensix-bfp-gptq` |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 (scripts auxiliares Apache 2.0) |
| Formato de pesos | Mosaicos Tensix empaquetados (`bfp4-packed/`), safetensors |

## Arquitectura y entrenamiento

El modelo base combina capas de atencion con capas Mamba-2 y con bloques MoE, un patron hibrido que reduce el coste por token al activar solo 3B de parametros de los 30B totales. La cuantizacion de Xylolabs no reentrena el modelo: comprime los pesos con un esquema de punto flotante por bloques (BFP) adaptado a los formatos nativos `bfloat4_b` y `bfloat8_b` de la NPU Tensix, y reorganiza los tensores en mosaicos (`packed Tensix tiles`) para que el kernel los consuma sin conversiones en tiempo de ejecucion. El mapeo es selectivo: los expertos enrutados, que concentran la mayor parte del peso, bajan a 4 bits; atencion, Mamba-2 y el experto compartido se mantienen en 8 bits por su sensibilidad; el resto permanece en `bf16`/`fp32`.

No hay informacion publicada en la documentacion disponible sobre el corpus de entrenamiento del modelo base (tokens, composicion), ni sobre fases de RLHF o DPO. La unica metrica de calidad de la cuantizacion documentada es la fuga KL media de 0,0377 sobre 8.188 posiciones de WikiText-2 test y Wikipedia en coreano; la model card aclara que el valor publicado anteriormente (0,0328) se midio con una referencia BF16 con min Mamba time step 0,001 que el modelo oficial no emplea. En el Blackhole (TT-QuietBox 2 con una p300c de 180 W TDP y batch 1) la concordancia greedy-32 con la implementacion de transformers es de `31+1/32` con 1 chip y `30+2/32` con tensorizado en 2 y 4 chips, con un PCC minimo por capa de 0,999979.

## Capacidades

- Generacion de texto autoregresiva en ingles, espanol, frances, aleman, italiano y japones.
- Capacidad del modelo base en razonamiento, codigo y matematicas (no documentada en la model card de la cuantizacion).
- Decodificacion basica con `tensix-runner`; el benchmark usa decodificacion "plain traced" con MTP desactivado.
- Muestreo greedy reproducible frente a transformers (32 tokens verificados).
- Soporte multilingue limitado a los seis idiomas declarados en la etiqueta `language`.
- No se documentan tool calling, modo agentico ni capacidades multimodales en la informacion disponible.

## Casos de uso

- Investigacion de hardware no GPU: evaluar el rendimiento real de un MoE de 30B-A3B sobre NPUs Tensix Wormhole/Blackhole sin depender de CUDA, usando las metricas pp512 y tg128 publicadas como punto de referencia.
- Laboratorio de cuantizacion: comparar la calidad (KL media) y la velocidad de BFP4 frente a alternativas de 4 bits sobre el mismo modelo base antes de comprometerse con un formato.
- Prototipado de aplicaciones multilingues internas en entornos con NPUs Tenstorrent, aprovechando el soporte de en, es, fr, de, it y ja.
- Evaluacion de despliegue en tension: el benchmark de 1, 2 y 4 chips con 67,4 a 199,9 W y 0,690 a 1,388 J/tok sirve para dimensionar un rack de inferencia y estimar el coste energetico por token.
- Validacion de paridad numerica: usar la concordancia greedy-32 y el PCC por capa para verificar que un kernel o un driver no introduce regresiones frente a transformers.
- Post-procesamiento experimental: desempaquetar los pesos a BF16 con `tensix-bfp-gptq` para analisis de calidad o para reutilizarlos en otros motores de inferencia.
- Base para afinar o destilar: trabajar con una cuantizacion de 19,6 GB en lugar de los pesos BF16 para reducir tiempos de carga y espacio en disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo publica metricas de fidelidad de cuantizacion y de throughput/eficiencia en Tenstorrent Blackhole (TT-QuietBox 2), p300c de 180 W TDP, batch 1, decodificacion trazada simple con MTP desactivado:

| Carpeta | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Steady (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 854,89 | 91,09 | 89,80 | 97,74 | 67,4 | 0,690 |
| `bfp4-packed/` | 2 | 1.022,35 | 110,59 | 110,94 | 116,21 | 113,5 | 0,977 |
| `bfp4-packed/` | 4 | 1.071,31 | 130,11 | 128,05 | 144,01 | 199,9 | 1,388 |

Fidelidad de la cuantizacion:

| Metric | Valor |
|---|---|
| Fuga KL media (`bfp4-packed/`) | 0,0377 |
| Posiciones evaluadas | 8.188 (WikiText-2 test + Wikipedia en coreano) |
| Concordancia greedy-32 con transformers | 31+1/32 (1 chip); 30+2/32 (TP2 y TP4) |
| PCC minimo por capa | 0,999979 |
| Tamano empaquetado | 19,554 GB |

Nota de la model card: el valor de KL publicado antes del 2026-12-22 (0,0328) se midio contra una referencia BF16 con min Mamba time step 0,001 que el modelo oficial no usa.

## Requisitos de hardware

- El formato esta pensado exclusivamente para NPUs Tensix de Tenstorrent (Wormhole y Blackhole), no para GPU CUDA ni CPU. La VRAM estimada no aplica; el repositorio completo ocupa 19,6 GB y la carpeta empaquetada 19,554 GB.
- Configuracion de referencia medida: Blackhole p300c (180 W TDP) en TT-QuietBox 2 con 1, 2 y 4 chips.
- Software: TT-NN 0.83.0, `tensix-runner` (fuente de 2026-12-15 a 2026-12-18) y `tensix-kernels` (fuente de 2026-12-14 a 2026-12-17), con kernels externos pasados via `--kernels`.
- Latencia/throughput: 91,09 tok/s de tg128 con 1 chip y 130,11 tok/s con 4 chips; pp512 de 854,89 tok/s con 1 chip y 1.071,31 tok/s con 4 chips.
- Energia: 67,4 W (0,690 J/tok) con 1 chip hasta 199,9 W (1,388 J/tok) con 4 chips.
- Opciones de despliegue: `tensix-runner` sobre `tt-metal`/`ttnn`/`tt-forge`; el desempaquetado a BF16 se hace con `tensix-bfp-gptq` y el resultado se puede usar con transformers (usado como referencia en las comprobaciones de paridad).
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Nemotron 3.5 Lightning 30B-A3B BFP4 Tensix | 30B (3B activos) | no disponible | tg128 91,09-130,11 tok/s en Blackhole; KL 0,0377 | OpenMDW-1.1 | Hugging Face, runner propio |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B (3B activos) | no disponible | referencia BF16 de la cuantizacion | OpenMDW-1.1 | Hugging Face |
| Cuantizaciones GGUF/AWQ/GPTQ de uso general | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la informacion proporcionada para comparar con alternativas de 4 bits orientadas a GPU (AWQ, GPTQ, GGUF Q4), por lo que esa comparacion queda como no disponible.

## Limitaciones y advertencias

- Dependencia total de hardware Tenstorrent: los pesos `bfp4-packed/` no se cargan en transformers, vLLM ni llama.cpp; el uso en GPU exige desempaquetar a BF16 con `tensix-bfp-gptq`.
- Proyecto comunitario independiente: la model card declara explicitamente que no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- Versiones de software muy concretas: los datos de rendimiento y paridad se obtuvieron con TT-NN 0.83.0 y commits concretos de `tensix-runner` y `tensix-kernels`; versiones distintas pueden alterar los resultados.
- Fuga de cuantizacion no nula: KL media de 0,0377, medida solo sobre WikiText-2 y Wikipedia en coreano, ambos en dos idiomas de seis; no hay evaluacion publicada de calidad en espanol, frances, aleman, italiano ni japones para esta cuantizacion.
- No se documenta la longitud de contexto, por lo que no se puede asegurar el comportamiento en prompts largos.
- Riesgo de alucinacion y sesgos del modelo base: no hay informacion publicada en esta ficha; habria que consultar la model card de NVIDIA.
- Licencia OpenMDW-1.1 heredada del modelo base: hay que revisar sus terminos antes de uso comercial, y los modificados estan anotados en `NOTICE` mientras los scripts auxiliares usan Apache 2.0.
- Al ser una cuantizacion de 4 bits de un MoE, no se recomienda para tareas donde la precision numerica sea critica sin validar antes la paridad frente a BF16.
- El modelo solo declara soporte para seis idiomas; el rendimiento fuera de ellos es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-lightning-30b-a3b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio de Hugging Face
- Licencia y avisos: LICENSE y NOTICE en el repositorio de Hugging Face
