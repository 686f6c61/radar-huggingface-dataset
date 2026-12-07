# OpensourceWTF/Qwen3.8-Flash-Next-exl3

## Resumen

Qwen3.8-Flash-Next-exl3 es un repositorio de cuantizaciones EXL3 del modelo Qwen3.8-Flash-Next, publicado originalmente por Qwen y cuantizado por turboderp mediante exllamav3. Este repositorio concreto, mantenido por OpensourceWTF, no contiene una cuantizacion nueva: reempaqueta los ficheros de turboderp en el formato que carga mlx-serve sobre Apple Silicon, con una rama por tasa de bits (5.05, 4.05, 3.05 y 2.05 bpw). Es, por tanto, un artefacto de distribucion para inferencia en Mac, no un modelo entrenado desde cero.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con un bloque de configuracion `trunk_quant`, etiquetado internamente como `qwen4_exp`. El repositorio ocupa 239,8 GB en total, aunque cada rama individual pesa entre 36,85 GB y 84,38 GB; a eso se suma una tabla n-gram que se mantiene en SSD y se lee por token, de 26,24 a 39,04 GB segun la rama. La licencia es qwen-community-1.0, lo que condiciona el uso comercial.

La relevancia de este repositorio es practica: permite ejecutar un modelo MoE de gran tamano en un unico Apple M5 Max de 128 GB de memoria, algo que las rutas convencionales (exllamav3, transformers, vLLM, SGLang, mlx-lm) no soportan con estos packs. El precio es una dependencia fuerte de un plugin concreto (turboexl3_qwen38) y de una GPU de clase M5 con soporte NAX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta interna `qwen4_exp`, con bloque `trunk_quant` en config) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 5.05, 4.05, 3.05 y 2.05 bpw (una rama por tasa) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (license: other) |
| Formato de pesos | EXL3 reempaquetado para mlx-serve (safetensors por rama, mas tabla n-gram separada) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer de mezcla de expertos, segun la etiqueta `moe` del repositorio y la referencia al plugin `turboexl3_qwen38`, que solo reclama un pack `qwen4_exp` cuando su `config.json` incluye un bloque `trunk_quant`. No se dispone de informacion sobre el numero de parametros totales o activos, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; la model card del repositorio se centra exclusivamente en el proceso de cuantizacion y empaquetado, no en el entrenamiento del modelo original.

