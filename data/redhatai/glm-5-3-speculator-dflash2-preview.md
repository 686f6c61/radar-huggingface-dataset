# RedHatAI/GLM-5.3-speculator.dflash2-preview

## Resumen

GLM-5.3-speculator.dflash2-preview es un modelo borrador (drafter) para decodificacion especulativa del modelo zai-org/GLM-5.3, publicado por RedHatAI dentro del ecosistema de la libreria `speculators`. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el verificador GLM-5.3 valida en paralelo, reduciendo el numero de pasos de decodificacion y aumentando el throughput de inferencia sin alterar la distribucion de salida del modelo base.

El borrador emplea el algoritmo DFlash2 sobre un backbone qwen3 de 5 capas (`DFlash2DraftModel`) con aproximadamente 2.038 millones de parametros en BF16 y un repositorio de 12,2 GB. Se distribuye en safetensors con codigo personalizado y requiere despliegue conjunto con el verificador; las tablas de aceptacion publicadas usan 8 tokens especulativos, contexto de servicio de 131.072 tokens y configuracion greedy.

Su relevancia es practica: permite acelerar el servicio de un modelo MoE de gran tamano (GLM-5.3, con pesos nativos FP8) en infraestructura de datacenter, con tasas de aceptacion medidas que van del 24,47% en roleplay al 62,33% en GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone qwen3 de 5 capas (`DFlash2DraftModel`); verificador `GlmMoeDsaForCausalLM` |
| Parametros totales | 2.037.834.368 (borrador) |
| Parametros activos | No disponible (el borrador no es MoE; el verificador GLM-5.3 si es MoE, pero no se detalla) |
| Longitud de contexto | 1.048.576 en config; 131.072 tokens en evaluacion de servicio |
| Tipos de cuantizacion | BF16 (borrador); verificador con pesos nativos FP8 y computo/KV en BF16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

El borrador es un transformer denso de 5 capas con backbone qwen3 que implementa el algoritmo de decodificacion especulativa DFlash2. Propone 8 tokens por paso (configuracion greedy) que el verificador GLM-5.3 acepta o rechaza; la verificacion adaptativa puede activarse o desactivarse en el servidor. El config serializado registra la version de libreria `Speculators 0.8.0.dev222`, que identifica la version de configuracion y no el entorno completo de entrenamiento.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El computo de entrenamiento fue proporcionado por Verda, proveedor de clusters NVIDIA con NVLink e InfiniBand. La validacion de aceptacion se realizo en 8 x NVIDIA H200 con TP8, y las curvas historicas de speedup en 4 x NVIDIA B300 con TP4.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre GLM-5.3; no genera respuestas finales por si solo.
- Aceleracion de dominios concretos medida por tasa de aceptacion: codigo (HumanEval, 51,69% a temperatura 0), matematicas (GSM8K 62,33%, MATH500 60,06%), RAG (49,62%), razonamiento (44,04%) y resumen (45,36%).
- Compatible con el chat template fijado de GLM-5.3 y con el endpoint `/v1/chat/completions`.
- Soporte de verificacion adaptativa configurable en vLLM (`enable_adaptive_verification`).
- Metricas por peticion de decodificacion especulativa (`--per-request-spec-decode-metrics summary`).
- No dispone de capacidades propias de tool calling, agentes, vision, audio ni modo de razonamiento: esas capacidades residen en el verificador GLM-5.3.

## Casos de uso

- Servicio de chat de alto throughput: desplegar GLM-5.3 con este borrador en vLLM permite procesar mas peticiones por segundo con el mismo hardware, ya que cada paso de verificacion acepta en media entre 3,0 y 6,0 tokens segun el dominio.
- Generacion de codigo en produccion: con una tasa de aceptacion del 51,69% en HumanEval a temperatura 0, el borrador reduce la latencia por token en pipelines de autocompletado y generacion de codigo donde el verificador es el cuello de botella.
- Razonamiento matematico por lotes: en GSM8K y MATH500 la longitud de aceptacion supera 5,8 tokens por paso, lo que resulta adecuado para cargas de evaluacion y generacion de soluciones matematicas a gran escala.
- Sistemas RAG con contexto largo: con 131.072 tokens de contexto de servicio y una aceptacion del 49,62% en SPEED-Bench RAG, el borrador mantiene ganancias de velocidad en consultas sobre documentos extensos.
- Despliegue multi-GPU en datacenter: la configuracion de referencia con TP4 y `max-num-seqs 128` esta pensada para clusters H200 o B300, escenario tipico de APIs internas de IA.
- Evaluacion comparativa de algoritmos de decodificacion especulativa: las tablas de aceptacion por posicion (posiciones 1 a 8) permiten analizar el comportamiento del borrador frente a MTP nativo o a verificacion adaptativa.
- Reduccion de coste por token en inferencia: al disminuir el numero de pasos de decodificacion del verificador, se reduce el consumo de GPU por peticion en cargas de alta concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (MMLU, HumanEval accuracy, GSM8K accuracy) en la informacion disponible. Las tablas publicadas son estadisticas de aceptacion de la decodificacion especulativa, no puntuaciones de precision ni factores de speedup medidos. Se reproducen a continuacion (8 tokens borrador, verificacion adaptativa desactivada, thinking activado, contexto 131.072, AIPerf 0.13.0).

Temperatura 0:

| Dataset | Longitud de aceptacion | Tasa de aceptacion | Pos 1 | Pos 4 | Pos 8 |
|---|---:|---:|---:|---:|---:|
| HumanEval | 5,1355 | 51,69% | 86,42% | 51,33% | 28,52% |
| GSM8K | 5,9862 | 62,33% | 90,62% | 63,93% | 39,56% |
| MATH500 | 5,8052 | 60,06% | 89,70% | 60,85% | 37,07% |
| MT-Bench | 3,4521 | 30,65% | 74,36% | 26,50% | 9,03% |

Temperatura 1:

| Dataset | Longitud de aceptacion | Tasa de aceptacion | Pos 1 | Pos 4 | Pos 8 |
|---|---:|---:|---:|---:|---:|
| HumanEval | 4,6999 | 46,25% | 82,06% | 45,13% | 24,16% |
| GSM8K | 5,7376 | 59,22% | 88,11% | 60,13% | 37,36% |
| MATH500 | 5,2272 | 52,84% | 84,69% | 53,09% | 30,34% |
| MT-Bench | 3,0878 | 26,10% | 68,87% | 21,42% | 6,59% |

SPEED-Bench cualitativo, temperatura 0:

| Categoria | Longitud de aceptacion | Tasa de aceptacion |
|---|---:|---:|
| coding | 4,0971 | 38,71% |
| humanities | 3,8826 | 36,03% |
| math | 3,9028 | 36,28% |
| qa | 4,2508 | 40,64% |
| rag | 4,9694 | 49,62% |
| reasoning | 4,5232 | 44,04% |
| stem | 3,8932 | 36,17% |
| writing | 3,1636 | 27,04% |
| multilingual | 3,9722 | 37,15% |
| summarization | 4,6290 | 45,36% |
| roleplay | 2,9572 | 24,47% |

Definiciones del autor: longitud de aceptacion = 1 + tokens borrador aceptados / pasos especulativos; tasa de aceptacion = 100 x aceptados / propuestos; posicion k = 100 x pasos que aceptan al menos k borradores / pasos especulativos. Los resultados de SPEED-Bench y las curvas de throughput son historicos.

## Requisitos de hardware

- El borrador pesa 2.037.834.368 parametros en BF16, aproximadamente 4,1 GB de pesos; el repositorio ocupa 12,2 GB. El requisito dominante es el del verificador GLM-5.3, con pesos nativos FP8.
- Validacion de aceptacion: 8 x NVIDIA H200 con tensor-parallel 8.
- Curvas historicas de speedup: 4 x NVIDIA B300 con tensor-parallel 4.
- Configuracion de referencia en vLLM: `--tensor-parallel-size 4`, `--dtype bfloat16`, `--kv-cache-dtype bfloat16`, `--max-model-len 131072`, `--max-num-seqs 128`, `--max-num-batched-tokens 16384`, `--gpu-memory-utilization 0.9`, sin prefix caching.
- No cabe en GPU de consumo (RTX 4090) en la configuracion evaluada, porque el verificador GLM-5.3 requiere multiples aceleradores de datacenter.
- Despliegue: vLLM con `speculative-config` usando `method: dflash` y `num_speculative_tokens: 7` (o 8 en las tablas de aceptacion). No se documentan soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican valores absolutos en tokens por segundo en la informacion disponible; las figuras de speedup son historicas y no se incluyen en el texto extraido.

## Comparativa con modelos similares

No se dispone de datos de otros borradores especulativos para GLM-5.3 en la informacion proporcionada. La comparativa se limita a las alternativas mencionadas en la propia model card.

| Alternativa | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/GLM-5.3-speculator.dflash2-preview | Borrador DFlash2 (qwen3 5 capas) | 2,04 M | 1.048.576 en config; 131.072 en servicio | No disponible | Hugging Face, libreria `speculators` |
| MTP nativo de GLM-5.3 | Prediccion multi-token integrada en el verificador | No disponible | No disponible | No disponible | Incluido en GLM-5.3 |
| Verificacion adaptativa DFlash2 | Variante de configuracion del mismo borrador | 2,04 M | 131.072 en servicio | No disponible | Activada via `enable_adaptive_verification` |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el verificador zai-org/GLM-5.3 no produce respuestas utiles.
- Las cifras publicadas son estadisticas de aceptacion, no precision de respuesta ni speedup medido; el autor lo advierte explicitamente.
- El rendimiento de aceptacion cae con la temperatura: en MT-Bench pasa de 30,65% a 26,10% y la longitud de aceptacion de 3,45 a 3,09.
- Los dominios creativos y conversacionales (roleplay 24,47%, writing 27,04%) presentan las tasas de aceptacion mas bajas.
- Los resultados de SPEED-Bench y las curvas de throughput son historicos y pueden no reflejar el estado actual del modelo.
- La licencia no esta declarada en los metadatos del Hub; debe verificarse antes de cualquier uso comercial.
- El config registra `Speculators 0.8.0.dev222`, version de desarrollo; la compatibilidad con versiones estables de vLLM y de la libreria `speculators` debe validarse.
- El contexto maximo de config (1.048.576) no equivale al contexto evaluado en servicio (131.072); usar valores superiores no esta validado.
- La configuracion de referencia desactiva prefix caching, lo que puede afectar a cargas con prompts repetidos.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion propios; hereda los del verificador GLM-5.3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/GLM-5.3-speculator.dflash2-preview
- Modelo base (verificador): https://huggingface.co/zai-org/GLM-5.3
- Verda (proveedor de computo de entrenamiento): https://verda.com/
