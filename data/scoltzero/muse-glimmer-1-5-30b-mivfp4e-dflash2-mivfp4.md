# scoltzero/Muse-Glimmer-1.5-30B-MIVFP4e-DFlash2-MIVFP4

## Resumen

Muse-Glimmer-1.5-30B-MIVFP4e-DFlash2-MIVFP4 es un modelo borrador (draft model) cuantizado a 4 bits para decodificacion especulativa, derivado de `meta-models/Muse-Glimmer-1.5-30B-assistant` y publicado por el usuario scoltzero. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo objetivo `scoltzero/Muse-Glimmer-1.5-30B-MIVFP4e` verifica, acelerando la inferencia en Apple Silicon.

El artefacto se distribuye en un unico fichero `model.miv` de 1.870.273.024 bytes (1,74 GiB) en formato propietario `dflash2_mivfp4`, con un peso efectivo de 4,50 bits por parametro y una relacion senal-ruido de cuantizacion agregada de 21,69 dB. La geometria del borrador consta de 5 capas con `hidden_size=6656` y `block_size=16`, extrayendo caracteristicas de las capas 1, 13, 25, 37 y 49 del modelo objetivo.

Su relevancia es acotada pero tecnica: demuestra una implementacion concreta de decodificacion especulativa con cuantizacion agresiva orientada al backend `ninfer-metal` sobre Metal 4 y Apple Silicon (etiquetado para M5 Ultra). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado informacion sobre benchmarks, idiomas o capacidades del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa de 5 capas sobre transformer (derivado de Qwen3 segun tags); `is_causal=false` |
| Parametros totales | No disponible (el modelo base se denomina 30B, pero no se especifica el recuento del borrador) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `dflash2_mivfp4` (4,50 bpw efectivos); 36 objetos `mivfp4_gauss_g64_s16_v1` y 45 objetos `direct_bf16_v1` |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.miv` (formato propietario de `ninfer-metal`); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa (DFlash2) con 5 capas, `hidden_size=6656` y `block_size=16`. Toma representaciones intermedias de las capas 1, 13, 25, 37 y 49 del modelo objetivo Muse-Glimmer-1.5-30B para predecir bloques de tokens candidatos. La configuracion indica `is_causal=false` y `spinquant_r1_applied=false`.

La cuantizacion combina 36 objetos `mivfp4_gauss_g64_s16_v1` con 45 objetos en `direct_bf16_v1`, aplica 10 transformadas FWHT-64 y suavizado AWQ en 5 capas. El resultado declarado es de 4,50 bits por parametro efectivos con 21,69 dB de SQNR agregado. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; el borrador se obtiene por cuantizacion del modelo base `meta-models/Muse-Glimmer-1.5-30B-assistant`, no por entrenamiento desde cero.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa en bloques de 16 posiciones.
- Aceleracion de inferencia del modelo objetivo `scoltzero/Muse-Glimmer-1.5-30B-MIVFP4e` mediante verificacion en paralelo.
- Integracion con el servidor `ninfer-metal-serve` mediante `--draft-dir` y `--spec-backend auto`.
- Autodescubrimiento en la aplicacion `MIV.app`, con preferencia de `DFlash2-MIVFP4` sobre variantes `Q8` y `BF16`.
- No es un modelo de proposito general: no se documentan capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingues propias.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: el borrador se pasa a `ninfer-metal-serve` con `--draft-dir` para reducir la latencia por token del modelo objetivo de 30B cuantizado a 4 bits, aprovechando la verificacion especulativa en bloques de 16.
- Despliegue en estaciones de trabajo con M5 Ultra: el formato `model.miv` y las etiquetas `metal4`, `nax` y `m5-ultra` indican que el artefacto esta pensado para ejecutarse integramente en GPU integrada de Apple, sin depender de CUDA.
- Empaquetado en la aplicacion MIV.app: al colocarse junto al modelo objetivo, la aplicacion lo descubre automaticamente y prioriza la variante DFlash2-MIVFP4 frente a Q8 y BF16, simplificando la configuracion del usuario final.
- Evaluacion de tecnicas de cuantizacion extrema: con 4,50 bpw y 21,69 dB de SQNR, sirve como caso de estudio para medir el impacto de la cuantizacion MIVFP4 en la tasa de aceptacion de tokens especulativos.
- Experimentacion con decodificacion especulativa multi-capa: la seleccion de capas 1, 13, 25, 37 y 49 permite investigar que profundidades del modelo objetivo aportan mas informacion al borrador.
- Pruebas de integracion de backends Metal: util para desarrolladores que quieran validar el pipeline `ninfer-metal` con un artefacto de 1,74 GiB antes de mover cargas mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica objetiva declarada es la calidad de cuantizacion: 4,50 bits por parametro efectivos y 21,69 dB de SQNR agregado. No se proporcionan tasas de aceptacion de tokens especulativos, latencia ni throughput.

## Requisitos de hardware

- VRAM/ memoria unificada: el artefacto ocupa 1,74 GiB en disco; el modelo objetivo asociado no se detalla en la informacion disponible.
- GPU recomendadas: Apple Silicon con Metal 4, etiquetado especificamente para M5 Ultra; no se documenta soporte en GPU NVIDIA o AMD.
- GPU de consumo: no aplica en el sentido habitual; el despliegue previsto es en memoria unificada de Apple Silicon, no en tarjetas dedicadas.
- Opciones de despliegue: `ninfer-metal-serve` con `--draft-dir` y `--spec-backend auto`, o la aplicacion `MIV.app` con autodescubrimiento. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Las unicas referencias son las variantes del mismo borrador en otros formatos (`Q8` y `BF16`), mencionadas como alternativas que `MIV.app` descarta en favor de `DFlash2-MIVFP4`, sin datos numericos de comparacion.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MIVFP4e-DFlash2-MIVFP4 | No disponible | No disponible | SQNR 21,69 dB; sin benchmarks | Apache 2.0 | Hugging Face, formato `model.miv` |
| Variante Q8 del borrador | No disponible | No disponible | No disponible | No disponible | Referenciada en la model card |
| Variante BF16 del borrador | No disponible | No disponible | No disponible | No disponible | Referenciada en la model card |

## Limitaciones y advertencias

- El artefacto no es un modelo autonomo: sin el modelo objetivo `scoltzero/Muse-Glimmer-1.5-30B-MIVFP4e` no puede generar texto util.
- Formato propietario `model.miv`: no es convertible directamente a safetensors ni GGUF con las herramientas habituales, y depende exclusivamente del ecosistema `ninfer-metal`.
- Dependencia de plataforma: las etiquetas `apple-silicon`, `metal4`, `nax` y `m5-ultra` restringen su uso a hardware Apple Silicon compatible; no hay soporte documentado para CUDA.
- Sin datos de evaluacion: no hay benchmarks de tasa de aceptacion, latencia ni calidad, por lo que no se puede cuantificar la ganancia real frente a decodificacion no especulativa.
- Idiomas no declarados: la model card no especifica cobertura linguistica.
- Sesgos y alucinacion: no hay informacion especifica del borrador; cualquier sesgo o alucinacion del modelo base `Muse-Glimmer-1.5-30B-assistant` puede propagarse a traves de las predicciones candidatas.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el backend `ninfer-metal` deben verificarse por separado para confirmar compatibilidad de licencias en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/scoltzero/Muse-Glimmer-1.5-30B-MIVFP4e-DFlash2-MIVFP4
- Modelo objetivo emparejado: https://huggingface.co/scoltzero/Muse-Glimmer-1.5-30B-MIVFP4e
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio del backend: https://github.com/scoltzero/ninfer-metal
