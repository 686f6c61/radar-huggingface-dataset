# Xylolabs/Hy-MT3-30B-A3B-Tenstorrent-Tensix

## Resumen
Hy-MT3-30B-A3B-Tenstorrent-Tensix es una version cuantizada del modelo tencent/Hy-MT3-30B-A3B, adaptada para ejecutarse en hardware Tenstorrent Tensix (Blackhole P150 y arquitecturas compatibles). Lo publica Xylolabs como proyecto comunitario, con licencia apache-2.0 y pesos en safetensors con precisiones block-floating-point (bfloat4_b y bfloat8_b) que coinciden bit a bit con las rejillas de tt-metal/ttnn.

El modelo original es un Transformer de tipo mixture-of-experts (MoE) con 30.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun la nomenclatura "30B-A3B" del identificador. La cuantizacion reduce el repositorio a 24,4 GB empaquetados, lo que permite cargarlo en aceleradores Tenstorrent con memoria limitada.

Su relevancia radica en que traslada un MoE de lenguaje de 30B a la pila Tenstorrent (tt-metal/ttnn) mediante el flujo tensix-bfp-gptq y tensix-runner, manteniendo una fidelidad documentada de KL medio de 0,082 y top-1 del 91,55 % frente a BF16. Es un artefacto pensado para despliegue en hardware Tenstorrent, no para GPU NVIDIA/AMD convencionales.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), segun el modelo base tencent/Hy-MT3-30B-A3B; detalles finos no disponibles |
| Parametros totales | 30B (aprox., segun el identificador 30B-A3B) |
| Parametros activos | Aprox. 3B (segun identificador A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4m: bfloat4_b en MLP/experts intermedios (gate/up), bfloat8_b en down_proj, shared experts, primeras y ultimas 4 capas y attention; bf16 en norms y embeddings |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors BF16 con matrices cuantizadas exactas en rejilla ttnn.bfloat4_b / ttnn.bfloat8_b |

## Arquitectura y entrenamiento
El modelo base tencent/Hy-MT3-30B-A3B emplea una arquitectura MoE de Transformer con 30B parametros totales y ~3B activos por token. La model card del cuantizado no detalla la composicion del dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO.

La innovacion principal de esta version es la cuantizacion block-floating-point para Tensix: las matrices lineales se cuantizan a bfloat4_b (4 bits con bloque compartido) o bfloat8_b (8 bits) mediante tensix-bfp-gptq, y se almacenan como safetensors BF16 cuyos valores descansan exactamente sobre la rejilla BFP correspondiente. El esquema BFP4m aplica 4 bits al gate/up de MLP y experts intermedios, 8 bits a down_proj, experts compartidos, primeras/ultimas cuatro capas y attention, y mantiene bf16 en norms y embeddings. La evaluacion reporta KL medio a BF16 de 0,082042 y top-1 del 91,55 %.

## Capacidades
- Generacion de texto autorregresiva (pipeline text-generation).
- Razonamiento y generacion de codigo implicitamente heredados del modelo base, aunque no se documentan explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo idiomas no esta informado).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Ejecucion en hardware Tenstorrent via tt-model, tensix-runner o carga directa con tt-metal/ttnn.

## Casos de uso
- Despliegue de inferencia de un MoE 30B-A3B en aceleradores Tenstorrent Blackhole P150: la cuantizacion BFP4m reduce el peso a 24,4 GB y encaja en la memoria del dispositivo, permitiendo servir generacion de texto con tt-model sin GPU NVIDIA.
- Evaluacion de hardware Tenstorrent en investigacion: comparar la fidelidad BFP4/BFP8 frente a BF16 usando la metrica KL (0,082) y top-1 (91,55 %) documentadas, para decidir politicas de cuantizacion.
- Integracion en pipelines on-premise con x86-64 Linux y TT-KMD 2.11: cuando las politicas de la organizacion exigen aceleradores no NVIDIA, este modelo ofrece una alternativa de 30B con licencia Apache 2.0.
- Prototipado de asistentes conversacionales de bajo coste por token: con ~3B parametros activos, el coste por token es menor que un denso de 30B equivalente, aunque no se han publicado benchmarks de tarea.
- Reproducibilidad de cuantizacion: usar el repositorio como referencia bit-exacta de como se almacenan matrices bfloat4_b/bfloat8_b en safetensors BF16 para validar conversiones propias con tensix-bfp-gptq.
- Benchmarking de TT-NN: cargar los pesos directamente en tt-metal/ttnn para medir throughput del stack en capas attention vs MLP cuantizadas a distinta precision.

## Benchmarks y rendimiento
Solo se publican metricas de fidelidad de cuantizacion frente a BF16:

| Metrica | Valor |
|---|---|
| KL medio a BF16 | 0,082042 |
| Top-1 | 91,55 % |
| Tamano empaquetado BFP4m | 24,386 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- Hardware objetivo: Tenstorrent Blackhole P150 con TT-KMD 2.11 o superior sobre x86-64 Linux.
- Tamano del repo: 24,4 GB empaquetados, requisito minimo aproximado de memoria del dispositivo para cargar todos los pesos.
- GPU consumer: no aplica; los pesos estan en rejilla ttnn bloque-flotante disenada para Tensix, no para CUDA/ROCm.
- Opciones de despliegue: tt-model (tt-model pull/serve/check/stop, puerto por defecto 20000), tensix-runner, tensix-bfp-gptq y carga directa en TT-NN.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-30B-A3B-Tenstorrent-Tensix | 30B totales / ~3B activos | No disponible | BFP4/BFP8 (bfloat4_b, bfloat8_b) | Apache 2.0 | Tenstorrent Tensix (Blackhole P150) |
| tencent/Hy-MT3-30B-A3B (base) | 30B totales / ~3B activos | No disponible | BF16 | Apache 2.0 | GPU / CPU generic |
| Alternativas MoE ~30B densos/equivalentes | No disponible | No disponible | No disponible | No disponible | No disponible |

Se desconocen modelos comparables directos en el ecosistema Tenstorrent a partir de la informacion proporcionada.

## Limitaciones y advertencias
- Degradacion por cuantizacion: KL medio de 0,082 y top-1 del 91,55 % frente a BF16 implican ~8,45 % de perdida de coincidencia top-1 en la distribucion evaluada.
- Dependencia fuerte de hardware: solo ejecutable en Tenstorrent Blackhole P150 (TT-KMD 2.11+) o mediante runtime compatible tt-metal/ttnn; no es portable a GPUs convencionales.
- Proyecto comunitario: Xylolabs declara no estar afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole son de Tenstorrent.
- Idiomas y contexto sin documentar: no se informan idiomas soportados ni longitud de contexto.
- Sin benchmarks de tarea: no hay datos MMLU/HumanEval/GSM8K que permitan estimar calidad en uso real.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se documentan evaluaciones de seguridad ni sesgos.
- Licencia Apache 2.0 permisiva para uso comercial, pero sujeta a los terminos del modelo base tencent/Hy-MT3-30B-A3B. El repositorio tiene 0 descargas y 0 likes, por lo que la comunidad de validacion es inexistente.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Guia de despliegue Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-30b-a3b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model: https://github.com/tenstorrent/tt-model-manager
