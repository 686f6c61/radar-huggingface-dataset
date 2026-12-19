# Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.6-27B-Tenstorrent-Tensix-BFP4 es una cuantizacion empaquetada del modelo Qwen/Qwen3.6-27B, publicada por Xylolabs, orientada especificamente a aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole con nucleos Tensix). El objetivo no es ofrecer un checkpoint generico de transformers, sino pesos ya dispuestos en el formato nativo que consumen las herramientas de Tenstorrent (tt-metal, TT-NN, tt-forge) mediante el runner `tensix-runner`.

El modelo base es multimodal de tipo image-text-to-text, con 27B de parametros segun la nomenclatura del checkpoint original. La cuantizacion emplea block floating point (BFP) con formatos `bfloat4_b` y `bfloat8_b` aplicados a las capas de atencion, DeltaNet y MLP, manteniendo el resto en `bf16`. El repositorio ofrece dos variantes empaquetadas: BFP4 (20,606 GB) y BFP8 (32,770 GB).

Su relevancia radica en que demuestra la viabilidad de ejecutar un modelo de 27B en NPUs de Tenstorrent con perdida de calidad medida (KL media de 0,03097 en BFP4 y 0,00081 en BFP8 sobre 16.240 posiciones), algo poco habitual en el ecosistema open source, donde la mayoria de cuantizaciones se dirigen a GPU NVIDIA o Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con DeltaNet (hibrido atencion/DeltaNet/MLP); detalles completos del base no disponibles |
| Parametros totales | 27B (segun nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8); resto en `bf16` |
| Idiomas soportados | no disponible (evaluacion KL incluye WikiText-2 en ingles y Wikipedia en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados para Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento (PTQ) del modelo Qwen3.6-27B. Segun la model card, las capas de atencion, DeltaNet y MLP se almacenan en `bfloat4_b` o `bfloat8_b` (block floating point con bloque compartido), mientras que el resto de tensores permanece en `bf16`. La arquitectura del base combina mecanismos de atencion con DeltaNet, un tipo de capa recurrente lineal que reduce el coste de contexto largo; no se detallan en la informacion disponible el numero de capas, dimensiones ni el regimen de entrenamiento del modelo original (tokens, composicion del dataset, RLHF/DPO).

La innovacion tecnica principal es el empaquetado especifico para Tensix: los pesos se reorganizan en el layout que esperan los kernels de Tenstorrent, de modo que `tensix-runner` puede ejecutarlos sin conversion en tiempo de carga. El proyecto incluye utilidades (`tensix-bfp-gptq`) para desempaquetar de vuelta a BF16, lo que permite auditar la cuantizacion o reutilizar los pesos en otro runtime. La fidelidad se mide con divergencia KL frente al modelo original: 0,03097 para BFP4 y 0,00081 para BFP8, calculada sobre 16.240 posiciones de WikiText-2 y Wikipedia en coreano, con y sin plantilla de chat. En generacion greedy de 32 tokens, la coincidencia con transformers es de 31/32 en configuracion de 1 chip BFP4 y TP2 BFP4, y 32/32 exacta en TP4 BFP4 y TP2/TP4 BFP8, con PCC por capa >= 0,999976.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen3.6-27B.
- Procesamiento multimodal image-text-to-text (pipeline declarado en Hugging Face; el runner soporta entrada de imagen con `--image` en versiones recientes).
- Inferencia en NPUs Tenstorrent Wormhole y Blackhole, con paralelismo tensorial (TP2, TP4).
- Decodificacion trazada (traced decode) con MTP desactivado en las mediciones publicadas.
- Compatibilidad con plantillas de chat (evaluacion KL incluye modo chat-templated).
- Capacidades de tool calling, agentes o thinking mode: no disponibles en la informacion proporcionada (dependen del modelo base, no documentadas aqui).

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue de un modelo de 27B en TT-QuietBox 2 (Blackhole) usando `tensix-runner`, aprovechando los pesos ya empaquetados para evitar conversion en el arranque.
- Servicio de chat multimodal en entornos con NPU: atender peticiones image-text-to-text con el runner y entrada `--image`, util en despliegues donde no hay GPU NVIDIA disponible.
- Evaluacion de cuantizacion BFP: comparar BFP4 frente a BFP8 en terminos de KL y throughput (21,10 vs 23,15 tg128 en TP2) para elegir el punto de equilibrio calidad/eficiencia.
- Investigacion en block floating point: usar los checkpoints empaquetados y el desempaquetado a BF16 como referencia reproducible para estudiar el impacto de BFP en capas de atencion y DeltaNet.
- Despliegue con paralelismo tensorial: escalar de 1 a 2 o 4 chips Blackhole para aumentar throughput (de 21,10 a 49,29 tg128 en BFP4) en cargas de generacion concurrente.
- Prototipado de pipelines multimodal en Python: cargar el modelo con la libreria transformers tras desempaquetar a BF16, para validar prompts y plantillas antes de pasar al runtime Tensix.
- Benchmarking energetico: medir J/token (3,561 en BFP4 1 chip frente a 6,829 en BFP8 TP4) para dimensionar costes operativos en despliegues de borde.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP):

