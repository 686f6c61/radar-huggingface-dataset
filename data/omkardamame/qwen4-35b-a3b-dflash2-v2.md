# omkardamame/Qwen4-35B-A3B-DFlash2-v2

## Resumen

Qwen4-35B-A3B-DFlash2-v2 es un modelo borrador (draft model) de decodificacion especulativa del tipo DFlash 2, publicado por el usuario omkardamame en Hugging Face. No es un modelo de lenguaje autonomo: es un drafter de 5 capas en BF16 disenado para acelerar la inferencia de los checkpoints objetivo de la familia Qwen4-35B-A3B (arquitectura MoE con 35B parametros totales y 3B activos, segun la nomenclatura del nombre). Su funcion es proponer tokens candidatos que el modelo objetivo verifica, de modo que la generacion resultante es matematicamente identica a la del objetivo (decodificacion sin perdida).

El modelo se entrena sobre trazas reales on-policy (1.445 documentos, 7,47M tokens) que cubren codigo de sistemas, parches de repositorios reales, contexto largo de 12K-24K tokens y llamadas a herramientas, con captura exacta de logits del profesor en BF16 y regularizacion RoPE multi-contexto hasta 560K posiciones. Su relevancia actual radica en que permite ejecutar un modelo MoE de 35B en GPUs de consumo de 16 GB (RTX 5070 Ti) con ventanas de contexto de hasta 573K tokens mediante KV en int8 elastico, alcanzando velocidades de decodificacion de 350-530 tok/s segun la tarea.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card publicada; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 5 capas (modelo borrador DFlash 2 para decodificacion especulativa sobre objetivo MoE Qwen4-35B-A3B) |
| Parametros totales | 395.158.784 (metadatos del Hub) |
| Parametros activos | No aplica (el drafter es denso; el objetivo Qwen4-35B-A3B es MoE con 3B activos segun nomenclatura) |
| Longitud de contexto | Hasta 573.440 tokens con KV int8 elastico en Basalt v0.8.0; validado en 0, 262K y 524K; pruebas needle hasta 556,3K tokens |
| Tipos de cuantizacion | BF16 (pesos publicados); Q8_0 alineado; NVFP4_PLANES para las 5 capas transformer con fc.weight en Q8_0 (431,5 MB frente a 550 MB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); compatible con convert.py --drafter y dflash2_attach.py de Basalt v0.8.0+ |

## Arquitectura y entrenamiento

DFlash2-v2 es un drafter de 5 capas transformer en BF16 pensado para integrarse en el runtime Basalt (v0.8.0 o superior) como componente de decodificacion especulativa DFlash 2. El mecanismo de verificacion del objetivo garantiza que cada token propuesto se contrasta con el modelo completo, por lo que la aceleracion es 100% sin perdida de calidad respecto al checkpoint objetivo. El drafter se usa junto a Qwen4-35B-A3B-RadixArk-NVFP4-Basalt o cualquier checkpoint Qwen4-35B-A3B.

El entrenamiento se realizo sobre 1.445 documentos reales on-policy (7,47M tokens, sin plantillas sinteticas): OpenCoder-LLM/opc-sft-stage2 y nvidia/OpenCodeInstruct (sistemas, redes, asincronia en Python y arquitectura), SWE-bench/SWE-smith (parches reales y ediciones multiarchivo), zai-org/LongBench-v2 (documentos de 12K-24K tokens), glaiveai/glaive-function-calling-v2 y tareas BFCL de tool calling, y transcripciones reales de agentes de codigo multiturno. La captura del profesor se hizo en BF16 completo con 5 taps [19, 23, 27, 31, 35] y top-32 logits del profesor sobre Qwen/Qwen4-35B-A3B con kl_temp=1,00, calibrado para el umbral de aceptacion acumulada de Basalt v0.8.0. Se aplico desplazamiento RoPE log-uniforme en posiciones 16K-560K y validacion autoregresiva greedy_path() en contextos de 0, 262K y 524K. El resultado final es un blend WiSE-FT (55% EMA fine-tuned + 45% merge TIES de 4 vias de la comunidad) con fc.weight y hidden_norm.weight congelados para alinear exactamente con el hidden state del objetivo.

## Capacidades

