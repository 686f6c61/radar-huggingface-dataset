# Xylolabs/Speed-2-Decider-Tenstorrent-Tensix

## Resumen

Speed-2-Decider-Tenstorrent-Tensix es una version cuantizada en block floating point de Xylolabs del modelo base sKT-Ai-Labs/Speed-2-Decider, un transformer de tipo Mixtral con mezcla de expertos (MoE, 32 expertos, top-2, 12 capas) orientado a generacion de texto y toma de decisiones tipadas. La arquitectura queda remapeada de forma sin perdidas a `MixtralForCausalLM`, con embeddings BF16 atados y un archivo `calibration_params.json` asociado, pensado para ejecutarse en NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante el runtime `tt-metal` y `ttnn`.

El modelo no incluye pesos en BF16 de gran tamano: el repositorio ocupa 1,6 GB y ofrecia dos paquetes de pesos: una variante BFP8 (0,939 GB empaquetados) y otra BFP4 (0,637 GB), en las que la atencion y los expertos enrutados usan `bfloat8_b`/`bfloat4_b` y el router, las normalizaciones y los embeddings permanecen en BF16. Su relevancia actual es que demuestra un flujo practico de cuantizacion GPTQ dirigida al bloque `bfloat8_b`/`bfloat4_b` propietario de Tensix, que permite despliegue de un MoE en un solo chip Blackhole con rendimiento de generacion en el entorno de 600-700 tok/s (greedy, batch 1).

