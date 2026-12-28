# Xylolabs/Mistral-7B-Instruct-v0.3-Tensix-BFP8

## Resumen

Mistral-7B-Instruct-v0.3-Tensix-BFP8 es una version cuantizada en punto flotante de bloque (BFP8) del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, empaquetada por Xylolabs especificamente para aceleradores Tenstorrent Wormhole y Blackhole (nucleos Tensix). El repositorio redistribuye los pesos en dos carpetas: `bfp4-packed/` (BFP4, con atencion y MLP en `bfloat4_b` y el resto en `bf16`, 4,466 GB empaquetados) y `bfp8-packed/` (BFP8, atencion y MLP en `bfloat8_b` y el resto en `bf16`, 7,956 GB). El identificador del repositorio menciona BFP8, aunque el paquete incluye ambas variantes.

El modelo hereda la arquitectura de Mistral-7B-Instruct-v0.3: transformer decoder denso de aproximadamente 7.300 millones de parametros con ventana de contexto de 32.768 tokens. La cuantizacion BFP8 reporta una divergencia KL media de 0,00070 sobre 16.288 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), mientras que BFP4 sube a 0,03221.

Su relevancia es de nicho: permite ejecutar Mistral-7B-Instruct sobre NPU de Tenstorrent con drivers `tt-metal`/`ttnn` mediante el runner `tensix-runner`, con吞吐 reportados de hasta 2.276 pp512 y 72,07 tg128 tokens por segundo en un solo chip Blackhole p300c en BFP4. Es un proyecto comunitario independiente, no afiliado a Tenstorrent, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso (hereda la arquitectura de Mistral-7B-Instruct-v0.3) |
| Parametros totales | Aproximadamente 7.300 millones (modelo base Mistral-7B-Instruct-v0.3) |
| Parametros activos | No es MoE (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredado de Mistral-7B-Instruct-v0.3) |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en atencion y MLP, `bf16` en el resto) y BFP8 (`bfloat8_b` en atencion y MLP, `bf16` en el resto) |
| Idiomas soportados | No disponible en la model card; la evaluacion KL cubre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` empaquetados para TT-NN (`bfp4-packed/`, `bfp8-packed/`); desempaquetado a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder denso de Mistral AI con ventana de contexto de 32K tokens. Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento de tipo block floating point (BFP) sobre las matrices de atencion y MLP, manteniendo el resto de pesos en `bf16`. El empaquetado esta disenado para los nucleos Tensix de Tenstorrent (Wormhole y Blackhole), con formatos nativos `bfloat4_b` y `bfloat8_b`.

Los datos de entrenamiento originales corresponden a Mistral-7B-Instruct-v0.3 (no detallados en la model card de este repositorio). La validacion de la cuantizacion se realizo midiendo la divergencia KL frente al modelo original en `bf16` sobre 16.288 posiciones de WikiText-2 test y Wikipedia en coreano, tanto en formato plano como con plantilla de chat. Adicionalmente, se reporta que la decodificacion greedy con 32 tokens coincide con `transformers` en la configuracion BFP8 (1, 2 y 4 chips) y en BFP4 con 2 chips (en BFP4 a 1 chip coinciden 31 de 32 posiciones).

## Capacidades

- Generacion de texto autoregresiva con plantilla de chat (Instruct/Roleplay) heredada de Mistral-7B-Instruct-v0.3.
- Razonamiento y generacion de codigo y matematicas heredadas del modelo base (sin benchmarks publicados en este repositorio).
- Soporte multilingue limitado al del modelo base; la model card no declara lista de idiomas, solo evaluación en ingles y coreano.
- Ejecucion en hardware Tenstorrent Blackhole y Wormhole mediante `tensix-runner` y kernels `tt-metal`/`ttnn`.
- Dos perfiles de calidad/ memoria intercambiables: BFP8 (mayor fidelidad, hasta 7,956 GB) y BFP4 (menor huella, 4,466 GB, con mayor divergencia KL).
- Desempaquetado a BF16 para inferencia con `transformers` mediante `tensix-bfp-gptq`.
- Decodificacion en modo trazado (plain traced decode); la model card indica MTP off en las mediciones.

## Casos de uso

- Prototipado y evaluacion de NPU Tenstorrent: desplegar Mistral-7B-Instruct en Blackhole o Wormhole para medir latencia, consumo (W por token) y throughput en el propio hardware antes de decidir una implementacion en produccion.
- Investigacion de cuantizacion block floating point: usar la pareja BFP4/BFP8 del mismo modelo para estudiar el impacto de la precision en la divergencia KL (0,03221 frente a 0,00070) sobre tareas reales de generacion.
- Inferencia energéticamente eficiente en borde: los datos reportan 82,0 W y 0,995 J/token en BFP4 a 1 chip Blackhole p300c, lo que permite desplegar un asistente de chat local con restricciones de consumo.
- Servicio de chat multilingue interno en ingles y coreano: la evaluacion KL cubre ambos idiomas, lo que da una cota razonable de fidelidad para asistentes conversacionales en esos idiomas.
- Validacion de consistencia transformers frente a TT-NN: usar el script de comparacion greedy-32 de `tensix-runner` como test de regresion cuando se actualicen `tensix-kernels` o la version de TT-NN (0.83.0).
- Banco de pruebas de escalado de paralelismo tensorial: los datos de 1, 2 y 4 chips Blackhole permiten evaluar el balanceo entre throughput (125,54 tg128 en 2 chips BFP4 frente a 124,11 en 4 chips) y consumo.
- Generacion de codigo asistida en entornos con NPU dedicado: aprovechar las capacidades de Mistral-7B-Instruct-v0.3 en un servidor con Blackhole cuando se quiera liberar VRAM de GPU para otros workloads.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se proporcionan metricas de rendimiento de hardware y fidelidad:

| Configuracion | Chips | pp512 | tg128 | d4096 | Steady (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` Blackhole p300c | 1 | 2.276,13 | 72,07 | 69,33 | 82,47 | 82,0 | 0,995 |
| `bfp4-packed/` TT-QuietBox 2 | 2 | 5.706,69 | 125,54 | 108,36 | 133,62 | 149,3 | 1,118 |
| `bfp4-packed/` TT-QuietBox 2 | 4 | 8.029,99 | 124,11 | 119,51 | 126,84 | 208,0 | 1,640 |
| `bfp8-packed/` Blackhole p300c | 1 | 2.160,43 | 43,47 | 38,73 | 53,81 | 86,3 | 1,605 |
| `bfp8-packed/` TT-QuietBox 2 | 2 | 5.006,02 | 90,87 | 81,31 | 94,42 | 149,6 | 1,584 |
| `bfp8-packed/` TT-QuietBox 2 | 4 | 7.260,29 | 107,32 | 96,91 | 113,42 | 245,5 | 2,165 |

