# opticblu/Qwen3.8-Flash-Next-HiFi-U5-W5W6-128PE-RAD2

## Resumen

Qwen3.8-Flash-Next-HiFi-U5-W5W6-128PE-RAD2 es una version cuantizada de Qwen/Qwen3.8-Flash-Next, un modelo multimodal de tipo image-text-to-text con arquitectura MoE, publicada por el usuario opticblu (no por el equipo de Qwen). El objetivo de esta publicacion no es entrenar un modelo nuevo, sino comprimir el modelo base para reducir su huella de memoria manteniendo la fidelidad de comportamiento respecto al original en BF16. El artefacto ocupa 181,52 GiB en disco y se distribuye en formato propietario RAD2 (51.489 tensores, alineados a 4096 B), pensado para el motor de inferencia Radiance sobre GPUs AMD RDNA4 (gfx1201, ROCm).

La relevancia practica de esta ficha radica en que documenta una receta de cuantizacion agresiva y especifica de hardware: gate/up en U5 trellis, down en W5NL (capas L00-L35) y W6NL (L36-L47), 128 expertos protegidos en BF16 repartidos en 31 capas, tronco, torre de vision y PLE en BF16, y cabezas MTP en W4NL/U4. El modelo conserva texto, vision, contexto nativo de 262.144 tokens y decodificacion especulativa con profundidad MTP 3.

El autor reporta una concordancia de siguiente token del 97,01% frente a BF16 en posiciones de asistente, con un incremento de perplejidad de solo +0,34%, y velocidades de decodificacion de 135 tok/s en prosa tecnica y 189 tok/s en codigo Python medidos en tres Radeon AI PRO R9700. La licencia es qwen-community-1.0, con restricciones que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con torre de vision, MTP (multi-token prediction) y PLE (N-gram based) |
| Parametros totales | No disponible (el repo declara 181,52 GiB en disco; 86,15 GiB de pesos no-PLE y 95,37 GiB de PLE BF16 en disco) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | U5 trellis (gate/up), W5NL (L00-L35), W6NL (L36-L47), W4NL/U4 (MTP blk.48), BF16 (128 expertos protegidos, tronco, vision, PLE); KV cache i8 |
| Idiomas soportados | No disponible en la model card (el benchmark de fidelidad incluye Wikipedia en DE, JA y ZH) |
| Licencia | qwen-community-1.0 (campo `license: other`) |
| Formato de pesos | RAD2 (contenedor propietario de Radiance, 51.489 tensores, alineacion 4096 B) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-Flash-Next es un transformer MoE multimodal con capacidad de vision y decodificacion especulativa mediante cabezas MTP. Esta publicacion no entrena un modelo nuevo: es una cuantizacion del modelo base orientada a GPUs AMD de la generacion RDNA4 (gfx1201) con ROCm, ejecutada sobre el motor Radiance. La receta combina cuantizacion de tipo trellis (U5) en las proyecciones gate/up, cuantizacion de pesos no lineal con 5 y 6 bits (W5NL, W6NL) en las proyecciones down segun la profundidad de la capa, y la preservacion en BF16 de 128 expertos considerados criticos repartidos en 31 capas.

El tronco, la torre de vision y la tabla PLE (N-gram de 95,37 GiB, almacenada en disco y leida via `ngram-placement: disk`) se mantienen en BF16. La cabeza MTP (blk.48) se cuantiza a W4NL/U4 y se sirve con un draft hibrido. El autor indica que el motor Radiance incluye un "BF16-trunk IQR bridge" y soporte para pools de tensor parallelism no uniformes (`kMaxProtected = 8`), aunque advierte que las builds estandar upstream v2.5.0 y v2.6.0 no se probaron en vivo por separado.

No se documentan en la model card datos sobre el dataset de entrenamiento, el numero de tokens vistos, ni si el modelo base uso RLHF o DPO. Tampoco se describe la innovacion de PLE mas alla de su nombre y su almacenamiento en disco.

## Capacidades

