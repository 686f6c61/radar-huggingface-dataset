# tlwu/Qwen4-35B-A3B-ONNX

## Resumen

Qwen4-35B-A3B-ONNX es un paquete de distribucion de pesos cuantizados en formato ONNX Runtime GenAI para el modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Este repositorio, publicado por el usuario tlwu, no contiene pesos originales en BF16 sino siete variantes cuantizadas (QMoE INT4, NVFP4, GGUF UD-Q4_K_XL y cuatro niveles CPTC entre 2,6 y 4,1 bits por peso) empaquetadas junto con un decodificador especulativo por difusion de bloques denominado DFlash2, procedente de RadixArk. El objetivo es permitir inferencia integramente en GPU con capacidad de contexto de 256K en una unica RTX 5090 de 32 GB, sin offload de los expertos MoE a CPU.

El modelo base declara 56.376.690.560 parametros totales en safetensors, aunque el autor distingue en sus mediciones 34,53B de parametros efectivamente residentes en GPU tras excluir embeddings y la tabla PLE (n-gramas respaldados en host). La relevancia actual del paquete reside en que combina cuantizacion agresiva, cache KV INT8 calibrada por canal y decodificacion especulativa sin perdida, manteniendo una divergencia KL frente a BF16 de solo 0,0225 en la mejor variante y un Top-1 de coincidencia del 94,41%.

