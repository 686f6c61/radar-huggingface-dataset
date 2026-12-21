# Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8

## Resumen

Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8 es una cuantización en bloque de punto flotante (block floating point, BFP) del modelo mistralai/Mistral-7B-Instruct-v0.3, publicada por Xylolabs para su ejecución en aceleradores NPU de Tenstorrent (familias Wormhole y Blackhole) mediante el stack tt-metal/ttnn y el runtime tensix-runner. No es un modelo nuevo: es un empaquetado de pesos optimizado para hardware Tensix, con formatos bfloat8_b y bfloat4_b en las capas de atención y MLP, manteniendo bf16 en el resto.

El paquete bfp8-packed ocupa 7,956 GB empaquetado y presenta una divergencia media de KL de 0,00070 frente al modelo original, medida sobre 16.288 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano, con y sin plantilla de chat). El paquete bfp4-packed ocupa 4,466 GB con KL media de 0,03221. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia radica en que permite desplegar un modelo de 7B de instrucciones sobre NPUs Tenstorrent con un consumo energético medido de entre 0,995 y 2,165 J/token según configuración, con soporte de paralelismo tensorial de 1, 2 y 4 chips. El repositorio tiene 49 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral-7B-Instruct-v0.3), con pesos empaquetados en block floating point para Tensix |
| Parametros totales | No disponible en la informacion proporcionada (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atencion y MLP, bf16 en el resto) y BFP4 (bfloat4_b en atencion y MLP, bf16 en el resto) |
| Idiomas soportados | No disponibles (la evaluacion de KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas bfp8-packed/ y bfp4-packed/; desempaquetables a BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-Instruct-v0.3, un transformer decoder-only de la familia Mistral con atención de ventana deslizante y ajuste por instrucciones. Esta ficha no aporta datos sobre el entrenamiento original (tokens, composición del dataset, RLHF/DPO); esa información corresponde a la model card del modelo base.

La contribución de esta publicación es la cuantización en bloque de punto flotante (block floating point, BFP) con formatos bfloat8_b y bfloat4_b aplicada a las capas de atención y MLP, manteniendo bf16 en el resto de los tensores. Los pesos se empaquetan para el formato nativo de los núcleos Tensix y se ejecutan con tensix-runner y tensix-kernels sobre TT-NN 0.83.0. El proceso de cuantización se realiza con tensix-bfp-gptq, que también permite desempaquetar a BF16. La evaluación de fidelidad se hace con KL media sobre 16.288 posiciones en inglés y coreano, con y sin plantilla de chat.

## Capacidades

- Generación de texto e instrucciones, heredadas del modelo base Mistral-7B-Instruct-v0.3.
- Ejecución en NPUs Tenstorrent Wormhole y Blackhole mediante tensix-runner.
- Paralelismo tensorial (TP) de 1, 2 y 4 chips, con rendimiento medido en cada configuración.
- Dos niveles de precisión seleccionables: BFP8 (mayor fidelidad, KL 0,00070) y BFP4 (menor huella, KL 0,03221).
- Decodificación trazada (plain traced decode) con MTP desactivado en las mediciones publicadas.
- Coincidencia codiciosa (greedy-32) con transformers: 31+1/32 en 1 chip BFP4 y 32/32 en 2 chips BFP4 y en 1, 2 y 4 chips BFP8.
- Capacidades específicas del modelo base (tool calling, agentes, multilingüismo) no están documentadas en esta publicación; deben consultarse en la model card de mistralai/Mistral-7B-Instruct-v0.3.

## Casos de uso

- Despliegue en NPUs Tenstorrent Blackhole (TT-QuietBox 2): el paquete bfp8-packed permite servir Mistral-7B-Instruct-v0.3 en 1, 2 o 4 chips con un throughput de generación de 43,47 a 107,32 tokens/s y un consumo de 1,605 a 2,165 J/token, adecuado para entornos con restricciones energéticas.
- Inferencia de bajo consumo con BFP4: el paquete bfp4-packed reduce la huella a 4,466 GB y alcanza 72,07 tokens/s en 1 chip con 0,995 J/token, útil para despliegues embebidos o de borde sobre Blackhole p300c con límite de placa de 180 W.
- Escalado horizontal con TP2 y TP4: en 2 chips BFP4 se alcanzan 125,54 tokens/s de generación y 5.706,69 tokens/s de prefill (pp512), lo que permite atender cargas de chat interactivo con latencia baja.
- Evaluación de fidelidad de cuantización: la métrica de KL media sobre inglés y coreano permite a investigadores comparar el impacto de BFP8 frente a BFP4 antes de adoptar una configuración en producción.
- Prototipado de pipelines de generación de texto en hardware no GPU: tensix-runner expone una interfaz de línea de comandos (`tensix-runner run ... --kernels ...`) que facilita integrar el modelo en scripts de prueba y validación.
- Conversión y reempaquetado: tensix-bfp-gptq permite desempaquetar a BF16 (`python -m tensix_bfp.packed unpack ...`), lo que sirve para inspeccionar pesos, comparar con el modelo original o reempaquetar con otras configuraciones.
- Benchmarking de infraestructura: las tablas de pp512, tg128, d4096, Steady, W y J/tok por número de chips permiten dimensionar clústeres Tenstorrent para cargas de inferencia concretas.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2), placa p300c con límite de 180 W, batch 1, decodificación trazada sin MTP:

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 2.276,13 | 72,07 | 69,33 | 82,47 | 82,0 | 0,995 |
| bfp4-packed | 2 | 5.706,69 | 125,54 | 108,36 | 133,62 | 149,3 | 1,118 |
| bfp4-packed | 4 | 8.029,99 | 124,11 | 119,51 | 126,84 | 208,0 | 1,640 |
| bfp8-packed | 1 | 2.160,43 | 43,47 | 38,73 | 53,81 | 86,3 | 1,605 |
| bfp8-packed | 2 | 5.006,02 | 90,87 | 81,31 | 94,42 | 149,6 | 1,584 |
| bfp8-packed | 4 | 7.260,29 | 107,32 | 96,91 | 113,42 | 245,5 | 2,165 |

