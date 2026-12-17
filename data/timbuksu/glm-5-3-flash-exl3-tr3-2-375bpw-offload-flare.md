# timbuksu/GLM-5.3-Flash-exl3-tr3-2.375bpw-Offload-FLARE

## Resumen
Repositorio de pesos cuantizados y optimizados para inferencia de GLM-5.3-Flash, un modelo MoE multimodal (texto e imagen) desarrollado originalmente por Zhipu AI / Z.ai. Esta variante, publicada por el usuario timbuksu, empaqueta los pesos en formato EXL3/TrellisMX a 2,375 bits por peso (bpw) y los prepara para el runtime Hyperflare (Flare) con offloading jerarquico de expertos MoE entre VRAM y RAM del host.

El objetivo es ejecutar un modelo MoE de gran tamano en una unica GPU Blackwell de 96 GB (SM120, gb202) con 64 GB de RAM del sistema, sin lecturas de NVMe en regimen estacionario tras el precalentamiento inicial. El repositorio ocupa 134,9 GB e incluye varias ramas (gb202, gb202-mxfp8, gb202-bf16-dflash2, gb202-bf16) que difieren en precision del carrier, decodificacion especulativa DFlash2 y presupuesto de cache KV.

La relevancia radica en que demuestra una via practica para servir modelos MoE muy grandes con contexto de hasta 1.048.576 tokens en hardware de un solo nodo, combinando cuantizacion de muy baja precision en expertos enrutados con offloading selectivo y decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con torre de vision BF16 y atencion MLA; detalles completos de la arquitectura base no disponibles |
| Parametros totales | No disponible (el bitstream de expertos enrutados ocupa 84,16 GiB a 2,375 bpw exactos) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (contexto maximo) |
| Tipos de cuantizacion | EXL3 / TrellisMX P8 variable-rate a 2,375 bpw (tasas k2/p25/k3/k4: 6,0/7,5/9,0/12,0 MiB por experto); carrier online MXFP8 o BF16 segun rama; escalas MoE inline-CSF |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (runtime Hyperflare / Flare) |

## Arquitectura y entrenamiento
GLM-5.3-Flash es un modelo MoE multimodal con torre de vision en BF16 (hasta 4 imagenes, hasta 8192 tokens por imagen) y atencion MLA (Multi-head Latent Attention). Esta ficha no contiene informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esos datos se consideran no disponibles.

La innovacion de este repositorio es de inferencia, no de entrenamiento: los expertos enrutados se almacenan en un bitstream TrellisMX P8 de tasa variable (2,375 bpw exactos, 84,16 GiB) con escalas MoE inline-CSF en las capas 3 a 44, y se sirven mediante offloading jerarquico variable entre VRAM y RAM. El repositorio incluye un predictor de offloading dual-horizon ShadowRecur (glm53/model.safetensors, prioridad knapsack ponderada por bytes) y, en la rama por defecto, decodificacion especulativa DFlash2 con 7 tokens draft en MXFP8. Las ramas gb202 incorporan ademas optimizaciones de prefill MLA para SM120, fused KDA prefill norm, compactacion de VRAM por strip-packing 1D (ahorro de 1,01 GiB de VRAM estatica) y comprobaciones de coherencia PCIe Relaxed Ordering.

## Capacidades
- Generacion de texto y razonamiento en un modelo MoE de gran escala.
- Comprension de imagen y texto (pipeline image-text-to-text) con torre de vision BF16, hasta 4 imagenes por peticion y hasta 8192 tokens por imagen.
- Contexto largo de hasta 1.048.576 tokens, con presupuestos de cache KV configurables entre 282K y 2,12M tokens segun el reparto VRAM/RAM.
- Decodificacion especulativa DFlash2 (7 tokens draft) en las ramas gb202 y gb202-bf16-dflash2, con cuerpo y cabeza draft en MXFP8 o BF16.
- Concurrencia maxima de 8 peticiones simultaneas y prefill_chunk_size de 4096.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso
- Inferencia multimodal en un solo nodo: servir un modelo de texto e imagen con contexto de hasta 1M tokens en una GPU Blackwell de 96 GB y 64 GB de RAM, usando el reparto --pool-vram 66G --pool-ram 24G para maximizar la cache KV (1,67M tokens).
- Procesamiento de documentos largos con imagenes: analisis de informes, contratos o expedientes que combinan texto extenso y hasta 4 imagenes por peticion, aprovechando el contexto de 1.048.576 tokens.
- Generacion de codigo con baja latencia: la rama gb202 reporta 176,8 tok/s en coding con DFlash2, adecuada para asistentes de programacion interactivos en entornos de un solo servidor.
- Servicio de chat concurrente: con max_concurrency = 8 y 286,2 tok/s agregados en C=8 (rama gb202, reparto 74G/16G), es viable para equipos pequenos o uso interno con varias sesiones simultaneas.
- Evaluacion e investigacion de tecnicas de offloading MoE: el repositorio sirve como banco de pruebas para predictores de offloading (ShadowRecur), cuantizacion TrellisMX de tasa variable y decodificacion especulativa en SM120.
- Prefill masivo de contexto: con 6.382 tok/s en prefill de 20K (gb202) y 6.666 tok/s en gb202-mxfp8, es adecuado para tareas batch de resumen o clasificacion sobre entradas largas.
- Despliegue air-gapped: al no requerir lecturas de NVMe en regimen estacionario tras el precalentamiento (15-25 s en NVMe PCIe Gen4/Gen5), encaja en entornos con almacenamiento lento o restringido una vez cargado el modelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son de inferencia y se recogen en la model card:

| Metrica | gb202 (default) | gb202-mxfp8 |
|---|---|---|
| Throughput prosa (C=1) | 101 tok/s | no disponible |
| Throughput coding (C=1) | 176,8 tok/s | no disponible |
| Throughput C=8 | 286,2 tok/s | no disponible |
| Prefill 20K | 6.382 tok/s | 6.666 tok/s |
| Huella GPU estatica | 16,46 GiB | 14,54 GiB |
| Cache KV (66G/24G) | 1,67M tokens | 2,12M tokens |

## Requisitos de hardware
- VRAM: disenado para una GPU de 96 GB (Blackwell SM120, gb202) mas 64 GB de RAM del host. Huella GPU estatica de 16,46 GiB (gb202), 14,54 GiB (gb202-mxfp8), 24,22 GiB (gb202-bf16-dflash2) y 22,55 GiB (gb202-bf16), a las que se suma el pool de VRAM configurable (66G-74G).
- GPU recomendadas: NVIDIA Blackwell SM120 (gb202) de 96 GB. No cabe en GPU de consumo (RTX 4090 de 24 GB) ni en A100/H100 de 80 GB segun los requisitos declarados.
- Reparto de pools: 72G VRAM / 18G RAM (equilibrado, 631K KV), 74G / 16G (pico C=8 y prefill, 282K KV) o 66G / 24G (contexto maximo, 1,67M KV).
- Despliegue: runtime Hyperflare (Flare v0.7.3+), con CLI `flare run`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Arranque: el precalentamiento transmite 84,16 GiB de bitstreams de expertos desde disco en aproximadamente 15-25 s con NVMe PCIe Gen4/Gen5; con discos por debajo de 750 MB/s puede expirar el plazo de 120 s de Helios.
- Latencia y throughput: ver tabla de benchmarks (101-286,2 tok/s segun carga y rama).

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de referencia frente a alternativas.

## Limitaciones y advertencias
- Es una cuantizacion agresiva a 2,375 bpw de expertos enrutados: es previsible cierta perdida de calidad frente al modelo original en BF16, aunque no se aportan mediciones.
- El rendimiento depende fuertemente del reparto VRAM/RAM: con 66G/24G solo el 75,8% de los expertos residen en VRAM, lo que puede aumentar la latencia por accesos al host.
- Requiere hardware muy especifico (GPU Blackwell SM120 de 96 GB) y el runtime Hyperflare; no es portable a stacks de inferencia habituales.
- El precalentamiento inicial necesita almacenamiento rapido (NVMe PCIe Gen4/Gen5); discos lentos pueden provocar fallos de arranque.
- Los cores estan firmados bajo la clave del publicador timbuksu; la verificacion de firma es un paso adicional en el primer uso interactivo.
- No hay informacion sobre sesgos, riesgo de alucinacion, cobertura idiomatica ni evaluaciones de seguridad del modelo base.
- Licencia MIT declarada en el repositorio, pero la licencia y condiciones del modelo base GLM-5.3-Flash no se detallan en la informacion disponible; conviene verificarlas antes de uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/timbuksu/GLM-5.3-Flash-exl3-tr3-2.375bpw-Offload-FLARE
- Modelo base (cuantizado): https://huggingface.co/brandonmusic/GLM-5.3-Flash-TrellisMX-2.375bpw-QEC
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Predictores de offloading: https://huggingface.co/local-inference-lab/hyperflare-offload-predictors
- Draft DFlash2: https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
