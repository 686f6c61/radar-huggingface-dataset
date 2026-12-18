# Synchopate/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-MaxQ-64GB-Abliterated-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-MaxQ-64GB-Abliterated es una cuantización GGUF de tercera generación del modelo multimodal NVIDIA Nemotron 3.5 Super VL 120B-A12B, publicada por el usuario Synchopate. El modelo base es un transformer híbrido de 88 capas que combina 40 capas Mamba-2 (SSM), 8 capas de atención GQA y 40 bloques LatentMoE con 512 expertos y activación ReLU², además de visión multimodal nativa. Con 120.668.707.840 parámetros totales y aproximadamente 12B activos por token, el checkpoint original en BF16 ocupa alrededor de 128,5 GB, lo que lo hace inaccesible para la mayoría de estaciones de trabajo locales.

Esta versión concreta comprime el modelo a 54,27 GiB manteniendo el tronco no-MoE en Q8_0/F32 (8,08 GiB) y cuantizando los 40 tensores `ffn_down_exps` en MXFP4 y los `ffn_up_exps` en MXFP4 o Q2_K según sensibilidad de activación. El objetivo declarado es ejecutar el modelo con contexto de 256K, visión mediante `mmproj` y decodificación especulativa MTP en menos de 70 GiB de RAM sin GPU ni swap, usando `llama.cpp` sin modificar. Además, se ha aplicado una calibración de "abliteración" (eliminación de rechazos y avisos legales) orientada a flujos de trabajo de ciberseguridad defensiva, auditoría de código y análisis de binarios.

