# Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8

## Resumen

Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8 es una conversión cuantizada de mistralai/Mistral-7B-Instruct-v0.3 publicada por Xylolabs, empaquetada específicamente para los NPU Tenstorrent Wormhole y Blackhole. El modelo conserva la arquitectura y el comportamiento del modelo base de Mistral AI (7B parámetros, transformer denso con 32.768 tokens de contexto) pero reemplaza los pesos de atención y MLP por formatos de bloque flotante Tensix (`bfloat8_b` y `bfloat4_b`) optimizados para el motor Tensix vía tt-metal y TT-NN.

La publicación incluye dos carpetas: `bfp8-packed/` (7,956 GB empaquetados, KL medio de 0,00070 frente al modelo original) y `bfp4-packed/` (4,466 GB, KL medio de 0,03221), medidos sobre 16.288 posiciones de texto en inglés y coreano. La relevancia es de nicho pero clara: permite ejecutar un 7B instruct en aceleradores Tenstorrent con `tensix-runner` y kernels propios, con rendimiento documentado en TT-QuietBox 2 (Blackhole) de hasta 72 tok/s de generación con un solo chip en BFP4 y 125 tok/s con dos chips.

Es, por tanto, una pieza de infraestructura para desarrolladores que trabajan con hardware Tenstorrent más que un modelo nuevo: no se publican idiomas, datos de entrenamiento propios ni benchmarks estándar de calidad, y el repo de 11,9 GB corresponde a los pesos empaquetados, no a un modelo distinto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Mistral-7B-Instruct-v0.3); pesos de atencion y MLP en formato de bloque flotante Tensix (`bfloat8_b` / `bfloat4_b`), resto en `bf16` |
| Parametros totales | No disponible (el conteo del repo no esta verificado por el autor; el modelo base es de 7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base declara 32.768 tokens) |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`) y BFP4 (`bfloat4_b`) con bloque flotante sobre Tensix; pesos restantes en `bf16` |
| Idiomas soportados | No disponible (los benchmarks de fidelidad KL cubren ingles y coreano) |
| Licencia | Apache 2.0 (hereda la del modelo base; modificaciones documentadas en `NOTICE`) |
| Formato de pesos | Safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`; desempaquetado a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Mistral-7B-Instruct-v0.3 de Mistral AI. No hay entrenamiento adicional con datos propios: se aplica GPTQ sobre los pesos de atención y MLP para producir tensores en formato de bloque flotante Tensix. Xylolabs publica dos variantes: BFP8, con 7,956 GB empaquetados y un KL medio de 0,00070 frente al original, y BFP4, con 4,466 GB y un KL medio de 0,03221. Las métricas de KL se calculan sobre 16.288 posiciones de WikiText-2 test e Wikipedia en coreano, con plantillas de texto plano y de chat.

El empaquetado está diseñado para `tensix-runner` y los kernels `tensix-kernels` sobre TT-NN 0.83.0. El flujo de trabajo incluye empaquetado, desempaquetado a BF16 con `tensix-bfp-gptq` y ejecución con trazas de decodificación greedy, con verificación de coincidencia frente a `transformers` (31+1/32 con un chip en BFP4 y 32/32 en el resto de configuraciones). No se documentan innovaciones de arquitectura propias del autor más allá del esquema de cuantización de bloque flotante y su integración con el stack de Tenstorrent.

## Capacidades

- Generación de texto instructiva heredada de Mistral-7B-Instruct-v0.3 (razonamiento, redacción, resumen, preguntas y respuestas).
- Ejecución de chat con plantillas conversacionales (el autor menciona pruebas de fidelidad KL con plantillas de chat, aunque no especifica la plantilla exacta).
- Compatibilidad con el ecosistema Tenstorrent: `tensix-runner`, `tensix-kernels`, `tensix-bfp-gptq` y el atajo `mistral:7b` en oTensix.
- Decodificación trazada en NPU Wormhole y Blackhole con soporte multi-chip (TP2 y TP4 documentados en Blackhole).
- Tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponibles en la información proporcionada (no se declaran capacidades adicionales sobre el modelo base).

## Casos de uso

- Inferencia de chat en TT-QuietBox 2 (Blackhole): ejecutar un modelo instructivo de 7B de forma local con `tensix-runner`, obteniendo 72 tok/s de generación en un chip y 125 tok/s con dos chips en BFP4. Adecuado para prototipos y demostraciones de NPU.
- Servicios de generación en edge con límite de potencia: la variante BFP8 con 7,956 GB y 1,605 J/tok (un chip) o 1,584 J/tok (dos chips) encaja en despliegues con presupuesto térmico estricto de 82-208 W medidos en p300c.
- Evaluación de cuantización de bloque flotante: comparar BFP4 frente a BFP8 usando la tabla de KL publicada (0,03221 frente a 0,00070) para decidir si el ahorro de 3,5 GB compensa la pérdida de fidelidad en tareas concretas.
- Integración en pipelines de agentes de código: el modelo card incluye un prompt directo para que un agente de programación descargue y ejecute el modelo con `tensix-runner`, útil para automatizar entornos de evaluación.
- Investigación sobre hardware alternativo: reproducir curvas de throughput (pp512, tg128, d4096) en configuraciones de 1, 2 y 4 chips para caracterizar escalado de tensor parallel en Blackhole.
- Desempaquetado y fine-tuning ligero: usar `tensix-bfp-gptq` para recuperar BF16 (`bfp4-bf16`) y continuar entrenamiento o evaluación fuera de NBU con `transformers`.

## Benchmarks y rendimiento

Calidad de la cuantización (KL medio frente al modelo original, 16.288 posiciones):

