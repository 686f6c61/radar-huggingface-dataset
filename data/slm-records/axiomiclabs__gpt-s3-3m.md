# SLM-Records/AxiomicLabs__GPT-S3-3M

## Resumen

GPT-S3-3M es un modelo de lenguaje de 2.973.666 parametros (aproximadamente 3M) desarrollado por Axiomic Labs, publicado en el Hub bajo la organizacion SLM-Records. Se trata de la tercera generacion de la familia GPT-S y esta disenado como modelo base de texto en ingles para generacion autoregresiva, con una arquitectura hibrida poco comun que combina Gated DeltaNet-2 (atencion lineal) en 6 capas con GQA con puerta sigmoide en 2 capas, ademas de un mecanismo propio de "Full Attention Residuals" con 17 puntos de agregacion aprendidos sobre el flujo residual.

El modelo se entrena desde cero con un tokenizador BPE byte-level propio de 4.096 tokens que separa cada digito en un token individual, y una ventana de contexto de 1.024 tokens. Su relevancia radica en dos aspectos: por un lado, explora arquitecturas lineales e hibridas en el regimen de pocos millones de parametros, donde el coste de la atencion cuadratica no es el cuello de botella pero si lo es la eficiencia de datos; por otro, sirve como referencia reproducible para investigacion en escalado de modelos pequenos con optimizador Muon.

En el Open SLM Leaderboard el autor reporta un Intelligence Index de 9,61, que situa al modelo en primera posicion de la clase por debajo de 3M de parametros y segunda en la clase por debajo de 10M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 6 capas Gated DeltaNet-2 (atencion lineal) + 2 capas GQN con puerta sigmoide; transformer con Full Attention Residuals |
| Parametros totales | 2.973.666 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan formatos GGUF/INT8/INT4) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere custom_code, modelo de confianza remota en transformers) |

Datos de configuracion adicionales: `hidden_size = 144`, `vocab_size = 4.096`, `rotary_dim = 24`, `rope_theta = 10.000`, `intermediate = 352` (SwiGLU, 2,44x), 3 cabezas de consulta y 1 de KV en las capas atencionales con `head_dim = 48`, y 3 cabezas x 48 en las capas GDN-2. El embedding esta atado al LM head (589.824 parametros).

## Arquitectura y entrenamiento

La arquitectura es una pila de 8 capas dispuesta en dos bloques de repeticion `[GDN-2, GDN-2, GDN-2, gated GQA]`, seguida de RMSNorm y LM head atado. Las capas Gated DeltaNet-2 usan 3 cabezas de dimension 48, puertas de borrado (`b`) y escritura (`w`) por canal, proyecciones de decay y de puerta de salida de rango completo, una convolucion causal corta de kernel 4 y q/k normalizados en L2; al ser atencion lineal con estado recurrente, estas capas no necesitan codificacion posicional. Las dos capas de atencion (capas 4 y 8) usan GQA 3:1 con QK-norm, puerta de salida sigmoide y RoPE parcial sobre 24 de las 48 dimensiones (theta 10.000). El flujo residual incorpora 17 agregaciones softmax aprendidas por profundidad, un mecanismo denominado Full Attention Residuals, con solo 4.896 parametros adicionales. La normalizacion es RMSNorm con upcast a float32.

