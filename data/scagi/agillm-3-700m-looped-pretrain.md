# ScAGI/AGILLM-3-700M-Looped-Pretrain

## Resumen

AGILLM-3 700M Looped es un checkpoint de entrenamiento continuado (step 5.250, 43.008.000 tokens) de un transformer con bucles recurrentes desarrollado por ScAGI. Su arquitectura se divide en tres partes: un Prelude de 8 capas, un Recurrent Core de 12 capas que se aplica un numero variable de veces (K_core) y un Coda de 4 capas, lo que permite escalar dinamicamente la profundidad efectiva entre 24 y 84 capas en tiempo de inferencia sin aumentar el numero de parametros. El modelo tiene 702.046.636 parametros y una dimension oculta de 1024 con 16 cabezas de atencion.

El repositorio publica tanto los pesos en FP16 (safetensors, 1,38 GB repartidos en dos shards) como un unico fichero Python autocontenido, `agillm3_700m_looped.py`, que cubre entrenamiento, evaluacion multi-K, benchmarks e inferencia con FastAPI. La innovacion principal es el "looping": el mismo nucleo de 12 capas se reutiliza varias veces, de modo que el coste de memoria se mantiene constante mientras la profundidad computacional crece con K.

Es relevante en el contexto actual por dos motivos: propone una via de escalado en profundidad sin incrementar parametros, y documenta con detalle correcciones tecnicas (FlashAttention-2 con `V` zero-padded, mitigacion del colapso de los gates de bucle, CUDA Graph sin perdida) que son aplicables a otros modelos recurrentes. La model card advierte ademas de un defecto conocido en el checkpoint (colapso de `gamma` hacia valores muy bajos) que penaliza las configuraciones con K alto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles recurrentes (Prelude 8 capas -> Recurrent Core 12 capas x K_core -> Coda 4 capas), atencion causal con ALiBi |
| Parametros totales | 702.046.636 |
| Parametros activos | No es MoE. La profundidad efectiva varia entre 24 y 84 capas segun K_core, con parametros fijos |
| Longitud de contexto | No disponible (la model card menciona buffers KV de 256, 512, 1024 y 2048 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16, 2 shards, 1,38 GB) |

## Arquitectura y entrenamiento

La arquitectura usa `d=1024`, 16 cabezas con `dk=64` y una proyeccion Q/K de bajo rango (`rank=128`). Los 24 bloques fisicos se organizan en 8 capas de Prelude, 12 capas de Recurrent Core que se iteran K_core veces y 4 capas de Coda. El vocabulario es de 128.815 tokens e incluye las etiquetas think con IDs 128798 y 128799. El calculo de atencion causal emplea ALiBi simetrico, con `dist = (j - i).clamp_min(0)`, lo que anula por completo el sesgo en el triangulo causal inferior y hace matematicamente exacta la SDPA causal estandar.

El entrenamiento continuado partio de un baseline (step 0) y llego al step 5.250 con 43.008.000 tokens de datos mezclados de FineWeb-Edu, FineMath-4plus, Cosmopedia-v2, SmolTalk y Dory-4B Dev. La model card indica que no se ha aplicado RLHF ni DPO: se trata de un checkpoint de pretraining continuado. La model card no detalla tecnicas de preentrenamiento adicionales mas alla de la decodificacion y la evaluacion multi-K.

Las innovaciones tecnicas destacadas son tres. Primero, el zero-padding de `V` de 64 a 128 dimensiones (`softmax(QK^T) @ [V, 0] = [softmax(QK^T) @ V, 0]`) para habilitar FlashAttention-2 hardware pese a que `dk` y `dv` son distintos, con una mejora de 30,2x frente a la SDPA de referencia en Jetson AGX Orin. Segundo, un objetivo de deep supervision sobre `h_new` con ruido reducido (`sigma_max=0.22` en la version legacy) que revierte el colapso de los gates `tanh(gamma_logit[0..4])` de `[0.075..0.030]` a `[0.080..0.034]` y consigue que `K=4` mejore a `K=1` (delta de -0,0013 en FineWeb-Edu y -0,0021 en FineMath-4plus). Tercero, un empaquetado QKV fusionado `[3*d, d]` que reduce el ancho de banda de DRAM un 40% y habilita CUDA Graph con buffers estaticos.

## Capacidades