| Carpeta | Formato atención/MLP | Tamaño empaquetado (GB) | KL medio |
|---|---|---:|---:|
| `bfp4-packed/` | `bfloat4_b`, resto `bf16` | 4,466 | 0,03221 |
| `bfp8-packed/` | `bfloat8_b`, resto `bf16` | 7,956 | 0,00070 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, límite de placa 180 W, batch 1, decodificación trazada sin MTP):

| Carpeta | Chips | pp512 tok/s | tg128 tok/s | d4096 tok/s | Estable tok/s | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.276,13 | 72,07 | 69,33 | 82,47 | 82,0 | 0,995 |
| `bfp4-packed/` | 2 | 5.706,69 | 125,54 | 108,36 | 133,62 | 149,3 | 1,118 |
| `bfp4-packed/` | 4 | 8.029,99 | 124,11 | 119,51 | 126,84 | 208,0 | 1,640 |
| `bfp8-packed/` | 1 | 2.160,43 | 43,47 | 38,73 | 53,81 | 86,3 | 1,605 |
| `bfp8-packed/` | 2 | 5.006,02 | 90,87 | 81,31 | 94,42 | 149,6 | 1,584 |
| `bfp8-packed/` | 4 | 7.260,29 | 107,32 | 96,91 | 113,42 | 245,5 | 2,165 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) de calidad en la información disponible. Las mediciones de rendimiento corresponden a `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; las trazas greedy coinciden con `transformers` en 31+1/32 posiciones (1 chip, BFP4) y 32/32 (2 chips BFP4 y 1, 2, 4 chips BFP8).

## Requisitos de hardware

- VRAM equivalente en NPU: 4,466 GB de pesos empaquetados en BFP4 y 7,956 GB en BFP8; el espacio de trabajo adicional (KV cache y buffers) no está documentado.
- GPU: no procede; el modelo está empaquetado para NPU Tenstorrent Wormhole y Blackhole con TT-NN 0.83.0. No está confirmado que cargue en GPUs NVIDIA mediante `vLLM` o similares.
- Cuantización BFP4 con un chip Blackhole: 72,07 tok/s en tg128 y 82,47 tok/s estables; dos chips escalan a 125,54 tok/s; cuatro chips quedan limitados a 124,11 tok/s.
- Consumo: 82,0 W (1 chip, BFP4) a 245,5 W (4 chips, BFP8), dentro del límite de doble placa de 180 W por chip.
- Opciones de despliegue: `tensix-runner` (recomendado por el autor), `tensix-kernels` v0.4.0, oTensix (atajo `mistral:7b`), y `tensix-bfp-gptq` para desempaquetar a BF16 y usar `transformers`.
- No cabe en GPU consumer por formato: los tensores `bfloat8_b` / `bfloat4_b` no son consumibles por `llama.cpp`, Ollama, vLLM o TGI sin desempaquetado previo a BF16 (lo que ocuparía ~14-15 GB y volvería a requerir GPU de gama alta o varias consumer).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formatos de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8 (este) | 7B (no verificado) | no disponible | `bfloat8_b`, `bfloat4_b` + `bf16` | Apache 2.0 | 10 descargas, 0 likes; repo 11,9 GB |
| mistralai/Mistral-7B-Instruct-v0.3 (base) | 7B | 32.768 | `safetensors` `bf16` | Apache 2.0 | ampliamente adoptado |
| Cuantizaciones GGUF / GPTQ / AWQ del mismo Mistral-7B v0.3 | 7B | 32.768 | GGUF, GPTQ, AWQ | según autor | amplia disponibilidad comunitaria |
| Modelos Tenstorrent Tensix para Wormhole/Blackhole de otros autores | no disponible | no disponible | BFP/BF16 | según autor | no disponible en la información |

La comparación estricta de fragmentos comunitarios Tenstorrent no está disponible en la información proporcionada; las alternativas viables son el modelo base en `transformers` y las cuantizaciones GGUF habituales, que sacrifican la ejecución nativa en NPU.

## Limitaciones y advertencias

- Es un modelo cuantizado post-entrenamiento: el BFP4 introduce una divergencia media de KL de 0,03221, palpable en tareas de razonamiento y código delicado; BFP8 (0,00070) es preferible cuando la fidelidad importa.
- El autor no declara idiomas soportados más allá de la evaluación KL en inglés y coreano; cualquier uso en otros idiomas (incluido el castellano) hereda la cobertura del Mistral-7B-Instruct-v0.3 base y no está verificada.
- No hay benchmarks de calidad (MMLU, HumanEval, GSM8K) ni datos de parámetros verificados; el conteo del repo es 11,9 GB de pesos empaquetados, no número de parámetros.
- Renombrado y compatibilidad: el repo mezcla nomenclatura `BFP8` en el nombre y carpetas `bfp8-packed/` y `bfp4-packed/`; asegurarse de la variante antes de descargar.
- Hardware propietario: depende de Tenstorrent Wormhole/Blackhole y de TT-NN 0.83.0; no es portable a GPUs sin desempaquetado previo con `tensix-bfp-gptq`.
- Licencia Apache 2.0 heredada del base: permite uso comercial, pero las modificaciones están registradas en `NOTICE` y los términos de Tenstorrent (marcas registradas) no cubren este proyecto, que es independiente y sin afiliación.
- La cuantización BFP4 con un chip Blackhole registró 31+1/32 coincidencias greedy con `transformers`, lo que indica una discrepancia ocasional de token en decodificación codiciosa.
- Riesgo de alucinación heredado del base, no mitigado por la cuantización; no hay datos de robustez o desalineación.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels (rama v0.4.0)
- Cuantización y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
