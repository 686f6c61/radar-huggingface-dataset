# zjj1993/Qwen4-35B-A3B-oQ4e-mtp-ChainTuned

## Resumen

Qwen4-35B-A3B-oQ4e-mtp-ChainTuned es un checkpoint derivado del modelo Qwen4-35B-A3B en formato oQ4e para MLX, publicado por el usuario zjj1993. No se trata de un modelo completo, sino de un reemplazo del cabezal MTP (multi-token prediction) de borrador utilizado en decodificacion especulativa. El modelo principal permanece intacto: solo cambian 26 tensores del cabezal MTP, mientras que los 256 expertos del MTP y todo lo que queda fuera del prefijo `mtp.*` son identicos bit a bit al checkpoint base.

El objetivo es acelerar la decodificacion en Apple Silicon con oMLX. Segun la model card, el cabezal original es bueno en el primer borrador pero flojo en los borradores encadenados (segundo, tercero, etc.), de modo que la profundidad adaptativa de oMLX rara vez llega a borradores profundos. Este cabezal se entreno por autodestilacion precisamente sobre esos pasos encadenados, lo que eleva la tasa de aceptacion y el numero de tokens por verificacion.

La relevancia es acotada pero concreta: para quien ya ejecuta Qwen4-35B-A3B en oMLX sobre hardware Apple, este checkpoint ofrece una mejora medida de velocidad de decodificacion sin alterar la distribucion de salida del modelo objetivo (decodificacion especulativa con aceptacion exacta). La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con cabezal MTP de decodificacion especulativa; checkpoint en formato MLX oQ4e |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (proyecciones del MTP en 8-bit affine); checkpoint base en Q4e |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), dos shards que contienen el cabezal MTP |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos. Sobre el se anade un cabezal MTP que actua como borrador en decodificacion especulativa: propone varios tokens que el modelo objetivo verifica despues. Este repositorio no reentrena el modelo principal ni toca sus pesos; unicamente sustituye el cabezal MTP por una version afinada.

El entrenamiento del nuevo cabezal se hizo por autodestilacion sobre los pasos encadenados de borrador (segundo, tercero, etc.), que es donde el cabezal original fallaba. La conversion desde un GGUF MTP de llama.cpp a un checkpoint oQ4e se realizo con la herramienta `tools/gguf_mtp_to_omlx.py` del repositorio de codigo, con un mapeo verificado por valor frente al GGUF original y al cabezal oQ4e de serie: `nextn.eh_proj` columnas 0:2048 / 2048:4096 a `mtp.fc_embedding` / `mtp.fc_hidden`; `hc_{attn,ffn}_down_inject` filas 0:256 / 256:260 a `input_mix_weight_down` / `block_inject_weight`; `indexer.q_proj` + `indexer.k_proj` apilados a `indexer.index_qk_proj`. Un detalle tecnico relevante: MLX almacena cada peso RMSNorm como `w - 1` (aplica `1 + w`) mientras que llama.cpp almacena `w`; omitir esta conversion hacia el cabezal un 18 % mas lento que el de serie. Cada tensor reemplazado se recuantiza con el ajuste propio del checkpoint base (8-bit affine para estas proyecciones).

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B (no modificados por este checkpoint).
- Decodificacion especulativa acelerada: el cabezal MTP afinado mejora la tasa de aceptacion de borradores encadenados.
- Borradores mas profundos: 2,51 tokens por verificacion frente a 2,16 del cabezal de serie.
- Tasa de aceptacion de borradores MTP del 73,9 % frente al 70,5 % del cabezal original.
- Compatibilidad con contextos de agente con herramientas (probado con contextos de aproximadamente 6K tokens).
- Distribucion de salida identica a la del modelo objetivo (aceptacion exacta en decodificacion especulativa).
- Soporte de tool calling y flujos de agente en la medida en que lo soporte el modelo base (no detallado en la informacion disponible).

## Casos de uso

