# reitsu333/Qwen4-35B-A3B-GSQ-RCO-Abliterated-IQ3_S-Q8PLE-Basalt

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por Qwen, con 35.000 millones de parametros totales y 3.000 millones activos por token. Esta ficha corresponde a una variante empaquetada en formato Basalt v2 por el usuario reitsu333, que parte de la cuantizacion GSQ-RCO IQ3_S de ISTA-DASLab y de la version abliterada de onemunanoyo, y anade un drafter DFlash 2, el modulo MTP oficial y un proyector de vision en BF16 para tareas image-text-to-text.

El paquete esta disenado para inferencia con todos los 10.240 expertos residentes en GPU (unos 15 GiB de VRAM) gracias a que la tabla PLE (n-gram) permanece en SSD o RAM del sistema, lo que reduce drasticamente los requisitos de memoria frente a un despliegue convencional del modelo completo. Incluye dos variantes: Q8PLE (38,99 GiB) y BF16PLE sin perdida (56,87 GiB).

Su relevancia radica en que combina un modelo MoE grande con cuantizacion agresiva (3,50 bpw en los pesos), decodificacion especulativa mediante DFlash 2 y MTP, soporte multimodal y una licencia Apache 2.0 permisiva, todo en un formato autocontenido verificado por SHA-256 en sus 19 secciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), 40 capas, 256 expertos enrutados por capa, top-8 |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (3,50 bpw), IQ3_XXS, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M (mezcla por tensor); PLE en Q8_0 o BF16; MTP experts en Q2_0; proyecciones Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt v2 (`.basalt`), convertido desde GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer MoE con 40 capas y 256 expertos enrutados por capa, activando los 8 mas relevantes por token (top-8). El paquete Basalt incorpora ademas hyper-connections (matrices `hc8` en 8 bits sobre las 40 capas y las 6 matrices MTP), un modulo de prediccion multi-token (MTP) oficial reconstruido directamente desde BF16 (31 tensores, 1,60 GiB, commit `c93e56b8`), y un drafter DFlash 2 con `target_layers = [19, 23, 27, 31, 35]` y 81 tensores. La tabla PLE (n-gram) tiene dimensiones `160.003.584 x 128` y se almacena en Q8_0 (20,27 GiB) o BF16 (38,15 GiB), permaneciendo fuera de la VRAM.

