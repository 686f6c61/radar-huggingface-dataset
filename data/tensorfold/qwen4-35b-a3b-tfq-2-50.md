# TensorFold/Qwen4-35B-A3B-TFQ-2.50

## Resumen

Qwen4-35B-A3B-TFQ-2.50 es un checkpoint cuantizado del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicado por TensorFold mediante su esquema propio de cuantizacion TFQ (TensorFold Quantization) en su variante TFP6 v6. El modelo base es un transformer MoE con 40 capas de decodificador (30 Gated DeltaNet y 10 de atencion GQA completa con indexadores dispersos), 256 expertos enrutados con top-8 mas un experto compartido con compuerta, Hyper-Connections de 4 flujos, torre de vision y un drafter MTP nativo. El checkpoint cuantizado ocupa 36,0 GB en el repositorio y declara 24.485.178.003 parametros en safetensors.

La relevancia de esta variante concreta esta en el objetivo de despliegue: reduce el peso de los pesos MoE a 2,50 bits por peso (bpw) mediante cuantizacion SwiGLU-Jacobian MCKP, manteniendo el PLE (tabla n-grama de capa 1) en FP8 oficial de Qwen y los pesos densos no-MoE en Q8_g64. El resultado es un consumo de VRAM de texto activo en GPU de 13,22 GB, lo que permite ejecutar un modelo de la familia Qwen4 en GPUs consumer de 16 GB o en Macs de 36-48 GB, a costa de una degradacion medible en la divergencia KL respecto al BF16 de referencia.

El modelo conserva las capacidades multimodales (image-text-to-text) y el pipeline declarado es image-text-to-text, con licencia Apache-2.0. La cuantizacion agresiva a 2,50 bpw lo situa en el extremo de maxima compresion de la lineup TFQ, por debajo de las variantes 4.60, 4.05, 3.55 y 3.00, y por encima solo de la 2.00.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas de decodificador (30 Gated DeltaNet + 10 full GQA attention con sparse indexers), 256 expertos enrutados top-8 + 1 experto compartido con compuerta, 4-stream Hyper-Connections, torre de vision de 27 capas, drafter MTP nativo |
| Parametros totales | 24.485.178.003 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (A3B, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 v6 (zero-LUT pure-ALU signed int8 con FLAG_A8_HADAMARD) a 2,50 bpw para MoE; FP8 E4M3 para PLE; Q8_g64 affine para pesos no-MoE; routers, norms y GDN in_proj_a/b en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (TFQ TFP6 v6, 40 shards verificados XXH64) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atencion hibrida: 30 de sus 40 capas usan Gated DeltaNet (un mecanismo de estado recurrente lineal) y las 10 restantes usan atencion GQA completa con indexadores dispersos. La capa MoE emplea 256 expertos enrutados con activacion top-8 mas un experto compartido con compuerta, lo que da un ratio de activacion muy bajo respecto al total. Incorpora ademas Hyper-Connections de 4 flujos, una tabla PLE (n-grama) en la capa 1, una torre de vision de 27 capas para entrada image-text-to-text y un drafter MTP (multi-token prediction) nativo para decodificacion especulativa.

El checkpoint TFQ-2.50 no reentrena el modelo: aplica cuantizacion post-entrenamiento. La innovacion tecnica esta en el esquema TFQ: cuantizacion SwiGLU-Jacobian MCKP con relleno de agua para los pesos MoE a 2,50 bpw, PLE en FP8 E4M3 con la escala oficial de Qwen (0x3BA8), pesos densos, de atencion y de vocabulario en Q8_g64 affine, y routers, norms y proyecciones GDN in_proj_a/b mantenidos en BF16. El formato TFP6 v6 es zero-LUT pure-ALU con enteros con signo de 8 bits y flag A8 Hadamard. El autor reporta verificacion XXH64 de los 40 shards y metricas de divergencia KL frente al BF16 de referencia sobre vocabulario exacto de 248.320 tokens en FP64. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones, heredado del modelo base Qwen4.
- Generacion de codigo (el modelo esta etiquetado como coding).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text, torre de vision de 27 capas).
- Decodificacion especulativa mediante drafter MTP nativo, que acelera la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU consumer de 16 GB: al requerir 13,22 GB de VRAM de texto activo, el modelo cabe en tarjetas como RTX 4060 Ti 16 GB, RTX 4070 Ti Super o similares, permitiendo ejecutar localmente un modelo MoE multimodal sin recurrir a servidores.
- Inferencia en Apple Silicon de 36-48 GB: el autor declara compatibilidad con Macs de esa franja de memoria unificada, lo que habilita prototipado y desarrollo en portatiles de gama alta.
- Asistente de codigo en local: la etiqueta coding y el bajo coste de VRAM permiten integrar el modelo en editores o CLIs sin conexion, con la ventaja de privacidad del despliegue on-device.
- Procesamiento de documentos con imagen y texto: la torre de vision y el pipeline image-text-to-text permiten extraer y razonar sobre capturas, diagramas o formularios escaneados en un solo paso.
- Generacion acelerada con MTP: el drafter multi-token prediction nativo reduce la latencia por token en escenarios de chat interactivo, donde la velocidad percibida es critica.
- Experimentacion e investigacion en cuantizacion extrema: como checkpoint de referencia a 2,50 bpw, sirve para estudiar el compromiso entre compresion y calidad (KL reportada de 0,109758 en WT2 64x4K y 91,40% Top-1 en 40x4K de 5 dominios) frente a variantes de mayor precision de la misma lineup.
- Servicio de bajo coste con PLE en host: al poder residir la tabla PLE (20,48 GB) en RAM o NVMe sin ocupar VRAM discreta, es viable montar un endpoint con GPU modesta y memoria de sistema como apoyo.