El repositorio ocupa 244,5 GB e incluye tanto los grafos ONNX (`model_int8kv.onnx` y `model.onnx` con KV FP16) como los pesos GGUF empaquetados. La licencia declarada es Apache 2.0. No se dispone de informacion sobre el pipeline de la tarea ni sobre los idiomas soportados en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal GDN, QSA y decodificador especulativo DFlash2 (block-diffusion); grafo ONNX Runtime GenAI `qwen4_graph` |
| Parametros totales | 56.376.690.560 (safetensors); 34,53B residentes en GPU segun el autor |
| Parametros activos | No disponible (el nombre A3B sugiere ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | 256K (capacidad declarada del runtime) |
| Tipos de cuantizacion | QMoE INT4 b32, NVFP4 b16, GGUF UD-Q4_K_XL, CPTC INT8 a 4,08 / 3,58 / 3,08 / 2,58 bpw; KV INT8 o FP16; PLE en IQ4_NL, Q8_0 o INT8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (Runtime GenAI), GGUF, safetensors (modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con modulos de atencion lineal (GDN, con fusion BF16 de `alpha` y `beta`), proyecciones QSA (`index_qk_proj` en BF16) y un router con puerta compartida (`router_gate_up_shexp_q8`). El paquete anade un decodificador especulativo DFlash2 que opera por difusion de bloques con "HyperConnectionPreMix" causal y taps auxiliares, junto con un `lm_head` INT4 dedicado en SM80 de 272,8 MiB. La inferencia se ejecuta con kernels especificos para SM120 (`gated_delta_net_bf16_precision = "bf16"`, `hyper_connection_hc8 = "1"`, `small_m_cluster_gemv = "1"`, `prefill.max_chunk = 4096`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica documentada es la integracion de decodificacion especulativa DFlash2 con muestreo sin perdida (greedy y sampled) a traves de la API del motor GenAI, combinada con cache KV INT8 calibrada por canal y una tabla PLE de n-gramas respaldada en host que reduce la huella en VRAM.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos, con modos de esfuerzo de razonamiento (`high` y `xhigh`) empleados en las evaluaciones.
- Generacion de codigo, evaluada con LiveCodeBench v6 sobre 175 problemas.
- Razonamiento de conocimiento general, evaluado con MMLU-Pro sobre un subconjunto de 200 muestras.
- Decodificacion especulativa sin perdida mediante DFlash2, con modos greedy y muestreado (temperatura, top-p, top-k y semilla configurables).
- Soporte de contexto largo de hasta 256K tokens.
- Inferencia integramente en GPU sin offload de expertos MoE.
- Capacidades multilingues: no disponible en la informacion.
- Soporte de tool calling o function calling: no disponible en la informacion.
- Capacidades de vision o audio: no disponible en la informacion.

## Casos de uso

- Analisis de repositorios completos: con 256K de contexto y decodificacion a mas de 500 tok/s en RTX 5090, el modelo puede ingerir arboles de codigo extensos y responder preguntas sobre ellos en una sola pasada.
- Asistencia de programacion en local: la variante `qmoe_int4_dflash2` (31,88 GiB) cabe en una GPU de consumo de 32 GB y mantiene un 78,29% en LiveCodeBench v6, adecuada para autocompletado y generacion de tests en estaciones de trabajo sin servidor.
- Razonamiento documental de largo alcance: contratos, informes tecnicos o expedientes que superan los 100K tokens se procesan sin truncado gracias a la ventana de 256K y a la cache KV INT8, que reduce la memoria necesaria frente a FP16.
- Despliegue en entornos con VRAM limitada: la variante `cptc_2.6bpw_dflash2` (30,86 GiB totales, 11,31 GiB excluyendo embeddings y PLE) permite ejecutar el modelo en GPUs de 24-32 GB con perdida controlada (KLD 0,1251, Top-1 87,16%).
- Evaluacion comparativa de cuantizaciones: el repositorio incluye siete paquetes con metricas de KLD, Top-1, MMLU-Pro, LiveCodeBench y throughput, lo que facilita elegir el punto de equilibrio entre calidad y velocidad para un pipeline concreto.
- Servicio de inferencia interactiva de baja latencia: con TTFT de 0,43-0,65 s y decodificacion de 370-510 tok/s en una sola GPU, es viable para asistentes conversacionales con requisitos de respuesta en tiempo real.
- Investigacion sobre decodificacion especulativa: los paquetes DFlash2 permiten reproducir experimentos de difusion de bloques con muestreo sin perdida sobre un modelo MoE de gran tamano en hardware de consumo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre RTX 5090 32 GB, decodificacion greedy salvo donde se indica:

| Paquete | KLD vs BF16 | Top-1 match | MMLU-Pro 200 | LiveCodeBench v6 (256K) | Decode TPS (8k) | TTFT (8k) | AL |
|---|---:|---:|---:|---:|---:|---:|---:|
| qmoe_int4_dflash2 | 0,0366 | 92,97% | 90,50% (181/200) | 78,29% (137/175) | 503,83 | 0,447 s | 3,14 |
| qmoe_nvfp4_dflash2 | 0,0541 | 91,21% | 89,50% (179/200) | 77,14% (135/175) | 509,47 | 0,430 s | 3,22 |
| UD_Q4_K_XL_dflash2 | 0,0225 | 94,41% | 90,50% (181/200) | 77,71% (136/175) | 424,62 | 0,642 s | 3,13 |
| cptc_4.1bpw_dflash2 | 0,0325 | 93,82% | 86,50% (173/200) | 78,29% (137/175) | 369,91 | 0,653 s | 3,02 |
| cptc_3.6bpw_dflash2 | 0,0525 | 90,97% | 88,50% (177/200) | 76,57% (134/175) | 402,61 | 0,613 s | 3,10 |
| cptc_3.1bpw_dflash2 | 0,0747 | 90,33% | 89,50% (179/200) | 71,43% (125/175) | 386,12 | 0,612 s | 3,02 |
| cptc_2.6bpw_dflash2 | 0,1251 | 87,16% | 83,50% (167/200) | 61,71% (108/175) | 397,06 | 0,605 s | 3,00 |

Metodologia: KLD y Top-1 calculados sobre 4.096 tokens retenidos de `standard_cal_data` (wiki, code, technical, c4) frente a referencia BF16 en PyTorch; MMLU-Pro con subconjunto fijo de 200 muestras y `reasoning_effort = 'high'`; LiveCodeBench con muestreo (T=1,0, top-p=0,95, top-k=20, seed=42) y `reasoning_effort = 'xhigh'`; throughput segun SPEED-Bench v1.1 con batch de 1. Las comprobaciones con KV FP16 confirman calibracion INT8 practicamente sin perdida (por ejemplo, 0,0217/94,48% frente a 0,0225/94,41% en UD_Q4_K_XL).

## Requisitos de hardware

- VRAM: los paquetes ocupan entre 30,86 GiB (cptc_2.6bpw) y 46,12 GiB (UD_Q4_K_XL) en disco logico; excluyendo embeddings y PLE, entre 11,31 GiB y 25,59 GiB. Los siete paquetes estan disenados para ejecutarse integramente en una RTX 5090 de 32 GB.
- GPU recomendadas: RTX 5090 (SM120, objetivo principal); los kernels SM80 INT8 del `lm_head` y de `shared_expert.down_proj` sugieren compatibilidad con Ampere en adelante. A100 y H100 no estan mencionadas en la informacion.
- GPU de consumo: si, en RTX 5090 de 32 GB; las variantes de menor bpw podrian caber en GPUs de 24 GB, aunque no se documenta explicitamente.
- Despliegue: ONNX Runtime GenAI con `model.type = "qwen4_graph"` y API del GenAI Engine; tambien se incluyen pesos GGUF empaquetados (UD-Q4_K_XL) para otros runtimes, aunque las metricas se reportan sobre los grafos ONNX.
- Latencia y throughput: TTFT de 0,430-0,653 s y decodificacion de 369,91-509,47 tok/s a 8K de contexto, batch 1, en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ONNX (este) | 56,38B totales, 34,53B residentes | 256K | ONNX INT4/NVFP4/CPTC, GGUF | Apache 2.0 | Paquete cuantizado con DFlash2; MMLU-Pro 90,50%, LCB v6 78,29% en la mejor variante |
| Qwen4-35B-A3B (base) | 56,38B totales | No disponible | BF16 safetensors | Apache 2.0 | Referencia de calidad; sin datos de benchmarks en la informacion |
| Qwen4-35B-A3B-Dflash2 (RadixArk) | No disponible | No disponible | No disponible | No disponible | Decodificador especulativo del que deriva este paquete |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparativa cuantitativa con otras familias queda como no disponible.

## Limitaciones y advertencias

- Los benchmarks proceden exclusivamente del autor del repositorio; no hay validacion independiente de las cifras de KLD, Top-1, MMLU-Pro ni LiveCodeBench.
- El subconjunto de MMLU-Pro es de solo 200 muestras y el de calibracion de 4.096 tokens, lo que limita la significacion estadistica.
- La variante de menor tamano (cptc_2.6bpw) degrada notablemente el rendimiento en codigo (61,71% en LiveCodeBench frente a 78,29% de la mejor variante) y el Top-1 (87,16%).
- El rendimiento esta medido unicamente en RTX 5090 con kernels SM120; el comportamiento en otras arquitecturas no esta documentado.
- El repositorio no declara idiomas soportados ni capacidades de tool calling, vision o audio; no deben asumirse en produccion.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de veracidad ni de sesgos.
- La licencia Apache 2.0 del paquete no exime de verificar las condiciones del modelo base y del decodificador DFlash2 de RadixArk, cuya licencia no se detalla en la informacion.
- El tamano del repositorio (244,5 GB) y la dependencia de ONNX Runtime GenAI con kernels especificos complican el despliegue fuera del ecosistema previsto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tlwu/Qwen4-35B-A3B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Decodificador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Paquete qmoe_int4_dflash2: https://huggingface.co/tlwu/Qwen4-35B-A3B-ONNX/tree/main/qmoe_int4_dflash2
- Paquete qmoe_nvfp4_dflash2: https://huggingface.co/tlwu/Qwen4-35B-A3B-ONNX/tree/main/qmoe_nvfp4_dflash2
- Paquete UD_Q4_K_XL_dflash2: https://huggingface.co/tlwu/Qwen4-35B-A3B-ONNX/tree/main/UD_Q4_K_XL_dflash2
- Paquete cptc_4.1bpw_dflash2: https://huggingface.co/tlwu/Qwen4-35B-A3B-ONNX/tree/main/cptc_4.1bpw_dflash2
- Paquete cptc_3.6bpw_dflash2: https://huggingface.co/tlwu/Qwen4-35B-A3B-ONNX/tree/main/cptc_3.6bpw_dflash2
- Paquete cptc_3.1bpw_dflash2: https://huggingface.co/tlwu/Qwen4-35B-A3B-ONNX/tree/main/cptc_3.1bpw_dflash2
- Paquete cptc_2.6bpw_dflash2: https://huggingface.co/tlwu/Qwen4-35B-A3B-ONNX/tree/main/cptc_2.6bpw_dflash2