La cuantizacion GSQ-RCO proviene de los articulos arXiv:2604.18556 y arXiv:2605.00649. Los pesos de expertos se cuantizaron con una mezcla de formatos i-quant (IQ3_S, IQ3_XXS, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M) y se elimino la capa `blk.40` (capa `nextn_predict_layers = 1` en Q4_K) antes del empaquetado. Las 20 matrices `attn_k`/`attn_v` de las 10 capas de atencion completa se convirtieron de BF16 a Q8_0 con redondeo de referencia de ggml. La variante "abliterated" procede de una modificacion que elimina los mecanismos de rechazo del modelo original. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el proceso de alineacion (RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Generacion de codigo y matematicas (capacidades tipicas de la familia Qwen4, sin datos de benchmarks en la informacion disponible).
- Vision e image-text-to-text mediante proyector BF16 `qwen3vl_merger` (modo `--vision dynamic`).
- Decodificacion especulativa con DFlash 2 (por defecto) y MTP oficial (`--drafter mtp`), con vocabulario de borrador restringido de 106.056 tokens.
- Plantilla de chat nativa Qwen4 (`tokenizer.chat_protocol = "qwen4"`) con valores de muestreo oficiales.
- Variante abliterada que suprime los rechazos del modelo base.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: el paquete mantiene todos los expertos en unos 15 GiB de VRAM con la tabla PLE en SSD (`--ple-io direct`) o RAM (`--ple-io ram`), lo que permite ejecutar un MoE de 35B en tarjetas de 16-24 GiB.
- Generacion de texto con decodificacion especulativa: usar DFlash 2 o MTP para acelerar la generacion en escenarios de chat o completado, reduciendo la latencia por token frente a decodificacion autoregresiva pura.
- Analisis de imagenes y documentos: el pipeline image-text-to-text con proyector BF16 permite describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas en aplicaciones de soporte y documentacion.
- Asistentes conversacionales sin censura: la variante abliterated es adecuada para entornos de investigacion o redaccion creativa donde se requiere menor tasa de rechazos, siempre que se asuma la responsabilidad de moderacion.
- Evaluacion de tecnicas de cuantizacion: el paquete sirve para comparar IQ3_S frente a otras cuantizaciones y medir el impacto de Q8PLE frente a BF16PLE en calidad y memoria.
- Investigacion sobre MoE y decodificacion especulativa: la estructura de secciones (experts, dense, hc8, mtp, dflash2) facilita experimentos con drafter, MTP y hyper-connections de forma aislada.
- Despliegue en estaciones de trabajo Blackwell: con CUDA 13 y GPU sm_120/sm_121 se puede servir el modelo con el runtime Basalt para prototipos de agentes multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 15,0-15,2 GiB con todos los 10.240 expertos residentes, identica en ambas variantes (Q8PLE y BF16PLE) porque la tabla PLE queda en SSD o RAM.
- Memoria adicional: 20,27 GiB de RAM con `--ple-io ram` para Q8PLE, o 38,15 GiB para BF16PLE; con `--ple-io direct` no se necesita RAM extra.
- GPU recomendadas: NVIDIA Blackwell sm_120 (RTX 50-series) o GB10/N1X sm_121 con CUDA 13; no es compatible con generaciones anteriores segun el autor.
- Cabe en consumer GPU: si, en tarjetas Blackwell de 16 GiB o mas (por ejemplo RTX 5060 Ti 16GB, RTX 5070 Ti, RTX 5080, RTX 5090).
- Opciones de despliegue: runtime Basalt v2 (libreria `basalt`); no se indica soporte para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF en Hugging Face |
| onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Esta variante (Basalt IQ3_S) | 35B totales / 3B activos | no disponible | Apache 2.0 | Basalt en Hugging Face |

La diferencia principal frente a las alternativas es el formato Basalt con PLE fuera de VRAM, el drafter DFlash 2 y MTP incluidos, y el proyector de vision BF16; las versiones GGUF requieren el runtime de llama.cpp y no incluyen estas optimizaciones.

## Limitaciones y advertencias

- La variante abliterated elimina los mecanismos de rechazo del modelo base, lo que aumenta el riesgo de generar contenido inapropiado o danoso; requiere moderacion externa en produccion.
- La cuantizacion IQ3_S (3,50 bpw) con mezcla de formatos hasta IQ1_M introduce perdida de precision frente al modelo en BF16; no hay datos publicados de la degradacion en benchmarks.
- Requiere hardware NVIDIA Blackwell (sm_120/sm_121) y CUDA 13; no funciona en GPU anteriores ni en entornos sin CUDA.
- El formato Basalt es especifico del runtime Basalt; no es directamente compatible con vLLM, llama.cpp, Ollama o TGI.
- La tabla PLE debe residir en SSD o RAM, lo que anade dependencia de almacenamiento rapido o de memoria del sistema.
- No se dispone de informacion sobre idiomas soportados, longitud de contexto ni sesgos conocidos.
- El riesgo de alucinacion es el propio de un modelo de 35B cuantizado; no hay evaluaciones publicadas en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las variantes derivadas deben respetar sus condiciones de atribucion.

## Enlaces

- Hugging Face: https://huggingface.co/reitsu333/Qwen4-35B-A3B-GSQ-RCO-Abliterated-IQ3_S-Q8PLE-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- GGUF abliterated: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF
- Variante oficial no abliterated: https://huggingface.co/reitsu333/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Paquete Basalt de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Runtime Basalt: https://github.com/jesdga95/basalt
- Articulo GSQ: https://arxiv.org/abs/2604.18556
- Articulo RCO: https://arxiv.org/abs/2605.00649
