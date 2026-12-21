# Xylolabs/Cosmos3-Nano-Text-Tensix-BFP4

## Resumen
Cosmos3-Nano-Text-Tensix-BFP4 es una cuantizacion del backbone de texto de nvidia/Cosmos3-Nano, empaquetada en tiles Tensix para su ejecucion en aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El trabajo lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y convierte un modelo base de NVIDIA a formatos de punto flotante por bloques (bfloat4_b y bfloat8_b) compatibles con las pilas tt-metal, tt-NN y tt-forge.

El repositorio ofrece dos variantes empaquetadas: text-bfp4-packed (atencion y MLP en bfloat4_b, resto en bf16, 6,409 GB) y text-bfp8-packed (atencion y MLP en bfloat8_b, resto en bf16, 9,881 GB). La cuantizacion BFP4 reduce el peso empaquetado aproximadamente un 35 % respecto a BFP8, con un coste medido de calidad de 0,03028 de KL medio frente a 0,00078 en BFP8, evaluado sobre 16.272 posiciones de WikiText-2 y Wikipedia en coreano.

La relevancia actual es doble: por un lado, demuestra que modelos de NVIDIA pueden portarse a hardware no-GPU con degradacion de calidad cuantificable; por otro, proporciona cifras de rendimiento y eficiencia energetica (pp512, tg128, d4096, J/tok) sobre Blackhole p300c, algo poco habitual en fichas de modelos cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (backbone de texto derivado de nvidia/Cosmos3-Nano; inicializacion de Qwen3-VL-8B segun NVIDIA) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b y bfloat8_b (block floating point) en atencion y MLP; bf16 en el resto |
| Idiomas soportados | no disponible (evaluacion KL sobre WikiText-2 y Wikipedia en coreano) |
| Licencia | openmdw-1.1 (con terminos heredados Apache 2.0 de Qwen3-VL-8B) |
| Formato de pesos | safetensors empaquetados en tiles Tensix (carpetas text-bfp4-packed y text-bfp8-packed); desempaquetado a bf16 mediante tensix_bfp.packed |

## Arquitectura y entrenamiento
El modelo es una cuantizacion post-entrenamiento del backbone de texto de nvidia/Cosmos3-Nano, no un entrenamiento nuevo. La cuantizacion aplica punto flotante por bloques (BFP) con formato bfloat4_b o bfloat8_b a las capas de atencion y MLP, manteniendo el resto de componentes en bf16. Los pesos se empaquetan en tiles Tensix para su consumo directo por tt-metal/tt-NN sobre Wormhole y Blackhole.

NVIDIA identifica en la tabla 2 de Cosmos 3 que la inicializacion del modelo proviene de Qwen3-VL-8B (Apache 2.0, Qwen Team, Alibaba Cloud), por lo que se heredan terminos Apache 2.0 junto a OpenMDW-1.1. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La innovacion tecnica destacable es el propio pipeline de cuantizacion y empaquetado Tensix, junto con la evaluacion de fidelidad mediante KL sobre 16.272 posiciones.

## Capacidades
- Generacion de texto (pipeline text-generation) sobre el backbone de texto de Cosmos3-Nano.
- Ejecucion en NPU Tenstorrent Wormhole y Blackhole mediante tensix-runner y tt-metal/tt-NN.
- Inferencia determinista con decodificacion greedy: coincidencia 32/32 con transformers en BFP4 y BFP8 TP4, y 31+1/32 en BFP8 con 1 chip y TP2, con PCC minimo >= 0,999987.
- Desempaquetado a bf16 para reutilizar los pesos fuera del formato Tensix.
- Soporte de decodificacion multi-token (MTP) mencionado en la model card, aunque desactivado en las mediciones publicadas.
- Capacidades de vision, audio, tool calling o agentes: no disponibles en la informacion proporcionada.

## Casos de uso
- Despliegue en NPU Tenstorrent Blackhole o Wormhole: el modelo esta empaquetado como tiles Tensix y se ejecuta con tensix-runner, por lo que permite servir generacion de texto en hardware no-GPU con un flujo de instalacion documentado.
- Evaluacion de eficiencia energetica en inferencia: las metricas J/tok (0,981 J/tok en BFP4 con 1 chip, 1,185 con 2 chips) permiten comparar coste energetico por token frente a alternativas GPU en entornos con restricciones de consumo.
- Prototipado de cuantizacion BFP4/BFP8: el par de variantes con KL medio conocido (0,03028 y 0,00078) sirve como referencia para validar pipelines de cuantizacion block-floating-point en otros modelos.
- Investigacion en hardware emergente: util para reproducir experimentos de portabilidad de modelos NVIDIA a aceleradores Tensix y medir el impacto de TP1/TP2/TP4 en throughput (tg128 de 80,96 a 118,33 tok/s en BFP4).
- Generacion de texto en entornos de borde con NPU: el tamano empaquetado de 6,409 GB en BFP4 facilita despliegues en dispositivos con memoria limitada frente a los 9,881 GB de BFP8.
- Benchmarking de fidelidad numerica: la comparativa greedy-32 frente a transformers permite usar el modelo como caso de prueba para verificar kernels Tensix y precisar su equivalencia numerica.

