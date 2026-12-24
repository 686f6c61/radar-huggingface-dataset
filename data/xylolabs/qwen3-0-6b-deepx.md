# Xylolabs/Qwen3-0.6B-DEEPX

## Resumen

Qwen3-0.6B-DEEPX es un paquete de pesos en formato DXNN v9 (INT8) del modelo Qwen/Qwen3-0.6B, publicado por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime abierto dx-open-runtime. No es un modelo entrenado desde cero, sino una cuantizacion orientada a hardware de borde que incluye 243 grafos de decodificacion y prefill ejecutados en la NPU, mientras el host se encarga de embeddings, normalizaciones, RoPE, atencion y muestreo.

El objetivo es desplegar un LLM de 0.6B parametros en un acelerador de bajo consumo (DX-M1 en formato M.2, PCIe 3.0 x4) con unas necesidades de memoria NPU de 0.57 GiB y una velocidad de decodificacion declarada de 42,28 tok/s. Es relevante para desarrolladores que integran inferencia local en dispositivos empotrados y quieren un modelo pequeno de la familia Qwen3 con cuantizacion INT8 especifica para NPU.

La licencia es Apache 2.0, igual que el modelo base, y el repositorio ocupa 1,4 GB. La disponibilidad publica es muy reciente (creado en diciembre de 2026) y sin descargas ni likes registrados en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-0.6B); pesos empaquetados en DXNN v9 con 243 grafos de prefill/decodificacion para NPU |
| Parametros totales | No disponible en la informacion proporcionada (modelo base Qwen3-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma oficial; el ejemplo de uso emplea `--ctx 512` |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | DXNN v9 (paquete DXRT con graficos para DX-M1); no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-0.6B, un transformer decoder-only pequeno. Sobre ese modelo base, Xylolabs ha realizado una cuantizacion INT8 y ha empaquetado 243 grafos de ejecucion (prefill y decode) para la NPU DX-M1. El reparto de trabajo es hibrido: la NPU ejecuta las capas intensivas en computo, mientras que el host ejecuta embeddings, normas, RoPE, mecanismo de atencion y muestreo.

No se proporcionan detalles sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la informacion disponible. La innovacion destacable de este paquete es la especializacion para una NPU concreta y la inclusion de grafos de prompt con S = 16 que comparten pesos con los de decodificacion, reduciendo la huella de memoria en la NPU a 0,57 GiB (0,97 GiB de ficheros de grafo en disco).

## Capacidades

- Generacion de texto autoregresiva en un transformer decoder-only.
- Ejecucion en NPU DEEPX DX-M1 mediante dx-open-runtime y la libreria dxrt.
- Soporte de prefill acelerado con grafos especificos (S = 16) y de decodificacion en la NPU.
- Integracion con la plantilla de chat del modelo base para respuestas conversacionales (segun el README).
- Cuantizacion INT8 con perdida medida frente a FP32 (KL y top-1 en los benchmarks publicados).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Inferencia local en dispositivos empotrados: desplegar un LLM pequeno en un modulo M.2 con NPU DX-M1, usando dx_open_llm y un contexto de 512 tokens, lo que permite asistentes embebidos con baja huella (0,57 GiB en NPU).
- Asistentes conversacionales offline: aplicar la plantilla de chat de Qwen3 y ejecutar generacion greedy o con muestreo sobre un prompt de 128 tokens, con un TTFT medido de 300,6 ms.
- Generacion de texto en tiempo real para interfaces de voz o agentes de borde: la decodificacion declarada de 42,28 tok/s permite respuestas interactivas sin depender de la nube.
- Clasificacion o etiquetado de texto en produccion: usar el modelo INT8 para tareas cortas (resumen, extraccion, categorizacion) con puntuaciones de fidelidad frente a FP32 (top-1 93,32% en WikiText-2).
- Prototipado y evaluacion de hardware de IA de bajo consumo: validar el rendimiento real de DX-M1 con los datos de cross-NPU publicados en el repositorio npu-benchmarks.
- Investigacion sobre cuantizacion para NPUs: comparar la perdida KL (0,01499 en WikiText-2 y 0,03602 en chat) del paquete INT8 frente a BF16/FP32.
- Generacion de codigo o texto tecnico en pipelines automatizados: ejecutar el runtime desde linea de comandos con salida a `out`, apto para procesos batch en entornos sin GPU dedicada.

## Benchmarks y rendimiento

Metricas publicadas por el autor para DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X, `dxm1-open 3.2.2`, con prompt de 128 tokens y 128 tokens greedy (media de 6 ejecuciones, firmware 2.8.1, `dx-open-runtime` v0.5.0):

| Metrica | Valor |
|---|---:|
| Memoria NPU | 0,57 GiB (grafos de prompt S = 16 compartiendo pesos de decodificacion) |
| Ficheros de grafo | 0,97 GiB |
| Prefill TTFT (128 tok) | 300,6 ms |
| Velocidad de decodificacion | 42,28 tok/s (23,65 ms TPOT) |
| WikiText-2 KL / top-1 vs FP32 (4.088 filas) | 0,01499 / 93,32% |
| Chat KL / top-1 (312 filas) | 0,03602 / 92,95% |
| Comprobacion de respuestas greedy | 22/33 (BF16: 21/33) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia: requiere una NPU DEEPX DX-M1 (formato M.2 en los benchmarks) con 0,57 GiB de memoria NPU y 0,97 GiB de grafos en disco; el repositorio ocupa 1,4 GB.
- Host: el ejemplo de benchmarks emplea un Ryzen 5 9600X con 6 hilos (`--threads 6`); el host ejecuta embeddings, normas, RoPE, atencion y muestreo.
- GPU consumer: no procede; el paquete DXNN esta orientado a la NPU, no a CUDA ni a otras GPU.
- Despliegue: `dx_open_llm` de dx-open-runtime (v0.5.0 recomendada en los benchmarks, v0.1.2 o posterior como minimo), compilado en Rust con `cargo build --release`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput declarados: TTFT de 300,6 ms con prompt de 128 tokens y 42,28 tok/s de decodificacion (23,65 ms por token).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad / notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-DEEPX | No disponible (base Qwen3-0.6B) | No disponible (ejemplo con 512) | INT8 / DXNN v9 para DX-M1 | Apache 2.0 | HF con 0 descargas al redactar; requiere NPU DX-M1 |
| Qwen3-0.6B (base) | No disponible en la informacion | No disponible en la informacion | FP16/BF16 y otras (safetensors) | Apache 2.0 | Disponible en Hugging Face; ejecutable en GPU/CPU con runtimes estandar |
| Otras cuantizaciones de Qwen3-0.6B (INT8/GGUF) | No disponible | No disponible | INT8, GGUF, etc. | Heredada de Qwen3-0.6B | No se proporcionan datos comparativos en la informacion |

No se dispone de datos verificados de otros modelos comparables en la informacion proporcionada; las filas distintas del modelo base se muestran como referencia generica sin cifras confirmadas.

## Limitaciones y advertencias

- Dependencia estricta de hardware: el paquete DXNN solo se ejecuta en NPU DEEPX DX-M1 con el runtime dx_open_runtime; no es portable a GPU o CPU sin reconvertir el modelo.
- Perdida de calidad por cuantizacion: la KL frente a FP32 es 0,01499 en WikiText-2 y 0,03602 en chat, con top-1 de 93,32% y 92,95% respectivamente; no es equivalente a FP32.
- Licencia Apache 2.0 en principio permisiva para uso comercial, pero el aviso de marcas indica que es un proyecto comunitario no afiliado ni patrocinado por DEEPX Co., Ltd.; conviene revisar el fichero NOTICE y la licencia del modelo base.
- Número reducido de respuestas greedy verificadas (22/33), superior a BF16 (21/33), pero con muestra pequena.
- Al ser un modelo de 0.6B, cabe esperar riesgo de alucinacion y limitaciones en tareas complejas, aunque no se documentan evaluaciones especificas en la informacion disponible.
- No se especifican idiomas soportados ni sesgos conocidos; no se puede asumir un rendimiento multilingue sin validacion.
- Requiere `tokenizers<1` en Python para el ejemplo de tokenizacion y un contexto configurado manualmente (`--ctx 512` en el ejemplo); la longitud maxima efectiva no esta documentada.
- Modelo recien publicado (0 descargas en el momento de la ficha), por lo que la madurez y el soporte comunitario son incipientes.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Revision del modelo base citada: https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks del paquete: BENCHMARKS.md (en el repositorio de Hugging Face)
- Datos cross-NPU: https://github.com/XylolabsInc/npu-benchmarks
- Proyecto relacionado (assets/marca): https://github.com/XylolabsInc/tensix-bfp-gptq
