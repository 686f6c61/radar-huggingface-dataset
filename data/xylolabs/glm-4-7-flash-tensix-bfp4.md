# Xylolabs/GLM-4.7-Flash-Tensix-BFP4

## Resumen

GLM-4.7-Flash-Tensix-BFP4 es una cuantizacion comunitaria del modelo zai-org/GLM-4.7-Flash, publicada por Xylolabs y empaquetada especificamente para aceleradores Tenstorrent Tensix (Blackhole, Wormhole) mediante el runtime `tensix-runner`, la libreria `tt-metal`/`ttnn` y `tt-forge`. El objetivo es ejecutar un modelo MoE de gran tamano en hardware Tenstorrent manteniendo la estructura de pesos original y reduciendo el coste de memoria mediante block floating point de 4 bits (`bfloat4_b`).

El artefacto no es un modelo nuevo ni un fine-tune: es una conversion de pesos con nombre de arquitectura `glm4_moe_lite`, derivada de GLM-4.7-Flash, que conserva la licencia MIT del modelo base y soporta generacion de texto en ingles y chino. El repositorio ocupa 20,7 GB y contiene el directorio `bfp4-packed/` con tiles empaquetados para tensores, junto con la documentacion de benchmarks y notificaciones de cambios respecto al modelo original.

Su relevancia es de nicho pero directa: permite que un GLM-4.7-Flash cuantizado se ejecute sobre placas Tenstorrent, un ecosistema alternativo a NVIDIA/AMD, y publica mediciones de throughput, potencia y energia por token que no son habituales en la comunidad. Para desarrolladores que evalúan portabilidad y eficiencia energetica, es una referencia concreta de cuantizacion bfp4 aplicada a un MoE en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `glm4_moe_lite` (derivada de GLM-4.7-Flash) |
| Parametros totales | no disponible (el recuento del repo es sin verificar; no se infiere) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las pruebas de inferencia usan `max_seq=4224`) |
| Tipos de cuantizacion | block floating point 4 bits (`bfloat4_b`) en MLA, MLP densa, MLP enrutada y MLP compartida; el resto en `bf16`/`float32` |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | `safetensors`, paquetes tile-packed en `bfp4-packed/` (formato Tenstorrent Tensix) |

## Arquitectura y entrenamiento

El modelo base es GLM-4.7-Flash, un MoE de la familia GLM4 con estructura que el propio tagging de la model card identifica como `glm4_moe_lite`. La cuantizacion aplica un esquema de block floating point de 4 bits (`bfloat4_b`) a los modulos MLA (multi-head latent attention), a la MLP densa, a la MLP enrutada y a la MLP compartida; el resto de los tensores se mantiene en `bf16` o `float32`. Los pesos se presentan empaquetados en tiles optimizados para la ejecucion en cores Tensix mediante `tt-metal`/`ttnn`.

No hay informacion sobre el entrenamiento del modelo base en la informacion proporcionada: no se dispone del numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. Si se documenta el proceso de conversion: la metodologia y los cambios respecto al modelo original estan en el fichero `NOTICE`, y la calidad de la cuantizacion se evalua con la divergencia KL media frente a BF16, con un valor de 0,093059 calculado sobre 16.288 posiciones en ingles y coreano (WikiText-2 test y Wikipedia coreana).

## Capacidades

- Generacion de texto autoregresiva mediante el pipeline `text-generation`.
- Razonamiento y generacion de codigo heredados del modelo base GLM-4.7-Flash (no se detallan capacidades adicionales en la model card).
- Funcionamiento en modo eager y modo traced en `tensix-runner`; el modo traced es el recomendado para decodificacion con kernels activados.
- Despliegue distribuido en paralelismo de tensor (TP2 y TP4) medido por el autor.
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con Transformers (>= 5.22.2) despaquetando los tiles a BF16 con `python -m tensix_bfp.packed unpack`.
- No se mencionan tool calling, modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia de texto en placas Tenstorrent: el modelo esta empaquetado para ejecutarse con `tensix-runner` sobre chips Blackhole (`p300c`); es la via directa para probar GLM-4.7-Flash fuera de GPUs NVIDIA.
- Evaluacion energetica de despliegues de LLM: el autor publica datos de vatios y julios por token (35,2 W y 3,403 J/tok en 1 chip eager), utiles para comparar eficiencia frente a otras plataformas.
- Chat y asistencia en ingles y chino: la aceptacion de ambos idiomas permite construir asistentes conversacionales bilingues sin modelos adicionales.
- Prototipado de arquitecturas MoE en hardware alternativo: al conservar la estructura `glm4_moe_lite`, sirve para validar kernels y compiladores (`tt-metal`, `ttnn`, `tt-forge`) antes de pasar a modelos mas grandes.
- Integracion en pipelines Transformers: despaquetando los tiles a BF16, el modelo puede cargarse en entornos Transformers >= 5.22.2 sobre GPU convencional.
- Benchmarking de cuantizacion bfp4: la metrica KL publicada permite reproducir y comprobar la perdida de fidelidad de la cuantizacion en tareas de generacion.
- Despliegue en paralelo de tensor para alto rendimiento: con TP4 traced se alcanzan 56,52 tok/s en decodificacion, adecuado para servicios que requieran mayor throughput por instancia.