- Generacion de texto en ingles con razonamiento iterativo controlado por el numero de bucles K_core (de 1 a 6 en las evaluaciones publicadas).
- Profundidad computacional configurable en tiempo de inferencia: 24 capas (K_core=1), 36 (K_core=2), 60 (K_core=4) y hasta 84 capas efectivas.
- Modo de razonamiento con etiquetas think nativas en el vocabulario (IDs 128798 y 128799).
- Evaluacion multi-K en un solo desenrollado del Prelude y el Core, aproximadamente 5x mas rapida que ejecuciones separadas.
- Inferencia sin perdida con CUDA Graph y buffers KV de 256, 512, 1024 y 2048 tokens.
- Servidor FastAPI incluido en el mismo fichero Python.
- Soporte de entrenamiento con streaming de datasets de Hugging Face.
- Tool calling: no documentado en la informacion disponible.
- Capacidades de agentes: no documentadas en la informacion disponible.
- Multilingue: no, solo ingles.
- Vision y audio: no soportados.

## Casos de uso

- Generacion de codigo con presupuesto de computo ajustable: en produccion se podria usar K_core bajo (24 capas efectivas) para respuestas rapidas y K_core alto (60-84 capas) en tareas de mayor complejidad, reutilizando los mismos pesos y sin cambiar de modelo.
- Razonamiento matematico por pasos: las metricas de FineMath-4plus (PPL de 48,34 en K_core=4 frente a 2.468,83 en el baseline) y la mejora de `K4-K1` con el objetivo v4.1 lo orientan a problemas de varios pasos donde profundizar el bucle aporta beneficios.
- Despliegue en dispositivos de borde: con 702M parametros en FP16 (1,38 GB) y decodificacion CUDA Graph de hasta 70,2 tok/s en K_core=1, encaja en placas como Jetson AGX Orin, donde el autor midio 25,8-34,7 tok/s con K_core=4.
- Investigacion sobre transformers recurrentes: el repositorio incluye el script de entrenamiento v4.1, la evaluacion multi-K y un diagnostico del colapso de gates, lo que permite reproducir experimentos de escalado en profundidad.
- Servicio de chat embebido: el modo `chat` descarga automaticamente el modelo desde Hugging Face y el comando `serve` levanta un endpoint FastAPI, util para demos internas con presupuesto de VRAM limitado.
- Evaluacion de attention eficaz en entornos limitados: la tecnica de zero-padding de `V` para habilitar FlashAttention-2 con `dk != dv` es directamente reutilizable en otros modelos con proyecciones de bajo rango.
- Fine-tuning continuado con presupuesto de datos pequeno: el autor demuestra con un A/B de 204.800 tokens que los ajustes de objetivo reviven los gates de bucle, lo que sirve de receta para continuar el preentrenamiento con recursos modestos.

## Benchmarks y rendimiento

Perplejidad en validacion disjunta (K_core=4, 60 capas efectivas):

| Benchmark | Step 0 baseline | Step 5.250 | Mejora |
|---|---|---|---|
| FineWeb-Edu PPL | 1.656,23 | 122,83 | 13,5x menor |
| FineMath-4plus PPL | 2.468,83 | 48,34 | 51,1x menor |
| Dory-4B Dev PPL | 223,99 | 22,53 | 9,9x menor |

A/B de 25 pasos con 204.800 tokens disjuntos partiendo de los pesos del step 5.250 (NLL en validacion):

| Metrica | Inicio (step 5.250) | Control legacy | v4.1 |
|---|---|---|---|
| FineWeb-Edu K1 / K2 / K4 / K6 | 4,8093 / 4,8093 / 4,8108 / 4,8130 | 4,8331 / 4,8329 / 4,8346 / 4,8369 | 4,8294 / 4,8280 / 4,8281 / 4,8289 |
| FineWeb-Edu K4-K1 | +0,0015 | +0,0015 | -0,0013 |
| FineMath K1 / K2 / K4 / K6 | 3,8763 / 3,8758 / 3,8777 / 3,8804 | 3,9198 / 3,9195 / 3,9218 / 3,9247 | 3,9158 / 3,9135 / 3,9137 / 3,9148 |
| FineMath K4-K1 | +0,0014 | +0,0020 | -0,0021 |

Latencia de atencion en Jetson AGX Orin (B=8, H=16, T=512, BF16):

| Kernel | Latencia | Aceleracion |
|---|---|---|
| SDPA Math (dk=128, dv=64) | 33,25 ms | 1,0x |
| SDPA Memory-Efficient | 1,80 ms | 18,5x |
| FlashAttention-2 con V zero-padded (dk=128, dv=128) | 1,10 ms | 30,2x (1,64x frente a MemEff) |