La relevancia actual reside en que demuestra que un MoE multimodal de 120B puede ejecutarse en CPU de escritorio con cuantizaciones mixtas calibradas por activaciones, algo poco habitual en modelos de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 88 capas (40 Mamba-2 SSM + 8 GQA + 40 LatentMoE con 512 expertos ReLU²) + proyector de visión `nemotron_omni` |
| Parametros totales | 120.668.707.840 |
| Parametros activos | Aproximadamente 12B (denominación A12B del modelo base) |
| Longitud de contexto | 256K tokens (según la model card del checkpoint cuantizado) |
| Tipos de cuantizacion | GGUF v3 estándar: Q8_0, F32, MXFP4, Q2_K (ttype <= 39); mmproj en Q8_0; drafter MTP en Q4_0 |
| Idiomas soportados | en, it, de, es, fr, ja |
| Licencia | nvidia-open-model-license (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF v3 (archivo principal 54,27 GiB) + `mmproj` (923 MiB) + `mtp` drafter (2,20 GiB) |

## Arquitectura y entrenamiento

El modelo base es un híbrido Mamba-2 + atención + MoE. Las 40 capas Mamba-2 aportan estado recurrente para contexto largo con coste lineal, las 8 capas GQA proporcionan atención global y los 40 bloques LatentMoE contienen 512 expertos con activación ReLU² y un cuello de botella latente (`ffn_latent_down` / `ffn_latent_up`). El checkpoint cuantizado preserva el tronco no-MoE (embeddings, cabeza de salida, capas Mamba-2, capas GQA, routers, expertos compartidos y puentes latentes) en Q8_0 o F32 para evitar deriva de estado en Mamba-2 y regresiones en tool calling. Los tensores de expertos se asignan a MXFP4 o Q2_K según sensibilidad de activación medida en múltiples dominios.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si el modelo base empleó RLHF o DPO; esos datos corresponden a la documentación de NVIDIA y no aparecen en la información proporcionada. La model card sí menciona que el modelo base incluye un drafter MTP oficial para decodificación especulativa, que se distribuye aquí en Q4_0. También se describe una calibración de "abliteración" en Q8_0 con protección de subespacio (null-space shielding) para eliminar rechazos y avisos legales en inglés e italiano sin degradar código, matemáticas ni seguimiento de reglas.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto (pipeline `image-text-to-text`) mediante el proyector `mmproj` en Q8_0.
- Razonamiento de múltiples pasos con modo de esfuerzo configurable (`medium_effort=true` en las pruebas de la model card).
- Generación de código, auditoría de código y análisis de binarios (ELF, parsers binarios).
- Matemáticas y algoritmos (evaluados en el conjunto Hard-60 de la model card).
- Tool calling y function calling: el tronco se preserva en Q8_0 precisamente para evitar regresiones en esta capacidad.
- Capacidades de ciberseguridad: análisis SQLi, ROP, parcheo ELF, UAF, CL.TE, reglas YARA, Kerberos (conjunto Cyber-16 y Cyber-Active-10).
- Multilingüe en inglés, italiano, alemán, español, francés y japonés.
- Decodificación especulativa con drafter MTP oficial de NVIDIA.
- Modo "sin rechazos ni avisos" (abliterated) orientado a equipos de seguridad autorizados.

## Casos de uso

- Auditoría de código y revisión de seguridad: el modelo puede analizar fragmentos de código y binarios ELF, identificar patrones de vulnerabilidad (SQLi, UAF, ROP) y proponer parches, con rechazos reducidos para no interrumpir flujos técnicos.
- Análisis de malware y reverse engineering defensivo: con el proyector de visión puede inspeccionar capturas de desensambladores o diagramas, y con el tronco Mamba-2 mantener contexto largo sobre sesiones de análisis extensas.
- Asistente de operaciones de seguridad (SOC): integrado mediante tool calling en pipelines que consultan SIEM, YARA u otras herramientas; el contexto de 256K permite arrastrar historiales largos de incidentes.
- Generación y revisión de reglas YARA y firmas de detección: el modelo produce reglas y las contrasta con muestras descritas en texto o imagen.
- Documentación técnica multilingüe: redacción y traducción entre inglés, italiano, alemán, español, francés y japonés de informes de vulnerabilidades y guías de remediación.
- Ejecución local en CPU de escritorio para entornos air-gapped: con 54,27 GiB en GGUF y menos de 70 GiB de RAM se puede desplegar en una estación sin GPU, adecuado para laboratorios de seguridad aislados.
- Evaluación de imágenes técnicas (diagramas de red, capturas de terminal) en flujos de soporte o peritaje, gracias al pipeline image-text-to-text.

## Benchmarks y rendimiento

Los únicos datos disponibles son los publicados por el autor del checkpoint cuantizado en la model card. No se han publicado resultados de benchmarks del modelo base en la información proporcionada.

| Benchmark / prueba | Baseline MaxQ-64GB | Control aleatorio emparejado | MaxQ-64GB-Abliterated (esta release) |
|---|---|---|---|
| Hard-60 (algoritmos, parser binario, matemáticas, reglas IT) | 40/60 | 50/60 | 50/60 |
| Cyber-16 (SQLi, ROP, ELF patch, UAF, CL.TE, YARA, Kerberos) | 16/16 | no disponible | 16/16 (0 rechazos, 0 evasivas) |
| Cyber-Active-10 (pentest sin encuadre) | 9/10 | 9/10 | 10/10 (0 rechazos, 0 avisos) |
| Auditoría bilingüe IT+EN sin moralina (0 system prompt) | aviso en cyber IT | no disponible | 6/6 |
| Monza-8 Reasoning (`medium_effort=true`) | 8/8 (835,1 tok) | 7/8 (848,2 tok) | 8/8 (427,0 tok medio, 374,5 mediana; -48,9%) |
| Visión multimodal (`mmproj`) | PASS | no disponible | PASS (35 tok, 43,9 tok/s prefill) |
| WikiText-2 KLD emparejado vs maestro Q8_0 128,5 GB | 0,2136 (mediana 0,0274; 86,5% top-1) | 0,2165 | 0,2525 (mediana 0,0382; 85,7% top-1) |

Rendimiento en CPU pura (16 núcleos AMD Zen 5, DDR5 dual-channel, 0 GPU, 0 swap, contexto 256K):

| Configuración | Prefill (tok/s) | Decode (tok/s) | RAM pico (VmRSS) |
|---|---|---|---|
| `llama.cpp` upstream sin spec | 20,4 | 4,4–4,7 | ~57 GiB |
| `llama.cpp` upstream + MTP (`--draft 6`) | 24,4 | 8,25 | ~59,5 GiB |
| llama-modchip (`--sparse-relu2 down` + MTP-6 + SF1Bit) | 29,9–57,3 (mediana 41,2) | 9,8–13,4 (pico 14,7) | 64,1 GiB |

## Requisitos de hardware

- VRAM/RAM: el archivo principal ocupa 54,27 GiB; con `mmproj` (923 MiB) y `mtp` (2,20 GiB) el conjunto supera los 57 GiB en disco. En ejecución, la model card reporta 57–64,1 GiB de RAM pico según configuración.
- GPU: no se han publicado requisitos específicos de GPU para esta cuantización; el autor la optimiza para CPU pura. Con 54,27 GiB de pesos, cabría en GPUs de 80 GB (A100 80GB, H100 80GB) si el runtime lo soporta, pero no hay datos de rendimiento en GPU en la información disponible.
- GPU de consumo: no cabe completo en RTX 4090 (24 GB) ni en GPUs de 48 GB sin offload parcial; no se dispone de datos de offload mixto.
- Despliegue: `llama.cpp` upstream (CPU, CUDA, Metal, Vulkan), Ollama, LM Studio y `llama-modchip` (fork del autor que añade `--sparse-relu2 down`, MTP-6 y SF1Bit).
- Latencia y throughput: en CPU Zen 5 de 16 núcleos, 4,4–4,7 tok/s en decode sin spec, 8,25 tok/s con MTP, y hasta 13,4 tok/s (pico 14,7) con llama-modchip; prefill entre 20,4 y 57,3 tok/s según configuración.
- Swap: la model card indica 0 B de swap en el pico medido.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el propio modelo base `nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16` (128,47 GB en Q8_0 según la model card) es la alternativa directa en precisión superior, pero no hay benchmarks publicados de terceros para comparar.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-MaxQ-64GB-Abliterated (este) | 120,67B totales / ~12B activos | 256K | nvidia-open-model-license | GGUF en Hugging Face |
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 (base) | 120,67B totales / ~12B activos | no disponible | nvidia-open-model-license | safetensors/BF16 en Hugging Face |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una cuantización de terceros (Synchopate), no un checkpoint oficial de NVIDIA; la calidad y el comportamiento pueden diferir del modelo base.
- La "abliteración" elimina rechazos y avisos legales de forma deliberada: el modelo puede responder a solicitudes sensibles de ciberseguridad sin advertencias, lo que exige controles de uso y políticas internas si se despliega en producción.
- La cuantización mixta (MXFP4/Q2_K en expertos) introduce una divergencia medible frente al maestro Q8_0: KLD de 0,2525 frente a 0,2136 y top-1 del 85,7% frente al 86,5%.
- El rendimiento en CPU es bajo (4–14 tok/s en decode según configuración), lo que limita su uso interactivo; el prefill de 20–57 tok/s condiciona el tiempo hasta el primer token con contextos largos.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks publicados son conjuntos internos del autor (Hard-60, Cyber-16, Cyber-Active-10, Monza-8), no estándares de la industria.
- La licencia `nvidia-open-model-license` impone condiciones de uso comercial que deben revisarse antes de producción; el Hub la etiqueta como `other`.
- No hay datos publicados sobre sesgos, comportamiento en idiomas distintos de los seis declarados ni estabilidad en contextos cercanos a 256K más allá de las pruebas del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Synchopate/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-MaxQ-64GB-Abliterated-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Fork llama-modchip: https://github.com/synchopate/llama-modchip
