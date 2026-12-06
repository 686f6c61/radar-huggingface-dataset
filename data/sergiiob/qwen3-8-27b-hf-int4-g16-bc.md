# SergiioB/Qwen3.8-27B-HF-INT4-G16-BC

## Resumen

Qwen3.8-27B-HF-INT4-G16-BC es una cuantizacion INT4 del modelo denso Qwen3.8-27B, publicada por el usuario SergiioB. Emplea un formato propietario denominado `hf_int4_g16/1` (XeBit4) con 4,260 bits por peso en las matrices del decodificador, combinado con vectores de correccion de sesgo (BiasCorr) en FP32 serializados. El objetivo es ofrecer una ruta de inferencia eficiente en GPUs Intel Arc Pro B60/B70 (arquitectura Xe2, bmg_g31), que carecen de instrucciones XMX nativas FP4/FP8 pero rinden el doble en INT8 XMX frente a FP16/BF16.

La relevancia de esta publicacion es fundamentalmente tecnica y de nicho: demuestra un pipeline de cuantizacion RTN rapido (11,5 minutos de conversion desde BF16 en una sola B70) con correccion de sesgo, y lo compara de forma honesta contra el GPTQ-Int4-sym-G128 que vLLM distribuye por defecto. El checkpoint preserva en BF16 los embeddings, el `lm_head`, los pesos de vision y los pesos MTP, y cuantiza las 496 lineales del decodificador.

El modelo base declarado es Qwen/Qwen3.8-27B, aunque el recuento real de parametros en safetensors es de 6.862.976.752 (aproximadamente 6,86 mil millones), lo que no coincide con la cifra de 27B del nombre. El repositorio ocupa 39,7 GB y esta pensado para servirse con vLLM-XPU (imagen `vllm/vllm-openai-xpu:v0.31.0`) o con el servidor nativo en C++ `xe-serve`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.8-27B), pesos cuantizados en formato `hf_int4_g16/1` (XeBit4) |
| Parametros totales | 6.862.976.752 (segun safetensors); el nombre del modelo indica 27B |
| Parametros activos | no disponible (checkpoint denso, no MoE) |
| Longitud de contexto | 36.864 tokens en la configuracion de servido documentada (`--max-model-len 36864`); benchmarks hasta 128K multi-turno |
| Tipos de cuantizacion | INT4 con grupo de 16 (`G16`), 4,260 bpw en matrices del decodificador; W4A16 en decode y W4A8 en prefill; embeddings, `lm_head`, vision y MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato binario propietario `hf_int4_g16/1`) |

## Arquitectura y entrenamiento

El checkpoint es una conversion de Qwen3.8-27B-bf16 mediante cuantizacion RTN (round-to-nearest) rapida con transformada Hadamard de 128 (`Had128NoPerm`) y vectores BiasCorr en FP32 excluyendo la posicion 0, serializados para las 496 lineales del decodificador. Se preservan en BF16 los embeddings, el `lm_head`, los pesos de vision y los pesos MTP. El formato empaquetado permite ejecutar en el mismo buffer de pesos un decode W4A16 con FWHT-128 fusionado en registro (para M <= 4) y un prefill W4A8 con DPAS INT8 XMX sin desempaquetado (para M >= 5) dentro de vLLM-XPU con grafos XPU activados.

No se documenta en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO). La model card se centra exclusivamente en el proceso de cuantizacion y en las mediciones de calidad y rendimiento del checkpoint resultante. La innovacion tecnica destacable es el uso de la transformada Hadamard para reducir outliers antes de la cuantizacion INT4, junto con la correccion de sesgo por vector, que reduce la KL frente a BF16 un 45,2% en prosa y un 57,3% en codigo respecto al GPTQ-Int4-sym-G128 de vLLM.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3.8-27B, aunque la model card no las detalla.
- Generacion de codigo: se evalua explicitamente con una bateria de codigo (KL causal sobre 64 capas) y una bateria graduada de 329 items.
- Vision: los pesos de vision se preservan en BF16, por lo que el checkpoint mantiene la torre visual del modelo base.
- Soporte de decodificacion especulativa: compatible con el drafter DFlash-2 (`SergiioB/Qwen3.8-27B-DFlash2-XeBit4`) en `xe-serve`.
- Servido en vLLM-XPU con grafos XPU y en `xe-serve` (binario C++20 nativo, sin Python ni Docker).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: la model card menciona el perfil de muestreo `qwen38-27b:nothink-p0`, lo que sugiere soporte de modo sin razonamiento explicito, pero no se detalla.

