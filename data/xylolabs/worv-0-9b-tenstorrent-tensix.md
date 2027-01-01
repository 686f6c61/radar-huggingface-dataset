# Xylolabs/WoRV-0-9B-Tenstorrent-Tensix

## Resumen

WoRV-0-9B-Tenstorrent-Tensix es un paquete de pesos (formato tt-model v6) que permite ejecutar el decodificador de texto de WoRV-0-9B, un fine-tune de Qwen3.5-9B orientado al control de robots, sobre hardware Tenstorrent Blackhole. Lo publica Xylolabs y no es un modelo nuevo, sino una exportación optimizada del modelo base `worv-ai/WoRV-0-9B` para el stack TT-NN de Tenstorrent.

El paquete sustituye 248 proyecciones del decodificador por tiles BFP8 transpuestos, mientras que el embedding y la LM head se mantienen en BF16. La exportación ocupa 12.840 GB repartidos en 34 shards de safetensors, con 527 tensores BF16 sin modificar. La cuantización BFP8 reduce el peso en memoria con una pérdida mínima de precisión frente al original (KL media de 0,000636 nats y 98,60 % de acuerdo top-1).

Su relevancia actual es que ofrece una vía concreta para desplegar un modelo de 9B en aceleradores Blackhole (P150) con decodificación greedy y un perfil por defecto de 4.224 tokens de contexto, sin depender de CUDA. El perfil de un chip reporta 2.822,67 tokens/s en prefill (pp512) y entre 50,95 y 53,95 tokens/s en decodificación, con 74,3 W y 1,377 J/token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (fine-tune de Qwen3.5-9B) |
| Parametros totales | 9B (según nombre del modelo; el paquete contiene 248 proyecciones BFP8 y 527 tensores BF16) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens en el perfil por defecto (un P150, una secuencia) |
| Tipos de cuantizacion | BFP8 en proyecciones del decoder; BF16 en embedding y LM head |
| Idiomas soportados | no disponibles (los benchmarks de precisión cubren inglés y coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (34 shards, directorio `bfp8-packed/`, 12.840 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es WoRV-0-9B, un fine-tune de Qwen3.5-9B para control de robots que recibe texto y genera texto. Esta ficha no dispone de detalles sobre el dataset de entrenamiento, el número de tokens, la composición del corpus ni si se aplicaron técnicas de RLHF o DPO en el modelo base; esos datos corresponden a la model card de `worv-ai/WoRV-0-9B`, no incluida aquí.

La innovación de este paquete es la exportación para Tenstorrent: las proyecciones del decodificador se almacenan como tiles BFP8 transpuestos que consume el runner de `tensix-kernels`, mientras que el embedding y la LM head permanecen en BF16. El instalador fija TT-NN 0.83.0, Python 3.12, `tensix-runner` y `tensix-kernels` a la pila de benchmarks. El servidor usa decodificación greedy y escucha en loopback por defecto; la primera arranque compila kernels y hace warm-up antes de exponer el endpoint de salud.

## Capacidades

- Generación de texto a partir de prompts de texto (pipeline `text-generation`).
- Aplicaciones de control de robotsheredadas del fine-tune base WoRV-0-9B.
- Servidor compatible con la API de chat de OpenAI (`/v1/chat/completions`) con decodificación greedy.
- Ejecución multi-chip: perfiles de 1, 2 o 4 chips; el perfil de cuatro chips usa un descriptor de malla 1×4 incluido.
- Soporte de contexto de hasta 4.224 tokens en el perfil por defecto de un P150.
- Capacidades multilingües: no disponibles (los benchmarks de precisión usan texto en inglés y coreano).
- Tool calling, modo thinking, visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Control de robots en el borde: el modelo base está entrenado para control robótico; este paquete permite ejecutarlo en hardware Tenstorrent Blackhole de bajo consumo (74,3 W en el perfil de un chip), adecuado para estaciones o robots con restricciones térmicas.
- Servicio de generación de texto en infraestructura Tenstorrent: el servidor expone una API compatible con OpenAI, por lo que se puede integrar como backend alternativo a GPU en un servicio interno con los 4.224 tokens de contexto del perfil por defecto.
- Evaluación y benchmarking de hardware Blackhole: el paquete incluye un perfil medido (TTFT de 181,4 ms, pp512 de 2.822,67 tokens/s, tg128 de 52,14 tokens/s a d0 y 50,95 a d4096), lo que lo convierte en una referencia reproducible para comparar configuraciones de chips y mallas.
- Despliegue en entornos sin CUDA: al fijar TT-NN, Python 3.12 y los repositorios de kernels, permite montar un entorno Linux x86-64 con hardware Blackhole sin dependencias de NVIDIA.
- Inferencia de baja latencia en una sola máquina: la decodificación greedy con 32 pasos verificados y un TTFT de 181,4 ms para 512 tokens es adecuada para tareas interactivas de respuesta corta.
- Validación de cuantización BFP8: la exportación incluye métricas de fidelidad (KL media de 0,000636 nats, 98,60 % de acuerdo top-1 y PCC por capa de al menos 0,99996), útil para equipos que quieran evaluar el impacto de BFP8 antes de adoptarlo en otros modelos.

## Benchmarks y rendimiento

Rendimiento del perfil por defecto (un P150, una secuencia, 64 MiB de trace; tasas en mediana de tokens/s):

| Perfil | Chips | TTFT (ms) | pp512 | tg128 d0 | tg128 d4096 | tg512 d0 | W | J/token |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| P150 | 1 | 181,4 | 2.822,67 | 52,14 | 50,95 | 53,95 | 74,3 | 1,377 |

Precisión frente al modelo original en BF16 (16.312 posiciones de texto en inglés y coreano, en modo normal y chat):

| Build | KL media (nats) | Acuerdo top-1 |
|---|---:|---:|
| Proyecciones BFP8, embedding y head en BF16 | 0,000636 | 98,60 % |

En un chip Blackhole, los 32 pasos greedy del test de release coinciden con el original y la PCC de salida por capa es de al menos 0,99996. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware: sistema Tenstorrent Blackhole; el perfil de referencia usa un P150. Se admiten perfiles de 1, 2 o 4 chips con los dispositivos visibles correspondientes.
- Sistema operativo: Linux x86-64.
- Memoria: la exportación ocupa 12.840 GB en disco (12.840.377.963 bytes en `bfp8-packed/`); la VRAM necesaria en el dispositivo no está indicada en la información disponible.
- GPU consumer (RTX 4090, etc.): no aplica; el paquete está orientado a aceleradores Tenstorrent, no a CUDA.
- Despliegue: servidor propio de `tensix-runner` sobre TT-NN 0.83.0 y Python 3.12, con kernels de `tensix-kernels`. No se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Consumo y latencia: 74,3 W y 1,377 J/token en el perfil de un chip; TTFT de 181,4 ms para 512 tokens; decodificación de 50,95 a 53,95 tokens/s según la profundidad del contexto (d0 a d4096).
- Arranque: la primera ejecución compila kernels y hace warm-up de decodificación antes de que el endpoint de salud esté listo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Ejecución | Notas |
|---|---|---|---|---|---|
| WoRV-0-9B-Tenstorrent-Tensix (este) | 9B | 4.224 tokens (perfil por defecto) | Apache-2.0 | Tenstorrent Blackhole (P150, 1–4 chips) | BFP8 en proyecciones, BF16 en embedding y head; 50,95–53,95 tokens/s en decodificación |
| worv-ai/WoRV-0-9B (base) | 9B | no disponible | Apache-2.0 | CUDA / BF16 | Modelo original en BF16; el paquete Tenstorrent tiene KL media de 0,000636 frente a él |
| Qwen3.5-9B (arquitectura de origen) | 9B | no disponible | no disponible | CUDA / BF16 | Arquitectura base del fine-tune WoRV; no se dispone de sus especificaciones en esta ficha |

## Limitaciones y advertencias

- No es un modelo nuevo: es una exportación del decodificador de WoRV-0-9B. Cualquier limitación del modelo base (sesgos, alucinaciones, calidad en dominios ajenos al control robótico) se hereda.
- La decodificación del servidor es greedy; no se documenta ajuste de temperatura ni muestreo en el paquete.
- El contexto del perfil por defecto es de 4.224 tokens; no se indica si existen perfiles con mayor longitud de contexto.
- Idiomas soportados no documentados; los benchmarks de precisión solo cubren inglés y coreano.
- Restricciones de licencia: Apache-2.0, uso comercial permitido; el NOTICE y LICENSE del paquete deben revisarse junto con la licencia del modelo base.
- Dependencia estricta del stack Tenstorrent: Linux x86-64, hardware Blackhole, TT-NN 0.83.0 y Python 3.12. No hay soporte documentado para GPU CUDA ni para CPU.
- El perfil de cuatro chips requiere el descriptor de malla 1×4 incluido y los dispositivos visibles correctos.
- El servidor escucha en loopback por defecto; exponerlo en red requiere configuración explícita.
- La primera ejecución tiene un coste de compilación de kernels y warm-up; no se indica la duración.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinación y sesgos: no hay datos específicos publicados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WoRV-0-9B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/worv-ai/WoRV-0-9B/tree/e68921399c2fa5dc4192989da80001312ca2a0d0
- Model card del base: https://huggingface.co/worv-ai/WoRV-0-9B/blob/e68921399c2fa5dc4192989da80001312ca2a0d0/README.md
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Procedimiento de benchmarks y ejecuciones individuales: BENCHMARKS.md (incluido en el repositorio)
- Licencia y avisos del paquete: LICENSE y NOTICE (incluidos en el repositorio)
