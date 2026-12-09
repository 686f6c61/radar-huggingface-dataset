# oneiron-dev/Ouro-1.4B-LoopMax-Fast

## Resumen

Ouro-1.4B-LoopMax-Fast es un runtime de inferencia para GPU única publicado por oneiron-dev bajo licencia Apache 2.0. No contiene pesos propios: empaqueta kernels Triton y grafos CUDA estáticos que ejecutan el modelo base ByteDance/Ouro-1.4B junto con el drafter LoopMax de haiquanlu/Ouro-1.4B-LoopMax, ambos descargados desde Hugging Face en el primer arranque. El objetivo es acelerar la decodificación especulativa sobre una única RTX 4090 de consumo sin romper la paridad exacta de tokens.

La aportación técnica central es el uso de proyecciones lineales con kernels Triton de Split-K fijo e invariancia de fila, cuyo orden de reducción depende solo de la forma de los pesos. Esto evita que cuBLAS altere el orden de reducción entre la decodificación autorregresiva de un token y la verificación de bloques multi-token, un problema que rompe la verificación especulativa exacta. El resultado son salidas idénticas bit a bit entre tamaños de lote, compatibles con CUDA Graphs estáticos.

El runtime ofrece cuatro niveles de cuantización (BF16 sin pérdida, FP8, W4A16 con cabeza FP8 y W4A16 completo) con velocidades de decodificación de entre 537 y 1013 tokens por segundo, es decir, entre 7x y 14,8x frente a la decodificación autorregresiva BF16 del mismo modelo en el mismo hardware. Está pensado para despliegue interactivo de un solo usuario, no para servir a múltiples inquilinos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped-transformer) y decodificación especulativa LoopMax |
| Parametros totales | 1,4 mil millones (modelo base Ouro-1.4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 2048 tokens configurable (límite de los grafos CUDA estáticos) |
| Tipos de cuantizacion | BF16, FP8, W4A16 con cabeza FP8, W4A16 completo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (runtime); pesos base Apache 2.0; drafter sin licencia declarada |
| Formato de pesos | safetensors (descargados en el primer arranque; cuantización en tiempo de carga) |

## Arquitectura y entrenamiento

El modelo base ByteDance/Ouro-1.4B es un transformer con bucles de 1,4 mil millones de parámetros. Sobre él se aplica el drafter LoopMax, un modelo de atención con backbone compartido que propone bloques de dieciséis tokens y extiende varios bloques mediante acuerdo de primer paso superficial antes de ejecutar la verificación completa de cuatro pasadas. El runtime de oneiron-dev sustituye las proyecciones lineales estándar por kernels Triton de Split-K fijo e invariancia de fila, con un calendario de reducción que depende únicamente de la forma de los pesos.

El resultado es una paridad exacta de tokens entre la decodificación autorregresiva y la verificación especulativa, condición necesaria para que la verificación acepte o rechace propuestas de forma determinista. Los kernels encajan en grafos CUDA estáticos que cubren longitudes de secuencia hasta el valor de `--max-seq-len` (2048 por defecto) y cubos de verificación de hasta 128 tokens. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base ni en el drafter.

## Capacidades

- Generación de texto autorregresiva con el modelo base Ouro-1.4B.
- Decodificación especulativa con el drafter LoopMax, con verificación exacta de tokens.
- Cuatro niveles de cuantización seleccionables en tiempo de carga: BF16 sin pérdida, FP8, W4A16 con cabeza FP8 y W4A16 completo.
- Ejecución en GPU única de consumo (RTX 4090) con kernels Triton y grafos CUDA estáticos.
- Modo de comparación contra autorregresivo (`--compare-ar`) para validar la paridad de salidas.
- Ajuste del número mínimo de coincidencias (`--min-match`) para controlar la agresividad de la especulación.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Servicio interactivo de un solo usuario en una RTX 4090: el runtime alcanza entre 537 y 1013 tokens por segundo en decodificación según el nivel de cuantización, adecuado para asistentes de chat locales con latencia baja.
- Prototipado de decodificación especulativa: los cuatro niveles de cuantización y el modo `--compare-ar` permiten medir el impacto de FP8 y W4A16 sobre la tasa de aceptación (tau) y la precisión en tareas de razonamiento.
- Evaluación de modelos Ouro con contexto de hasta 2048 tokens: útil para experimentos de investigación que requieren comparar el modelo con bucles frente a transformers convencionales del mismo tamaño.
- Despliegue con restricciones de VRAM: el nivel W4A16 completo ocupa 2,60 GiB de pico, lo que deja margen en GPUs de 8 GB o menos para otras tareas.
- Generación de respuestas en tareas de matemáticas y razonamiento de opción múltiple: los resultados retenidos muestran 0,5312 en GSM8K y 0,9375 en ARC-Challenge con el nivel BF16.
- Validación de kernels Triton personalizados: el repositorio sirve como referencia de implementación de Split-K fijo con invariancia de fila para grafos CUDA estáticos.
- Integración en pipelines de inferencia locales que ya usan PyTorch y Triton, sin necesidad de servidores multi-tenant.

## Benchmarks y rendimiento

Resultados medidos sobre 48 prompts retenidos (GSM8K test y ARC-Challenge test, hasta 384 tokens generados, lote de tamaño uno, decodificación greedy, una RTX 4090, ejecución LP-087b-ouro14b-loopmax-release).

| Nivel | Metodo | Decode tok/s | E2E tok/s | Aceleracion vs AR del nivel | Aceleracion vs AR base | Tau media | Exact match | Precision retenida | GSM8K | ARC | VRAM pico |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 sin perdida | Autoregresivo | 76,66 | 75,98 | 1,000x | 1,000x | - | 1,0000 | 0,6667 | 0,5312 | 0,9375 | 4,98 GiB |
| BF16 sin perdida | LoopMax k10 | 537,90 | 493,62 | 7,016x | 7,016x | 11,81 | 1,0000 | 0,6667 | 0,5312 | 0,9375 | 4,98 GiB |
| BF16 sin perdida | LoopMax k8 | 526,57 | 484,40 | 6,869x | 6,869x | 12,46 | 1,0000 | 0,6667 | 0,5312 | 0,9375 | 4,98 GiB |
| FP8 invariable por fila | Autoregresivo | 126,39 | 124,21 | 1,000x | 1,619x | - | 1,0000 | 0,5625 | 0,3750 | 0,9375 | 3,38 GiB |
| FP8 invariable por fila | LoopMax k10 | 803,95 | 700,79 | 6,361x | 10,295x | 11,76 | 1,0000 | 0,5625 | 0,3750 | 0,9375 | 3,38 GiB |
| FP8 invariable por fila | LoopMax k8 | 783,67 | 688,82 | 6,200x | 10,035x | 12,03 | 1,0000 | 0,5625 | 0,3750 | 0,9375 | 3,38 GiB |
| W4A16 + cabeza FP8 | Autoregresivo | 179,03 | 173,72 | 1,000x | 2,610x | - | 1,0000 | 0,6458 | 0,5312 | 0,8750 | 2,64 GiB |
| W4A16 + cabeza FP8 | LoopMax k10 | 1012,94 | 864,81 | 5,658x | 14,767x | 9,52 | 1,0000 | 0,6458 | 0,5312 | 0,8750 | 2,64 GiB |
| W4A16 + cabeza FP8 | LoopMax k8 | 983,41 | 837,88 | 5,493x | 14,336x | 9,83 | 1,0000 | 0,6458 | 0,5312 | 0,8750 | 2,64 GiB |
| W4A16 completo | Autoregresivo | 187,28 | 182,92 | 1,000x | 2,696x | - | 1,0000 | 0,5417 | 0,3750 | 0,8750 | 2,60 GiB |
| W4A16 completo | LoopMax k10 | 978,47 | 848,51 | 5,225x | 14,087x | 8,58 | 1,0000 | 0,5417 | 0,3750 | 0,8750 | 2,60 GiB |
| W4A16 completo | LoopMax k8 | 959,49 | 839,63 | 5,123x | 13,813x | 8,76 | 1,0000 | 0,5417 | 0,3750 | 0,8750 | 2,60 GiB |

## Requisitos de hardware

- VRAM estimada: 4,98 GiB en BF16, 3,38 GiB en FP8, 2,64 GiB en W4A16 con cabeza FP8 y 2,60 GiB en W4A16 completo (valores de pico medidos).
- GPU recomendada: NVIDIA RTX 4090 de consumo, hardware sobre el que se midieron todos los resultados.
- Requiere una GPU NVIDIA con soporte de Triton y grafos CUDA; no se documenta compatibilidad con otras arquitecturas.
- Cabe en GPUs de consumo con 8 GB o más de VRAM en cualquiera de los niveles cuantizados.
- Despliegue mediante el script `fast_serve_ouro_loopmax.py` incluido en el repositorio; dependencias: torch, transformers, triton, safetensors y huggingface_hub.
- No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Throughput de decodificación: entre 537,90 y 1012,94 tok/s según nivel; E2E entre 493,62 y 864,81 tok/s. Latencia no disponible de forma explícita.
- Lote de tamaño uno; no es un servidor multi-tenant por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decodificacion en RTX 4090 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouro-1.4B-LoopMax-Fast (W4A16 + FP8 head) | 1,4 mil millones | 2048 | 1012,94 tok/s | Apache 2.0 | Hugging Face |
| Ouro-1.4B-LoopMax-Fast (BF16 sin perdida) | 1,4 mil millones | 2048 | 537,90 tok/s | Apache 2.0 | Hugging Face |
| ByteDance/Ouro-1.4B (autorregresivo BF16) | 1,4 mil millones | no disponible | 76,66 tok/s | Apache 2.0 | Hugging Face |
| haiquanlu/Ouro-1.4B-LoopMax (drafter) | 1,4 mil millones | no disponible | no disponible | sin licencia declarada | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Diseñado para servicio interactivo con lote de tamaño uno en una única GPU NVIDIA con Triton; no es un servidor multi-tenant por lotes.
- Los grafos CUDA estáticos cubren longitudes de secuencia hasta `--max-seq-len` (2048 por defecto) y cubos de verificación de hasta 128 tokens; superar esos límites requiere reconfiguración.
- El repositorio no incluye pesos: el usuario debe descargarlos de Hugging Face en el primer arranque y la cuantización se realiza en su máquina al cargar.
- El drafter haiquanlu/Ouro-1.4B-LoopMax no declara licencia en Hugging Face, lo que puede afectar al uso comercial del conjunto.
- La precisión retenida cae al cuantizar: 0,6667 en BF16 frente a 0,5625 en FP8 y 0,5417 en W4A16 completo; GSM8K baja de 0,5312 a 0,3750 en FP8 y W4A16 completo.
- La tasa de aceptación (tau) también disminuye con la cuantización: 11,81 en BF16, 11,76 en FP8, 9,52 en W4A16 con cabeza FP8 y 8,58 en W4A16 completo.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni idiomas soportados.
- No se documentan capacidades de tool calling, agentes, visión ni audio.
- El proyecto tiene cero descargas y cero likes en el momento de la consulta, lo que limita la validación por parte de la comunidad.

## Enlaces

- Repositorio del runtime: https://huggingface.co/oneiron-dev/Ouro-1.4B-LoopMax-Fast
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B
- Drafter LoopMax: https://huggingface.co/haiquanlu/Ouro-1.4B-LoopMax
- Código upstream de LoopMax: https://github.com/haiquanlu/LoopMax