## Casos de uso

- Inferencia de produccion en GPUs Intel Arc Pro B60/B70: el checkpoint esta disenado especificamente para estas tarjetas, aprovechando el doble throughput INT8 XMX frente a FP16/BF16, con prefill entre 1,26x y 1,28x mas rapido que el GPTQ-Int4 de vLLM.
- Servido de contexto largo en vLLM-XPU: con `--max-model-len 36864` y hasta 96 secuencias concurrentes, es adecuado para cargas de trabajo con prompts largos donde el TTFT de prefill domina la latencia.
- Despliegue sin Python con `xe-serve`: para entornos donde no se quiere mantener un stack Python/Docker, el binario nativo C++20 sirve el checkpoint directamente.
- Decodificacion especulativa de alto rendimiento: combinado con el drafter DFlash-2, se puede reducir la latencia de generacion en el servidor nativo.
- Evaluacion de tecnicas de cuantizacion: el repositorio documenta de forma reproducible la comparacion entre RTN+BiasCorr y GPTQ con calibracion Hessiana, util para investigadores que estudien cuantizacion INT4 en hardware Intel.
- Fine-tuning o destilacion sobre el modelo base: al preservar `lm_head` y embeddings en BF16, puede servir como punto de partida para experimentos que requieran pesos de salida de mayor precision.
- Investigacion de robustez de cuantizacion en codigo: la bateria de 329 items y la medicion de KL en codigo permiten validar la degradacion en tareas de programacion antes de adoptar el checkpoint.

## Benchmarks y rendimiento

Mediciones en una unica Intel Arc Pro B70 (limite de 230 W, `vllm/vllm-openai-xpu:v0.31.0`, grafos XPU activados, `--max-model-len 36864 --max-num-seqs 96 --gpu-memory-utilization 0.90 --no-enable-prefix-caching`):

| Metrica | HF-INT4-G16-BC (este modelo) | GPTQ-Int4-sym-G128 de vLLM | Delta |
|---|---:|---:|---:|
| Prefill 8K: TTFT / tok/s (n=6) | 3,371 s (2.364,4 tok/s) | 4,310 s (1.849,1 tok/s) | 1,28x mas rapido |
| Prefill 32K: TTFT / tok/s (n=6) | 15,842 s (2.054,4 tok/s) | 19,920 s (1.633,8 tok/s) | 1,26x mas rapido, -10,7% J/tok |
| Decode C=1 a 0K / 8K / 32K (n=6) | 29,48 / 28,38 / 26,26 tok/s | 33,42 / 31,95 / 29,20 tok/s | -10,1% a -11,8% mas lento |
| Decode agregado C=4 / C=8 (n=3) | 69,1 / 166,8 tok/s | 97,9 / 213,3 tok/s | -29% / -22% mas lento |
| KL causal WT2 vs BF16 (64 capas) | 0,0271 (PPL 7,947; 94,3% Top-1) | 0,0494 (PPL 8,119; 91,4% Top-1) | -45,2% KL en prosa |
| KL causal en codigo vs BF16 (64 capas) | 0,1290 W4A16 / 0,1348 W4A8 | 0,3020 (PPL 2,835; 85,7% Top-1) | -57,3% / -55,4% KL en codigo |
| Bateria graduada de 329 items (vLLM en vivo) | 287/329 (7 topes de 1536) | 283/329 (10 topes de 1536) | +4 (McNemar p = 0,481, no significativo) |
| Canary exacta de 8 items (vLLM en vivo) | 7/8 exacto, 8/8 cualquiera (sumsq=14) | 6/8 exacto, 7/8 cualquiera (sumsq=30) | Corrige el fallo de sumsq |
| Tiempo de conversion desde BF16 (1x B70) | 11,5 min (691,7 s) | Calibracion Hessiana externa (duracion no medida) | - |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 18,47 GiB en formato `hf_int4_g16/1` (2.687 tensores, incluidos 496 vectores BiasCorr en FP32); con margen para KV cache y overhead, la configuracion documentada usa 0,90 de utilizacion de memoria GPU.
- GPU recomendadas: Intel Arc Pro B60 y B70 (arquitectura Xe2, bmg_g31); las mediciones se realizaron en una sola B70 con limite de 230 W.
- Cabe en GPU de consumo: no disponible; el formato esta pensado para GPUs Intel Arc Pro y no se documenta soporte en GPUs de consumo.
- Opciones de despliegue: `vllm/vllm-openai-xpu:v0.31.0` con el plugin `SergiioB/vllm-hf-int4-g16-xpu` v0.2.0 (soporta denso y MoE), y `xe-serve` v0.2.0+ (binario C++20 nativo, requiere `intel-level-zero-gpu`/`libze-dev`, cmake >= 3.20 y g++). El plugin no cualifica aun colectivos multi-GPU TP=2 en vLLM en vivo.
- Latencia y throughput: prefill de 2.364,4 tok/s a 8K y 2.054,4 tok/s a 32K; decode de 29,48 tok/s a C=1 y 0K, y 166,8 tok/s agregados a C=8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL WT2 vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-HF-INT4-G16-BC (este) | 6,86B reales | 36.864 en servido | 0,0271 | apache-2.0 | Hugging Face |
| Qwen3.8-27B-HF-INT4-G16-GPTQ (mismo autor) | no disponible | no disponible | -39,3% KL en prosa y -30,4% en codigo frente a este | apache-2.0 | Hugging Face |
| GPTQ-Int4-sym-G128 (incluido en vLLM) | no disponible | no disponible | 0,0494 | no disponible | Incluido en vLLM |
| TFQ3-4b (trellis, de Ash) | no disponible | no disponible | 0,0318 (data-free) / 0,0321 (WT2 con lm_head BF16) | no disponible | Referencia externa en la model card |

