# V3sr/Ling-3.3-flash-dspark-chonk-GGUF

## Resumen

Ling-3.3-flash-dspark-chonk-GGUF es un paquete de cuantizaciones GGUF del borrador especulativo DSpark para el modelo Ling-3.3-flash, publicado por el usuario V3sr el 25 de diciembre de 2026. No es un modelo generativo completo, sino un drafter autonomo de 3 capas MoE con atencion MLA que se empareja con el modelo principal para acelerar la decodificacion mediante especulacion. El paquete pesa 23,7 GB en el repositorio, aunque los ficheros individuales van de 3,67 GiB (Q4_K_M) a 11,98 GiB (BF16).

El drafter esta disenado para funcionar con el runtime chonk.cpp y el esquema `dflash` exportado desde `inclusionAI/Ling-3.3-flash-dspark`, con capas objetivo `[56, 64, 72]` y verificacion fail-closed contra `lint_gguf_schema.py` (`0` sesgos omitidos, `0` normas/routers/gates/conf_proj fuera de F32). Su utilidad practica radica en permitir decodificacion especulativa sobre el modelo principal en GPUs consumer de 24 GB combinando cuantizaciones agresivas del modelo principal con un drafter en Q4_K_M.

La relevancia actual es de nicho pero tecnica: el upstream Ling-3.3-flash es un MoE de inclusionAI, y este pack facilita su despliegue en un unico GPU de 24 GB con `--spec-type draft-dspark`, `-cmoe`, `--moe-cache-mib 9216` y `-ngl 99`. Los parametros de pesos completos registrados por el Hub son 6.428.600.961, aunque la model card no aclara si ese recuento corresponde al drafter o al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de 3 capas con MLA (drafter especulativo DSpark); arquitectura GGUF `dflash` |
| Parametros totales | 6.428.600.961 (metadatos del Hub; no aclarado si corresponde al drafter o al base) |
| Parametros activos | no disponible (no se detalla la configuracion de expertos activos por token) |
| Longitud de contexto | no disponible para el drafter; el ejemplo de despliegue usa `-c 32768` en el modelo principal |
| Tipos de cuantizacion | Q4_K_M, Q8_0, BF16 |
| Idiomas soportados | no Disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El drafter es un modelo MoE de tres capas con atencion MLA, derivado de `inclusionAI/Ling-3.3-flash-dspark` y convertido mediante `BailingMoeV3DSparkModel` con la constante `BACKBONE_LING3_MLA` de chonk.cpp (commit `e6380e4f`). La exportacion a GGUF utiliza el esquema `dflash` con `dflash.target_layers=[56, 64, 72]`, lo que indica que el drafter predice tokens basandose en trayectorias ocultas de tres capas concretas del modelo principal. La verificacion `lint_gguf_schema.py` confirma cero sesgos (`.bias`) ausentes y cero tensores no F32 en normas, routers, gates y `conf_proj`.

La cuantizacion mezcla precisiones: Q4_K_M aplica Q4_K_M a los 128 expertos MoE, Q6_K o Q8_0 a los modulos MLA/Markov/FC, y F32 a gates, normas y `conf_proj`. Los ficheros Q8_0 y BF16 mantienen pesos de alta precision y solo rezervan F32 para gates, normas y `conf_proj`. No se dispone de informacion sobre dataset de entrenamiento, tokens vistos, composicion, RLHF/DPO ni detalles del entrenamiento del modelo base Ling-3.3-flash.

## Capacidades

- Decodificacion especulativa: genera borradores de tokens que el modelo principal valida, acelerando la generacion sin alterar el resultado.
- Emparejamiento con Ling-3.3-flash: se usa junto a `V3sr/Ling-3.3-flash-chonk-GGUF` mediante `--spec-type draft-dspark`.
- Soporte MoE con cache de expertos: funciona con `-cmoe` y `--moe-cache-mib 9216`, lo que permite gestionar memoria de expertos en GPUs limitadas.
- Compatibilidad con `llama-server`: el ejemplo de despliegue usa el servidor de llama.cpp.
- Cuantizacion multinivel: tres ficheros (Q4_K_M, Q8_0, BF16) con checksums SHA-256 verificados.
- Integracion con tooling de verificacion: esquema `dflash` validado con `lint_gguf_schema.py`.
- No es un modelo conversacional por si mismo: no se documentan capacidades de generacion autonoma, agentes, tool calling ni multilingues propias.

## Casos de uso