## Benchmarks y rendimiento
Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c 180 W TDP, batch 1, decodificacion trazada sin MTP, TT-NN 0.83.0):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| text-bfp4-packed | 1 | 4.247,49 | 80,96 | 69,32 | 84,71 | 83,1 | 0,981 |
| text-bfp4-packed | 2 | 5.872,43 | 118,33 | 100,89 | 126,35 | 149,7 | 1,185 |
| text-bfp4-packed | 4 | 7.570,38 | 114,91 | 101,43 | 123,76 | 228,8 | 1,848 |
| text-bfp8-packed | 1 | 3.492,79 | 51,16 | 44,94 | 53,98 | 80,1 | 1,483 |
| text-bfp8-packed | 2 | 4.918,79 | 83,99 | 74,93 | 89,48 | 154,5 | 1,727 |
| text-bfp8-packed | 4 | 7.020,36 | 97,80 | 87,86 | 102,54 | 249,6 | 2,435 |

Calidad de cuantizacion (KL medio sobre 16.272 posiciones de WikiText-2 test y Wikipedia en coreano, plantilla plana y de chat):

| Variante | Tamano empaquetado (GB) | KL medio |
|---|---:|---:|
| text-bfp4-packed | 6,409 | 0,03028 |
| text-bfp8-packed | 9,881 | 0,00078 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El modelo esta orientado a NPU Tenstorrent, no a GPU, y el recuento de parametros del repo no esta verificado.
- GPU recomendadas: no aplica directamente; el formato de pesos es Tensix empaquetado y requiere desempaquetado a bf16 para su uso en GPU.
- Cabe en consumer GPU: no disponible (no se documenta el tamano en bf16 tras desempaquetar).
- Opciones de despliegue: tensix-runner sobre Tenstorrent Wormhole y Blackhole (tt-metal, tt-NN, tt-forge); desempaquetado a bf16 con python -m tensix_bfp.packed unpack para uso con transformers.
- Latencia y throughput: en Blackhole p300c, BFP4 rinde 80,96 tok/s (tg128) con 1 chip, 118,33 con 2 chips y 114,91 con 4; BFP8 rinde 51,16, 83,99 y 97,80 tok/s respectivamente. El consumo se situa entre 80,1 y 249,6 W segun configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Cosmos3-Nano-Text-Tensix-BFP4 | no disponible | no disponible | tg128 80,96 tok/s (1 chip Blackhole); KL 0,03028 | openmdw-1.1 + Apache 2.0 heredado | Hugging Face, 57 descargas |
| Xylolabs/Cosmos3-Nano-Text-Tensix-BFP8 | no disponible | no disponible | tg128 51,16 tok/s (1 chip); KL 0,00078 | openmdw-1.1 + Apache 2.0 heredado | Hugging Face |
| nvidia/Cosmos3-Nano (modelo base) | no disponible | no disponible | no disponible | openmdw-1.1 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct (inicializacion) | 8B | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- La cuantizacion BFP4 introduce una degradacion medible: KL medio de 0,03028 frente a 0,00078 en BFP8, unas 39 veces mayor. Para tareas sensibles a la fidelidad numerica conviene usar la variante BFP8.
- El modelo esta empaquetado en tiles Tensix y no es directamente cargable con transformers sin desempaquetar a bf16; requiere el flujo tensix-runner o el desempaquetado con tensix_bfp.packed.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento de alucinacion en la informacion disponible; la unica evaluacion multilingue es coreano.
- El alcance de la licencia openmdw-1.1 debe revisarse antes de uso comercial; ademas se heredan terminos Apache 2.0 de Qwen3-VL-8B, lo que exige cumplir ambas condiciones.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni requisitos de memoria.
- Las cifras de rendimiento corresponden a batch 1 y decodificacion greedy sin MTP; el rendimiento con MTP activado o con lotes mayores no esta publicado.
- El proyecto es comunitario e independiente, no cuenta con respaldo de Tenstorrent Inc. ni de NVIDIA.
- El modelo es solo el backbone de texto de Cosmos3-Nano; no se documentan capacidades multimodales en esta variante.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/cosmos3-nano-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper Cosmos 3 (arXiv): https://arxiv.org/html/2606.02800v2
- Licencia de Qwen3-VL-8B: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Licencia upstream Qwen en el repo: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/UPSTREAM_QWEN_LICENSE
