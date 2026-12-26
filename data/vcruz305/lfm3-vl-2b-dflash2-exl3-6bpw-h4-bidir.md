# vcruz305/LFM3-VL-2B-DFlash2-EXL3-6bpw-h4-bidir

## Resumen
`vcruz305/LFM3-VL-2B-DFlash2-EXL3-6bpw-h4-bidir` es una cuantizacion EXL3 con calibracion de 6 bits por peso (bpw) del borrador especulativo multimodal `LiquidAI/LFM3-VL-2B-DFlash2`, orientado al decodificado especulativo "sin perdida" contra el objetivo `vcruz305/LFM3-VL-2B-SAGE-REXL3-8.00bpw`. El modelo deriva del modelo base `LiquidAI/LFM3-VL-2B` y conserva la arquitectura de borrador `DFlash2DraftLfm3` con 5 capas transformadoras y bidireccionales (atencion no causal), bloque de 16 tokens y 15 tokens predichos por paso.

El paquete ocupa aproximadamente 0,46 GiB (481,67 MB) en un unico shard `model.safetensors`, y reutiliza en tiempo de ejecucion los embeddings y la cabeza de salida del checkpoint objetivo. Su funcion principal es acelerar la generacion autoregresiva de texto e imagen a texto del modelo objetivo manteniendo la misma distribucion de salida que la version sin cuantizar. Es relevante hoy porque permite servir modelos multimodales con memoria reducida y mayor rendimiento en entornos con GPU de escritorio o nodos unicos.

La informacion disponible indica que el modelo fue creado y actualizado en diciembre de 2026, utiliza la biblioteca `exllamav3` y mantiene la licencia LFM Open License v1.0 (identificada como `lfm1.0`), por lo que las condiciones comerciales y de redistribucion dependen de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DFlash2DraftLfm3` (`lfm3_dflash2_draft`), 5 capas bidireccionales de borrador, `block_size = 16`, `prediction_tokens = 15`, capas de extraccion del objetivo `[2, 6, 10, 18, 22]` |
| Parametros totales | 240.825.600 segun metadatos del Hub (no equivalente al conteo completo del modelo base LFM3-VL-2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 6 bpw; REXL3; SAGE (metodo propio de cuantizacion de precision mixta, no publicado) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`); etiqueta Hub `other` |
| Formato de pesos | `safetensors` (`model.safetensors`, 481.670.484 B), compatible con `exllamav3` |

## Arquitectura y entrenamiento
El modelo es un borrador especulativo multimodal que acompaña al modelo objetivo en un esquema de decodificado especulativo. La arquitectura declarada es `DFlash2DraftLfm3`, con 5 capas de borrador que emplean atencion bidireccional, lo que permite generar y verificar un bloque de 16 posiciones anticipando hasta 15 tokens por paso. Los pesos cuantizados se almacenan en `safetensors` y se cargan mediante `exllamav3`/REXL3; los embeddings de tokens y la cabeza de salida se comparten en tiempo de ejecucion con el checkpoint objetivo.

El modelo original `LiquidAI/LFM3-VL-2B-DFlash2` pertenece a la familia LFM3 de Liquid AI y esta orientado a tareas de imagen-texto a texto (`image-text-to-text`). La informacion disponible no incluye datos sobre el corpus de entrenamiento, el numero de tokens vistos, tecnicas de ajuste como RLHF o DPO ni detalles del proceso de calibracion SAGE. La cuantizacion se anuncia como calibrada y con garantia de salida sin perdida cuando se utiliza junto al paquete objetivo indicado por el autor.

## Capacidades
- Generacion especulativa de texto para modelos objetivo LFM3-VL de 2.000 millones de parametros.
- Prediccion de bloques de hasta 16 posiciones con 15 tokens anticipados por paso en el borrador.
- Soporte multimodal indirecto: el pipeline declarado es `image-text-to-text` y puede integrarse en flujos LFM3-VL con imagenes.
- Verificacion exacta de la distribucion de salida cuando se combina con el objetivo `LFM3-VL-2B-SAGE-REXL3-8.00bpw`.
- Compatibilidad con EXL3 y REXL3 para carga en entornos de inferencia de exllamav3.
- No se declaran capacidades especificas de tool calling, agentes, modo de razonamiento ni idiomas; no disponibles.