Notas de la medicion: Blackhole p300c con limite de placa de 180 W, batch 1, decodificacion trazada simple (MTP off), `tensix-runner` (fuente de 2026-12-13 a 2026-12-17) con `tensix-kernels` sobre TT-NN 0.83.0. Coincidencia greedy-32 frente a `transformers`: 31+1/32 en 1 chip BFP4 y 32/32 en 2 chips BFP4 y en 1, 2 y 4 chips BFP8.

Metricas de fidelidad de cuantizacion:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`; resto `bf16` | 4,466 | 0,03221 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto `bf16` | 7,956 | 0,00070 |

KL medida sobre 16.288 posiciones en ingles y coreano (WikiText-2 test y Wikipedia coreana), en formato plano y con plantilla de chat.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Blackhole (p300c, limite de placa 180 W) y Wormhole (nombrados en la model card), en configuraciones de 1, 2 y 4 chips (TT-QuietBox 2 para las pruebas multi-chip).
- Tamano de los pesos empaquetados: 4,466 GB en BFP4 y 7,956 GB en BFP8; el repositorio completo ocupa 11,9 GB. La model card no da cifras de VRAM ni de memoria de dispositivo necesaria.
- No aplica VRAM de GPU: el despliegue se hace sobre NPU Tenstorrent con `tt-metal`/`ttnn` (TT-NN 0.83.0 en las mediciones). No se menciona soporte para GPU consumer (RTX 4090, etc.).
- Opciones de despliegue: `tensix-runner` (v0.3.0 de `tensix-kernels` recomendado) con los paquetes `bfp4-packed/` o `bfp8-packed/`; tambien es posible desempaquetar a BF16 con `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack ...`) y usarlo con `transformers` en una maquina con memoria suficiente.
- Throughput y latencia medidos: ver tabla de benchmarks (por ejemplo, 72,07 tg128 a 1 chip en BFP4 y 43,47 tg128 a 1 chip en BFP8; 125,54 tg128 a 2 chips en BFP4).
- Consumo: 82,0 W a 1 chip BFP4 y 208,0 W a 4 chips BFP4; 0,995 J/token a 1 chip BFP4 frente a 1,605 J/token a 1 chip BFP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Hardware objetivo | Licencia | Calidad reportada |
|---|---|---|---|---|---|---|
| Xylolabs Mistral-7B-Instruct-v0.3-Tensix-BFP8 | ~7.300 M | 32.768 | BFP4 y BFP8 empaquetados para TT-NN | Tenstorrent Wormhole/Blackhole | Apache 2.0 | KL 0,00070 (BFP8) y 0,03221 (BFP4) |
| mistralai/Mistral-7B-Instruct-v0.3 | ~7.300 M | 32.768 | BF16 original | GPU/NPU genericos | Apache 2.0 | Referencia de bf16 |
| Versiones GGUF cuantizadas de Mistral-7B-Instruct-v0.3 | ~7.300 M | 32.768 | Q4_K_M, Q8_0, etc. | CPU/GPU con llama.cpp | Apache 2.0 (heredada) | No disponible en esta informacion |
| Versiones GPTQ/AWQ de Mistral-7B-Instruct-v0.3 | ~7.300 M | 32.768 | INT4/INT8 grupo | GPU CUDA | Apache 2.0 (heredada) | No disponible en esta informacion |

No se han aportado datos comparativos de otros repositorios; la comparativa se limita a variantes del mismo modelo base. La model card menciona un archivo `BENCHMARKS.md` con "full details and rivals", cuyo contenido no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos del modelo base Mistral-7B-Instruct-v0.3 no documentados en esta model card; riesgo de alucinacion inherente a modelos densos de 7B.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,03221, mas de 45 veces superior a la de BFP8 (0,00070); en pruebas greedy de 32 tokens, BFP4 a 1 chip difiere del original en una posicion. Para tareas sensibles a la fidelidad, usar BFP8.
- La evaluacion de fidelidad solo cubre ingles y coreano; no hay datos para el resto de idiomas, incluido el espanol.
- Los pesos estan empaquetados para TT-NN; no son cargables directamente con `transformers` sin desempaquetar a BF16 con `tensix-bfp-gptq`.
- Dependencia estricta de versiones: `tensix-kernels` v0.3.0 y TT-NN 0.83.0 en las mediciones; las actualizaciones pueden alterar la coincidencia con `transformers`.
- Las mediciones se realizan con batch 1 y MTP off; el throughput con batch mayor o con MTP no esta caracterizado.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base, con modificaciones anotadas en el archivo `NOTICE` del repositorio; no hay restricciones adicionales conocidas para uso comercial, pero el `NOTICE` debe conservarse.
- El repositorio tiene un uso muy bajo (17 descargas, 0 likes) y se actualizo el 2026-12-28; el soporte y mantenimiento no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tensix-BFP8
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (desempaquetado a BF16): https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks citado en la model card: `./BENCHMARKS.md` (en el repositorio de Hugging Face)
