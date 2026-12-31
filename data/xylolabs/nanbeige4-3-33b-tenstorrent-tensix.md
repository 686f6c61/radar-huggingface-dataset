# Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix

## Resumen
Nanbeige4.3-33B-Tenstorrent-Tensix es una cuantización de los pesos de Nanbeige/Nanbeige4.3-33B publicada por Xylolabs para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El problema que resuelve es la falta de pesos optimizados para las NPU de Tenstorrent: empaqueta los tensores en el formato propio del hardware (`bfp4-packed/`) con cuantización de bloque de punto flotante (`bfloat4_b`) en atención y MLP mientras mantiene el resto en BF16. El modelo base es un transformer de 33 000 millones de parámetros orientado a generación de texto en inglés y chino, derivado de la familia Llama.

El repositorio ocupa 22,1 GB (pesos empaquetados), con una pérdida media KL de 0,0702 frente a BF16 medida sobre 16 220 posiciones de WikiText-2 y Wikipedia en coreano. Es relevante ahora sobre todo para desarrolladores que quieren ejecutar un modelo de 33B en silicio no convencional sin salir del ecosistema Apache 2.0, aunque la infraestructura de ejecución aún es experimental y de comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (familia indicada por la etiqueta `llama`) |
| Parametros totales | 33 000 millones |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` (block floating point) en atención y MLP; resto en `bf16` |
| Idiomas soportados | Inglés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados en `bfp4-packed/` (repositorio en safetensors, desempaquetable a BF16) |
| Modelo base | Nanbeige/Nanbeige4.3-33B |
| Hardware objetivo | Tenstorrent Tensix: Wormhole y Blackhole |
| Tamano del repositorio | 22,1 GB |

## Arquitectura y entrenamiento
La ficha corresponde a una cuantización posterentrenamiento, no a un modelo entrenado desde cero. Se parte de Nanbeige4.3-33B, un transformer denso de 33B parámetros, y se aplica una esquema de cuantización de bloques en punto flotante (`bfloat4_b`, equivalente a un formato de 4 bits con exponente compartido por bloque) sobre las capas de atención y MLP, dejando el resto de parámetros en BF16. Los pesos resultantes se empaquetan como tiles nativos de Tensix para su ejecución directa en las NPU de Tenstorrent.

No se dispone de información sobre la composición del dataset de entrenamiento del modelo base, el número de tokens vistos, ni sobre si se empleó RLHF o DPO. La única referencia técnica objetiva aportada por el autor es la calidad de la cuantización: KL media de 0,0702 respecto a BF16 sobre 16 220 posiciones de WikiText-2 y Wikipedia en coreano, y coincidencia greedy-32 de 30+2/32 y 31+1/32 en 1 y 2/4 chips respectivamente, con PCC por capa ≥ 0,999987 respecto a `transformers`.

## Capacidades
- Generación de texto autoregresiva en inglés y chino.
- Ejecución nativa en NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante `tensix-runner`, `tt-metal`, `ttnn` y `tt-forge`.
- Desempaquetado a BF16 mediante `tensix-bfp-gptq` para uso en otras plataformas.
- Trazado detallado de la inferencia (`--trace`) para depuración y perfilado.
- Integración como modelo `nanbeige4.3:33b` dentro del framework `oTensix`.
- Soporte de decodificación especulativa con MTP desactivada en las mediciones publicadas (raw traced decode, MTP off).
- No se documentan capacidades de tool calling, function calling, visión, audio, modo de razonamiento extendido ni agentes multi-paso.

## Casos de uso
- Inferencia de un LLM de 33B sobre silicio Tenstorrent en entornos de I+D: sustituir GPU propietarias por Blackhole wormhole para prototipado de pipelines de 33B con un coste energético certificado de 3,976 J/token en 1 chip.
- Servicio de generación en inglés y chino de nivel base 33B: el modelo mantiene calidad equivalente a BF16 (PCC ≥ 0,999987) en una fracción del espacio de memoria (22,1 GB frente a ~66 GB en BF16), apto para APIs internas con cuota moderada.
- Escalado horizontal con tensor paralelo en TT-QuietBox 2: pasar de 22,6 tok/s (1 chip) a 48,3 tok/s (4 chips) con batch 1, adecuado para throughput sostenido en entornos con presupuesto energético restringido.
- Validación de hardware Tenstorrent en CI: usar el modo `--trace` de `tensix-runner` y la coincidencia greedy-32 frente a `transformers` como test de regresión determinista en pipelines de integración de kernels.
- Punto de partida para cuantizaciones experimentales: la receta `bfloat4_b` y el flujo `tensix-bfp-gptq` sirven como plantilla para portar otros modelos de la familia Llama a Tensix.
- Desempaquetado e investigación con BF16: `python -m tensix_bfp.packed unpack` produce pesos BF16 utilizables para análisis de sensibilidad por capa, cuantización mixta o comparación de KL con métodos rivales.
- Demo y perfilado energético en ferias o prototipos: ejecución de un 33B en una caja Tenstorrent con límite de placa de 180 W y datos de potencia medidos (91,1 a 285,8 W según número de chips).

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, 180 W de placa, batch 1, trazeado plano con MTP off):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sustained tg (tok/s) | Potencia (W) | Energía (J/tok) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 711,76 | 22,62 | 21,18 | 22,92 | 91,1 | 3,976 |
| 2 | 702,24 | 37,48 | 34,59 | 38,51 | 167,5 | 4,350 |
| 4 | 627,00 | 46,05 | 42,48 | 48,29 | 285,8 | 5,918 |

Calidad de cuantización:

| Metrica | Valor |
|---|---|
| Carpeta `bfp4-packed/` | 22,092 GB |
| KL medio frente a BF16 | 0,0702 (16 220 posiciones; WikiText-2 test + Wikipedia en coreano) |
| Coincidencia greedy-32 frente a transformers | 30+2/32 (1c y 4c), 31+1/32 (2c) |
| PCC mínimo por capa | ≥ 0,999987 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización ni para el modelo base en la información proporcionada. El archivo `BENCHMARKS.md` referenciado por el autor no tiene su contenido disponible en esta ficha.

## Requisitos de hardware

- VRAM / memoria de dispositivo: 22,1 GB en formato `bfp4-packed` para el conjunto completo; ≈66 GB si se desempaqueta a BF16.
- GPU objetivo: NPU Tenstorrent Tensix, concretamente Blackhole p300c (límite de placa 180 W) y Wormhole; no se ofrecen pesos GGUF/Torch para GPU NVIDIA/AMD.
- Configuración medida: 1 chip (22,9 tok/s sostenidos), 2 chips TP2 (38,5 tok/s) y 4 chips TP4 (48,3 tok/s), todos con batch 1.
- ¿Cabe en GPU de consumo? No aplica en el formato publicado: son tiles Tensix. En su versión BF16 (~66 GB) excede cualquier GPU de consumo individual; requeriría al menos una A100 80 GB o similar.
- Opciones de despliegue: `tensix-runner` (vía `tensix-kernels` v0.4.0), framework `oTensix` (`nanbeige4.3:33b`), y ejecución de referencia en `transformers` sobre los pesos desempaquetados.
- Latencia y throughput: prefill pp512 entre 627 y 711,76 tok/s según número de chips; decode tg128 entre 22,62 y 46,05 tok/s; energía entre 3,976 y 5,918 J/token. La primera ejecución recompila kernels y es sensiblemente más lenta.
- Software requerido: TT-NN 0.83.0 (para las mediciones publicadas), `tensix-kernels` (fuente 2026-12-14), `tensix-runner` (2026-12-15/16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponible en HF |
|---|---|---:|---|---|---|
| Nanbeige4.3-33B-Tenstorrent-Tensix | 33B | no disponible | Tenstorrent Tensix (Blackhole/Wormhole) | Apache 2.0 | Si |
| Nanbeige/Nanbeige4.3-33B | 33B | no disponible | GPU (BF16) | Apache 2.0 | Si |
| Cuantizaciones GGUF/AWQ/GPTQ de modelos 33B tipo Llama | ~33B | depende del modelo base | GPU NVIDIA/AMD | según base | Si, en repositorios de terceros |

No hay datos publicados de KL, throughput ni benchmarks estándar de modelos rivales cuantizados para Tensix en la información disponible, por lo que la comparativa numérica queda limitada a las cifras propias de esta ficha.

## Limitaciones y advertencias
- El modelo solo está optimizado y empaquetado para NPU Tenstorrent; no es utilizable en GPUs sin desempaquetado previo a BF16.
- Soporte lingüístico limitado a inglés y chino; el rendimiento en castellano no está documentado.
- La cuantización `bfloat4_b` introduce degradación medible (KL 0,0702, coincidencia greedy-32 no perfecta en 2 de los cuatro casos), por lo que no es intercambiable con BF16 en tareas de alta sensibilidad numérica.
- No se documentan mitigaciones de sesgo, tasas de alucinación ni filtros de seguridad; el uso en producción exige capa de moderación propia.
- La longitud máxima de contexto no se indica en la ficha publicada; no asumir ventanas largas sin verificarlo en el modelo base.
- El proyecto es de comunidad independiente, no afiliado ni patrocinado por Tenstorrent; el soporte y la evolución de la infraestructura dependen de un único mantenedor (XylolabsInc).
- El flujo de despliegue todavía requiere compilación de kernels y versiones concretas de TT-NN, `tensix-runner` y `tensix-kernels`, lo que complica la reproducibilidad.
- Las mediciones publicadas son con batch 1 y MTP desactivado; no hay datos de rendimiento en batch alto ni con decodificación especulativa.
- El uso comercial está permitido por la Apache 2.0, pero conviene revisar el archivo `NOTICE` por posibles avisos de modificación y las marcas registradas de Tenstorrent.

## Enlaces
- https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix
- https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- https://modelzoo.xylolabs.com/m/nanbeige4.3-33b-tenstorrent-tensix/
- https://github.com/XylolabsInc/tensix-runner
- https://github.com/XylolabsInc/tensix-kernels
- https://github.com/XylolabsInc/tensix-bfp-gptq
- https://github.com/XylolabsInc/oTensix
