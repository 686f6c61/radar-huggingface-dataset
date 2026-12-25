# YichengXia/LoomPythia-2.8B-Splice

## Resumen

LoomPythia-2.8B-Splice es un modelo de lenguaje de 2.800 millones de parametros derivado de Caiyun-AI/LoomPythia-2.8B mediante cirugia de arquitectura y preentrenamiento continuado con 30 millones de tokens en prediccion pura del siguiente token. Lo desarrolla YichengXia como primera entrega publica de la serie Splice, una linea de investigacion centrada en componer mecanismos de atencion de alto impacto con kernels fusionados propios.

Su aportacion principal es sustituir el cache KV global cuadratico completo por una compresion global de KV mediante Tensor Product Attention (TPA) con recurrencia por bloques de tamano 128, logrando un factor de compresion de 16,65x (11.072 flotantes por token en las 32 capas frente a 184.320 de un MHA completo). El modelo mantiene la atencion local estricta SWA-128 (cache deslizante de 127 tokens) y una atencion global con GQA 4:1 y softmax conjunta para posiciones anteriores a t-128.

Es relevante ahora porque demuestra que se puede reducir drasticamente la memoria del cache KV sin sacrificar apenas calidad: recupera el 98,8% de la brecha de perdida media en cuatro dominios a T=2048, retiene el 98,6% del rendimiento en ocho benchmarks estandar de zero-shot y mantiene 100% de recuperacion de passkey a T=4096 con RoPE sin escalar, contexto en el que el modelo base degrada al 68,8%. La licencia Apache 2.0 y el soporte standar de transformers facilitan su evaluacion y despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con recurrencia por bloques (28 capas de tronco recurrente + 4 capas coda), tipo `loompythia_tpa` |
| Parametros totales | 2.800.107.908 (2.775,3M base + 24,92M del escritor `LoomTPAGlobalKVWriter`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens de entrenamiento; extrapolacion evaluada hasta 8.192 con RoPE parcial YaRN |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 y safetensors); el repositorio menciona notebooks con `fp16` y `bf16`, no cuantizaciones discretas |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`transformers`, `custom_code`) |
| Dimensiones internas | `D = 2560`, 32 cabezas, `d = 80`, `r_dim = 20`, `d_k = 64` |
| Atencion local | SWA-128 estrictamente causal, MHA de 32 cabezas, cache deslizante O(1) de 127 tokens |
| Atencion global | GQA 4:1 con `H_kv = 8`, softmax conjunta, permutacion de cabezas por capa con optimizacion 2-opt |
| Rango de factores KV globales | `R_K = R_V = 16` (compresion 16,65x) |
| Tamano del repositorio | 5,6 GB |

## Arquitectura y entrenamiento

La arquitectura parte de LoomPythia-2.8B, un modelo con 32 capas y 1.024 cabezas que leen sus vectores de valor (`d = 80`) y sus porciones semanticas de clave (`d = 80`) de una unica matriz de memoria por token sin rotar, `M_t [64, 80]`. El analisis del autor indica que el 96,5% de la varianza de valores entre capas se concentra en la matriz posterior al tronco, `M_trunk`. Sobre esa base, la cirugia introduce un unico escritor unificado de rango 16, `LoomTPAGlobalKVWriter` (+24,92M de parametros, +0,90%), situado tras la capa 28, que lee los factores KV globales directamente de `M_trunk` sin rotacion adicional. El resultado es un esquema TPA global con recurrencia por bloques de 128 tokens que sustituye el cache KV global cuadratico.

El entrenamiento posterior consta de cuatro etapas: calentamiento de destilacion de KV (200 pasos), calentamiento recurrente con backbone congelado (164K tokens), alineacion de atencion con LoRA (655K tokens) y preentrenamiento continuado puro con prediccion del siguiente token (20M tokens) mas enfriamiento WSD (10M tokens), todo a T=2048 sobre ClimbMix, FineMath-3+, CodeParrot-clean y Cosmopedia-v2. Se aplico una tasa de aprendizaje diferencial de 1.5e-4 para atencion/Loom/TPA frente a 3.0e-5 para FFN/embeddings/LM. El coste de entrenamiento indicado es de 86,9 minutos en una H100 80GB spot. No se menciona RLHF ni DPO: el proceso es exclusivamente de prediccion del siguiente token.

## Capacidades

- Generacion de texto autorregresiva en ingles con ventana de entrenamiento de 2.048 tokens.
- Razonamiento de largo alcance dentro del documento: recuperacion de passkey del 100% a T=1024 y 93,8% a T=2048; con RoPE sin escalar, 100% a T=4096 y 93,8% a T=8192.
- Atencion hibrida local-global: atencion local de 128 tokens mas atencion global comprimida para posiciones anteriores a t-128.
- Rendimiento en tareas de conocimiento y sentido comun estandar de zero-shot (MMLU, BoolQ, PIQA, WinoGrande, HellaSwag, ARC-Challenge, ARC-Easy, LAMBADA) con 58,34% de media.
- Contexto extensible mediante RoPE parcial y YaRN (evaluado con `beta_fast=32`, `beta_slow=1` y `mscale` en `full_attn`).
- Sin capacidades de tool calling, function calling, agentes, vision ni audio indicadas en la documentacion disponible.
- No se declaran capacidades multilingues: solo ingles.