- Decodificacion especulativa sin perdida sobre checkpoints Qwen4-35B-A3B (hasta 573K tokens de contexto con KV int8 elastico).
- Aceleracion de generacion de codigo de sistemas, edicion de codigo y razonamiento mixto codigo-matematicas (segun los benchmarks publicados).
- Soporte de tool calling y agentes multi-herramienta: BFCL v4 con 97/120 (80,8%) a 528,2 tok/s en modo greedy.
- Contexto largo real: needle-in-a-haystack de 556,3K tokens superado en 58,7 s con 15.658 MiB de VRAM.
- Vision dinamica: prueba de 12 MP (4000x3000) superada en 7,5 s con 15.660 MiB de VRAM (la vision corresponde al modelo objetivo, no al drafter).
- Integracion con Basalt v0.8.0 mediante convert.py --drafter y dflash2_attach.py; compatible con cualquier runtime DFlash 2.
- Capacidad multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de codigo en produccion: el drafter acelera la generacion de parches multiarchivo y ediciones de repositorio reales (entrenado con SWE-smith), con 421,8 tok/s en codigo de sistemas y 468,9 tok/s en edicion de codigo sobre RTX 5070 Ti 16 GB.
- Asistentes con tool calling: BFCL v4 con 97/120 a 528,2 tok/s permite servir agentes multi-herramienta con latencia baja en una unica GPU consumer, manteniendo exactitud de function calling.
- Analisis de documentos largos (128K-512K tokens): con KV int8 elastico hasta 573K tokens y needle-in-a-haystack superado a 556,3K, es adecuado para resumen y QA sobre repositorios o expedientes extensos en 16 GB de VRAM.
- Servidores de inferencia economicos: al permitir ejecutar un MoE de 35B en 16 GB con 350-530 tok/s, reduce el coste por token frente a despliegues en A100/H100 para cargas de codigo y agentes.
- Evaluacion de pipelines DFlash 2: sirve como drafter de referencia para comparar nuevas versiones (v3 con QAT NVFP4_PLANES de 7 pasos reporta +11,9 tok/s medios sobre v2 en 308 prompts).
- Procesamiento de imagenes de alta resolucion en flujos multimodales: la prueba de 12 MP en 7,5 s indica viabilidad de pipelines de vision dinamica sobre el objetivo Qwen4-35B-A3B en 16 GB.
- Investigacion en decodificacion especulativa: el modelo documenta tecnicas reproducibles (captura BF16 de taps, RoPE log-uniforme, blend WiSE-FT) utiles para experimentos de aceleracion sin perdida.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre RTX 5070 Ti 16 GB con Basalt v0.8.0, KV int8 de 573K, spec=8 y suffix-draft=2, comparando v1 y v2 del drafter (Q8_0 alineado):

| Drafter | Media 6 tareas | Media 7 tareas (incl. 512K) | Agente multi-tool | Codigo de sistemas | Edicion de codigo | Codigo y razonamiento mixto | Contexto 128K (159K) | Contexto 256K (325K) | Contexto 512K (530K) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DFlash2-v1 | 374,95 tok/s | 359,62 tok/s | 398,2 | 408,1 | 458,9 | 298,0 | 338,5 | 348,1 | 267,7 |
| DFlash2-v2 | 378,80 tok/s | 364,89 tok/s | 399,8 | 421,8 | 468,9 | 319,0 | 350,1 | 313,2 | 281,4 |

Puertas de verificacion sin perdida de v2:
- BFCL v4 (N=120, greedy): 97/120 (80,8%) a 528,2 tok/s; en shootout controlado 98/120 (81,7%).
- Needle-in-a-haystack de 556,3K tokens: PASS en 58,7 s, 15.658 MiB de VRAM, 0 OOM.
- Vision dinamica de 12 MP (4000x3000): PASS en 7,5 s, 15.660 MiB de VRAM, 0 OOM.

Empaquetado NVFP4_PLANES de las 5 capas con fc.weight en Q8_0 (431,5 MB frente a 550 MB):

| Formato del drafter | Media 6 tareas | Media 7 tareas | Agente multi-tool | Codigo de sistemas | Edicion de codigo | Codigo y razonamiento mixto | 128K | 256K | 512K | BFCL v4 (N=120) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 alineado (550 MB) | 396,08 tok/s | 380,55 tok/s | 565,1 | 395,3 | 393,6 | 306,8 | 366,1 | 349,6 | 287,4 | 97/120 a 528,2 tok/s |
| NVFP4_PLANES + Q8_0 fc.weight (431,5 MB) | 425,05 tok/s (+7,3%) | 404,67 tok/s (+6,3%) | 570,4 | 426,9 | 514,3 | 330,7 | 370,4 | 337,6 | 282,4 (88,7% hit) | 96/120 a 545,2 tok/s |

La model card tambien menciona la version v3 (QAT NVFP4_PLANES de 7 pasos, 25,2M tokens on-policy) con +11,9 tok/s medios sobre v2 en 308 prompts y 106/120 en BFCL v4 a 547,4 tok/s.