- Generacion de texto y razonamiento en contextos largos (hasta 262.144 tokens).
- Procesamiento de imagen y texto (pipeline image-text-to-text, torre de vision activa con `language_model_only: 0`).
- Codigo y prosa tecnica: el autor reporta 189 tok/s en Python y 135 tok/s en prosa tecnica.
- Razonamiento matematico y financiero: el benchmark de fidelidad incluye un dominio `math_reasoning` con 11.741 posiciones.
- Agentic tool calling: el dominio `agentic_tool` obtiene 98,11% de concordancia top-1 con BF16.
- Escritura creativa y conversacion multi-turno (dominios `creative_writing` y `conversational` evaluados).
- Multilingue parcial: el benchmark incluye Wikipedia en aleman, japones y chino.
- Decodificacion especulativa con MTP de profundidad 3 y draft hibrido (aceptacion del 45,4% en prosa y 77,1% en codigo).
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historial extenso de cliente, politicas y documentacion sin truncar. El dominio `conversational` muestra 95,08% de concordancia top-1 con BF16, suficiente para despliegues de produccion con validacion humana.
- Generacion de codigo en produccion: con 189 tok/s en Python y un dominio `code_technical` con 98,13% de concordancia top-1, es adecuado para asistentes de IDE, generacion de tests y refactorizacion asistida en pipelines de CI/CD.
- Analisis de documentos con imagen: al ser image-text-to-text, permite extraer informacion de capturas, diagramas y documentos escaneados combinados con texto, usando la torre de vision en RAM y el tronco en GPU.
- Agentes con tool calling: el dominio `agentic_tool` alcanza 98,11% de concordancia top-1, lo que lo hace apto para orquestacion de herramientas en flujos multi-paso donde la fidelidad al modelo original es critica.
- Razonamiento financiero y matematico: el dominio `math_reasoning` (`finance_instruct`) con 11.741 posiciones y 96,85% de concordancia top-1 lo hace util para analisis de estados financieros, calculo de ratios y explicacion de resultados.
- Procesamiento de contexto largo: con 262.144 tokens nativos y un dominio `long_context` evaluado (97,83% de concordancia top-1), sirve para resumen de contratos, analisis de repositorios completos o revision de expedientes extensos.
- Despliegue local en estaciones de trabajo AMD: el caso de uso principal declarado por el autor es inferencia de alta fidelidad en GPUs AMD RDNA4 (Radeon AI PRO R9700) con 3x32 GiB o 2x32 GiB mas RAM del sistema, evitando depender de GPUs NVIDIA.

## Benchmarks y rendimiento

Los datos de la model card son metricas de fidelidad frente al modelo base en BF16, no benchmarks estandar (MMLU, HumanEval, GSM8K).

| Metrica | Valor |
|---|---|
| Concordancia top-1 (posiciones de asistente, 55.757 pos) | 97,01% |
| Concordancia top-1 (todas las posiciones, 141.738 pos) | 95,41% |
| KL media (asistente) | 0,01529 |
| KL mediana (asistente) | 0,00143 |
| KL P99 (asistente) | 0,2408 |
| Perplejidad asistente vs BF16 | 40,98 vs 40,84 (ratio 1,0034, +0,34%) |
| Perplejidad todas las posiciones vs BF16 | 31,39 vs 31,35 (ratio 1,0010, +0,10%) |
| Velocidad de decodificacion (prosa tecnica, 3x R9700, TP=3) | 135,0 tok/s (aceptacion draft 45,4%) |
| Velocidad de decodificacion (codigo Python, 3x R9700, TP=3) | 189,0 tok/s (aceptacion draft 77,1%) |

Desglose por dominio (posiciones de asistente):

| Dominio | Posiciones | KL media | Concordancia top-1 |
|---|---:|---:|---:|
| `agentic_tool` | 3.223 | 0,00665 | 98,11% |
| `external_challenge` | 2.387 | 0,01074 | 97,40% |
| `creative_writing` | 13.468 | 0,01118 | 97,68% |
| `code_technical` | 9.777 | 0,01156 | 98,13% |
| `math_reasoning` (`finance_instruct`) | 11.741 | 0,01312 | 96,85% |
| `long_context` | 2.494 | 0,01855 | 97,83% |
| `conversational` | 12.667 | 0,02699 | 95,08% |

