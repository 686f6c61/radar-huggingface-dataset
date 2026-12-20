# Xylolabs/INTELLECT-4-Strata-tt-model

## Resumen

INTELLECT-4-Strata-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo base PrimeIntellect/INTELLECT-4 sobre hardware Tenstorrent Blackhole (configuración P300x2, cuatro chips en anillo 1x4). No se trata de un modelo nuevo: el repositorio no almacena pesos, sino scripts, configuración y un almacén local cuantizado con el que el runtime `tt-model` carga los pesos originales desde el repositorio upstream de PrimeIntellect.

El modelo subyacente es un transformer MoE de 284.300 millones de parámetros con arquitectura `deepseek_v4`, 43 capas, 256 expertos enrutados con top-6 más un experto compartido, atención híbrida (sliding window, CSA y HCA) y Sinkhorn mHC de cuatro flujos. La contribución de Xylolabs es la capa de serving: cuantización Strata `MCKP_2.95`, particionado TP4+EP4 entre los cuatro chips y un formato de shards `.bh_ep4.bin` que ocupa aproximadamente 27,32 GiB por chip.

Su relevancia es acotada pero clara: demuestra que un MoE de casi 300.000 millones de parámetros puede servirse en un QuietBox 2 de cuatro Blackhole p300c con 128 GB de GDDR6 totales y un consumo medido de 148,7 W, algo que en GPUs equivalentes exigiría varias aceleradoras de gama alta. Es, sin embargo, un puerto en estado de preview, de un solo usuario y con contexto limitado a 4.096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE `deepseek_v4`, 43 capas, 256 expertos enrutados top-6 + 1 compartido, atención híbrida sliding/CSA/HCA, Sinkhorn mHC de 4 flujos |
| Parametros totales | 284,3 B (modelo base INTELLECT-4) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (límite del runtime de serving) |
| Tipos de cuantizacion | Strata `MCKP_2.95` en expertos enrutados (95,16 GiB) y Q8_G32 en el tronco denso (7,25 GiB) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos, upstream); scripts y configuración Apache-2.0 |
| Formato de pesos | Shards `.bh_ep4.bin` por chip; pesos originales cargados desde upstream (`05bf9276cb6d`) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base INTELLECT-4 de PrimeIntellect: un MoE de 284,3 B parámetros con 43 capas, 256 expertos enrutados con selección top-6 más un experto compartido, y un esquema de atención híbrido que combina ventana deslizante, CSA (compressed sparse attention) y HCA. El bloque de mezcla de estados utiliza Sinkhorn mHC con cuatro flujos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que la model card del paquete no los documenta.

La innovación de este repositorio no está en el entrenamiento sino en la adaptación al hardware. Strata `MCKP_2.95` es un esquema de cuantización propio de Xylolabs que reduce los expertos enrutados a 95,16 GiB y el tronco denso a 7,25 GiB en Q8_G32, con un almacén local de aproximadamente 102,4 GiB en NVMe que se empaqueta en el primer arranque. El particionado TP4+EP4 reparte tensores y expertos entre los cuatro chips Blackhole, con 27,32 GiB por chip. El stack de ejecución se apoya en `tt-strata`, `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0`, y el arranque se gestiona con `tt-model-manager`.

## Capacidades

- Generación de texto en modo conversacional de un solo turno y un solo usuario (`max_num_seqs: 1`).
- Razonamiento y generación de código heredados del modelo base INTELLECT-4, sujetos al límite de 4.096 tokens de contexto.
- Decodificación en modo plano (plain decode); la decodificación especulativa multi-token (MTP) está desactivada en la configuración medida.
- No hay soporte documentado de tool calling, function calling ni agentes multi-paso en este paquete de serving.
- Capacidades multimodales: no disponibles; el paquete es explícitamente text-only.
- Capacidades multilingües: no disponibles en la documentación del repositorio.
- Verificación de arranque mediante comprobaciones greedy: 7/7 pruebas superadas según la model card.

## Casos de uso