## Limitaciones y advertencias

- Decode mas lento que GPTQ-Int4-sym-G128: entre un 10,1% y un 11,8% a C=1 y entre un 22% y un 29% en throughput agregado a C=4/C=8, por el mayor numero de bytes de escala (G16) y el calculo online de FWHT-128.
- Calidad por bit inferior a TFQ3-4b en regimen data-free: 0,0253/0,1104 frente a 0,0318/0,1480 de KL en prosa/codigo; el reparto por dominio depende de que este checkpoint conserva el `lm_head` en BF16.
- Repositorio superado por la version GPTQ del mismo autor, que reduce la KL un 39,3% en prosa y un 30,4% en codigo con el mismo formato binario y kernels de servido.
- Colectivos multi-GPU TP=2 en vLLM en vivo no cualificados aun.
- El recuento real de parametros (6,86B) no coincide con la cifra de 27B del nombre del modelo, lo que puede inducir a error en el dimensionado de hardware.
- Riesgo de alucinacion y sesgos conocidos del modelo base: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se documenta cobertura multilingue especifica.
- Licencia apache-2.0, que permite uso comercial, pero sin garantias explicitas del autor sobre el checkpoint cuantizado.
- Dependencia de hardware Intel Arc Pro: no hay soporte documentado para GPUs NVIDIA o AMD con este formato.
- La paridad entre servido en vivo y offline muestra una diferencia de +0,08% en perplejidad WikiText-2 (7,94887 en vivo frente a 7,94236 offline), aceptable pero no identica.

## Enlaces

- Hugging Face: https://huggingface.co/SergiioB/Qwen3.8-27B-HF-INT4-G16-BC
- Version GPTQ recomendada: https://huggingface.co/SergiioB/Qwen3.8-27B-HF-INT4-G16-GPTQ
- Version XeBit3.6m: https://huggingface.co/SergiioB/Qwen3.8-27B-XeBit3.6m
- Drafter DFlash-2: https://huggingface.co/SergiioB/Qwen3.8-27B-DFlash2-XeBit4
- Plugin vLLM-XPU: https://github.com/SergiioB/vllm-hf-int4-g16-xpu
- Servidor nativo xe-serve: https://github.com/SergiioB/xe-serve
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