La innovacion tecnica relevante aqui es el esquema de cuantizacion EXL3 de turboderp y su repackaging para mlx-serve. Cada rama incluye los expertos en memoria y delega la tabla n-gram a SSD, leida por token, de modo que el coste de esa tabla se paga en disco y cache de ficheros en lugar de en RAM. Las tasas de bits mas bajas (2.05 y 3.05 bpw) requieren un paso adicional de generacion de tabla n-gram durante la conversion, documentado en los scripts del repositorio de convertidores. Las metricas de calidad (KLD y PPL) que acompanan a cada rama fueron medidas por turboderp con exllamav3 sobre sus ficheros originales, no sobre los packs reempaquetados.

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation; el autor indica que las pruebas se hicieron solo con texto, no con imagen ni video.
- Mezcla de expertos: al ser un modelo MoE, activa un subconjunto de expertos por token, lo que reduce el coste de computo frente a un modelo denso del mismo tamano.
- Decodificacion multi-token (MTP): la ruta del plugin turboexl3_qwen38 requiere el soporte de MTP introducido en mlx-serve 26.11.1 y posteriores (PR #1017).
- Ejecucion en Apple Silicon: soporte nativo mediante mlx-serve con el plugin turboexl3_qwen38 o con soporte EXL3 completo para Qwen3.8 y el plugin de cuantizacion turboexl3.
- Tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara lista de idiomas.

## Casos de uso

- Inferencia local en estaciones de trabajo Mac: un equipo con Apple M5 Max y 128 GB puede servir el modelo con mlx-serve, usando la rama 2.05 bpw (36,85 GB) si la memoria es ajustada o la 5.05 bpw (84,38 GB) si se prioriza calidad.
- Prototipado e investigacion en entornos sin GPU NVIDIA: al no cargar en vLLM, SGLang ni transformers, el repositorio cubre el hueco de experimentacion con modelos MoE grandes en hardware Apple, sin necesidad de aprovisionar A100 o H100.
- Evaluacion comparativa de cuantizaciones: las cuatro ramas con KLD y PPL documentados (de 0.0040/1.3848 a 0.0681/1.4871) permiten medir la degradacion por tasa de bits en un mismo modelo y decidir el equilibrio calidad/memoria para un caso concreto.
- Despliegue de generacion de texto en local para equipos pequenos: con la tabla n-gram en SSD, el consumo de RAM se mantiene por debajo del peso de la rama, lo que facilita servir el modelo en una sola maquina sin infraestructura de cluster.
- Pruebas de pipelines de decodificacion especulativa: la dependencia de MTP en mlx-serve 26.11.1 permite validar tecnicas de decodificacion acelerada sobre un MoE cuantizado en Apple Silicon.
- Reproduccion de resultados de terceros: al conservar los ficheros de turboderp sin recuantizar, sirve para verificar sus metricas de KLD/PPL en una ruta de inferencia distinta (mlx-serve en lugar de exllamav3).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas de calidad de la cuantizacion (KLD y PPL) medidas por turboderp con exllamav3:

| Rama | bpw | Tamano de rama | Tabla n-gram (fuera de la rama) | KLD | PPL |
|---|---:|---:|---:|---:|---:|
| 5.05bpw | 5.05 | 84,38 GB | 39,04 GB | 0,0040 | 1,3848 |
| 4.05bpw | 4.05 | 68,59 GB | 39,04 GB | 0,0066 | 1,3897 |
| 3.05bpw | 3.05 | 52,72 GB | 32,64 GB | 0,0174 | 1,4074 |
| 2.05bpw | 2.05 | 36,85 GB | 26,24 GB | 0,0681 | 1,4871 |

No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: entre 36,85 GB (2.05 bpw) y 84,38 GB (5.05 bpw) para los pesos en memoria, mas la tabla n-gram en SSD (26,24 a 39,04 GB de disco y cache de ficheros).
- GPU recomendadas: Apple M5 Max con 128 GB de memoria unificada, unico hardware probado por el autor. El plugin turboexl3_qwen38 exige una GPU de clase M5 (NAX) y rechaza cualquier otra por nombre al cargar.
- GPU consumer: no cabe en GPUs NVIDIA de consumo; el repositorio no carga en vLLM, SGLang, transformers, exllamav3 ni mlx-lm.
- Opciones de despliegue: mlx-serve (version 26.11.1 o posterior para MTP; el `plugin.json` pide 26.11.1 o mas) con el plugin turboexl3_qwen38 o con soporte EXL3 completo y el plugin de cuantizacion turboexl3. Para exllamav3 hay que usar el repositorio de turboderp.
- Latencia y throughput: no disponible. La model card menciona tablas de velocidad medidas en la ruta original, pero no se incluyen en la informacion proporcionada.
- Nota de instalacion: el repositorio de plugins compila contra un kit de mlx-serve 26.11.3, mientras que la ultima release a 14 de noviembre de 2026 es 26.11.2, por lo que el instalador del repositorio no puede descargar ese kit todavia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpensourceWTF/Qwen3.8-Flash-Next-exl3 (este) | no disponible (MoE) | no disponible | EXL3 para mlx-serve | qwen-community-1.0 | 4 ramas, 65 descargas |
| turboderp/Qwen3.8-Flash-Next-exl3 | no disponible (MoE) | no disponible | EXL3 para exllamav3 | qwen-community-1.0 | Repositorio fuente, ramas por bitrate |
| Qwen/Qwen3.8-Flash-Next | no disponible (MoE) | no disponible | Pesos originales | qwen-community-1.0 | Modelo base en Hugging Face |

La comparativa se limita al mismo modelo en distintos formatos y al modelo base, porque la informacion disponible no incluye otros modelos de la misma categoria con datos verificables de parametros o contexto.

## Limitaciones y advertencias

- El repositorio no recuantiza nada: la calidad depende enteramente de las cuantizaciones EXL3 de turboderp, y las metricas KLD/PPL se midieron sobre sus ficheros, no sobre estos packs.
- Solo se probo en un Apple M5 Max de 128 GB; no hay validacion en otros Mac ni en GPUs NVIDIA.
- El plugin turboexl3_qwen38 rechaza cualquier GPU que no sea de clase M5 (NAX), lo que excluye Macs anteriores.
- Dependencia de una version concreta de mlx-serve (26.11.1 o posterior para MTP) y de un PR especifico (#1017); el instalador de plugins esta bloqueado por el desfase entre el kit 26.11.3 y la release 26.11.2.
- Los packs no cargan en exllamav3, transformers, vLLM, SGLang ni mlx-lm; para esas rutas hay que usar el repositorio de turboderp o los pesos originales.
- Solo se probo texto; no hay validacion de entrada de imagen o video.
- La tabla n-gram vive en SSD y se lee por token, lo que introduce dependencia del rendimiento del disco y de la cache de ficheros.
- Licencia qwen-community-1.0: conviene revisar sus terminos antes de uso comercial, ya que impone condiciones adicionales a las licencias permisivas habituales.
- No hay informacion sobre sesgos, riesgo de alucinacion, cobertura idiomatica ni limites de contexto; no disponible.
- El numero de descargas (65) y de likes (1) es bajo, lo que reduce la base de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OpensourceWTF/Qwen3.8-Flash-Next-exl3
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantizaciones EXL3 de turboderp: https://huggingface.co/turboderp/Qwen3.8-Flash-Next-exl3
- Rama 5.05bpw de turboderp: https://huggingface.co/turboderp/Qwen3.8-Flash-Next-exl3/tree/5.05bpw_h6_ng6
- Rama 4.05bpw de turboderp: https://huggingface.co/turboderp/Qwen3.8-Flash-Next-exl3/tree/4.05bpw_h6_ng6
- Rama 3.05bpw de turboderp: https://huggingface.co/turboderp/Qwen3.8-Flash-Next-exl3/tree/3.05bpw_h5_ng5
- Rama 2.05bpw de turboderp: https://huggingface.co/turboderp/Qwen3.8-Flash-Next-exl3/tree/2.05bpw_h4_ng4
- mlx-serve: https://github.com/ddalcu/mlx-serve
- PR de mlx-serve con soporte MTP: https://github.com/ddalcu/mlx-serve/pull/1017
- exllamav3: https://github.com/turboderp-org/exllamav3
- Repositorio de plugins de CommunityServe: https://github.com/CommunityServe/plugins
- Plugin turboexl3_qwen38: https://github.com/CommunityServe/plugins/tree/main/plugins/turboexl3_qwen38
- README del plugin: https://github.com/CommunityServe/plugins/blob/main/plugins/turboexl3_qwen38/README.md
- Scripts de conversion para mlx-serve: https://github.com/OpenSourceWTF/mlx-serve-streaming-pack-converters/tree/main/qwen38
- Repositorio stub 5.05bpw: https://huggingface.co/OpensourceWTF/Qwen3.8-Flash-Next-EXL3-5.05-mlx-serve
- Repositorio stub 4.05bpw: https://huggingface.co/OpensourceWTF/Qwen3.8-Flash-Next-EXL3-4.05-mlx-serve
- Repositorio stub 3.05bpw: https://huggingface.co/OpensourceWTF/Qwen3.8-Flash-Next-EXL3-3.05-mlx-serve
- Repositorio stub 2.05bpw: https://huggingface.co/OpensourceWTF/Qwen3.8-Flash-Next-EXL3-2.05-mlx-serve