Dominio adicional (texto bruto, todas las posiciones): `multilingual` (Wikipedia DE/JA/ZH), 13.872 posiciones, KL media 0,01533. El resto de metricas de ese dominio no aparece completo en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: 86,15 GiB de pesos no-PLE en GPU, mas KV cache y activaciones. El PLE (95,37 GiB) se sirve desde disco NVMe mediante `ngram-placement: disk`, por lo que no ocupa VRAM.
- Configuracion recomendada por el autor: 3x 32 GiB (por ejemplo, tres Radeon AI PRO R9700) con `tp: 3`, `host-pool-mib: 24576`, `max-num-seqs: 4`, `max-model-len: 262144`, `kv-cache-dtype: i8`, `prefix-cache-mib: 10240` y `num-speculative-tokens: 3`.
- Configuracion alternativa: 2x 32 GiB (`tp: 2`) con `host-pool-mib` ampliado (por ejemplo, 32768), ya que 86,15 GiB de pesos no-PLE mas KV cache y activaciones exceden los 64 GiB de VRAM.
- GPUs soportadas: AMD RDNA4 (gfx1201) con ROCm, segun los tags `rocm`, `amd`, `rdna4`, `gfx1201`. No se menciona soporte para NVIDIA CUDA.
- No cabe en GPUs de consumo: el requisito minimo documentado es de 64 GiB de VRAM repartidos en dos GPUs mas RAM del sistema.
- Almacenamiento: el archivo `.rad` debe residir en NVMe rapido (181,52 GiB en disco, de los cuales 95,37 GiB corresponden al PLE en disco).
- Motor de despliegue: Radiance (codeberg.org/StillDeadcode/radiance), probado en builds v2.5.0 y v2.6.0 con parches locales de despliegue. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 135 tok/s en prosa tecnica y 189 tok/s en codigo Python, con KV cache i8, MTP 3 y draft hibrido en 3x R9700.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-HiFi-U5-W5W6-128PE-RAD2 (este) | No disponible (181,52 GiB en disco; 86,15 GiB no-PLE) | 262.144 | 97,01% top-1 vs BF16; 135-189 tok/s en 3x R9700 | qwen-community-1.0 | Hugging Face, formato RAD2, motor Radiance |
| Qwen/Qwen3.8-Flash-Next (BF16) | No disponible | 262.144 | Referencia de fidelidad (100% top-1, PPL 40,84) | qwen-community-1.0 | Hugging Face, pesos BF16 |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, etc.) | No disponible | 262.144 | No disponible | Segun autor de cada cuantizacion | No disponible en la informacion proporcionada |

No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) para comparar con modelos de la misma categoria y tamano, ni de otras cuantizaciones del mismo modelo base con metricas publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medible: 97,01% de concordancia top-1 en posiciones de asistente implica que aproximadamente 3 de cada 100 tokens predichos difieren del modelo BF16. En el dominio `conversational` la concordancia baja al 95,08%, y la KL P99 en asistente alcanza 0,2408, con un maximo de 5,2525.
- El dominio `conversational` es el mas afectado por la cuantizacion (KL media 0,02699, la mas alta de los dominios de asistente), por lo que conviene validar calidad en despliegues conversacionales.
- La licencia qwen-community-1.0 (`license: other`) impone restricciones que deben revisarse antes de uso comercial; no se detallan en la model card los terminos concretos.
- El modelo base no documenta la composicion del dataset de entrenamiento ni si se aplico RLHF/DPO, lo que dificulta evaluar sesgos conocidos.
- La model card no lista los idiomas soportados; el benchmark solo cubre DE, JA y ZH en Wikipedia, por lo que el rendimiento en otros idiomas no esta verificado.
- Dependencia de hardware muy especifica: ROCm, AMD RDNA4 (gfx1201) y el motor Radiance. No hay evidencia de funcionamiento en CUDA, vLLM, llama.cpp, Ollama o TGI.
- El autor advierte que las builds upstream estandar de Radiance v2.5.0 y v2.6.0 no se probaron en vivo por separado; el benchmark se ejecuto con parches locales de despliegue y un override especifico `RADIANCE_MTP_DISABLE_Q2` en el host de pruebas.
- El PLE de 95,37 GiB se sirve desde disco NVMe, por lo que el rendimiento depende de la velocidad de almacenamiento y no solo de la GPU.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion especificas para esta cuantizacion; el dominio `external_challenge` muestra 97,40% de concordancia top-1, pero no mide veracidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/opticblu/Qwen3.8-Flash-Next-HiFi-U5-W5W6-128PE-RAD2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor de inferencia Radiance: https://codeberg.org/StillDeadcode/radiance
- Licencia: LICENSE (referenciado en la model card, no se incluye URL directa en la informacion proporcionada)
- Imagen de evaluacion (perplexity retention y cuantiles KL): evaluation/bf16-perplexity-and-quantiles.png (ruta relativa dentro del repositorio)
