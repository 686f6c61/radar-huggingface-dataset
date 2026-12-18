# Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix-BFP4

## Resumen

GLM-4.7-Flash-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo zai-org/GLM-4.7-Flash realizada por Xylolabs, empaquetada especificamente para el acelerador Tensix de Tenstorrent (chips Blackhole). No es un modelo nuevo: es una distribucion de pesos en formato block floating point de 4 bits (`bfloat4_b`) con tiles preempaquetados para el runtime `tensix-runner`, orientada a ejecutar inferencia de un modelo MoE de la familia GLM-4 sobre hardware Tenstorrent en lugar de GPU convencionales.

El modelo base emplea una arquitectura `glm4_moe_lite` (transformer con mezcla de expertos), y esta variante cuantiza las proyecciones MLA, las capas densas y las MLP enrutadas y compartidas a `bfloat4_b`, manteniendo el resto en `bf16`/`float32`. El repositorio ocupa 20,7 GB empaquetado y declara una divergencia media de KL de 0,093059 frente a la referencia BF16 sobre 16.288 posiciones en ingles y coreano.

Su relevancia es acotada pero concreta: es una de las pocas distribuciones publicas de un modelo de razonamiento de gran tamano lista para correr en silicio Tenstorrent, con mediciones de rendimiento y consumo energetico publicadas (hasta 56,5 tok/s de generacion en configuracion TP4 sobre cuatro chips Blackhole p300c).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm4_moe_lite (transformer con mezcla de expertos y atencion MLA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las pruebas se realizaron con `max_seq=4224`) |
| Tipos de cuantizacion | `bfloat4_b` (block floating point de 4 bits) en MLA, dense y MLP enrutada/compartida; `bf16`/`float32` en el resto |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`), con utilidad de desempaquetado a BF16 para Transformers |

## Arquitectura y entrenamiento

El modelo base es zai-org/GLM-4.7-Flash, un transformer de tipo MoE con atencion MLA (multi-head latent attention). Esta variante no reentrena el modelo: aplica cuantizacion post-entrenamiento (GPTQ, segun el repositorio `tensix-bfp-gptq` de Xylolabs) a las proyecciones de atencion y a las capas MLP, y reorganiza los pesos en tiles nativos del formato Tensix para su ejecucion directa en el runtime `tensix-runner`.

La cuantizacion se realiza en formato block floating point `bfloat4_b`, donde cada bloque de pesos comparte un exponente, lo que reduce el almacenamiento a 4 bits efectivos por peso con un impacto controlado en calidad (KL medio de 0,093 frente a BF16). Los pesos se empaquetan con un orden especifico de filas rotatorias: las ultimas 64 filas de cada cabeza de `q_b_proj` y de `kv_a_proj_with_mqa` usan ordenacion par-antes-que-impar. Para uso con Transformers (>= 5.22.2) es necesario desempaquetar los tiles a BF16 con `python -m tensix_bfp.packed unpack`.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y generacion de codigo heredados del modelo base GLM-4.7-Flash (capacidades especificas del base no detalladas en la informacion disponible).
- Ejecucion en hardware Tenstorrent Tensix: un chip (eager) o cuatro chips con tensor parallelism TP4 (traced).
- Soporte de decodificacion con kernel optimizado (`--kernels`) en el runtime `tensix-runner`.
- Compatibilidad con el ecosistema Transformers tras desempaquetar los tiles a BF16.
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia de un LLM MoE de gran tamano en hardware Tenstorrent: el formato `bfp4-packed/` permite cargar y ejecutar el modelo directamente sobre chips Blackhole sin GPU, usando `tensix-runner` con el flag `--kernels`.
- Despliegue en servidores de bajo consumo: las mediciones publicadas muestran 10,12 tok/s sostenidos con 39,3 W (3,885 J/token) en un solo chip, lo que encaja en entornos con restricciones termicas o energeticas.
- Escalado horizontal con tensor parallelism: la configuracion TP4 sobre cuatro chips Blackhole p300c alcanza 56,52 tok/s en `tg128 d0` y 46,78 tok/s en `tg128 d4096`, adecuada para servicios de generacion interactiva.
- Evaluacion de calidad de cuantizacion: la metrica KL frente a BF16 (0,093059 sobre 16.288 posiciones) permite a investigadores medir el coste de la cuantizacion BFP4 en un modelo de razonamiento real.
- Integracion en pipelines de Transformers: tras desempaquetar con `tensix_bfp.packed unpack`, los pesos en BF16 pueden usarse con Transformers >= 5.22.2 para validacion o comparacion frente a la ejecucion nativa en Tensix.
- Prototipado de aplicaciones multilingues en ingles y chino sobre hardware no-GPU, aprovechando el soporte declarado de ambos idiomas.

## Benchmarks y rendimiento

Rendimiento medido en chips Blackhole `p300c` a 180 W TDP, batch 1, decodificacion simple, `max_seq=4224`:

| Configuracion | Chips | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | eager, `--kernels` | 352,73 | 8,53 | 7,22 | 10,12 | 39,3 | 3,885 |
| `bfp4` (TP4) | 4 | traced, `--kernels` | 616,40 | 56,52 | 46,78 | no disponible | 164,3 | 2,926 |

Calidad de cuantizacion: KL medio de 0,093059 frente a BF16 sobre 16.288 posiciones en ingles y coreano (WikiText-2 test y Wikipedia en coreano). En el chip unico, la PCC minima por capa (0/23/46) frente a referencia CPU en float32 es 0,999957.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: chips Tenstorrent Tensix (Blackhole `p300c`, TT-QuietBox 2). No esta pensado para GPU.
- Un chip Blackhole: ejecucion eager con `--kernels`, 39,3 W medidos, 10,12 tok/s sostenidos.
- Cuatro chips Blackhole con TP4: ejecucion traced, 164,3 W medidos, 56,52 tok/s en `tg128 d0`.
- Repositorio: 20,7 GB empaquetado (`bfp4-packed/`).
- Despliegue: runtime `tensix-runner` (revision `ce67aea` para un chip, `cc93a672` para TP4). Alternativamente, desempaquetado a BF16 para Transformers >= 5.22.2, aunque en ese caso el requisito de memoria crece respecto al formato cuantizado.
- No cabe en GPU de consumo en formato nativo Tensix; no se dispone de datos de VRAM para la version desempaquetada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Tenstorrent-Tensix-BFP4 (este) | no disponible | no disponible | Tenstorrent Blackhole | MIT | Hugging Face, 115 descargas |
| zai-org/GLM-4.7-Flash (base) | no disponible | no disponible | GPU convencional | MIT (segun el repo derivado) | Hugging Face |
| Otras cuantizaciones de GLM-4.7-Flash (GGUF, AWQ, etc.) | no disponible | no disponible | GPU/CPU | MIT | no disponible en la informacion proporcionada |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- Formato propietario de facto: los pesos estan empaquetados en tiles Tensix y no son cargables directamente por runtimes estandar; requieren `tensix-runner` o desempaquetado previo a BF16.
- La cuantizacion BFP4 introduce una divergencia medible frente a BF16 (KL medio 0,093059); no es equivalente al modelo original en precision.
- La evaluacion de calidad se limito a 16.288 posiciones en ingles y coreano, no a benchmarks de razonamiento o codigo.
- Idiomas declarados: solo ingles y chino. El rendimiento en castellano no esta documentado.
- El modelo base es de terceros (zai-org); la licencia MIT se hereda segun el autor de la cuantizacion, con un fichero `NOTICE` que lista la revision fuente y los cambios.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Las mediciones de rendimiento corresponden a configuraciones concretas (batch 1, `max_seq=4224`, revisiones especificas del runtime) y no son extrapolables a otros escenarios.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime de ejecucion: https://github.com/XylolabsInc/tensix-runner
- Detalles de benchmarks: `BENCHMARKS.md` en el repositorio de Hugging Face