Velocidad de decodificacion con CUDA Graph en Jetson AGX Orin:

| Configuracion | Antes (eager) | Despues | Aceleracion |
|---|---|---|---|
| K_core=4 (60 capas) | 6,98-7,35 tok/s | 25,8-34,7 tok/s | 3,7x-4,7x |
| K_core=2 (36 capas) | ~10 tok/s | 44,1 tok/s | ~4,4x |
| K_core=1 (24 capas) | ~12 tok/s | 56,3-70,2 tok/s | ~5,0x-5,8x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 1,38 GB en FP16. En inferencia habria que anadir el coste de los buffers KV (hasta 2048 tokens en los cuatro tamanos de bucket) y la memoria de activaciones, no cuantificada en la informacion disponible.
- GPU recomendadas: el autor valida sobre NVIDIA Jetson AGX Orin. No se mencionan A100, H100 ni RTX 4090 en la model card. Dado el tamano de 702M parametros en FP16, cabe en consumer GPU con al menos 4 GB de VRAM de forma holgada, aunque el autor no lo confirma.
- Opciones de despliegue: el fichero `agillm3_700m_looped.py` con dependencias `torch`, `safetensors`, `tokenizers` y `huggingface_hub`; opcionalmente `datasets` para entrenamiento y `fastapi`/`uvicorn` para `serve`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF la cuantizacion no es una via disponible.
- Latencia y throughput: 25,8-34,7 tok/s (K_core=4), 44,1 tok/s (K_core=2) y 56,3-70,2 tok/s (K_core=1) en Jetson AGX Orin con CUDA Graph. La atencion con FlashAttention-2 tarda 1,10 ms en el perfil B=8, H=16, T=512 en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AGILLM-3 700M Looped | 702M (24-84 capas efectivas) | No disponible (buffers KV hasta 2048) | Apache 2.0 | Hugging Face, safetensors FP16 | Profundidad variable por bucle |
| Qwen2.5-0.5B | 494M | 32.768 tokens | Apache 2.0 | Hugging Face, safetensors y GGUF | Transformer denso estandar |
| Llama 3.2 1B | 1.240M | 131.072 tokens | Llama 3.2 Community | Hugging Face, safetensors y GGUF | Transformer denso, multilingue |
| Gemma 2 2B | 2.610M | 8.192 tokens | Gemma Terms of Use | Hugging Face | Incluye tecnicas de atencion alternada |

La comparacion de rendimiento frente a alternativas no esta disponible: los datos publicados de AGILLM-3 son solo de perplejidad en sus propios shards de validacion y no son equiparables a metricas de modelos de otros autores.

## Limitaciones y advertencias

- Colapso de bucle documentado: en el step 5.250, el 65% de ruido `dblock_1pass` (`sigma_max=0.22`) llevo los gates `gamma` a `[0.075..0.030]`, haciendo que K=4 y K=6 fueran peores que K=1 y K=2 en perplejidad. El checkpoint publico es anterior a la correccion v4.1.
- Solo ingles: el campo `language` de la model card declara unicamente `en`.
- Sin RLHF ni DPO: es un checkpoint de pretraining continuado, por lo que es esperable una alineacion conversacional limitada y mayor riesgo de alucinacion en tareas de hechos; no se han publicado evaluaciones de veracidad.
- Entrenamiento muy corto: 43.008.000 tokens es un presupuesto pequeno para un modelo de 702M parametros, y la perplejidad absoluta sigue siendo alta (122,83 en FineWeb-Edu, 48,34 en FineMath-4plus).
- Sin cuantizacion publicada: no hay GGUF, AWQ ni GPTQ, por lo que el despliegue rapido en CPU o en GPUs muy pequenas no esta documentado.
- Sin documentacion sobre tool calling, agentes, sesgos o casos de produccion; la licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones de seguridad es un riesgo para produccion.
- Metricas sin validez comparativa: los benchmarks publicados son perplejidad sobre shards propios y mediciones en una placa Jetson AGX Orin ejecutadas concurrentemente con entrenamiento 24/7, lo que puede afectar a los numeros de latencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en comunidad ni de mantenimiento posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ScAGI/AGILLM-3-700M-Looped-Pretrain
- Fichero de inferencia y entrenamiento: `agillm3_700m_looped.py` (incluido en el repositorio de Hugging Face)
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
