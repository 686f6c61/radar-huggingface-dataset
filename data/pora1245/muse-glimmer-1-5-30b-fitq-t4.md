# pora1245/Muse-Glimmer-1.5-30B-FITQ-t4

## Resumen

Muse-Glimmer-1.5-30B-FITQ-t4 es un checkpoint cuantizado mediante cuantizacion post-entrenamiento (PTQ) del modelo `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario pora1245. Utiliza el formato propietario FITQ 1.0 con cuantizacion en trellis (`t4`) y esta disenado especificamente para caber en GPUs de 16 GB de VRAM, un objetivo poco habitual para un modelo de 30.000 millones de parametros.

El checkpoint conserva unicamente los pesos del `language_model` (el codificador de vision ha sido omitido), por lo que se trata de un modelo estrictamente de texto. El autor recomienda emparejarlo con su runtime `HDLab Lightning` para reducir el overhead de GPU a unos 200-350 MiB y habilitar una cache KV de 39.104 tokens en 16 GB.

Su relevancia radica en la combinacion de un modelo base de 30B con un peso activo en GPU de 12,98 GiB y una perdida de calidad medida muy baja frente a BF16 (perplejidad 3,252 a 3,253, coincidencia top-1 del 95,91%). No obstante, la ficha del modelo es un artefacto tecnico de un autor individual con 0 descargas y 0 likes en el momento de la consulta, por lo que debe tratarse con cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Muse-Glimmer-1.5-30B; detalles internos no disponibles) |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 39.104 tokens KV con HDLab Lightning en 16 GB VRAM (longitud nativa del modelo base no disponible) |
| Tipos de cuantizacion | FITQ 1.0: trellis `t4` (4,002 bpw) en 416 matrices del decoder, `plain8` (8,002 bpw) en `lm_head`, `embed_tokens` en BF16 exacto (2,505 GiB, alojado en RAM del host) |
| Idiomas soportados | No disponible en la metadata; el conjunto de evaluacion incluye `ja`, `de`, `es` y `pt` (no se incluye coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ 1.0 (`model.fitq`, TP=1, sin sharding) |

## Arquitectura y entrenamiento

El modelo base es `meta-models/Muse-Glimmer-1.5-30B`, un transformer de 30.000 millones de parametros del que esta ficha no dispone de detalles de arquitectura interna, datos de entrenamiento ni proceso de alineacion. Este repositorio no reentrena el modelo: aplica cuantizacion post-entrenamiento con la receta FITQ 1.0 (`--single-node`, `rot_in=512/4096`, `rot_out=128` en el tronco y `1` en `lm_head`, redondeo `onesided`, `upstream={form: measured-eta/layer, lam: 0.5, rho: 0.25}`), con un conjunto de calibracion de 384 x 2.048 tokens en 7 dominios y 0 reejecuciones por truncamiento en 52 capas.

La innovacion tecnica principal es el esquema de cuantizacion trellis con escalas FP16 (3.423.552 escalas finitas repartidas en 836 tensores), que alcanza 4,002 bits por peso en el decoder con una perdida de calidad muy contenida. El autor reporta una verificacion `fitq verify PASS` con TP=1. Tambien se menciona un drafter `DFlash-2` para decodificacion especulativa, aunque el autor indica que no cabe en GPUs de 16 GB bajo WSL2 y remite a una variante `t2` externa.

## Capacidades

- Generacion de texto conversacional en modo solo texto (el codificador de vision ha sido excluido del checkpoint).
- Razonamiento y generacion en dominios evaluados por el autor: agentico, STEM, salida estructurada, codigo, chat y multilingue.
- Capacidades multilingues parciales: el conjunto de evaluacion cubre japones, aleman, espanol y portugues; no se evalua coreano.
- No hay informacion disponible sobre soporte de tool calling, function calling, agentes o modos de razonamiento extendido (etiquetas think) en la informacion proporcionada.
- Compatibilidad con decodificacion especulativa mediante el drafter `DFlash-2` (no incluido en este repositorio; requiere la variante `t2` en GPUs de 16 GB).

## Casos de uso

- Despliegue local en GPU de consumo de 16 GB: el checkpoint esta dimensionado para 12,98 GiB de pesos activos en GPU, por lo que un usuario con una RTX 5080 o similar puede ejecutar un modelo de 30B en local si acepta el overhead minimo de `HDLab Lightning` (200-350 MiB).
- Asistentes conversacionales de contexto largo: la cache KV de 39.104 tokens permitida por el runtime hace viable mantener conversaciones o documentos extensos sin recortar el historial.
- Procesamiento de documentos y extraccion estructurada: el dominio `structured` del conjunto de evaluacion muestra una coincidencia top-1 del 98,9% y un cambio de perplejidad del -0,00%, lo que sugiere fidelidad alta en tareas de formato.
- Generacion de codigo asistida: el dominio `code` mantiene un 97,6% de coincidencia top-1 frente a BF16, adecuado para autocompletado o generacion de fragmentos en entornos con recursos limitados.
- Investigacion y experimentacion con cuantizacion: el repositorio documenta la receta completa, las metricas KL y las comparativas frente al checkpoint QAT oficial, lo que lo convierte en una referencia util para estudiar PTQ en trellis a 4 bits.
- Evaluacion de modelos base en entornos academicos: al ser un artefacto derivado con licencia Apache 2.0, puede servir para reproducir experimentos de compresion sin depender de infraestructura de gran escala.
- Razonamiento STEM en local: el dominio `stem` presenta un KL de 0,0037 y un 97,4% de coincidencia top-1, lo que respalda su uso en tareas tecnicas de baja latencia con hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad frente a BF16 sobre un conjunto interno de evaluacion (`default_eval.jsonl.gz`, 24 documentos x 2.048 tokens, 23.893 tokens puntuados de 36.245 validos, 6 dominios):

| Metrica | t4 |
|---|---:|
| KL forward media (p95 / p99 / max) | 0,0312 (0,0648 / 0,5407 / 10,6582) |
| KL forward macro (mediana / peor fila) | 0,0248 (0,0056 / 0,2003) |
| KL reverse media (macro) | 0,0311 (0,0244) |
| Suelo BF16 del teacher (bs=1 vs bs=16) | 0,001214 (ratio 25,70x, top-1 99,30%, dPPL -0,03%) |
| Coincidencia top-1 (macro por dominio) | 95,91% (96,54%) |
| Coincidencia top-5 | 99,67% |
| Flips de alta confianza (p >= 0,90) | 0,088% (11 / 12.478) |
| Perplejidad (original -> cuantizado) | 3,252 -> 3,253 (+0,05%) |

| Dominio | Documentos | Tokens | KL media | Top-1 | Flips HC | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|
| `agentic` | 4 | 1.674 | 0,0066 | 98,1% | 0,000% (0) | +0,14% |
| `stem` | 4 | 4.804 | 0,0037 | 97,4% | 0,000% (0) | +0,16% |
| `structured` | 4 | 3.499 | 0,0052 | 98,9% | 0,073% (2) | -0,00% |
| `code` | 4 | 2.546 | 0,0142 | 97,6% | 0,058% (1) | -0,18% |
| `chat` | 4 | 5.072 | 0,0679 | 93,5% | 0,130% (3) | -0,12% |
| `multilingual` | 4 | 6.298 | 0,0504 | 93,9% | 0,233% (5) | +0,21% |

El autor advierte que cada dominio tiene menos de 8.192 tokens puntuados y que los numeros por dominio deben interpretarse como direccionales. La mayoria de los flips provienen de `creative_prose` (1 documento, KL 0,2003, 3 flips) y `multilingual_chat` (japones/aleman, 2 documentos, KL 0,1139, 5 flips).

Rendimiento medido con `HDLab Lightning` en una RTX 5080 de 16 GB bajo WSL2 (`sm_120`, `RhtInt8Kv`, `HDLAB_GLIMMER_HOST_EMBED=1`, `HDLAB_GLIMMER_GRAPH=1`):

| Modo | B=1 | B=16 | Lote maximo sin drafter | Prefill P=512 |
|---|---:|---:|---:|---:|
| `t4` sin drafter | 52,98 tok/s (18,87 ms) | 802,25 tok/s (50,14 por usuario) | B=32: 1.370,67 tok/s (42,83/u, KV=39.104 tokens) | 5.285,1 tok/s (96 ms) |

La paridad frente a BF16 con `RhtInt8Kv` se reporta como `final_logits cos = 0,99960271` y `Greedy8 8/8`; con KV BF16 de control, `cos = 0,99961090`, `Greedy8 8/8`, B=1 a 53,92 tok/s, prefill P=512 en 96,38 ms y KV de 20.160 tokens.

## Requisitos de hardware

- VRAM estimada: 12,98 GiB de pesos activos en GPU (13,934 GB), mas el overhead del runtime (`HDLab Lightning` reduce el overhead a 200-350 MiB, incluido el contexto CUDA). El `embed_tokens` en BF16 (2,505 GiB) se mantiene en RAM del host con `HDLAB_GLIMMER_HOST_EMBED=1`.
- RAM del host: minimo 16 GB con `HDLAB_GLIMMER_HOST_EMBED=1`; el autor recomienda 32 GB.
- GPUs soportadas: `sm_80` (A100), `sm_86` (RTX 30xx), `sm_120` (RTX 5080/5090); `sm_89` (RTX 40xx) no ha sido probada. No hay datos de H100.
- GPU de consumo: si cabe en 16 GB (RTX 5080 bajo WSL2 con 14,60 GiB usables), siempre que se use `HDLab Lightning`. El drafter `DFlash-2` de 1,393 GiB no cabe en 16 GB bajo WSL2; en su lugar se remite a la variante `t2` (0,798 GiB).
- Opciones de despliegue: `HDLab Lightning` (runtime propio del autor, requisito para alcanzar los 39.104 tokens de KV en 16 GB). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato `model.fitq` es propietario.
- Latencia y throughput: 18,87 ms por token a B=1 y 50,14 ms por usuario a B=16 en RTX 5080 16 GB; prefill de 512 tokens en 96 ms (5.285,1 tok/s).

## Comparativa con modelos similares

| Variante | Metodo | Decoder | `lm_head` | Total activo | Embed |
|---|---|---:|---:|---:|---:|
| Official `INT4` (QAT) | QAT fijo | 12,978 GB (4,126 bpw) | 0,693 GB (4,124 bpw) | 13,671 GB (4,126 bpw) | 0,693 GB (4 bits) |
| FITQ `t4` (este repo) | PTQ | 12,589 GB (4,002 bpw) | 1,345 GB (8,002 bpw) | 13,934 GB (4,205 bpw) | 2,690 GB (BF16, RAM host) |
| FITQ `t3` (`embBF16-head4`) | PTQ | 9,443 GB (3,002 bpw) | 0,673 GB (4,002 bpw) | 10,116 GB (3,053 bpw) | 2,690 GB (BF16, RAM host) |

Frente al checkpoint QAT oficial, la variante `t4` usa 0,263 GB mas de pesos activos pero mantiene el embedding en BF16 en RAM del host en lugar de 4 bits, lo que reduce la perdida de calidad en la capa de entrada. Frente a `t3`, `t4` gasta 3,8 GB mas de VRAM a cambio de mayor precision en el decoder (4,002 frente a 3,002 bpw). No se dispone de comparativas con modelos de otros autores de la misma categoria (30B en 16 GB), por lo que no se pueden ofrecer alternativas externas verificadas.

## Limitaciones y advertencias

- Artefacto de autor individual: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.
- El formato `model.fitq` es propietario y requiere `HDLab Lightning`; no es compatible con los runtimes estandar (vLLM, llama.cpp, Ollama, TGI) sin conversiones no documentadas.
- Sesgos: no hay informacion sobre sesgos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; los benchmarks publicados miden fidelidad frente a BF16, no correccion factual.
- Limitaciones de idioma: la evaluacion multilingue solo cubre `ja`, `de`, `es` y `pt`; no se incluye coreano y los datos por dominio son direccionales (menos de 8.192 tokens puntuados por dominio).
- La mayor degradacion se concentra en `creative_prose` (KL 0,2003) y `multilingual_chat` (KL 0,1139), por lo que la generacion creativa y el chat multilingue son los escenarios mas expuestos a divergencias frente a BF16.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo base subyacente (`meta-models/Muse-Glimmer-1.5-30B`) puede tener condiciones adicionales no verificadas en esta ficha.
- El checkpoint excluye el codificador de vision; cualquier caso de uso multimodal requiere el modelo base original.
- `sm_89` (RTX 40xx) no ha sido probada; el soporte en esa arquitectura es incierto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-FITQ-t4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Runtime HDLab Lightning: https://github.com/pora1245/hdlab-lightning
- Variante con drafter `DFlash-2` para 12/16 GB: https://huggingface.co/hadeok/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2
