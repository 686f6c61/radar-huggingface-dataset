# Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4 es una cuantizacion de Qwen/Qwen3.5-27B empaquetada especificamente para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). La distribuye Xylolabs, que publica los pesos en formato de tiles Tensix empaquetados dentro del directorio `bfp4-packed/`, con capas DeltaNet, attention y MLP en `bfloat4_b` y el resto en `bf16`/`float32`. El pipeline declarado es image-text-to-text, por lo que el modelo base conserva capacidad multimodal.

El modelo base Qwen3.5-27B es un transformer de 27.000 millones de parametros con arquitectura hibrida que incluye DeltaNet (mecanismo de attention linear), y esta cuantizacion busca hacerlo ejecutable en NPUs de Tenstorrent con un coste de memoria reducido: el repositorio ocupa 20,6 GB empaquetados. La relevancia actual esta en que permite desplegar un modelo de 27B en hardware no-GPU con un KL medio de 0,0254 frente a BF16, y con throughput medido de hasta 51,32 tok/s en decode con 4 chips Blackhole.

Esta ficha describe la cuantizacion de Xylolabs, no el modelo original de Qwen. Los datos de arquitectura, entrenamiento, capacidades y benchmarks del modelo base no estan incluidos en la informacion disponible y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con DeltaNet (attention linear) segun la model card; detalles completos no disponibles |
| Parametros totales | 27B (segun el nombre del modelo base Qwen/Qwen3.5-27B); recuento sin verificar |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`, block floating point) en DeltaNet, attention y MLP; `bf16`/`float32` en el resto |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`); desempaquetables a BF16 |

## Arquitectura y entrenamiento

La model card indica que el modelo base es Qwen/Qwen3.5-27B y que esta version cuantiza las capas DeltaNet, attention y MLP a `bfloat4_b` (block floating point de 4 bits), dejando el resto en `bf16`/`float32`. Los pesos se empaquetan como tiles Tensix para ejecutarse sobre Wormhole y Blackhole mediante `tt-metal`/`ttnn` y el runner `tensix-runner`. El proceso de cuantizacion es de tipo GPTQ con calibracion, segun el nombre del repositorio `tensix-bfp-gptq`, pero el numero de tokens de calibracion, la composicion del dataset y los hiperparametros no estan disponibles.