## Casos de uso

- Procesamiento de documentos largos en memoria reducida: con 11.072 flotantes por token de cache KV global frente a 184.320 de un MHA completo, el modelo permite procesar entradas de 2.000 a 8.000 tokens en GPUs con poca VRAM para tareas de resumen o extraccion de informacion por documento.
- Investigacion de mecanismos de compresion de KV: el repositorio incluye codigo de cirugia y kernels fusionados, por lo que sirve como referencia reproducible para comparar TPA, SWA y GQA en condiciones controladas.
- Evaluacion comparativa de extrapolacion de contexto: los resultados a T=4096 y T=8192 con y sin YaRN permiten estudiar el impacto del escalado de RoPE frente al deterioro del modelo base.
- Generacion de texto de dominio especifico en ingles: al estar preentrenado de forma continuada sobre FineMath-3+, CodeParrot-clean y Cosmopedia-v2, es aplicable a continuacion de texto tecnico, matematico y de codigo en un entorno de 2.048 tokens.
- Recuperacion de informacion dentro de contexto (needle in a haystack): el 100% de passkey a T=1024 y T=4096 permite construir demos de busqueda de claves o fragmentos dentro de documentos largos.
- Prototipado en CPU y GPUs de consumo: los notebooks de inicio rapido indican ejecucion en T4 (`fp16`), L4 a H100 (`bf16`) y una variante en CPU con GQA 4:1 preexpandida, lo que facilita pruebas de concepto sin hardware de datacenter.
- Destilacion y transferencia a modelos mayores: el esquema de escritor de KV global y las etapas de calentamiento descritas sirven de plantilla para aplicar compresion TPA a otros backbones de la misma familia.

## Benchmarks y rendimiento

Resultados de evaluacion a T=2048 y T=1024 sobre divisiones retenidas de documento unico (perdida, menor es mejor):

| Benchmark (t >= 128) | LoomPythia-2.8B completo (1x KV) | SWA-128 (0 KV global) | LoomPythia-2.8B-Splice (16,65x KV) | Brecha recuperada |
|---|---:|---:|---:|---:|
| ClimbMix (T=2048, n=40) | 2,0929 | 2,3594 | 2,1226 (PPL 8,35) | 88,9% |
| FineMath-3+ (T=2048, n=40) | 1,7449 | 2,1345 | 1,7898 (PPL 5,99) | 88,5% |
| CodeParrot-clean (T=2048, n=40) | 0,8746 | 1,1797 | 0,9344 (PPL 2,55) | 80,4% |
| Cosmopedia-v2 (T=2048, n=40) | 1,4464 | 1,7444 | 1,3267 (PPL 3,77) | 140,2% |
| Media de 4 dominios (T=2048) | 1,5397 | 1,8545 | 1,5434 (PPL 4,68) | 98,8% |
| ClimbMix (T=1024, n=64) | 2,2665 | 2,4476 | 2,3195 (PPL 10,17) | 70,5% |
| Passkey Retrieval (T=1024, n=32) | 100,0% (NLL 0,123) | 0,0% (8,791) | 100,0% (NLL 0,101) | no aplica |
| Passkey Retrieval (T=2048, n=32) | 100,0% (NLL 0,135) | 0,0% (9,171) | 93,8% (NLL 0,267) | no aplica |

Resultados de zero-shot y extrapolacion:

| Prueba | Resultado |
|---|---|
| Media de 8 benchmarks zero-shot (39.160 ejemplos, BF16, lm-evaluation-harness) | 58,34% frente a 59,18% del LoomPythia-2.8B completo (98,6% retenido, -0,85%) |
| Diferencias por tarea | WinoGrande +1,66%, MMLU +0,60%, BoolQ -0,40%, PIQA -0,54%, LAMBADA -0,95%, HellaSwag -2,05%, ARC-Challenge -2,30%, ARC-Easy -2,78% |
| Passkey T=4096, RoPE sin escalar (s=1) | 100,0%, perdida 1,3681, NLL 0,081; el base cae al 68,8% |
| Passkey T=8192, RoPE sin escalar (s=1) | 93,8%, perdida 1,4319, NLL 0,167; el base colapsa al 0,0% |
| YaRN propio (beta_fast=32, beta_slow=1, mscale en full_attn), T=4096 s=2 | Splice 1,3547 frente a base 1,4208; ambos 100% de passkey |
| YaRN propio, T=8192 s=4 | Base 1,3874; el dato de Splice queda truncado en la informacion disponible |

## Requisitos de hardware