## Casos de uso
- Aceleracion de servidores LFM3-VL: desplegar este borrador junto al objetivo para reducir la latencia de generacion manteniendo salidas equivalentes a las del modelo sin cuantizar.
- Atencion al cliente multimodal: procesar consultas con capturas o imagenes y respuestas de texto dentro de un despliegue LFM3-VL, usando el borrador para disminuir el coste por token generado.
- Analisis de documentos con imagenes: extraer texto y responder preguntas sobre PDFs escaneados o capturas, aprovechando la velocidad del decodificado especulativo en cargas por lotes.
- Evaluacion en GPU de escritorio: servir una pila LFM3-VL de 2.000 millones de parametros en equipos con 16-24 GB de VRAM mediante EXL3 y este borrador de 0,46 GiB.
- Prototipado de agentes de vision: construir asistentes que describen o razonan sobre imagenes en entornos locales, con menor consumo de memoria que el modelo objetivo sin cuantizar.
- Investigacion sobre cuantizacion y decodificado especulativo: comparar REXL3/EXL3/SAGE frente a alternativas de bits por peso y medir tasas de aceptacion en borradores con atencion bidireccional.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para el borrador: aproximadamente 0,46 GiB en EXL3 de 6 bpw, mas la memoria del objetivo `LFM3-VL-2B-SAGE-REXL3-8.00bpw` y la cache KV.
- GPU recomendadas: no se indican de forma explicita; el autor menciona una receta de servicio en DGX Spark GB10 y un soporte de prefill FP8 en REXL3.
- GPU de consumo: cabe en GPU de escritorio siempre que se añada la memoria del modelo objetivo y la cache KV; el borrador por si solo es inferior a 0,5 GiB.
- Opciones de despliegue: `exllamav3` con soporte REXL3 y la PR `REXL3/REXL3#250`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; dependen del objetivo, la tasa de aceptacion del borrador y la longitud de la cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `vcruz305/LFM3-VL-2B-DFlash2-EXL3-6bpw-h4-bidir` | 240,8 M (borrador) | No disponible | LFM 1.0 | Borrador EXL3 bidireccional de 6 bpw para LFM3-VL-2B |
| `LiquidAI/LFM3-VL-2B-DFlash2` | No disponible | No disponible | LFM 1.0 | Modelo original de borrador; mayores requisitos de memoria al no estar cuantizado |
| `vcruz305/LFM3-VL-2B-SAGE-REXL3-8.00bpw` | Modelo base LFM3-VL-2B (no confirmado) | No disponible | LFM 1.0 | Modelo objetivo compatible; consume mas VRAM que el borrador |
| `LiquidAI/LFM3-VL-2B` | Modelo base de 2B (familia LFM3-VL) | No disponible | LFM 1.0 | Modelo base sin cuantizar ni rol especulativo |

## Limitaciones y advertencias
- La cuantizacion SAGE es un metodo propio no publicado; su reproducibilidad y validacion externa no estan documentadas.
- El borrador solo resulta util junto a un objetivo compatible y con el mismo tokenizador y espacio de embeddings; no es un modelo autonomo.
- No se dispone de evaluacion independiente de calidad, sesgos o alucinacion para esta cuantizacion.
- No se detallan idiomas soportados ni longitud de contexto; la cobertura multilingue no puede afirmarse.
- La licencia LFM Open License v1.0 debe revisarse antes de uso comercial, redistribucion o despliegue en produccion.
- El autor declara salidas sin perdida frente al objetivo, pero cualquier aplicacion productiva deberia validar la tasa de aceptacion y la calidad en su propio dominio.
- El uso de atencion bidireccional en el borrador exige un motor con soporte especifico (exllamav3/REXL3); otros motores no se han verificado.
- Los metadatos del Hub informan de un unico autor y un numero muy bajo de descargas (29); conviene contrastar el estado del repositorio antes de adoptarlo.

## Enlaces
- [Repositorio Hugging Face](https://huggingface.co/vcruz305/LFM3-VL-2B-DFlash2-EXL3-6bpw-h4-bidir)
- [Modelo base LFM3-VL-2B](https://huggingface.co/LiquidAI/LFM3-VL-2B)
- [Modelo base LFM3-VL-2B-DFlash2](https://huggingface.co/LiquidAI/LFM3-VL-2B-DFlash2)
- [Objetivo compatible LFM3-VL-2B-SAGE-REXL3-8.00bpw](https://huggingface.co/vcruz305/LFM3-VL-2B-SAGE-REXL3-8.00bpw)
- [Receta de servicio en dos modelos para DGX Spark](https://github.com/vcruz305/TWOMODELS-ONESPARK-Muse-Glimmer-1.5-and-LFM3-REXL3)
- [PR de soporte REXL3 para la familia LFM3, vision y DFlash-2](https://github.com/REXL3/REXL3/pull/250)
- [Documentacion de Liquid AI sobre decodificado especulativo](https://docs.liquid.ai/lfm/key-concepts/speculative-decoding)
- [Blog de Liquid AI sobre LFM3-DFlash2](https://www.liquid.ai/blog/lfm3-dflash2)
- [Playground de Liquid AI](https://playground.liquid.ai/)
- [Consola de Liquid AI](https://console.liquid.ai/dashboard)