- Inferencia local en Apple Silicon: cargar el checkpoint en oMLX con MTP activado para obtener decodificacion mas rapida en Mac Studio y equipos equivalentes, sin cambiar el modelo objetivo.
- Asistentes conversacionales de chat: la mejora del 6 % en velocidad de decodificacion (259,4 tok/s frente a 244,1 tok/s) reduce la latencia percibida en prompts conversacionales.
- Agentes con herramientas: la mejora del 13 % en contextos de agente (261,1 tok/s frente a 230,7 tok/s) y el mayor numero de tokens por verificacion benefician flujos multi-paso con llamadas a herramientas.
- Sustitucion de cabezal en pipelines existentes: si ya se ejecuta el checkpoint base en oMLX, basta con sobrescribir dos shards para adoptar el cabezal afinado, sin reinstalar el modelo completo.
- Experimentacion con decodificacion especulativa: util para investigar el efecto de la profundidad adaptativa de oMLX y de la autodestilacion en cabezales MTP.
- Despliegue de bajo coste en hardware de consumo: el formato oQ4e y el tamano del repo (10,1 GB) permiten ejecutar el modelo en equipos Apple con memoria unificada suficiente, aprovechando la aceleracion del cabezal.

## Benchmarks y rendimiento

Datos de la model card, medidos en Mac Studio M5 Ultra con oMLX 0.8.5, muestreo (T=1.0, top-p 0.95, top-k 20), una peticion a la vez y dos rondas alternas por cabezal:

| Cabezal MTP | Prompts de chat (24) | Contextos de agente con herramientas (8, ~6K tokens) | Borradores MTP aceptados | Tokens por verificacion |
|---|---:|---:|---:|---:|
| stock (oQ4e-mtp) | 244,1 tok/s | 230,7 tok/s | 70,5 % | 2,16 |
| este cabezal | 259,4 tok/s (+6 %) | 261,1 tok/s (+13 %) | 73,9 % | 2,51 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 10,1 GB; el checkpoint base completo en oQ4e debe sumarse a esa cifra. No se detalla el consumo total de memoria en la informacion disponible.
- GPU recomendadas: Apple Silicon con memoria unificada; las mediciones se hicieron en un Mac Studio M5 Ultra.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente (no se especifica el minimo).
- Opciones de despliegue: oMLX (con Trust Remote Code y MTP activados). El modelo base tambien se distribuye en formato MLX; existe una version GGUF/Strata del cabezal (v5) para llama.cpp.
- Latencia y throughput: 259,4 tok/s en chat y 261,1 tok/s en contextos de agente con herramientas en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-mtp (stock) | 35B totales / 3B activos | no disponible | 244,1 tok/s chat; 230,7 tok/s agente; 70,5 % aceptacion | Apache-2.0 | Hugging Face (mlx-community) |
| Este checkpoint (ChainTuned) | 35B totales / 3B activos | no disponible | 259,4 tok/s chat; 261,1 tok/s agente; 73,9 % aceptacion | Apache-2.0 | Hugging Face (zjj1993) |
| Cabezal v5 (GGUF/Strata) | 35B totales / 3B activos | no disponible | +5 % chat; +10 % agente en oMLX (mejor en Strata con Q4_0) | Apache-2.0 | Hugging Face (zjj1993) |

No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo completo: solo contiene dos shards con el cabezal MTP; requiere descargar el checkpoint base en la revision exacta (`1818a053e7a73515b84be7661dd628c4db7e375f`) y sobrescribir los shards.
- Las mejoras de velocidad estan medidas en un unico hardware (Mac Studio M5 Ultra) y con una configuracion concreta de oMLX; pueden no reproducirse en otros equipos.
- El cabezal v3 (este) es el mejor para oMLX con proyecciones en 8-bit; en Strata con Q4_0 el autor recomienda el cabezal v5.
- No hay datos publicados sobre sesgos, alucinacion o calidad multilingue especificos de este checkpoint; hereda las caracteristicas del modelo base.
- El modelo base requiere Trust Remote Code en oMLX, lo que implica ejecutar codigo del repositorio.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/zjj1993/Qwen4-35B-A3B-oQ4e-mtp-ChainTuned
- Modelo base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Cabezal v3 (referencia): https://huggingface.co/zjj1993/Qwen4-35B-A3B-MTP-ChainTuned
- Version GGUF/Strata: https://huggingface.co/zjj1993/Qwen4-35B-A3B-MTP-ChainTuned
- Codigo de conversion y entrenamiento: https://github.com/zengjiajun0623/qwen4-mtp-chaintune
- oMLX: https://github.com/jundot/omlx