- VRAM de pesos en BF16: aproximadamente 5,6 GB (2,80B parametros a 2 bytes) mas cache de activaciones y la cache KV comprimida; no se indican cifras oficiales de VRAM total.
- Cache KV global: 11.072 flotantes por token en todas las 32 capas, mas 127 tokens de cache deslizante por capa; a T=2048 en BF16 supone del orden de decenas de MB, muy por debajo de un MHA completo.
- GPU recomendadas segun los notebooks: T4 en `fp16`, y de L4 a H100 en `bf16`; el entrenamiento de continuacion se ejecuto en una H100 80GB spot en 86,9 minutos.
- GPU de consumo: no se indica de forma explicita, pero el tamano de pesos en BF16 (5,6 GB) sugiere que cabe en tarjetas con 8 GB o mas al ejecutarse en `fp16`; la variante CPU preexpandida con GQA 4:1 permite decodificacion sin GPU.
- Opciones de despliegue: libreria `transformers` con `custom_code`; el repositorio ofrece kernels fusionados propios y notebooks listos para Colab y Kaggle (GPU y CPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; solo se da el tiempo de entrenamiento (86,9 minutos en H100 80GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Compresion KV | Licencia | Notas |
|---|---:|---|---|---|---|
| LoomPythia-2.8B-Splice | 2,800B | 2.048 entrenado, uso hasta 8.192 | 16,65x | Apache 2.0 | Recupera 98,8% de la perdida media a T=2048 |
| Caiyun-AI/LoomPythia-2.8B | 2,775B | 2.048, degrada a 4.096-8.192 sin escalado | 1x (MHA completo) | Apache 2.0 (modelo base) | Base de la derivacion; referencia con cache KV completo |
| Variante SWA-128 pura (sin KV global) | no disponible | 128 tokens locales | 0 KV global | no aplica | Referencia interna de ablation; 0% en passkey |

No hay datos en la informacion proporcionada para comparar con otros modelos de 2,8B de terceros.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara rendimiento multilingue.
- La ventana de entrenamiento es de 2.048 tokens: usar T=4096 o T=8192 a partir de los resultados publicados requiere aplicar escalado de RoPE/YaRN propio, y a T=8192 el dato de Splice con YaRN queda truncado en la documentacion.
- A T=4096-8192 sin escalar, la recuperacion de passkey a 8K es del 93,8%, no del 100%.
- En cuatro de los ocho benchmarks zero-shot el rendimiento baja entre 0,40 y 2,78 puntos respecto al modelo base, con caidas notables en ARC-Easy (-2,78) y ARC-Challenge (-2,30).
- La perdida media se mantiene (98,8% recuperado) pero la perdida por tarea puede empeorar respecto al base: Cosmopedia-v2 mejora (-0,120), mientras ClimbMix, FineMath-3+ y CodeParrot-clean empeoran entre 0,030 y 0,060.
- Es un modelo de investigacion con `custom_code`, por lo que depende de codigo no estandar del repositorio y requiere instalar/confiar en implementaciones personalizadas para cargarlo.
- No hay datos publicados de comportamiento en RLHF/DPO, alineacion, seguridad ni sesgos; no se ha aplicado ningun ajuste por preferencias.
- No se documentan cuantizaciones GGUF o GPTQ, por lo que el despliegue fuera de BF16/FP16 no esta cubierto por la informacion disponible.
- El modelo deriva de LoomPythia-2.8B via cirugia de arquitectura; cualquier limitacion del modelo base en dominio o idioma se hereda.
- No se describen capacidades de tool calling ni de uso agente; su uso en pipelines que requieran function calling no esta respaldado por datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YichengXia/LoomPythia-2.8B-Splice
- Modelo base: https://huggingface.co/Caiyun-AI/LoomPythia-2.8B
- Codigo fuente, cirugia y kernels fusionados: https://github.com/xiayicheng3-code/LoomPythia-2.8B-Splice
- Informe tecnico: `TECHNICAL_REPORT.md` en el repositorio del modelo en Hugging Face
- Notebook de inicio rapido GPU (Colab): https://colab.research.google.com/github/xiayicheng3-code/LoomPythia-2.8B-Splice/blob/main/notebooks/quickstart_demo.ipynb
- Notebook de inicio rapido GPU (Kaggle): https://kaggle.com/kernels/welcome?src=https://github.com/xiayicheng3-code/LoomPythia-2.8B-Splice/blob/main/notebooks/quickstart_demo.ipynb
- Notebook de inicio rapido CPU (Colab): https://colab.research.google.com/github/xiayicheng3-code/LoomPythia-2.8B-Splice/blob/main/notebooks/quickstart_cpu_demo.ipynb
- Notebook de inicio rapido CPU (Kaggle): https://kaggle.com/kernels/welcome?src=https://github.com/xiayicheng3-code/LoomPythia-2.8B-Splice/blob/main/notebooks/quickstart_cpu_demo.ipynb
- Articulos referenciados en los tags: arXiv:2611.30634, arXiv:2501.06425, arXiv:2604.21215, arXiv:2405.05254, arXiv:2602.03560, arXiv:2609.26368, arXiv:2309.00071, arXiv:2307.08691, arXiv:2404.06395, arXiv:2305.16300, arXiv:2504.13161, arXiv:2502.02737
