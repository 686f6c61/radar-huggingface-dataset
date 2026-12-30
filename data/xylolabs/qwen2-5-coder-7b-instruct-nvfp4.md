# Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4 es una cuantizacion NVFP4 (W4A16) del modelo Qwen2.5-Coder-7B-Instruct de Alibaba Qwen, publicada por Xylolabs. Se distribuye como pesos cuantizados en formato de 4 bits para pesos con activaciones en 16 bits, generados con ModelOpt, y conserva `embed_tokens`, `lm_head` y las capas de normalizacion en BF16. El repositorio ocupa 5,9 GB en dos shards.

Su relevancia practica reside en que reduce el modelo base de 7B a menos de 6 GB de pesos manteniendo una fidelidad alta respecto a BF16: la divergencia KL media sobre ventanas de 512 tokens es 0,01346 y la coincidencia top-1 es del 94,58%. Esto permite desplegar el modelo en vLLM con una GPU de 12 GB para un contexto de 32K, lo que facilita su uso en entornos de codigo asistido y agentes en hardware de gama media.

La ficha se centra en la cuantizacion concreta publicada por Xylolabs; los detalles del modelo base (arquitectura, entrenamiento, capacidades de lenguaje y codigo) proceden del Qwen/Qwen2.5-Coder-7B-Instruct original al que esta cuantizacion referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-Coder), cuantizacion NVFP4 W4A16 con ModelOpt |
| Parametros totales | No disponible (el recuento no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM) |
| Tipos de cuantizacion | NVFP4 (W4A16), etiquetado como 8-bit en los tags; pesos en 4 bits con capas de embedding, lm_head y layer norms en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2 shards, 5,851 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-Coder-7B-Instruct, un transformer denso de la familia Qwen2.5 orientado a generacion de codigo y conversacion. Esta publicacion no reentrena el modelo: aplica cuantizacion NVFP4 (W4A16) con ModelOpt sobre la revision `c03e6d358207e414f1eca0bb1891e29f1db0e242` del modelo base, manteniendo `embed_tokens`, `lm_head` y las capas de normalizacion en BF16 para limitar la perdida de precision.

Los datos de entrenamiento del modelo base (tokens, composicion del dataset, uso de RLHF/DPO o preferencias) no se detallan en la informacion disponible. La metodologia de cuantizacion se documenta mediante mediciones de fidelidad: divergencia KL y coincidencia top-1 frente a BF16 sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas held-out de 512 tokens, usando las escalas de pesos que aplica vLLM. El 2026-12-22 se reemplazaron ambos shards para que las capas que vLLM fusiona compartan una escala, por lo que las descargas anteriores deben renovarse.

## Capacidades

- Generacion de codigo en multiples lenguajes, segun el modelo base Qwen2.5-Coder.
- Generacion de texto conversacional y formato instruct.
- Razonamiento de codigo, explicacion y depuracion heredados del modelo base.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para esta cuantizacion.
- Soporte de agentes y razonamiento multi-paso: la model card propone su uso con agentes de codigo mediante instrucciones de despliegue en vLLM, aunque sin confirmar capacidades agenticas especificas.
- Capacidades multilingues: no disponibles.
- Capacidad especial: cuantizacion NVFP4 compatible con vLLM (`--quantization modelopt_fp4`).

## Casos de uso

- Asistencia de codigo en un IDE o servidor local: el modelo responde en formato instruct y cabe en GPU de 12 GB, adecuado para autocompletado y generacion de funciones en entornos con recursos limitados.
- Despliegue en servidores con una sola GPU consumer o profesional pequena: con 5,9 GB de pesos y 1,9 GB de cache para 32K, puede servirse en vLLM con `--gpu-memory-utilization 0.8` en hardware de 12 GB.
- Explicacion y depuracion de codigo en pipelines de revision: el modelo base esta entrenado para tareas de codigo y razonamiento, y la cuantizacion mantiene 94,58% de coincidencia top-1 con BF16.
- Chat tecnico con contexto largo: los 32K tokens permiten conversaciones sobre repositorios o fragmentos extensos de codigo.
- Prototipado rapido con agentes de codigo: la model card incluye un prompt de arranque para que un agente de codigo configure el despliegue en vLLM.
- Experimentacion en investigacion de cuantizacion: la publicacion incluye metricas de KL y perplejidad frente a BF16 y un CSV de precision frente a tamano de archivo, util para evaluar perdidas de cuantizacion.
- Uso en DGX Spark o entornos con memoria compartida CPU-GPU: la model card documenta una ejecucion validada en una NVIDIA DGX Spark con vLLM 0.35.0rc1.dev1031.

## Benchmarks y rendimiento

La model card no incluye benchmarks clasicos (MMLU, HumanEval, GSM8K) del modelo base. Si incluye mediciones de fidelidad de la cuantizacion frente a BF16.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 5,85 GB | 0,01458 | 0,013635 | 0,01217 | 0,01346 | 94,58% |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad Held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 15,2 | 16,6 |
| BF16, NVIDIA DGX Spark | - | 15,0 | 16,6 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada: 5,9 GB de pesos mas 1,9 GB de cache para un contexto de 32K; con los buffers de vLLM se recomienda planificar una GPU de 12 GB.
- GPU recomendadas: NVIDIA DGX Spark (validado por el autor con vLLM 0.35.0rc1.dev1031); el formato NVFP4 requiere soporte de hardware NVFP4, no disponible en GPUs consumer estandar de generaciones anteriores.
- Cabe en GPU consumer: no confirmado; la cuantizacion NVFP4 depende de GPU NVIDIA con soporte nativo de FP4, por lo que RTX 4090 u otras GPU Ampere/Ada sin FP4 no estan validadas.
- Opciones de despliegue: vLLM (`vllm serve ... --quantization modelopt_fp4 --max-model-len 32768`). No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4 | No disponible (base 7B) | 32K configurado | Mean KL 0,01346 y top-1 94,58% frente a BF16 | Apache-2.0 | Hugging Face, 773 descargas |
| Qwen/Qwen2.5-Coder-7B-Instruct (BF16) | 7B | 32K segun el base | Referencia BF16, perplejidad 15,0 WikiText-2 | Apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | No disponible | 32K | No disponible | Apache-2.0 | No disponible |

La model card menciona "Other quants and raw numbers" en BENCHMARKS.md y un accuracy-by-size.csv, pero no aporta datos comparativos de esos otros quants en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente al modelo base de codigo y lenguaje; no se documentan tasas.
- Limitaciones de contexto o idioma: contexto configurado a 32K en el ejemplo; los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache-2.0, con LICENSE y NOTICE en el repositorio; uso comercial permitido bajo los terminos de la licencia.
- Caveat de revision: el 2026-12-22 se reemplazaron ambos shards de pesos; las copias anteriores deben descargarse de nuevo para que las capas fusionadas por vLLM compartan escala.
- Hardware: la cuantizacion NVFP4 requiere soporte de GPU para FP4 y vLLM con `--quantization modelopt_fp4`; no se garantiza compatibilidad con backends como llama.cpp u Ollama.
- El recuento de parametros no esta verificado y no debe inferirse del tamano de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Guia de despliegue en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-coder-7b-instruct-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- LICENSE: https://huggingface.co/Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4/blob/main/LICENSE
- Repositorio de Xylolabs citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
