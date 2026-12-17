# Xylolabs/Qwen3-14B-Tenstorrent-Tensix

## Resumen
Xylolabs/Qwen3-14B-Tenstorrent-Tensix es una exportacion cuantizada en formato block-floating-point `bfloat4_b` del modelo Qwen/Qwen3-14B, empaquetada en tiles para aceleradores Tenstorrent Tensix (Blackhole). El objetivo no es crear un modelo nuevo, sino ofrecer pesos ya preparados para ejecutar Qwen3-14B en NPUs de Tenstorrent mediante el runtime `tensix-runner` y la pila `tt-metal`/`ttnn`, evitando al usuario la conversion y el empaquetado manual.

El repositorio ocupa 10,6 GB y contiene una unica carpeta `bfp4-packed/` (10,556 GB) donde atencion y MLP se almacenan en `bfloat4_b` y el resto de tensores en `bf16`, todo en tiles nativos de Tensix. La cuantizacion se evalua sobre 16.240 posiciones en ingles y coreano (WikiText-2 y Wikipedia en coreano), con una divergencia KL media de 0,0327 y un top-1 del 92,40 % frente al modelo base.

Su relevancia es de nicho pero concreta: permite desplegar un modelo de 14B en hardware de Tenstorrent con 1 o 2 chips, con benchmarks medidos en Blackhole p300c (TT-QuietBox 2) y paridad greedy 32/32 en configuracion de 1 chip y TP2. La licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-14B); pesos empaquetados en tiles Tensix |
| Parametros totales | 14B (modelo base Qwen3-14B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el benchmark mide decode con d0 y d4096) |
| Tipos de cuantizacion | `bfloat4_b` (block-floating-point) en atencion y MLP; `bf16` en el resto |
| Idiomas soportados | no disponible (evaluacion de cuantizacion en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, tile-packed para Tensix (`bfp4-packed/`); desempaquetable a `bf16` para Transformers |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Qwen/Qwen3-14B, un transformer denso de 14.000 millones de parametros. Este repositorio no reentrena el modelo: aplica una cuantizacion post-entrenamiento en formato block-floating-point `bfloat4_b` sobre las capas de atencion y MLP, manteniendo el resto en `bf16`, y reorganiza los tensores en tiles compatibles con los nucleos Tensix de Tenstorrent (Blackhole).

La cuantizacion se genera con la herramienta `tensix-bfp-gptq` del propio autor y se valida mediante divergencia KL y top-1 contra el modelo base sobre WikiText-2 y Wikipedia en coreano. No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card original de Qwen3-14B.

## Capacidades
- Generacion de texto autoregresiva en ingles y coreano segun la evaluacion realizada (no se documentan otros idiomas).
- Inferencia en decodificacion simple (plain decode) con kernels trazados en `ttnn 0.83.0`.
- Ejecucion en 1 chip o en 2 chips con tensor parallelism (TP2).
- Paridad greedy 32/32 respecto al modelo base en 1 chip y en TP2, lo que indica fidelidad de la cuantizacion en generacion determinista.
- Capacidades heredadas de Qwen3-14B (razonamiento, codigo, matematicas, tool calling, modo de razonamiento con etiquetas think) no estan verificadas ni documentadas en esta exportacion.
- No se documenta soporte de vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso
- Despliegue en NPUs Tenstorrent Blackhole: ejecutar Qwen3-14B en TT-QuietBox 2 con `tensix-runner`, aprovechando el empaquetado en tiles para evitar conversion manual de pesos.
- Inferencia de bajo consumo energetico: con 90,9 W y 1,874 J/token en 1 chip, es adecuado para entornos con restricciones de potencia donde se prioriza eficiencia energetica sobre throughput maximo.
- Servicio de generacion de texto en produccion interna: 47,47 tok/s en 1 chip (d0) y 42,83 tok/s con contexto de 4096 tokens permiten atender cargas moderadas de batch 1.
- Escalado horizontal con TP2: 58,86 tok/s en d0 y 59,51 tok/s en d4096 con 2 chips, util cuando se necesita mayor throughput manteniendo latencia estable con contexto largo.
- Evaluacion e investigacion en hardware Tenstorrent: el repositorio sirve como referencia para medir el impacto de `bfloat4_b` en calidad (KL 0,0327, top-1 92,40 %) frente a `bf16`.
- Integracion en pipelines de Transformers: desempaquetando `bfp4-packed/` a `bf16` con `tensix_bfp.packed unpack`, se puede usar el modelo en entornos estandar para pruebas de regresion o comparativas.
- Prototipado de asistentes conversacionales en ingles y coreano: la evaluacion cubre ambos idiomas, aunque no se garantiza calidad fuera de ese conjunto.

## Benchmarks y rendimiento

Calidad de la cuantizacion (16.240 posiciones en WikiText-2 y Wikipedia en coreano):

| Carpeta | Precision | Tamano (GB) | KL media | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`; resto `bf16` | 10,556 | 0,0327 | 92,40 |

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode simple, kernels trazados, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.595 | 47,47 | 42,83 | 90,9 | 1,874 |
| `bfp4-packed/` | 2 (TP2) | 2.189 | 58,86 | 59,51 | 149,6 | 2,059 |

Paridad greedy 32/32 en 1 chip y TP2 frente al modelo base.

## Requisitos de hardware
- Hardware objetivo: NPUs Tenstorrent Tensix, en concreto Blackhole (el repositorio cita Blackhole p300c y TT-QuietBox 2). No se documenta soporte para Wormhole ni para GPU convencionales.
- Memoria: el repositorio pesa 10,6 GB en disco; no se indica VRAM ni memoria de dispositivo necesaria en la informacion disponible.
- Configuraciones medidas: 1 chip (90,9 W, 1,874 J/token) y 2 chips en TP2 (149,6 W, 2,059 J/token).
- Runtime: `tensix-runner` version `e4361257` o posterior, con `ttnn 0.83.0`.
- Opciones de despliegue: `tensix-runner run` sobre la carpeta `bfp4-packed/`; para Transformers, desempaquetar a `bf16` con `python -m tensix_bfp.packed unpack` de `tensix-bfp-gptq`.
- No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: pp512 de 2.595 tok/s (1 chip) y 2.189 tok/s (TP2); tg128 de 47,47 tok/s (d0) y 42,83 tok/s (d4096) en 1 chip; 58,86 y 59,51 tok/s en TP2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-14B-Tenstorrent-Tensix | 14B | no disponible | Apache 2.0 | Hugging Face, 0 descargas, 0 likes | Exportacion `bfloat4_b` para Tensix |
| Qwen/Qwen3-14B | 14B | no disponible en esta ficha | Apache 2.0 | Hugging Face (modelo base) | Pesos originales en `bf16`, sin empaquetado Tensix |
| Otras cuantizaciones de Qwen3-14B (GGUF, AWQ, GPTQ) | 14B | no disponible | Apache 2.0 (heredada) | ecosistema Hugging Face | Orientadas a GPU/CPU; no disponibles en la informacion proporcionada para comparar metricas |

La comparativa directa con otras exportaciones cuantizadas no esta disponible en la informacion proporcionada; la unica referencia cuantitativa es la del modelo base Qwen/Qwen3-14B mediante KL y top-1.

## Limitaciones y advertencias
- Dependencia estricta de hardware Tenstorrent Blackhole y de `tensix-runner` `e4361257` o posterior; no es ejecutable en GPU o CPU sin desempaquetar a `bf16`.
- La cuantizacion `bfloat4_b` introduce una divergencia KL media de 0,0327 y un top-1 del 92,40 %, por debajo del modelo base en `bf16`; puede degradar tareas sensibles a precision.
- La evaluacion de calidad cubre solo ingles y coreano (16.240 posiciones); no hay datos para otros idiomas, incluido el espanol.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto especificas de esta exportacion; deben consultarse en la model card de Qwen/Qwen3-14B.
- Las capacidades avanzadas de Qwen3-14B (tool calling, modo de razonamiento con etiquetas think, agentes) no estan verificadas en esta exportacion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Repositorio sin descargas ni likes en el momento de la consulta; soporte y mantenimiento no garantizados.
- Licencia Apache 2.0 heredada del modelo base; los cambios respecto al original se listan en `NOTICE`.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-14B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-14B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3-14B-Tenstorrent-Tensix/blob/main/LICENSE
- Cambios: https://huggingface.co/Xylolabs/Qwen3-14B-Tenstorrent-Tensix/blob/main/NOTICE
