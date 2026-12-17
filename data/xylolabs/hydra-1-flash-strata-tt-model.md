# Xylolabs/hydra-1-flash-Strata-tt-model

## Resumen

hydra-1-flash-Strata-tt-model es un paquete de despliegue comunitario publicado por Xylolabs que permite ejecutar el modelo perplexity-ai/hydra-1-flash (un MoE de 321B parametros y 45 capas) sobre hardware Tenstorrent Blackhole P300x2, concretamente en una configuracion de 4 chips en anillo 1x4 (TT-QuietBox 2). No contiene pesos propios: actua como manifiesto y conjunto de scripts que cargan los pesos originales desde el repositorio upstream y los sirven mediante el stack tt-strata, tensix-runner y tensix-kernels sobre ttnn 0.83.0.

El modelo subyacente es un transformer de mezcla de expertos orientado a generacion de texto, con un contexto efectivo de 4.224 tokens en esta configuracion y soporte de un solo usuario concurrente (`max_num_seqs: 1`). La relevancia de este paquete es que demuestra una ruta de inferencia funcional para modelos MoE de gran tamano en aceleradores Tenstorrent, un ecosistema alternativo a GPU, con paralelismo tensor y de expertos (TP4+EP4) sobre 4 chips.

Es un port experimental de la comunidad, no afiliado a Tenstorrent, con licencia MIT para los pesos upstream y Apache-2.0 para los scripts del bundle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 45 capas |
| Parametros totales | 321B |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens |
| Tipos de cuantizacion | no disponible (pesos cargados desde upstream; store EP4 local de ~200 GB) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos upstream); Apache-2.0 (scripts y servidor del bundle) |
| Formato de pesos | no disponible (carga desde upstream `0932da0b0130`; store local EP4 en NVMe) |

## Arquitectura y entrenamiento

El modelo base, perplexity-ai/hydra-1-flash, es un transformer de mezcla de expertos con 321B parametros totales y 45 capas. En esta configuracion se ejecuta con paralelismo tensor de 4 vias y paralelismo de expertos de 4 vias (TP4+EP4) repartido entre 4 chips Blackhole p300c en un anillo FABRIC_1D_RING. La inferencia utiliza decodificacion trazada simple (plain traced decode) con MTP desactivado, sobre ttnn 0.83.0.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo upstream. El paquete de Xylolabs no modifica los pesos: solo aporta el runtime de despliegue. La paridad numerica frente a una referencia CPU en FP32 se reporta con cosine de 0.994100 en la capa L44 y PCC de logits de 0.995206 sobre un vocabulario de 154.880 tokens, con coincidencia top-1 y 4 de 5 solapamiento top-5.

## Capacidades

- Generacion de texto en modo conversacional de un solo turno por peticion, con contexto de 4.224 tokens.
- Razonamiento y generacion de codigo heredados del modelo base hydra-1-flash (no verificados en esta configuracion).
- Servidor compatible con la API de OpenAI (se reportan 10 de 10 comprobaciones en vivo superadas).
- Ejecucion en un solo usuario concurrente (`max_num_seqs: 1`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking en esta configuracion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de modelos MoE de gran tamano en aceleradores Tenstorrent: el paquete permite medir TTFT, throughput de prefill y decode, y consumo energetico (192,2 W, 6,777 J/token) en un QuietBox 2 sin necesidad de GPU.
- Prototipado de asistentes de texto de un solo usuario: con `max_num_seqs: 1` y 4.224 tokens de contexto, es adecuado para demos interactivas y pruebas de concepto donde no se requiere concurrencia.
- Investigacion sobre paralelismo de expertos: la configuracion TP4+EP4 sobre 4 chips sirve como referencia reproducible para estudiar el reparto de expertos y el coste de comunicacion en anillo.
- Validacion de paridad numerica: los scripts permiten comparar logits frente a una referencia CPU en FP32, util para verificar portes de kernel y operadores.
- Benchmarking energetico: la medicion con hwmon a 4 Hz sobre 4 chips facilita estudios de eficiencia (J/token) frente a soluciones GPU.
- Integracion en pipelines internos mediante la API compatible con OpenAI que expone `tt-model serve` en el puerto 20000, para tareas de generacion de texto de baja concurrencia.

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | Prefill (tok/s) | Decode (tok/s/usuario) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p300x2 | 512 | 128 | 1 | 2.318,0 | 220,84 | 28,36 | 192,2 | 6,777 |

Medido en TT-QuietBox 2 (4 x Blackhole p300c, 1x4 FABRIC_1D_RING, 125 W TDP por chip), batch 1, decodificacion trazada simple (MTP desactivado), ttnn 0.83.0, potencia hwmon a 4 Hz sumada sobre 4 chips. En la variante d4096 se reportan 27,57 tok/s y 199,1 W, con 27,82 GiB por chip.

No se han publicado resultados de benchmarks de tareas downstream (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- 4 chips Tenstorrent Blackhole p300c en anillo 1x4 (TT-QuietBox 2 o 2 x p300c), con 128 GB GDDR6 en total y 27,82 GiB por chip en la variante d4096.
- Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0 y SFPI 7.96.0 (el `install.sh` lo provisiona en el venv si la toolchain del host difiere).
- Almacenamiento NVMe de ~200 GB para el store EP4 local en el primer arranque, salvo que se pase `--store`.
- Tiempo de carga en frio de aproximadamente 138 s.
- No cabe en GPU de consumo: requiere hardware Tenstorrent Blackhole.
- Despliegue mediante `tt-model` (tt-model-manager): `tt-model pull`, `tt-model serve --port 20000`, `tt-model check` y `tt-model stop`. Se menciona vLLM en las etiquetas del repositorio, pero el quickstart usa tt-model.
- Latencia y throughput: TTFT de 2.318 ms, prefill de 220,84 tok/s y decode de 28,36 tok/s con un usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hydra-1-flash-Strata-tt-model | 321B MoE (45 capas) | 4.224 tokens | 4 x Blackhole p300c | MIT (pesos) / Apache-2.0 (scripts) | Hugging Face, 0 descargas |
| perplexity-ai/hydra-1-flash | 321B MoE (45 capas) | no disponible | GPU (segun upstream) | MIT | Hugging Face (upstream) |
| Otros MoE de ~300B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo upstream, ya que no se dispone de datos de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere exactamente 4 chips Blackhole en anillo 1x4; no es portable a GPU ni a configuraciones menores.
- El primer arranque construye un store EP4 local de ~200 GB en NVMe si no se especifica `--store`.
- Solo texto, un usuario concurrente (`max_num_seqs: 1`) y contexto de 4.224 tokens; la carga en frio tarda ~138 s.
- Port comunitario experimental: no se han ejecutado suites completas de tareas downstream.
- Riesgo de alucinacion y sesgos del modelo base: no evaluados en esta configuracion.
- Restricciones de licencia: los pesos mantienen MIT con copyright de Perplexity AI; los scripts del bundle son Apache-2.0 con copyright de Jiyong Youn y Xylolabs Inc.
- Proyecto independiente no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se documentan idiomas soportados ni tipos de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/hydra-1-flash-Strata-tt-model
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- tt-strata: https://github.com/XylolabsInc/tt-strata/tree/d84642e0303c7e52199ed78c7a631ee2158849b5
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/4643e3a330d8e5e4f9b9e2ecf6ba9015f36c9fa6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/d402c27338b8f267a45f9dcf790f3bef5800e62b
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio de assets: https://github.com/XylolabsInc/tensix-bfp-gptq