## Benchmarks y rendimiento

Calidad de cuantizacion (frente a BF16):

| Carpeta | Formato | Tamano empaquetado (GB) | KL media vs BF16 |
| --- | --- | ---: | ---: |
| `bfp4-packed/` | MLA, dense MLP y routed/shared MLP en `bfloat4_b`; resto `bf16`/`float32` | 20,691 | 0,093059 |

Muestreo de razonamiento: 16.288 posiciones en ingles y coreano (WikiText-2 test y Wikipedia coreana). Detalles completos en `BENCHMARKS.md` del repositorio.

Rendimiento en Tenstorrent Blackhole (`p300c`, 180 W TDP, batch 1, decodificacion simple, `max_seq=4224`):

| Carpeta | Chips | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| `bfp4-packed/` | 1 | traced, `--kernels` (source 2026-12-21) | 350,83 | 44,23 | 38,67 | - | - |
| `bfp4-packed/` | 2 | traced, `--kernels` (source 2026-12-21) | 470,90 | 49,89 | 44,38 | - | - |
| `bfp4-packed/` | 1 | eager, `--kernels` (source 2026-12-19) | 353,56 | 6,74 | 7,81 | 35,2 | 3,403 |
| `bfp4-packed/` | 2 | eager, `--kernels` (source 2026-12-19) | 474,48 | 8,71 | 8,59 | - | - |
| `bfp4-packed/` | 4 | eager, `--kernels` (source 2026-12-19) | 531,96 | 8,12 | 8,05 | 149,8 | 18,341 |
| `bfp4` (TP4) | 4 | traced, `--kernels` (source 2026-12-13) | 616,40 | 56,52 | 46,78 | 164,3 | 2,926 |

Notas del autor: las filas traced usan la fuente de `tensix-runner` del 2026-12-21 (32/32 eager==traced); las filas eager usan la del 2026-12-19 (PCC minimo 0,999957 en 1 chip y 0,999934 en TP4); la fila `bfp4` TP4 usa la del 2026-12-13.

## Requisitos de hardware

- Hardware objetivo: chips Tenstorrent Blackhole `p300c` (probado en TT-QuietBox 2, 180 W TDP) y el ecosistema Tensix (`tt-metal`, `ttnn`, `tt-forge`); se mencionan Wormhole como marca del fabricante pero no hay mediciones.
- VRAM: no disponible para GPU; el despliegue documentado es sobre chips Tenstorrent y el repo pesa 20,7 GB empaquetados.
- GPU recomendadas: no disponible; el paquete `bfp4-packed/` no esta pensado para ejecutarse en GPU sin despaquetar.
- Despliegue via `tensix-runner` (v0.2.0 o superior para decodificacion traced); despaquetado a BF16 para Transformers >= 5.22.2.
- Latencia y throughput: segun la tabla anterior, 350,83-616,40 tok/s de prefill (pp512) y 6,74-56,52 tok/s de decodificacion (tg128) segun modo y numero de chips, con eficiencia de 2,926-18,341 J/tok en las filas con potencia reportada.
- No se proporcionan requisitos de RAM del host ni de almacenamiento distintos del tamano del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Xylolabs/GLM-4.7-Flash-Tensix-BFP4 | no disponible | no disponible (pruebas con `max_seq=4224`) | Ver tabla de benchmarks en Tenstorrent Blackhole | MIT | Hugging Face, 33 descargas |
| zai-org/GLM-4.7-Flash (modelo base) | no disponible | no disponible | No disponible en esta informacion | MIT | Hugging Face |
| Otras cuantizaciones de GLM-4.7-Flash | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no incluye modelos comparables con datos de parametros o rendimiento, por lo que la comparacion se limita al modelo base y no es posible cuantificar diferencias numericas fuera de laKL reportada.

## Limitaciones y advertencias

- El paquete esta optimizado para hardware Tenstorrent Tensix; no es un GGUF ni una cuantizacion generica apta para vLLM, llama.cpp u Ollama sin trabajo adicional.
- La KL media de 0,093059 frente a BF16 se calculo sobre 16.288 posiciones en ingles y coreano; la perdida de calidad en otras tareas (codigo, matematicas, contextos largos) no esta documentada.
- Solo idiomas ingles y chino: no hay soporte declarado para espanol.
- La model card no informa sobre sesgos, tasas de alucinacion ni limites de contexto del modelo base.
- No hay resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible; solo cifras de throughput y fidelidad de cuantizacion.
- Requiere `tensix-runner` >= 0.2.0 y Transformers >= 5.22.2 para el flujo documentado; versiones anteriores pueden no funcionar con los pesos empaquetados.
- Las mediciones de rendimiento estan fechadas y dependen de la revision de `tensix-runner` usada; no son necesariamente reproducibles con versiones futuras.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad del fabricante.
- La licencia MIT se hereda del modelo base y aplica al contenido del repositorio; el uso comercial esta permitido por licencia, pero no hay garantias sobre el rendimiento ni sobre exactitud en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tensix-BFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/glm-4.7-flash-tenstorrent-tensix/
- Runner del autor: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencia del modelo relacionado: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix
- Fichero de benchmarks: `BENCHMARKS.md` (incluido en el repositorio)
- Fichero de cambios y revision de origen: `NOTICE` (incluido en el repositorio)