La licencia es Apache 2.0, igual que la del modelo base, y el idioma declarado es ingles (aunque la evaluacion KL incluye Wikipedia en coreano).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE tipo Mixtral (`MixtralForCausalLM`), 12 capas, 32 expertos, top-2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-2 sobre 32 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block floating point Tensix (`bfloat8_b`, `bfloat4_b` vía GPTQ); router, norms y embeddings en BF16 |
| Idiomas soportados | ingles (evaluacion KL adicional sobre coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado (carpetas `bfp8-packed/`, `bfp4-packed/`), con utilidad de desempaquetado a BF16 |

## Arquitectura y entrenamiento

El modelo es una adaptacion de `sKT-Ai-Labs/Speed-2-Decider` a Tenstorrent. El autor remapea los pesos del modelo base (revision `e2801430d4b3`) a la clase `MixtralForCausalLM` con 12 capas, 32 expertos y enrutado top-2, manteniendo los embeddings atados en BF16. Las capas de atencion y los expertos enrutados se cuantizan en bloque: la variante BFP8 usa `bfloat8_b` en ambas, mientras que la BFP4 usa `bfloat4_b` con GPTQ solo para los expertos enrutados y mantiene la atencion en `bfloat8_b`. El router, las capas norm y los embeddings permanecen en BF16 para preservar la direccion de enrutamiento y la fidelidad de la salida. Se publica un `calibration_params.json` con los parametros de calibracion empleados.

Los datos de entrenamiento del modelo base no se detallan en la informacion disponible; el autor no documenta tokens de entrenamiento, composicion de dataset ni si hubo RLHF o DPO. La fidelidad numerica frente al BF16 se evalua mediante KL diverge en 8.176 posiciones (WikiText-2 test y Wikipedia coreano) y mediante un protocolo de "typed-decision agreement" de 20 prompts repartidos en cuatro esquemas de flujo de trabajo; frente a la salida greedy de `transformers` se reporta `32/32` de coincidencia en BFP8 (PCC minimo por capa 0,999658) y `30+1/32` en BFP4 (PCC minimo 0,999664).

## Capacidades

- Generacion de texto autoregresiva en ingles, orientada a decisiones tipadas (salidas restringidas a conjuntos de opciones definidos, p. ej. `true`/`false`).
- Toma de decisiones estructurada en el estilo de "Decider": el quickstart muestra clasificacion binaria sobre una decision con opciones enumeradas.
- Mezcla de expertos (MoE, 32 expertos, top-2), con enrutamiento preservado en BF16 para no degenerar la seleccion de expertos tras la cuantizacion.
- Soporte de cuantizacion en bloque `bfloat8_b` y `bfloat4_b` pensada para kernels Tensix (prefill y decode trazado).
- Compatibilidad teorica con inferencia mediante `transformers` una vez desempaquetado a BF16 (el autor usa `transformers` como referencia de comparacion de fidelidad greedy).
- Capacidades de tool calling, agentes y multi-step reasoning: no disponibles explicitamente en la documentacion.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Clasificacion de decisiones en flujos de negocio (por ejemplo, decidir si se reembolsa una incidencia, con opciones `true`/`false`): el modelo esta disenado para prompts con conjunto de opciones y ofrece una tasa de acuerdo de 19/20 en BFP8 sobre los cuatro esquemas de flujo de trabajo evaluados.
- Triaje de tickets o casos en back office: al emitir salidas restringidas y deterministas, la integracion en via de decisiones resulta facil de auditar.
- Enrutado de peticiones a submodelos: el MoE top-2 con router en BF16 permite ejecutar la primera capa de decision en NPU y reenviar el resultado a otro sistema.
- Despliegue en entornos con restriccion de energia: con un solo chip Blackhole p300c se miden 41-48 W sostenidos y 0,063 J por token (payload bfp8/bfp4), lo que lo hace apto para dispositivos de borde o equipos sin GPU.
- Inferencia en hardware Tenstorrent o Wormhole/Blackhole: el runtime `tensix-runner` permite levantar prefill a ~8.400-8.900 tok/s (pp512) y decode a ~645-670 tok/s (tg128) por chip, apto para servidores de baja latencia con un modelo pequeno.
- Experimentos de evaluacion de cuantizacion: el repo publica metricas de KL y fidelidad frente a BF16, lo que permite usarlo como referencia al comparar otros esquemas de cuantizacion BFP/GPTQ.
- Prototipado rapido de agentes de decision con salida tipada: el usuario puede construirse un pipeline de prompts en el que el modelo emite una etiqueta controlada y el programa la valida.

## Benchmarks y rendimiento

| Metrica | BFP8 (`bfp8-packed/`) | BFP4 (`bfp4-packed/`) |
|---|---:|---:|
| Tamano empaquetado (GB) | 0,939 | 0,637 |
| Mean KL frente a BF16 (8.176 posiciones) | 0,0074 | 0,0249 |
| Acuerdo de decision tipada (20 prompts) | 19/20 | 16/20 |
| Prefill pp512 (tok/s, 1 chip) | 8.426,46 | 8.901,38 |
| Decode tg128 (tok/s, 1 chip) | 645,21 | 670,34 |
| Decode d4096 (tok/s, 1 chip) | 577,58 | 574,11 |
| Decode sostenido (tok/s) | 658,35 | 757,06 |
| Consumo (W) | 41,3 | 47,7 |
| Energia (J/tok) | 0,063 | 0,063 |
| Coincidencia greedy-32 vs `transformers` | 32/32 | 30+1/32 |
| PCC minimo por capa | 0,999658 | 0,999664 |

No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar como MMLU, HumanEval o GSM8K. Las mediciones anteriores corresponden a Tenstorrent Blackhole p300c (limite de placa 180 W), batch 1, decodificacion trazada, con `tensix-runner` de 2026-12-20, `tensix-kernels` de 2026-12-17 y TT-NN 0.83.0.

## Requisitos de hardware

- VRAM: no aplica, el modelo esta cuantizado para NPUs Tenstorrent. El paquete BFP8 ocupa 0,939 GB y el BFP4 0,637 GB en almacenamiento; la huella en memoria del dispositivo no esta desglosada, pero el repo completo pesa 1,6 GB incluyendo ambos paquetes.
- GPU recomendadas: no disponibles; el modelo esta optimizado para NPUs Tenstorrent (Wormhole y Blackhole).
- Cabe en consumer GPU: no disponible. Tras desempaquetar a BF16, el modelo seguiria siendo un MoE de 32 expertos, por lo que no se recomienda su ejecucion en GPU consumer sin cuantizacion adicional.
- Opciones de despliegue: `tensix-runner` con kernels `tensix-kernels` sobre `tt-metal`/`ttnn` 0.83.0; desempaquetado de pesos con `tensix-bfp-gptq`; inferencia de referencia con `transformers` (BF16).
- Latencia y throughput medidos en Blackhole p300c, batch 1: prefill pp512 ~8.400-8.900 tok/s, decode tg128 ~645-670 tok/s, decode d4096 ~574-578 tok/s, decode sostenido 658-757 tok/s; rendimiento energético 0,063 J/tok. No se dispone de latencias para otras configuraciones (p. ej. Wormhole).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Formato |
|---|---|---|---|---|---|
| Speed-2-Decider-Tenstorrent-Tensix | no disponible (MoE 32 expertos top-2, 12 capas) | no disponible | Apache 2.0 | Tenstorrent Wormhole/Blackhole | safetensors BFP8/BFP4 |
| sKT-Ai-Labs/Speed-2-Decider (modelo base) | no disponible | no disponible | Apache 2.0 | GPU/CPU generica | no disponible |
| Mixtral 8x7B | 46.700 millones (12.900 millones activos, dato de conocimiento general) | 32.768 (dato de conocimiento general) | Apache 2.0 | GPU NVIDIA/AMD | safetensors, GGUF |

La comparativa con modelos MoE genericos como Mixtral 8x7B no puede respaldarse por completo con la informacion proporcionada: el modelo Speed-2-Decider comparte arquitectura Mixtral (12 capas, 32 expertos, top-2) pero no se han publicado parametros totales ni activos. Otras alternativas de la categoria "modelos cuantizados para NPU" no estan disponibles en la informacion.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; no se documenta multilingue, aunque los tests de KL incluyan coreano.
- El paquete BFP4 reduce la fidelidad de las decisiones: cae a 16/20 prompts con acuerdo, frente a 19/20 de BFP8; el autor recomienda BFP8 para maximizar la fidelidad.
- La cuantizacion en bloque `bfloat8_b`/`bfloat4_b` requiere hardware y runtime especificos (Tenstorrent con `tt-metal`). No se garantiza su ejecucion en GPU consumer sin desempaquetar y convertir.
- El repositorio es una comunidad independiente y no tiene afiliacion con Tenstorrent (marcas mencionadas en la model card).
- No hay informacion sobre sesgos, datos de entrenamiento, longitud de contexto ni evaluaciones de seguridad; cualquier evaluacion de alucinacion o sesgo queda pendiente de pruebas propias.
- El acuerdo de decision se mide con 20 prompts en cuatro esquemas; puede no generalizar a esquemas no incluidos.
- El checkpoint base corresponde a la revision `e2801430d4b3` de sKT-Ai-Labs/Speed-2-Decider; futuras revisiones no estan cubiertas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- Guia del model zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
