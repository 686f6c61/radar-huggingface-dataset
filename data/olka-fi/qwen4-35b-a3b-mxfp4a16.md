# olka-fi/Qwen4-35B-A3B-MXFP4A16

## Resumen

Qwen4-35B-A3B-MXFP4A16 es una cuantizacion de solo pesos (weight-only) del modelo Qwen4-35B-A3B, publicada por el usuario olka-fi. El modelo base, desarrollado por Alibaba Qwen, es un transformer hibrido con arquitectura MoE (mixture of experts) que combina atencion completa y atencion lineal, e incluye una torre de vision, lo que lo convierte en un modelo multimodal de entrada imagen-texto. Esta version reduce el peso del repositorio de aproximadamente 114 GB en bf16 a unos 66 GB.

La innovacion principal de esta ficha es que solo se cuantizan los expertos enrutados del MoE: 40 capas x 256 expertos, unos 32.000 millones de parametros, pasan a FP4 (E2M1) con grupos de 32 y escalas compartidas E8M0. Todo lo demas (embeddings, atencion, expertos compartidos, routers, torre de vision, cabecera MTP y las tablas de n-gram PLE de unos 41 GB) permanece en bf16 bit a bit. El resultado es un modelo que conserva la fidelidad de las capas criticas mientras reduce el coste de los expertos.