- Aceleracion de inferencia en produccion con llama-server: emparejar el drafter Q4_K_M con el modelo principal en un unico GPU de 24 GB usando `--spec-type draft-dspark -cmoe -lm none --moe-cache-mib 9216 -ngl 99 -c 32768` para reducir la latencia por token en cargas de texto generativo.
- Despliegue de un MoE grande en GPU consumer: la combinacion del modelo principal en cuantizacion agresiva con el drafter Q4_K_M permite servir Ling-3.3-flash en una RTX 4090 u otra GPU de 24 GB sin caer en offloading a CPU.
- Investigacion en decodificacion especulativa: comparar el impacto del drafter DSpark frente a otras tecnicas de especulacion en terminos de tasa de aceptacion y throughput efectivo.
- Reproduccion de resultados tecnicos: los checksums SHA-256 y la verificacion fail-closed del esquema permiten auditar la integridad de los pesos antes de evaluar rendimiento.
- Evaluacion de cuantizaciones en MoE con MLA: usar las tres variantes (Q4_K_M, Q8_0, BF16) para medir la perdida de calidad del drafter segun la precision y su efecto sobre la tasa de aceptacion de tokens.
- Integracion en entornos self-hosted: como componente de un stack llama.cpp con un servidor local que exponga la API de `llama-server` para aplicaciones internas que generen texto con modelo principal Ling-3.3-flash.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del drafter: 3,67 GiB en Q4_K_M, 6,37 GiB en Q8_0 y 11,98 GiB en BF16 (tamanos en disco de los ficheros; la VRAM real incluye overhead de contexto y cache de expertos).
- GPU recomendada en el ejemplo: configuracion de un solo GPU de 24 GB con Q4_K_M y `--moe-cache-mib 9216` reservado para cache de expertos.
- Cabe en GPU consumer de 24 GB: si, con RTX 4090, RTX 3090 o equivalentes, combinando el modelo principal en cuantizacion IQ2_M y el drafter Q4_K_M.
- Despliegue: llama.cpp (`llama-server`) con flags `--spec-type draft-dspark`, `-cmoe`, `-lm none`, `--moe-cache-mib 9216`, `-ngl 99`, `-c 32768`; el runtime custom chonk.cpp tambien esta soportado.
- Latencia y throughput: no disponibles; no se publican metricas de velocidad ni tasas de aceptacion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-flash-dspark-chonk-GGUF | Drafter especulativo MoE MLA en GGUF | 6.428.600.961 (Hub) | no disponible (ejemplo con 32768 en modelo principal) | MIT | Hugo de V3sr (1 like, 0 descargas) |
| inclusionAI/Ling-3.3-flash-dspark | Drafter upstream | no disponible | no disponible | MIT | Hugging Face |
| V3sr/Ling-3.3-flash-chonk-GGUF | Modelo principal cuantizado | no disponible | no disponible | MIT | Hugging Face |
| inclusionAI/Ling-3.3-flash | Modelo base | no disponible | no disponible | no disponible | Hugging Face |

No se conocen alternativas publicas comparables de drafter especulativo especificas para Ling-3.3-flash; por tanto, la comparativa de rendimiento frente a otras tecnicas de especulacion queda no disponible.

## Limitaciones y advertencias

- El drafter no funciona de forma autonoma: debe combinarse con el modelo principal Ling-3.3-flash y con un runtime que soporte `--spec-type draft-dspark`.
- La model card no detalla los parametros activos ni el contexto real del drafter; el valor de 32768 proviene del ejemplo de despliegue del modelo principal.
- El recuento de parametros del Hub (6.428.600.961) no se aclara si corresponde al drafter o al modelo base, lo que impide estimar con precision la memoria del componente.
- No se ha publicado informacion sobre sesgos, datos de entrenamiento ni idiomas soportados.
- La verificacion con `lint_gguf_schema.py` es del propio autor; no hay evaluacion independiente.
- Riesgo de incompatibilidad con versiones de llama.cpp o chonk.cpp distintas del commit `e6380e4f` mencionado.
- Aunque la licencia MIT permite uso comercial, el peso recae en la licencia del modelo base inclusionAI/Ling-3.3-flash, no detallada en la informacion disponible.
- El repositorio tiene 0 descargas y 1 like, por lo que su validacion por la comunidad es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/V3sr/Ling-3.3-flash-dspark-chonk-GGUF
- Modelo base upstream: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Modelo principal emparejado: https://huggingface.co/V3sr/Ling-3.3-flash-chonk-GGUF
- Repositorio chonk.cpp: https://github.com/V3sr/chonk.cpp
- Discusiones: https://github.com/V3sr/chonk.cpp/discussions/18
- Coleccion de packs verificados: https://huggingface.co/collections/V3sr/chonkcpp-verified-single-gpu-moe-packs-6b2c3c4862fe30a887bae8be