No se proporcionan datos sobre el entrenamiento del modelo base: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se detallan innovaciones tecnicas del base mas alla de la mencion a DeltaNet. La innovacion destacable de esta publicacion es el formato de empaquetado BFP4 para Tensix, que reduce el peso empaquetado a 20,616 GB con un KL medio de 0,0254 respecto a BF16.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text).
- Procesamiento de imagenes y texto combinados: la model card menciona ejecuciones con `--image` en Blackhole con `tensix-runner` v0.2.0 o superior.
- Capacidades de razonamiento, codigo y matematicas: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo en y ko declarados.
- Modo thinking: no disponible.
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner` y `tensix-kernels`.

## Casos de uso

- Despliegue en NPUs Tenstorrent: ejecutar un modelo de 27B en Wormhole o Blackhole sin GPU, usando `tensix-runner` con los tiles empaquetados de `bfp4-packed/`. Es el caso de uso principal y el unico documentado por el autor.
- Inferencia multimodal en edge: el pipeline image-text-to-text permite procesar imagenes y texto con `--image` en Blackhole con `tensix-runner` v0.2.0 o superior, util en entornos con restricciones de potencia (180 W por placa p300c).
- Servicio de chat de baja latencia en cluster pequeno: con 4 chips Blackhole en TP4 se obtienen 51,32 tok/s en decode tg128 y 2.158 tok/s en prefill pp512, adecuado para cargas interactivas en un nodo.
- Evaluacion de cuantizacion BFP4: el KL medio de 0,0254 frente a BF16 y la coincidencia greedy-32 (32/32) permiten usar esta version como referencia para estudiar el impacto de BFP4 en modelos hibridos con DeltaNet.
- Investigacion en eficiencia energetica: los datos de 3,784 J/tok con 1 chip y 4,563 J/tok con 4 chips sirven para comparar coste energetico frente a GPU en inferencia de modelos de 27B.
- Prototipado de modelos multimodales en hardware no convencional: el repositorio `tensix-runner` y el Model Zoo de Xylolabs permiten integrar el modelo en pipelines de investigacion sobre NPUs Tensix.
- Desempaquetado a BF16 para reutilizacion: con `tensix_bfp.packed unpack` se obtienen pesos BF16 que pueden servir para validar resultados o para reempaquetar con otra calibracion.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W por placa, batch 1, decode trazado sin MTP):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 1.010,02 | 21,28 | 20,72 | 21,90 | 82,9 | 3,784 |
| 2 | 1.472,38 | 30,60 | 30,05 | 33,08 | 142,2 | 4,299 |
| 4 | 2.158,00 | 51,32 | 50,77 | 51,38 | 234,4 | 4,563 |

Calidad de cuantizacion:

| Formato | Tamano empaquetado (GB) | KL medio frente a BF16 |
|---|---:|---:|
| BFP4 (`bfp4-packed/`) | 20,616 | 0,0254 |

La model card indica que las ejecuciones greedy-32 con 1 y 2 chips coinciden con `transformers` (32/32, PCC por capa >= 0,999988). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole. No se menciona soporte para GPU.
- Memoria: el repositorio empaquetado ocupa 20,6 GB; el peso en memoria durante la inferencia no esta disponible.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole (TT-QuietBox 2) con p300c limitada a 180 W por placa.
- No cabe en GPU de consumo por diseno: los pesos estan empaquetados como tiles Tensix y requieren `tensix-runner`, no `llama.cpp`, vLLM ni Ollama.
- Despliegue: `tensix-runner` (v0.2.0 o superior para imagen) con `tensix-kernels`, sobre TT-NN 0.83.0. El desempaquetado a BF16 se hace con `tensix-bfp-gptq`.
- Throughput medido: 21,28 tok/s en decode con 1 chip, 30,60 tok/s con 2 chips y 51,32 tok/s con 4 chips (tg128); prefill pp512 de 1.010,02 a 2.158,00 tok/s segun numero de chips.
- Eficiencia energetica: 3,784 J/tok con 1 chip, 4,299 J/tok con 2 chips y 4,563 J/tok con 4 chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4 | 27B (sin verificar) | no disponible | apache-2.0 | Tenstorrent Wormhole/Blackhole | Hugging Face, 34 descargas |
| Qwen/Qwen3.5-27B (base) | 27B | no disponible | apache-2.0 | GPU (formato original) | Hugging Face |
| Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix (BF16) | 27B | no disponible | apache-2.0 | Tenstorrent Wormhole/Blackhole | Hugging Face (mencionado en la model card) |

No se dispone de datos de contexto ni de benchmarks de tareas para comparar el rendimiento frente al modelo base o frente a otras cuantizaciones. Las alternativas de la misma categoria (cuantizaciones de Qwen3.5-27B para otras plataformas) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una perdida media de KL de 0,0254 frente a BF16; no se han publicado evaluaciones de tareas que cuantifiquen el impacto en calidad.
- Los pesos estan empaquetados como tiles Tensix y solo son ejecutables con `tensix-runner` y `tensix-kernels` sobre TT-NN 0.83.0; no son compatibles con vLLM, llama.cpp, Ollama ni TGI.
- El soporte de imagen requiere `tensix-runner` v0.2.0 o superior.
- Los datos de rendimiento corresponden a configuraciones concretas (Blackhole p300c, batch 1, decode trazado sin MTP, fechas de fuente especificas); no deben extrapolarse a otras condiciones.
- Idiomas declarados: solo en y ko. El comportamiento en castellano no esta documentado.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- Licencia Apache 2.0, compatible con uso comercial, pero deben conservarse los avisos de `LICENSE` y `NOTICE` y citar Qwen3.5.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto del modelo base.
- El repositorio tiene 34 descargas y 0 likes, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.5-27b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion/empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