El entrenamiento se realizo desde cero con prediccion estandar de siguiente token durante 114.441 pasos en una sola GPU, con lote global de 262.144 tokens por paso (64 secuencias de 1.024 tokens por microbatch y 4 pasos de acumulacion de gradiente), longitud de secuencia fija de 1.024 y precision mixta en bfloat16 con recorte global de norma de gradiente a 1.0. El checkpoint publicado corresponde al paso 101.000, tras unos 26,48B tokens de los 30B totales de la ejecucion completa, seleccionado por su mejor Intelligence Index interno. El optimizador es un hibrido de Muon (pesos ocultos 2D, LR maximo 0.02, momentum 0.95 con Nesterov, cinco pasos de Newton-Schulz, weight decay 0.01) y AdamW (embeddings, kernels de convolucion, parametros de normalizacion y sesgos, LR maximo 8e-3, betas 0.9/0.95, sin weight decay), con calentamiento lineal de 2.000 pasos y decaimiento lineal al final. Los datos mezclan cinco fuentes con pesos fijos desde el paso 0: Nemotron-ClimbMix (35%), TxT360-v2 (35%), OpenMathInstruct-2 (15%), UltraData-Math (10%) y FactBase-DCLM (5%), todo re-tokenizado con el tokenizador propio. No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva en ingles, con 1.024 tokens de contexto efectivo.
- Aritmetica basica reforzada por la particion digito a digito del tokenizador y por los datos matematicos de OpenMathInstruct-2 y UltraData-Math; el autor reporta 39,10% en ArithMark-3.
- Razonamiento de sentido comun de nivel elemental (HellaSwag 27,68%, ARC-Easy 34,76%, ARC-Challenge 23,12%, PIQA 57,02%).
- Soporte de formato de chat mediante los tokens especiales `<|im_start|>` y `<|im_end|>`, mas `<|pad|>` y `<|endoftext|>`.
- Capacidad de atencion lineal/estado recurrente en 6 de 8 capas, lo que reduce la memoria asociada a la cache KV durante la generacion.
- No se documentan capacidades de tool calling, function calling, uso de agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Clasificacion y etiquetado ligero de texto en el borde: con ~3M de parametros y una ventana de 1.024 tokens puede ejecutarse en CPU o microcontroladores para filtrar, categorizar o detectar palabras clave en flujos de datos, donde el coste por inferencia prima sobre la calidad de generacion.
- Pruebas de investigacion sobre arquitecturas lineales: sirve como banco de experimentos reproducible para comparar Gated DeltaNet-2 con atencion softmax bajo condiciones identicas de datos y optimizador, gracias a que las 6 capas GDN-2 y las 2 capas GQA son conmutables por configuracion.
- Validacion de tecnicas de optimizacion (Muon vs AdamW): el repositorio documenta hiperparametros, semilla de datos y cronologia de entrenamiento, lo que permite replicar el regimen y estudiar convergencia en modelos por debajo de 10M.
- Generacion de texto en entornos con presupuesto de memoria minimo: con 2,97M parametros el modelo cabe en unos pocos MB en float32 y mucho menos en cuantizacion, util para demos educativas, tests unitarios de pipelines de transformers o entornos air-gapped.
- Estudio de tokenizacion con digitos separados: el tokenizador de 4.096 tokens con particion de digitos permite analizar el efecto de la segmentacion numerica sobre tareas de aritmetica en modelos diminutos.
- Prototipado de formatos de conversacion: los tokens `<|im_start|>`/`<|im_end|>` permiten montar conversaciones multi-turno sinteticas para validar plantillas de chat antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Modelo | Organizacion | Parametros | Intelligence Index | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark-3 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **GPT-S3-3M** | Axiomic Labs | 2,97M | **9,61** | 27,68% | 34,76% | 23,12% | 57,02% | 39,10% |
| Tokle-3M | Tech.us | 2,91M | 8,91 | 27,20% | 34,85% | 23,98% | 55,01% | 40,80% |
| pulvis-v2 | Bench Labs | 2,96M x3 | 8,62 | 27,93% | 31,86% | 22,78% | 56,86% | 37,40% |
| pulvis-v1 | Bench Labs | 2,96M x3 | 7,85 | 27,91% | 31,61% | 22,27% | 55,93% | 36,90% |
| GPT-S2-5M | Axiomic Labs | 5,4M | 7,12 | 27,87% | 33,92% | 22,87% | 57,56% | 27,90% |
| GPT-S-5M | Axiomic Labs | 5,2M | 6,90 | 27,46% | 33,21% | 21,16% | 57,24% | 30,20% |
| ZeroS-Micro-v1.0 | FromZero | 2,87M | 6,49 | 28,46% | 31,27% | 22,01% | 53,86% | 35,60% |
| Sol Nano | Sol Intelligence | 2,90M | 6,07 | 28,40% | 32,07% | 21,16% | 53,92% | 33,80% |

