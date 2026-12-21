# Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix

## Resumen

Llama-3.2-3B-Instruct-Tenstorrent-Tensix es una version cuantizada y empaquetada del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs y optimizada para ejecutarse sobre aceleradores Tenstorrent con arquitectura Tensix (en concreto Blackhole p300c). El objetivo no es mejorar las capacidades del modelo base, sino adaptar sus pesos al formato nativo de block floating point (BFP) que consumen los nucleos Tensix mediante la pila tt-metal y ttnn, reduciendo el peso en disco y permitiendo inferencia de baja latencia en hardware dedicado.

El repositorio distribuye dos variantes empaquetadas: bfp4-packed (2,383 GB) y bfp8-packed (3,792 GB), donde las capas de atencion y MLP usan bfloat4_b o bfloat8_b respectivamente y el resto permanece en BF16. La cuantizacion se obtuvo con un pipeline de GPTQ propio del autor (tensix-bfp-gptq) y se ejecuta con tensix-runner, no con runtimes convencionales de GPU.

Es relevante porque demuestra un flujo completo de cuantizacion especifica para aceleradores no-GPU, con metricas medidas de throughput y consumo energetico en Blackhole, y porque permite evaluar el coste de precision (KL medio de 0,0442 en bfp4 frente a 0,0008 en bfp8) antes de desplegar el modelo en produccion sobre ese hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), pesos en block floating point Tensix |
| Parametros totales | 3B (modelo base Llama-3.2-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b, bfloat8_b (block floating point); resto de capas en BF16 |
| Idiomas soportados | en, ko |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors empaquetados en carpetas bfp4-packed/ y bfp8-packed/ |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint instruct de Llama 3.2 3B, que emplea una arquitectura transformer decoder-only con atencion por grupos (GQA) y RoPE. El autor no reentrena el modelo: aplica GPTQ con una representacion de punto flotante por bloques (BFP) que encaja con la unidad de computo Tensix. En las variantes empaquetadas, las matrices de atencion y MLP se almacenan en bfloat4_b o bfloat8_b, mientras que el resto de tensores (embeddings, normalizaciones, cabezas) se mantienen en BF16.

El repositorio incluye un empaquetado especifico (tensix_bfp.packed) que debe desempaquetarse a BF16 con la herramienta tensix-bfp-gptq antes de usarse. La evaluacion de fidelidad frente al modelo original se hace con divergencia KL media (0,0442 para bfp4 y 0,0008 para bfp8) y con coincidencia de decodificacion greedy: 31/32 mas un empate en bfp4 (1 y 2 chips) y 32/32 en bfp4 con 4 chips y en bfp8 con 1, 2 y 4 chips. Las capas 0, 14 y 27 alcanzan un PCC de al menos 0,999962 frente al modelo de referencia.

## Capacidades

- Generacion de texto conversacional en modo instruct, heredada de Llama-3.2-3B-Instruct.
- Razonamiento basico y respuesta a preguntas de conocimiento general.
- Generacion de codigo y matematicas elementales, en linea con el modelo base de 3B.
- Soporte de tool calling y function calling segun el formato de Llama 3.2 Instruct (no se documenta en esta ficha ninguna extension especifica).
- Capacidades multilingues limitadas a los idiomas declarados: ingles y coreano.
- Ejecucion en hardware Tenstorrent Blackhole mediante tensix-runner, con decodificacion trazada (traced decode) y modo multi-chip (1, 2 o 4 chips).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia de baja latencia en aceleradores Tenstorrent: el modelo esta pensado para desplegarse en Blackhole p300c usando tensix-runner, con throughput medido de hasta 221,31 tokens/s en regimen estable con 2 chips en bfp4, lo que lo hace adecuado para servicios de generacion de texto en ese hardware.
- Despliegue con restricciones de memoria: la variante bfp4-packed ocupa 2,383 GB en disco, lo que permite cargar el modelo en dispositivos con memoria limitada sin recurrir a GPU dedicada.
- Evaluacion de precision de cuantizacion: los datos de KL medio y coincidencia greedy permiten decidir entre bfp4 y bfp8 segun el margen de error aceptable en la aplicacion.
- Prototipado de pipelines de cuantizacion BFP: el repositorio y sus herramientas (tensix-bfp-gptq, tensix-runner) sirven como referencia para cuantizar otros modelos Llama al formato Tensix.
- Servicio de chat en ingles y coreano: al conservar el comportamiento instruct de Llama 3.2 3B, puede usarse como asistente conversacional en esos dos idiomas.
- Analisis de eficiencia energetica: las metricas de vatios y julios por token (0,493 J/tok en bfp4 con 1 chip) permiten comparar configuraciones de 1, 2 y 4 chips para dimensionar despliegues.
- Integracion en entornos de investigacion sobre aceleradores no-GPU: util para estudiar el impacto de la cuantizacion por bloques en la calidad de generacion frente a BF16.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de serie, batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Estable | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 6.999,07 | 155,03 | 122,79 | 157,14 | 77,5 | 0,493 |
| bfp4-packed | 2 | 11.122,42 | 201,32 | 166,23 | 221,31 | 128,6 | 0,581 |
| bfp4-packed | 4 | 11.668,09 | 185,38 | 157,89 | 202,56 | 197,6 | 0,976 |
| bfp8-packed | 1 | 5.845,94 | 103,03 | 91,61 | 114,56 | 76,2 | 0,665 |
| bfp8-packed | 2 | 8.398,73 | 159,79 | 136,20 | 169,50 | 135,0 | 0,797 |
| bfp8-packed | 4 | 10.168,01 | 165,14 | 142,95 | 179,82 | 221,5 | 1,232 |

Metricas de fidelidad frente a Transformers: KL medio de 0,0442 (bfp4) y 0,0008 (bfp8); coincidencia greedy 31/32 mas un empate en bfp4 con 1 y 2 chips, y 32/32 en bfp4 con 4 chips y en bfp8 con 1, 2 y 4 chips. No se publican resultados de benchmarks de calidad tipo MMLU o HumanEval en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole p300c (TT-QuietBox 2), con configuraciones de 1, 2 o 4 chips.
- Memoria en disco: 2,383 GB para bfp4-packed y 3,792 GB para bfp8-packed.
- VRAM en GPU: no aplica; el formato empaquetado esta pensado para Tensix y requiere desempaquetar a BF16 para otros entornos.
- Consumo medido: entre 76,2 W y 221,5 W segun variante y numero de chips.
- Software necesario: tensix-runner (version >= ce67aea) y ttnn 0.83.0; desempaquetado con tensix_bfp.packed unpack de tensix-bfp-gptq.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: ver tabla de benchmarks (hasta 221,31 tokens/s en regimen estable con bfp4 y 2 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Tenstorrent-Tensix (este) | 3B | no disponible | safetensors BFP empaquetado | Llama 3.2 Community | Hugging Face, 54 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3B | no disponible en esta ficha | safetensors BF16 | Llama 3.2 Community | Hugging Face, oficial de Meta |
| Otras cuantizaciones de Llama 3.2 3B (GGUF, AWQ, GPTQ) | 3B | no disponible | GGUF, safetensors | Llama 3.2 Community | Hugging Face, multiples autores |

La diferencia principal frente al modelo base y frente a cuantizaciones genericas es el formato de destino: este checkpoint solo es directamente ejecutable en hardware Tensix, mientras que el original y las cuantizaciones GGUF/AWQ/GPTQ estan orientados a GPU o CPU. No se dispone de datos comparativos de calidad (MMLU, HumanEval) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta empaquetado para Tensix y no es ejecutable directamente con runtimes estandar de GPU o CPU; requiere desempaquetado a BF16 o el uso de tensix-runner.
- La cuantizacion bfp4 introduce una divergencia medible (KL medio 0,0442) y un empate en la decodificacion greedy frente al modelo original; conviene validar la calidad en la tarea concreta.
- Idiomas declarados limitados a ingles y coreano; el rendimiento en castellano no esta documentado.
- El modelo base de 3B tiene capacidad limitada de razonamiento y conocimiento factual, con riesgo de alucinacion inherente a ese tamano.
- Licencia Llama 3.2 Community License con Acceptable Use Policy: existen restricciones de uso comercial y obligaciones de atribucion; revisar LICENSE y USE_POLICY.md antes de desplegar.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La informacion publicada no detalla la longitud de contexto soportada ni el proceso de entrenamiento del modelo base.
- Repositorio con muy baja adopcion (54 descargas, 0 likes), lo que reduce la probabilidad de soporte comunitario y de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