## Requisitos de hardware

- VRAM del drafter: 550 MB en Q8_0 alineado; 431,5 MB en NVFP4_PLANES con fc.weight en Q8_0 (-118,5 MB, libera espacio para ~70 expertos MoE adicionales en GPU de 16 GB).
- VRAM total del sistema: las pruebas reportan 15.658-15.660 MiB ocupados en configuracion completa (objetivo NVFP4 + drafter + KV int8 de 573K) sobre una RTX 5070 Ti de 16 GB con 30 GiB de DDR5 y sin swap.
- GPU validadas: RTX 5070 Ti 16 GB (unica plataforma con mediciones publicadas). No hay datos para A100, H100 ni otras GPUs.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o mas con el objetivo cuantizado NVFP4 y KV int8 elastico; no hay datos para 8 GB o 12 GB.
- Despliegue: Basalt v0.8.0+ (convert.py --drafter, dflash2_attach.py); compatible con cualquier runtime DFlash 2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 350-530 tok/s segun tarea y contexto en RTX 5070 Ti; needle de 556,3K en 58,7 s; vision de 12 MP en 7,5 s.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-v2 (este) | Drafter DFlash 2 | 395,2M | Hasta 573K con KV int8 | 378,80 tok/s media 6 tareas; BFCL v4 97/120 a 528,2 tok/s | Apache 2.0 | Hugging Face (129 descargas) |
| Qwen4-35B-A3B-DFlash2-v1 | Drafter DFlash 2 | No disponible | No disponible | 374,95 tok/s media 6 tareas; BFCL v4 96/120 con Basalt v0.8.0 | No disponible | Hugging Face |
| Qwen4-35B-A3B-DFlash2-v3 | Drafter DFlash 2 con QAT NVFP4_PLANES | No disponible | No disponible | +11,9 tok/s sobre v2; BFCL v4 106/120 a 547,4 tok/s | No disponible | Hugging Face |
| Checkpoint objetivo Qwen4-35B-A3B (RadixArk-NVFP4-Basalt) | Modelo MoE objetivo | 35B totales / 3B activos (segun nomenclatura) | No disponible | No aplica (es el objetivo verificado) | No disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como drafter dentro de un runtime DFlash 2 (Basalt v0.8.0+) junto a un checkpoint objetivo Qwen4-35B-A3B; no genera texto por si mismo.
- Las mediciones de rendimiento provienen de una unica plataforma (RTX 5070 Ti 16 GB, Linux, relojes de stock) y de configuraciones concretas (spec=8, suffix-draft=2, KV int8 de 573K); no hay datos para otras GPUs ni para otros backends.
- En contexto de 256K la version Q8_0 de v2 rinde por debajo de v1 (313,2 frente a 348,1 tok/s), y en 512K con NVFP4_PLANES baja a 282,4 tok/s con 88,7% de hit; el rendimiento no es monotono con el contexto.
- El empaquetado NVFP4_PLANES reduce BFCL v4 de 97/120 a 96/120 (aunque a mayor velocidad, 545,2 frente a 528,2 tok/s); conviene validar la precision para cada caso de uso.
- La model card no documenta sesgos, idiomas soportados ni riesgos de alucinacion del drafter; al ser sin perdida, la calidad de salida depende del modelo objetivo.
- Licencia Apache 2.0 permite uso comercial, pero el drafter depende de checkpoints objetivo cuyas licencias no estan indicadas en la informacion disponible.
- Existe una version posterior (v3) con mejor rendimiento reportado; v2 puede quedar obsoleta para nuevos despliegues.
- El modelo base declarado incluye checkpoints de terceros (Blackfrost-AI/Cyber-Frost-35B-DFlash2, quant-mind/...-Uncensored-Agent, entre otros); la procedencia del blend y sus implicaciones de licencia no estan detalladas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omkardamame/Qwen4-35B-A3B-DFlash2-v2
- Version v3: https://huggingface.co/omkardamame/Qwen4-35B-A3B-DFlash2-v3
- Version v1: https://huggingface.co/omkardamame/Qwen4-35B-A3B-DFlash2-v1
- Checkpoint objetivo NVFP4 Basalt: https://huggingface.co/omkardamame/Qwen4-35B-A3B-RadixArk-NVFP4-Basalt
- Runtime Basalt: https://github.com/jesdga95/basalt
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base: https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Modelo base: https://huggingface.co/quant-mind/Qwen4-35B-A3B-Dflash2-Uncensored-Agent
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Modelo profesor citado: https://huggingface.co/Qwen/Qwen4-35B-A3B
