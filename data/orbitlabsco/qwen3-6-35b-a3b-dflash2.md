# OrbitLabsCo/Qwen3.6-35B-A3B-DFlash2

## Resumen

Qwen3.6-35B-A3B-DFlash2 es un modelo borrador (draft model) para decodificación especulativa, no un modelo de lenguaje autónomo. Lo publica OrbitLabsCo y está diseñado específicamente para acelerar la inferencia de Qwen/Qwen3.6-35B-A3B, un modelo MoE de 35 000 millones de parámetros totales con 3 000 millones activos. DFlash 2 implementa un esquema de block diffusion: predice un bloque completo de tokens en una sola pasada y conserva los mejores candidatos en cada posición, tras lo cual un selector ligero traza una trayectoria coherente entre ellos.

La innovación principal reside en las convoluciones dinámicas de dos tomas (two-tap dynamic convolutions) del backbone, que evitan la degradación de la calidad del borrador hacia el final del bloque. La decodificación es sin pérdida (lossless): la salida greedy coincide exactamente con la del modelo objetivo y el muestreo preserva su distribución. Esto lo diferencia de aproximaciones que sacrifican fidelidad por velocidad.

Con 526 millones de parámetros reales en safetensors y un repositorio de 1,1 GB, el modelo se integra en servidores de decodificación especulativa como SGLang y vLLM. Su relevancia actual es práctica: reduce el coste por token en despliegues de Qwen3.6-35B-A3B con incrementos de throughput de hasta 2,09× frente a decodificación autorregresiva, manteniendo la calidad intacta del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block diffusion drafter con selector de trayectoria y convoluciones dinamicas de dos tomas |
| Parametros totales | 526.251.520 |
| Parametros activos | no disponible (no es MoE; el modelo objetivo Qwen3.6-35B-A3B si es MoE con 3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (heredados del modelo objetivo Qwen3.6-35B-A3B) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DFlash 2 es un drafter de difusión por bloques para decodificación especulativa. En lugar de generar tokens de uno en uno, predice un bloque completo en una sola pasada y mantiene los mejores candidatos en cada posición del bloque. Un selector ligero recorre esos candidatos para construir una única trayectoria coherente que se envía al modelo objetivo para su verificación. El backbone incorpora convoluciones dinámicas de dos tomas, un mecanismo pensado para mantener la calidad del borrador estable a lo largo de todo el bloque y evitar su decaimiento en las posiciones finales.

El modelo se entrena como complemento de Qwen/Qwen3.6-35B-A3B, del que toma su tokenizer, vocabulario y distribución objetivo. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La decodificación resultante es sin pérdida: la salida greedy es idéntica a la del modelo objetivo y el muestreo conserva su distribución, lo que convierte a DFlash 2 en una optimización de rendimiento sin degradación de calidad.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa sobre Qwen3.6-35B-A3B.
- Borrador paralelo de bloques de tokens con selección de trayectoria coherente.
- Decodificación sin pérdida: salida greedy idéntica al modelo objetivo.
- Preservación exacta de la distribución de muestreo del modelo objetivo.
- Integración con SGLang mediante `--speculative-algorithm DFLASH`.
- Integración con vLLM mediante configuración `speculative-config` con método `dflash`.
- Compatibilidad con backends de atención FlashInfer (modelo objetivo) y FlashAttention 4 (borrador).
- No soporta tool calling, agentes, visión ni audio por sí mismo: esas capacidades pertenecen al modelo objetivo.

## Casos de uso

- Servicio de chat de alto rendimiento: desplegar Qwen3.6-35B-A3B con DFlash 2 en SGLang para reducir la latencia por token en conversaciones multi-turno, con incrementos medidos de hasta 1,53× en MT-Bench a concurrencia 1.
- Generación de código en producción: acelerar pipelines de autocompletado y generación de funciones con incrementos de 1,90× en HumanEval y 1,83× en MBPP a concurrencia 1, manteniendo exactamente la salida del modelo objetivo.
- Razonamiento matemático en lote: procesar grandes volúmenes de problemas GSM8K y MATH-500 con hasta 2,09× de throughput a concurrencia 1 y 1,89× a concurrencia 32, útil en evaluación automatizada y tutoría.
- Infraestructura de inferencia con SLA estrictos: aprovechar la decodificación sin pérdida para escalar capacidad sin reentrenar ni recalibrar el modelo principal, ya que la distribución de salida no cambia.
- Reducción de coste por token en clústeres con GB300: el benchmark de referencia se ejecutó en una NVIDIA GB300, por lo que es directamente aplicable a despliegues en hardware Blackwell.
- Serving multiinquilino: a concurrencia 32 se mantienen ganancias de 1,46× a 1,89×, lo que permite atender más peticiones simultáneas con el mismo parque de GPUs.
- Investigación en decodificación especulativa: servir como referencia reproducible para comparar MTP nativo de Qwen3.6 frente a drafters de difusión por bloques.

## Benchmarks y rendimiento

Longitud de aceptación (tokens de completion por paso de verificación, concurrencia 1; mayor es mejor):

| Tarea | MTP | DFlash 2 |
|---|---:|---:|
| GSM8K | 4,92 | 5,21 |
| MATH-500 | 5,02 | 5,34 |
| HumanEval | 4,44 | 4,90 |
| MBPP | 4,36 | 4,76 |
| MT-Bench | 4,26 | 4,41 |

Throughput a concurrencia 1 (tokens de salida por segundo y speedup frente a autorregresivo):

| Tarea | Autorregresivo | MTP | DFlash 2 |
|---|---:|---:|---:|
| GSM8K | 358,6 | 505,1 (1,41×) | 670,0 (1,87×) |
| MATH-500 | 358,8 | 542,1 (1,51×) | 749,4 (2,09×) |
| HumanEval | 358,7 | 480,1 (1,34×) | 680,3 (1,90×) |
| MBPP | 361,0 | 474,2 (1,31×) | 660,1 (1,83×) |
| MT-Bench | 360,5 | 425,4 (1,18×) | 550,0 (1,53×) |

Throughput a concurrencia 8:

| Tarea | Autorregresivo | MTP | DFlash 2 |
|---|---:|---:|---:|
| GSM8K | 1.524,0 | 1.850,0 (1,21×) | 2.323,7 (1,52×) |
| MATH-500 | 1.600,0 | 2.391,2 (1,49×) | 3.018,2 (1,89×) |
| HumanEval | 1.595,9 | 2.126,1 (1,33×) | 2.814,4 (1,76×) |
| MBPP | 1.503,4 | 2.024,6 (1,35×) | 2.532,5 (1,68×) |
| MT-Bench | 1.460,6 | 1.727,4 (1,18×) | 2.146,2 (1,47×) |

Throughput a concurrencia 32:

| Tarea | Autorregresivo | MTP | DFlash 2 |
|---|---:|---:|---:|
| GSM8K | 2.499,4 | 2.957,5 (1,18×) | 3.971,2 (1,59×) |
| MATH-500 | 3.432,0 | 5.201,4 (1,52×) | 6.483,1 (1,89×) |
| HumanEval | 3.060,7 | 4.361,9 (1,43×) | 5.621,9 (1,84×) |
| MBPP | 2.777,0 | 3.700,0 (1,33×) | 5.025,9 (1,81×) |
| MT-Bench | 2.535,3 | 3.082,5 (1,22×) | 3.705,5 (1,46×) |

Configuración de evaluación: SGLang sobre una NVIDIA GB300, FlashInfer para atención del objetivo y FlashAttention 4 para el borrador, bloque de especulación de 8 (7 tokens borrador por verificación), temperatura 1,0, top-p 0,95, top-k 20, penalización de presencia 0,0, penalización de repetición 1,0, thinking activado, máximo 4096 tokens nuevos, 32 peticiones por dataset y concurrencia, semilla 42.

## Requisitos de hardware

- VRAM del borrador: 1,1 GB de pesos en safetensors; el consumo real en inferencia depende del backend y del tamaño de bloque, no disponible con precisión.
- VRAM total: dominada por el modelo objetivo Qwen3.6-35B-A3B (35B totales, 3B activos), no por el drafter.
- GPU de referencia en benchmarks: NVIDIA GB300.
- Cabe en GPU consumer: el borrador sí; el modelo objetivo completo requiere cuantización agresiva o offloading para GPUs de 24 GB.
- Despliegue: SGLang (recomendado en la model card) y vLLM (requiere build desde el PR 52816 en el momento de publicación).
- Backends de atención: FlashInfer para el modelo objetivo y FlashAttention 4 para el borrador.
- Latencia y throughput: ver tabla de benchmarks; hasta 2,09× de speedup a concurrencia 1 en MATH-500 y 1,89× a concurrencia 32.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---:|---|---|
| DFlash 2 (este) | Drafter de difusión por bloques | 526 M | no disponible | Borrador paralelo con selector de trayectoria | Apache 2.0 |
| MTP nativo de Qwen3.6 | Cabecera multi-token prediction | no disponible | heredado del objetivo | Predicción multi-token integrada | Apache 2.0 (vía Qwen3.6) |
| DFlash (original) | Drafter de difusión por bloques | no disponible | no disponible | Block diffusion para decodificación especulativa (ICML 2026) | no disponible |

Frente a MTP, DFlash 2 ofrece mayor longitud de aceptación en todas las tareas medidas (por ejemplo, 5,21 frente a 4,92 en GSM8K) y mayor throughput en todas las configuraciones de concurrencia. Frente al DFlash original, DFlash 2 añade el selector de trayectoria y las convoluciones dinámicas de dos tomas para evitar el decaimiento del borrador al final del bloque.

## Limitaciones y advertencias

- No es un modelo autónomo: no puede usarse con `pipeline("text-generation")` ni como chat model; requiere un servidor de decodificación especulativa y el modelo objetivo Qwen3.6-35B-A3B.
- El campo `inference: false` de la model card confirma que no está pensado para inferencia directa.
- Solo funciona con el modelo objetivo para el que fue entrenado; no es transferible a otros modelos sin reentrenamiento.
- El soporte en vLLM requiere una build desde un PR concreto, lo que implica riesgo de inestabilidad y cambios de API.
- Los benchmarks se han medido exclusivamente en una NVIDIA GB300 con SGLang; el rendimiento en otras GPUs o backends puede diferir.
- No se han publicado datos sobre sesgos, alucinación o cobertura idiomática del drafter; estos riesgos son los del modelo objetivo, que no se modifican al ser la decodificación sin pérdida.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo objetivo Qwen3.6-35B-A3B, que pueden ser distintas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/OrbitLabsCo/Qwen3.6-35B-A3B-DFlash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- Repositorio GitHub de DFlash: https://github.com/z-lab/dflash
- SGLang: https://github.com/sgl-project/sglang
- vLLM (PR de soporte): https://github.com/vllm-project/vllm/pull/52816
- Paper DFlash (ICML 2026): Chen, Liang y Liu, "DFlash: Block Diffusion for Flash Speculative Decoding"