Fidelidad frente al modelo base (KL media sobre 16.288 posiciones en inglés y coreano):

| Carpeta | Formato | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| bfp4-packed | Atención y MLP bfloat4_b; resto bf16 | 4,466 | 0,03221 |
| bfp8-packed | Atención y MLP bfloat8_b; resto bf16 | 7,956 | 0,00070 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole; las mediciones publicadas corresponden a Blackhole p300c (TT-QuietBox 2) con límite de placa de 180 W.
- Huella de pesos empaquetados: 7,956 GB en bfp8-packed y 4,466 GB en bfp4-packed; el repositorio completo ocupa 11,9 GB.
- Configuraciones validadas: 1, 2 y 4 chips con paralelismo tensorial (TP1, TP2, TP4).
- Consumo medido: 82,0 a 245,5 W según carpeta y número de chips; eficiencia de 0,995 a 2,165 J/token.
- No se proporcionan requisitos de VRAM para GPU convencional ni soporte documentado en CUDA; el formato es específico de Tensix.
- Opciones de despliegue: tensix-runner (runtime) con tensix-kernels sobre TT-NN 0.83.0; descarga vía `hf download` y ejecución con `tensix-runner run`; desempaquetado a BF16 con tensix-bfp-gptq.
- Throughput de generación (tg128): 43,47 a 125,54 tokens/s; prefill (pp512): 2.160,43 a 8.029,99 tokens/s.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8 | No disponible (base 7B) | No disponible | safetensors BFP empaquetado para Tensix | Apache 2.0 | Hugging Face, 49 descargas |
| mistralai/Mistral-7B-Instruct-v0.3 | 7B | No disponible en esta ficha | safetensors BF16 | Apache 2.0 | Hugging Face (modelo base) |
| Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix (BFP4) | No disponible (base 7B) | No disponible | safetensors BFP4 empaquetado para Tensix | Apache 2.0 | Incluido en el mismo repositorio (bfp4-packed/) |

No se dispone de datos de benchmarks comparativos con otras cuantizaciones (GPTQ, AWQ, GGUF) en la información proporcionada.

## Limitaciones y advertencias

- El formato de pesos es específico de Tenstorrent Tensix; no es directamente cargable en GPUs convencionales ni en runtimes estándar como vLLM o llama.cpp.
- La cuantización BFP4 introduce una divergencia mayor que BFP8 (KL media 0,03221 frente a 0,00070); en tareas sensibles a la fidelidad conviene usar BFP8.
- La coincidencia greedy-32 con transformers es de 31+1/32 en 1 chip BFP4, es decir, no es exacta en esa configuración.
- Las mediciones se realizaron con decodificación trazada y MTP desactivado; el rendimiento con MTP u otras rutas de ejecución no está documentado.
- La evaluación de fidelidad cubre solo inglés y coreano; no hay datos para español ni para otros idiomas.
- No se documentan sesgos, tasas de alucinación ni limitaciones de contexto específicas de esta publicación; deben consultarse en la model card del modelo base.
- Es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en el fichero NOTICE, según indica la model card.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Cuantización y empaquetado tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Núcleos tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: ./BENCHMARKS.md (referenciado en la model card)