- Evaluación de hardware Tenstorrent en laboratorio: el paquete permite medir TTFT, throughput y consumo energético de un MoE de 284 B en un QuietBox 2 con cuatro Blackhole p300c, sin necesidad de montar un clúster GPU equivalente.
- Investigación sobre cuantización de expertos: el esquema Strata `MCKP_2.95` con Q8_G32 en el tronco denso sirve como referencia reproducible para estudiar el impacto de cuantizar expertos enrutados a baja precisión.
- Demostraciones de inferencia local de gran escala: con 128 GB de GDDR6 y 148,7 W medidos, es adecuado para prototipos en entornos con restricciones de consumo eléctrico o de espacio.
- Desarrollo de kernels y runtimes alternativos: los repositorios `tensix-runner` y `tensix-kernels` permiten iterar sobre implementaciones de atención híbrida y enrutado MoE en Tensix.
- Validación de pipelines de serving con `tt-model-manager`: útil para probar los comandos `pull`, `serve`, `check` y `stop` antes de desplegar modelos mayores o con más usuarios concurrentes.
- Benchmarking energético comparado: la métrica de J/tok (90,79 J/tok en el perfil medido) permite comparar el coste por token frente a despliegues en GPU para el mismo modelo base.

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT | Prefill | Decode | Consumo | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 1,88 s | 272,2 tok/s | 1,7 tok/s | 148,7 W | 90,79 | TP4+EP4, Strata MCKP_2.95, 27,32 GiB/chip |

Medición sobre TT-QuietBox 2 (4x Blackhole p300c, anillo 1x4, 180 W/chip), batch 1, decodificación plana sin MTP, `ttnn` 0.83.0 y suma de hwmon a 4 Hz. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: cuatro chips Tenstorrent Blackhole en anillo 1x4 (dos P300x2 o cuatro p300c), 128 GB de GDDR6 en total, 27,32 GiB por chip.
- Almacenamiento: aproximadamente 102,4 GiB en NVMe para el almacén Strata local (95,16 GiB de expertos cuantizados más 7,25 GiB de tronco denso Q8_G32) y los shards `.bh_ep4.bin`, salvo que se pase `--store`.
- Sistema: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0` y `tt-model-manager`; `install.sh` instala SFPI 7.96.0 en el entorno virtual si la toolchain del host difiere.
- No cabe en GPU de consumo: el despliegue no está soportado sobre CUDA ni sobre GPUs convencionales en este paquete.
- Despliegue: `tt-model pull`, `tt-model serve --port 20000`, `tt-model check` y `tt-model stop`.
- Rendimiento medido: TTFT de 1,88 s con ISL 512, prefill de 272,2 tok/s, decode de 1,7 tok/s y 148,7 W para un único usuario.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware de referencia |
|---|---|---|---|---|
| INTELLECT-4-Strata-tt-model (este) | 284,3 B MoE | 4.096 | MIT / Apache-2.0 (scripts) | 4x Blackhole p300c, 128 GB |
| PrimeIntellect/INTELLECT-4 | 284,3 B MoE | no disponible | MIT | GPU de datacenter (no disponible) |
| DeepSeek-V4 | no disponible | no disponible | no disponible | no disponible |
| Modelos MoE de ~250-300 B en GPU | no disponible | no disponible | no disponible | Multi-GPU H100/A100 (no disponible) |

La comparación cuantitativa con alternativas no está disponible en la documentación del repositorio: no se publican cifras de calidad del modelo base ni de competidores en esta ficha. La diferencia principal frente al upstream es el hardware objetivo y la cuantización Strata, no el modelo en sí.

## Limitaciones y advertencias

- Requiere exactamente cuatro chips Blackhole en anillo 1x4; no hay soporte para configuraciones menores ni para GPU.
- El primer arranque empaqueta aproximadamente 102,4 GiB en NVMe, lo que implica un tiempo de preparación considerable y espacio en disco dedicado.
- Text-only y de un solo usuario (`max_num_seqs: 1`): no apto para serving concurrente.
- Contexto limitado a 4.096 tokens, muy por debajo de lo habitual en modelos de este tamaño.
- Estado de preview: las suites completas de tareas downstream no se han ejecutado, por lo que la calidad real del modelo bajo esta cuantización no está verificada.
- La cuantización Strata `MCKP_2.95` en expertos y Q8_G32 en el tronco puede introducir degradación frente a los pesos originales en precisión completa; no se documentan evaluaciones comparativas.
- Licencia: los pesos heredan MIT del upstream; los scripts y la configuración del bundle son Apache-2.0. Es un proyecto comunitario independiente, sin afiliación ni respaldo de Tenstorrent Inc.
- Riesgo de alucinación y sesgos: no disponible, al no publicarse evaluaciones del modelo base en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/INTELLECT-4-Strata-tt-model
- Modelo base: https://huggingface.co/PrimeIntellect/INTELLECT-4
- tt-strata: https://github.com/XylolabsInc/tt-strata/tree/18ecd1d9b7b955d25409a3ab6d35336f84953e07
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/c8c51c386f0ecc502a1105d4c5311db225e69774
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/fbc29ef6ad18b1bbc89cb3a51f976b248697f061
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