## Benchmarks y rendimiento

Los datos publicados por el autor son metricas de divergencia KL frente al BF16 de referencia (vocabulario exacto de 248.320 tokens, FP64), no benchmarks de tareas estandar como MMLU o HumanEval.

| Metrica | TFQ 2.50 |
|---|---|
| WT2 64x4K KL (Top-1) | 0,109758 (87,36%) |
| WT2 16x2K KL (Top-1) | 0,130206 (86,54%) |
| 40x4K 5-dominios KL (Top-1) | 0,067948 (91,40%) |
| VRAM texto GPU | 13,22 GB |
| Texto + PLE | 33,70 GB |
| Repo completo (MTP + vision) | 35,98 GB |

Comparativa con checkpoints publicos EXLR8 segun el autor:

| Checkpoint | VRAM texto GPU | WT2 16x2K KL (Top-1) |
|---|---|---|
| EXLR8 bit250 (2,50 bpw) | 15,80 GB | 0,1522 (84,74%) |
| TFQ 2.50 | 13,22 GB | 0,130206 (86,54%) |

El autor afirma que TFQ 2.50 reduce la KL un 14,5% respecto a EXLR8 bit250 con 2,58 GB menos de VRAM. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,22 GB de pesos de texto activos en GPU (10,33 GB MoE + 2,89 GB densos/atencion/vocabulario); el PLE (20,48 GB) puede residir en RAM de host o NVMe.
- VRAM total con PLE en GPU: 33,70 GB; repo completo con MTP y vision: 35,98 GB.
- GPU recomendadas: cualquier GPU con 16 GB o mas de VRAM (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090, A100, H100). El autor indica compatibilidad con CUDA y Apple Silicon.
- Cabe en GPU consumer: si, en modelos de 16 GB o superiores; tambien en Macs de 36-48 GB de memoria unificada.
- Opciones de despliegue: el formato es TFQ TFP6 v6, propio de TensorFold; requiere el runtime TFQ (repositorio github.com/ashhart/TFQ). No se declara compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el drafter MTP nativo esta pensado para decodificacion especulativa y reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM texto GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TFQ 2.50 (este) | 24,49B (3B activos) | no disponible | 13,22 GB | Apache-2.0 | Hugging Face |
| TFQ 3.00 | mismo base | no disponible | 15,23 GB | Apache-2.0 | Hugging Face |
| TFQ 3.55 | mismo base | no disponible | 17,45 GB | Apache-2.0 | Hugging Face |
| TFQ 4.05 | mismo base | no disponible | 19,46 GB | Apache-2.0 | Hugging Face |
| TFQ 4.60 | mismo base | no disponible | 21,68 GB | Apache-2.0 | Hugging Face |
| EXLR8 bit250 | mismo base | no disponible | 15,80 GB | no disponible | publico |

La comparativa natural es dentro de la propia lineup TFQ y frente a los checkpoints EXLR8 del mismo modelo base. Frente a la variante TFQ 3.00, este checkpoint gana 2,01 GB de VRAM pero empeora la KL de 0,067833 a 0,109758 en WT2 64x4K. Frente a EXLR8 bit250, ofrece mejor KL y menor VRAM segun los datos del autor. No se dispone de comparacion con modelos de otros fabricantes del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva a 2,50 bpw: la divergencia KL frente al BF16 es la segunda peor de la lineup TFQ (0,109758 en WT2 64x4K, 87,36% Top-1), lo que implica degradacion de calidad perceptible frente a variantes de mayor precision.
- El formato TFQ TFP6 v6 es propietario y requiere el runtime de TensorFold; no es compatible de forma nativa con ecosistemas estandar como llama.cpp o vLLM, lo que limita la portabilidad.
- La tabla PLE (20,48 GB) debe residir en host o NVMe si no se dispone de VRAM suficiente; el rendimiento dependera del ancho de banda de esa memoria.
- Idiomas soportados no declarados: no se puede garantizar cobertura multilingue sin verificacion.
- Riesgo de alucinacion inherente a los modelos generativos; la cuantizacion puede amplificarlo en dominios de baja frecuencia.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y sus derivados pueden estar sujetos a terminos adicionales de Qwen; conviene revisar la licencia del modelo base.
- El checkpoint tiene muy baja adopcion (118 descargas, 1 like) y fue creado en diciembre de 2026; no hay validacion independiente de las metricas del autor.
- No se publican resultados de benchmarks de tareas estandar, solo metricas de divergencia KL, lo que dificulta la comparacion con otros modelos.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.50
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- TFQ 4.60: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.60
- TFQ 4.05: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.05
- TFQ 3.55: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.55
- TFQ 3.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.00
- TFQ 2.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.00
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ (runtime): https://github.com/ashhart/TFQ
- Sitio de Qwen: https://qwenlm.github.io/
- Licencia: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.50/blob/main/LICENSE