Nota metodologica del autor: el Intelligence Index normaliza frente al azar HellaSwag, ARC combinado (media de ARC-Easy y ARC-Challenge), PIQA y ArithMark-3, con pesos de 1,00, 1,00, 1,00 y 0,65 respectivamente. No se han publicado resultados de benchmarks independientes ni metricas de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 20 MB en float32 (2,97M parametros x 4 bytes), aproximadamente 10 MB en bfloat16/float16, y un par de MB en cuantizacion de 8 bits; la cache KV es de tamano fijo con 1.024 tokens y solo aplica a las 2 capas atencionales.
- GPU recomendadas: innecesarias; cualquier GPU consumer es suficiente, y la inferencia cabe con holgura en una RTX 4090, RTX 3060 o incluso en GPU integradas.
- Cabe en consumer GPU: si, ademas de en CPU y en dispositivos de borde, dado el reducido tamano del checkpoint.
- Opciones de despliegue: transformers con `trust_remote_code=True` (la arquitectura Gated DeltaNet-2 y el mecanismo de attention residuals requieren el codigo personalizado del repositorio). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, ni existen pesos GGUF publicados; la conversión a llama.cpp no es directa al tratarse de capas lineales hibridas no estandar.
- Latencia y throughput estimados: no disponible; el autor no publica mediciones de tokens por segundo ni latencias.

Sobre el entrenamiento, la model card indica que el modelo se entreno en una sola GPU (el detalle del hardware aparece truncado en la informacion disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Intelligence Index | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| GPT-S3-3M (Axiomic Labs) | 2,97M | 1.024 | 9,61 | Apache 2.0 | Hugging Face |
| Tokle-3M (Tech.us) | 2,91M | no disponible | 8,91 | no disponible | no disponible |
| pulvis-v2 (Bench Labs) | 2,96M x3 | no disponible | 8,62 | no disponible | no disponible |
| ZeroS-Micro-v1.0 (FromZero) | 2,87M | no disponible | 6,49 | no disponible | no disponible |
| Sol Nano (Sol Intelligence) | 2,90M | no disponible | 6,07 | no disponible | no disponible |
| GPT-S2-5M (Axiomic Labs, generacion anterior) | 5,4M | no disponible | 7,12 | Apache 2.0 | Hugging Face |

Excepto en los modelos de Axiomic Labs, los datos de licencia, disponibilidad y contexto de los competidores no aparecen en la informacion proporcionada. GPT-S3-3M logra su mejor resultado con menos parametros que su predecesor GPT-S2-5M (2,97M frente a 5,4M) y una puntuacion superior en el indice (9,61 frente a 7,12).

## Limitaciones y advertencias

- Tamano minimo: con menos de 3M de parametros la capacidad de generacion es muy limitada; los porcentajes de HellaSwag (27,68%) y ARC-Challenge (23,12%) estan proximos a las tasas de azar, por lo que no es apto para tareas de produccion que requieran comprension profunda.
- Riesgo de alucinacion alto: entrenado exclusivamente con prediccion de siguiente token y sin RLHF ni DPO, no esta alineado para responder con precision ni para seguir instrucciones complejas.
- Idioma: solo ingles; no hay soporte multilingue ni datos en castellano.
- Contexto corto: 1.024 tokens, insuficiente para documentos largos, resumen de multiples paginas o conversaciones extensas.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero exige conservar la atribucion y la nota de licencia; no incluye garantias.
- Codigo personalizado: la carga requiere `trust_remote_code=True`, lo que implica ejecutar codigo de terceros y debe revisarse antes de desplegar en entornos de produccion.
- Compatibilidad de ecosistema limitada: sin pesos GGUF, sin soporte documentado en llama.cpp, Ollama, vLLM o TGI, y sin cuantizaciones oficiales.
- Resultados evaluados por el propio autor con un indice propietario (Intelligence Index); no existen evaluaciones independientes que confirmen las cifras.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/AxiomicLabs__GPT-S3-3M
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset Nemotron-ClimbMix: https://huggingface.co/datasets/nvidia/Nemotron-ClimbMix
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset TxT360-v2: https://huggingface.co/datasets/IFM/TxT360-v2
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset FactBase-DCLM: https://huggingface.co/datasets/AxiomicLabs/FactBase-DCLM
- Organizacion Axiomic Labs: https://huggingface.co/AxiomicLabs