| Variante | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 1.005,91 | 21,10 | 20,71 | 21,91 | 78,0 | 3,561 |
| bfp4-packed | 2 (TP2) | 1.166,74 | 31,32 | 30,68 | 33,15 | 143,0 | 4,314 |
| bfp4-packed | 4 (TP4) | 2.155,57 | 49,29 | 48,28 | 52,60 | 264,0 | 5,019 |
| bfp8-packed | 2 (TP2) | 1.351,39 | 23,15 | 22,85 | 24,02 | 146,9 | 6,116 |
| bfp8-packed | 4 (TP4) | 2.017,48 | 38,44 | 38,00 | 40,36 | 275,6 | 6,829 |

Calidad de cuantizacion (KL media sobre 16.240 posiciones):

| Variante | Tamano empaquetado (GB) | Mean KL |
|---|---:|---:|
| bfp4-packed | 20,606 | 0,03097 |
| bfp8-packed | 32,770 | 0,00081 |

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: no aplica directamente; el modelo se ejecuta en NPUs Tenstorrent. Los pesos empaquetados ocupan 20,606 GB (BFP4) y 32,770 GB (BFP8), repartidos entre los chips configurados.
- Hardware objetivo: Tenstorrent Wormhole y Blackhole; las mediciones publicadas usan Blackhole p300c en TT-QuietBox 2 con 1, 2 o 4 chips.
- No cabe en GPU consumer: el formato empaquetado es especifico de Tensix y requiere `tensix-runner`; para GPU habria que desempaquetar a BF16 (aproximadamente 54 GB en BF16 para 27B, no confirmado en la informacion disponible).
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga via `hf download`; desempaquetado con `tensix-bfp-gptq`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 21,10 tg128 en 1 chip BFP4 hasta 49,29 tg128 en TP4 BFP4; pp512 de 1.005,91 a 2.155,57 segun configuracion.
- Consumo: 78,0 W (1 chip BFP4) hasta 275,6 W (4 chips BFP8), con 3,561 a 6,829 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-Tenstorrent-Tensix-BFP4 (este) | 27B | no disponible | 21,10-49,29 tg128 en Blackhole; KL 0,03097 | Apache 2.0 | Hugging Face, 76 descargas |
| Qwen/Qwen3.6-27B (base) | 27B | no disponible | referencia de calidad; no ejecuta en Tensix sin empaquetar | Apache 2.0 | Hugging Face |
| Variante BFP8 del mismo repo | 27B | no disponible | 23,15-38,44 tg128; KL 0,00081 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la misma categoria (cuantizaciones para NPU Tenstorrent) en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad no despreciable en BFP4: KL media de 0,03097 frente a 0,00081 en BFP8; para tareas sensibles a la precision conviene BFP8 o el modelo base.
- Dependencia fuerte del ecosistema Tenstorrent: los pesos empaquetados solo son consumibles por `tensix-runner` y kernels Tensix; fuera de ese stack hay que desempaquetar a BF16.
- Proyecto comunitario independiente: no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- Recuento de parametros sin verificar: el tamano de 27B proviene de la nomenclatura del checkpoint, no de un recuento confirmado.
- Idiomas y contexto no documentados en esta ficha; la evaluacion KL solo cubre ingles y coreano.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Las mediciones de rendimiento corresponden a configuraciones concretas (batch 1, MTP off, versiones fijadas de runner y kernels) y pueden variar con otras versiones.
- Descargas y likes muy bajos (76 descargas, 0 likes): adopcion limitada y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de empaquetado/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: ./BENCHMARKS.md (en el repositorio de Hugging Face)