Es relevante ahora porque permite desplegar un modelo MoE multimodal de gran tamano en hardware con memoria unificada como el NVIDIA DGX Spark (GB10), con decodificacion especulativa MTP y una tasa de decodificacion de hasta 59,4 tokens por segundo en un unico flujo. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion completa y atencion lineal (Mamba), torre de vision, hyper-connections y cabecera MTP |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | ~3 mil millones (35B-A3B segun el nombre del modelo base) |
| Longitud de contexto | 32.768 tokens en la configuracion de servicio recomendada (max-model-len 32768) |
| Tipos de cuantizacion | MXFP4A16: FP4 (E2M1) en pesos de expertos enrutados, grupos de 32, escalas E8M0 (uint8); activaciones y resto de pesos en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con formato compressed-tensors (`mxfp4-pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer hibrido que alterna capas de atencion completa con capas de atencion lineal de tipo Mamba, e incorpora un indice QSA (indexer) en la atencion, hyper-connections, convoluciones conv1d, una torre de vision para entrada de imagenes y una cabecera MTP (multi-token prediction) para decodificacion especulativa. La capa MoE contiene 40 capas con 256 expertos enrutados cada una, mas expertos compartidos y routers. El checkpoint base almacena los expertos como tensores 3D fusionados (`experts.gate_up_proj`, `experts.down_proj`); esta cuantizacion los reescribe por experto (`experts.{i}.gate_proj`, `up_proj`, `down_proj`).

El proceso de cuantizacion es data-free (sin conjunto de calibracion), con redondeo al vecino mas cercano, mediante `llmcompressor.model_free_ptq` (llm-compressor 0.15.0, compressed-tensors 0.20.1). Solo se cuantizan las proyecciones gate, up y down de los expertos enrutados; el resto se mantiene en bf16 segun la lista de ignorados del recipe. El error relativo medido en los pesos cuantizados es de aproximadamente 11,5% (similitud coseno 0,993), de forma consistente entre capas y proyecciones. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento configurable (thinking off en las evaluaciones reportadas).
- Entrada multimodal imagen-texto (pipeline image-text-to-text) mediante la torre de vision, que se mantiene en bf16.
- Razonamiento matematico: 95,5% en GSM8K sin modo thinking.
- Soporte de tool calling y function calling, con parser `qwen4` en vLLM.
- Soporte de agentes y razonamiento multi-paso a traves del parser de razonamiento `qwen4`.
- Decodificacion especulativa con cabecera MTP (hasta 3 tokens especulativos, con comparticion de indice entre iteraciones).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Atencion con contexto largo de hasta 32.768 tokens en la configuracion recomendada.

## Casos de uso

- Atencion al cliente automatizada: con 32.768 tokens de contexto y soporte multi-turno, el modelo puede mantener conversaciones largas con historial extenso y llamar a herramientas internas (consultas de pedidos, estado de cuenta) mediante tool calling.
- Generacion de codigo en produccion: el soporte de function calling y el parser `qwen4` permiten integrarlo en pipelines de CI/CD para revision de parches, generacion de tests o resumen de cambios.
- Analisis de documentos con imagenes: al aceptar entrada imagen-texto, sirve para extraer informacion de capturas, diagramas o formularios escaneados junto con texto.
- Razonamiento matematico asistido: su 95,5% en GSM8K sin thinking lo hace adecuado para tutoria o verificacion de calculos en flujos educativos.
- Despliegue en estaciones de trabajo con memoria unificada: con unos 22 GiB de pesos en GPU y el resto en memoria de host, encaja en un unico DGX Spark (GB10) para prototipado y servicios internos.
- Agentes multi-paso con herramientas: el parser de razonamiento y la decodificacion especulativa MTP permiten cadenas de razonamiento y llamadas a APIs con mayor throughput (hasta 372 tokens/s agregados con 16 peticiones concurrentes).
- Servicio de inferencia por API compatible con OpenAI: el contenedor `vllm/vllm-openai:qwen4` expone un endpoint compatible, lo que facilita sustituir backends existentes sin cambiar el cliente.

## Benchmarks y rendimiento

Evaluacion reportada por el autor sobre el conjunto de test completo de GSM8K (1.319 preguntas), sin thinking, decodificacion greedy, 0-shot y maximo de 1.024 tokens de salida, ejecutada en un DGX Spark con `vllm/vllm-openai:qwen4`.

| Benchmark | Este modelo |
|---|---|
| GSM8K (test, 1.319, sin thinking) | 95,5 (1.260/1.319) |

Throughput medido en un DGX Spark (GB10), peticiones con prompt de GSM8K y 512 tokens generados:

| Peticiones concurrentes | Decodificacion sin MTP (tok/s) | Total sin MTP (tok/s) | Decodificacion con MTP (tok/s) | Total con MTP (tok/s) | Aceleracion | Tokens aceptados medios por paso |
|---|---|---|---|---|---|---|
| 1 | 34,5 | 34 | 59,4 | 58 | 1,72x | 2,92 |
| 4 | 30,3 | 120 | 43,6 | 168 | 1,39x | 2,93 |
| 16 | 18,2 | 289 | 24,5 | 372 | 1,29x | 2,85 |

Tiempo hasta el primer token: 83, 188 y 405 ms sin MTP para 1, 4 y 16 peticiones concurrentes; 132, 204 y 444 ms con MTP.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 22 GiB de pesos en GPU en el esquema MXFP4A16 con kernels MarlinExperts; el resto de pesos bf16 y las tablas de n-gram PLE (~41 GB) residen en memoria de host en GB10.
- GPU recomendadas: NVIDIA DGX Spark (GB10) es el hardware validado por el autor. No se reportan pruebas en A100, H100 ni RTX 4090.
- Memoria para KV cache: con `--gpu-memory-utilization 0.90` hay 13,7 GiB de KV cache (341k tokens); con 0.80 y MTP activo solo quedan ~1,6 GiB (41k tokens) y las peticiones se encolan a 16 concurrentes.
- Cabe en GPU de consumo: no disponible; el modelo completo requiere ~66 GB de almacenamiento y el diseno asume memoria unificada o suficiente VRAM mas memoria de host.
- Opciones de despliegue: vLLM mediante la imagen `vllm/vllm-openai:qwen4` (arm64 y amd64), ya que Qwen4 aun no esta en una release estable de vLLM. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 59,4 tok/s por peticion con MTP a 1 concurrente y 372 tok/s agregados a 16 concurrentes; ver tabla de benchmarks.
- Nota de configuracion: con MTP activo, `--max-num-seqs` debe bajarse a 64 porque el valor por defecto de 256 supera el numero de bloques de estado de atencion lineal (Mamba) y el arranque falla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP4A16 (este) | 56,8B totales, ~3B activos | 32.768 en config recomendada | MXFP4A16 (solo expertos) | Apache 2.0 | Hugging Face, vLLM imagen qwen4 |
| Qwen4-35B-A3B (base) | 35B-A3B segun nombre; ~114 GB en bf16 | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa de rendimiento fiable.

## Limitaciones y advertencias

- La cuantizacion es data-free y de solo pesos: el error relativo en los expertos es de ~11,5% (coseno 0,993), lo que puede degradar tareas sensibles a la precision numerica en los expertos enrutados.
- El soporte de Qwen4 no esta en una release estable de vLLM; requiere la imagen especifica `vllm/vllm-openai:qwen4`, lo que limita opciones de despliegue y actualizacion.
- En GB10, las tablas PLE (~41 GB) consumen memoria de host y `--gpu-memory-utilization` las contabiliza, reduciendo el KV cache disponible si se configura mal.
- Con MTP activo, `--max-num-seqs` debe limitarse a 64; valores mayores impiden el arranque.
- El modelo base puede presentar sesgos y alucinaciones habituales en modelos de lenguaje; no se reportan evaluaciones de sesgo ni de robustez en la informacion disponible.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue uniforme.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el modelo cuantizado; conviene validar en el dominio de produccion antes de desplegar.
- No se han publicado resultados de benchmarks mas alla de GSM8K; no hay datos de MMLU, HumanEval ni evaluaciones multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olka-fi/Qwen4-35B-A3B-MXFP4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Model card original del base (incluida en el repo): ./README-base-model.md
- Licencia: ./LICENSE
