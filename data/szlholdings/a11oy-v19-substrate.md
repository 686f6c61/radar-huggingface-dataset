# SZLHOLDINGS/a11oy-v19-substrate

## Resumen

a11oy-v19-substrate es un adaptador LoRA PEFT publicado por la organizacion SZLHOLDINGS en Hugging Face, etiquetado en el Hub como `szl-kind:adapter`. Segun la informacion del propio repositorio, se construye sobre el modelo base `Qwen/Qwen3.5-0.8B`, con rango 16 y un unico fichero de pesos de 4.331.744 bytes (`final/adapter_model.safetensors`). No es, por tanto, un modelo independiente, sino un delta de ajuste fino que requiere el modelo base para ejecutarse.

El proyecto se presenta como parte de una familia bautizada "Rumi" (nombre quechua propuesto en un registro de nombres denominado Chakana, con caracter meramente de visualizacion) y linea K. La model card es un documento de auditoria tecnica: declara explicitamente que la mayoria de los datos (arquitectura, entrenamiento, evaluacion, benchmarks) son UNKNOWN o NOT RUN, que el commit prometido en GitHub es un gap y que no existe revision fusionada en el Hub.

Su relevancia practica es limitada en el estado actual: es un artefacto experimental y sin verificar, aunque si resulta relevante como ejemplo de model card centrada en procedencia y evidencia verificable. Toda evaluacion de calidad o idoneidad para produccion esta pendiente de evidencia independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un transformer; arquitectura concreta del base no disponible |
| Parametros totales | No disponible (no se declara el total del modelo base); el adaptador tiene 4.331.744 bytes |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`, segun el Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA en `final/adapter_model.safetensors`) |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Rango LoRA | 16 |
| Regiones | us |

## Arquitectura y entrenamiento

La unica informacion tecnica concreta disponible es que se trata de un adaptador PEFT LoRA, con rango 16, aplicado sobre `Qwen/Qwen3.5-0.8B`. El repositorio guarda el adaptador en el subdirectorio `final/` junto con su `adapter_config.json`. El SHA-256 observado del fichero de pesos en la revision del 28 de noviembre de 2026 es `c2a4d9e7258253211b74c0913a6fb7eb01f30d37ab4e6d9744112f6548161def`.

Respecto al entrenamiento, la model card recoge un resumen del productor para la ejecucion identificada como `OU30-V19-SUBSTRATE` que reporta 300 pasos y 11 ejemplos de validacion (held-out). No se especifica el numero de tokens, la composicion del dataset, ni si se empleo RLHF, DPO u otra fase de alineamiento. La propia card advierte de que la reproduccion independiente, la compatibilidad de carga del adaptador, el rendimiento en benchmarks y la preparacion para produccion permanecen sin verificar.

## Capacidades

- Al ser un adaptador LoRA sobre Qwen/Qwen3.5-0.8B, sus capacidades inheritas son las del modelo base, no documentadas en esta ficha.
- No se documentan capacidades especificas adicionales introducidas por el adaptador.
- Soporte de tool calling o function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: el Hub declara unicamente ingles.
- Capacidades especiales (vision, audio, modo thinking con etiquetas think): no documentadas en la informacion disponible.

## Casos de uso

- Evaluacion de procedencia y auditoria de artefactos ML: el repositorio funciona como caso de estudio de una model card centrada en lattice de evidencia, hashes SHA-256 y estado explicito de evidencias (LICENSE PRESENT, TRAIN UNKNOWN, STD BENCH NOT_RUN). Es util para equipos que disenen politicas de aceptacion de modelos en repositorios internos.
- Prototipacion de carga de adaptadores PEFT: el fichero `adapter_model.safetensors` y su `adapter_config.json` permiten probar flujos de carga de un LoRA de rango 16 sobre Qwen3.5-0.8B en entornos de investigacion, con la advertencia de que la carga no esta verificada de forma independiente.
- Experimentos de bajo coste en GPU de consumo: supeditado a la disponibilidad del modelo base Qwen3.5-0.8B, un adaptador de 4,3 MB anade un coste de memoria despreciable y cabe en una sola GPU consumer.
- Baseline para comparativas de ajuste fino de 300 pasos: el resumen del productor (300 pasos, 11 ejemplos held-out) sirve como referencia documentada de una ejecucion concreta, aunque sin metricas de calidad publicadas.
- Pruebas de pipelines de trazabilidad: el uso de etiquetas como `szl-audit:2026-12-21` y ficheros de recibos (`RESURRECTION_RECEIPT.json`) permite disenar y validar herramientas que verifiquen procedencia y firmas en artefactos de Hub.
- Docencia sobre buenas y malas practicas en model cards: el contraste entre las secciones declaradas (NOT RUN, UNKNOWN) y la ausencia de benchmarks publicados es un ejemplo claro de como declarar ausencia de evidencia en lugar de inventarla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente NOT RUN para MMLU-Pro, GPQA-Diamond, GSM8K, MATH-500, IFEval, BBH, ARC-C, TruthfulQA, SimpleQA y AbstentionBench, sin intervalos de confianza ni recibos de ejecucion.

## Requisitos de hardware

- VRAM para inferencia: no disponible para el adaptador aislado; depende del modelo base Qwen/Qwen3.5-0.8B, cuyos requisitos no se detallan en el repositorio. Un modelo de 0,8 B de parametros suele caber holgadamente en GPUs consumer, pero esta estimacion no esta respaldada por datos publicados en esta ficha.
- GPU recomendadas: no disponibles. Por tamano del base, cualquier GPU consumer reciente seria candidata, aunque sin verificacion de compatibilidad de carga.
- Cabe en consumer GPU: probablemente si, supeditado al tamano del base; no verificado.
- Opciones de despliegue: no documentadas. Al ser un adaptador PEFT, los frameworks habituales serian PEFT junto con transformers, o vLLM con soporte LoRA; ninguno aparece citado en la card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | a11oy-v19-substrate | Adaptador LoRA PEFT generico | Modelo base Qwen3.5-0.8B |
|---|---|---|---|
| Naturaleza | LoRA rango 16 sobre Qwen3.5-0.8B | LoRA variable | Modelo base completo |
| Parametros | 4,3 MB de pesos de adaptador | Variable | No disponible en la card |
| Contexto | No disponible | Variable | No disponible en la card |
| Benchmarks publicados | Ninguno (NOT RUN) | Depende del autor | No disponibles aqui |
| Licencia | Apache-2.0 | Depende del autor | Depende del propietario del base |
| Verificacion de carga | No verificada | No aplica | No aplica |
| Disponibilidad | Hub publico, sin descargas ni likes | Amplia | Publica |

No se dispone de otros modelos comparables concretos con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de evidencia incompleto: TRAIN, EVAL, SIGNED y HELD-OUT figuran como UNKNOWN; STD BENCH como NOT_RUN; GITHUB como GAP (repositorio nombrado sin commit).
- Compatibilidad de carga con Qwen/Qwen3.5-0.8B no verificada de forma independiente; no hay garantia de que el adaptador funcione en produccion.
- Sin benchmarks ni cifras de rendimiento: no es posible estimar calidad, riesgo de alucinacion ni rendimiento comparativo.
- El registro de nombres "Chakana" y el nombre "Rumi" son de visualizacion y no constituyen informacion tecnica verificable.
- Version en estado de borrador no fusionado (`HUB_PR_UNMERGED`), con posibles cambios o retirada del repositorio.
- Idioma declarado unicamente ingles, lo que limita su uso en castellano u otros idiomas.
- El uso comercial esta habilitado por Apache-2.0, pero conviene revisar las condiciones del modelo base Qwen3.5-0.8B, que no se documentan en esta ficha.
- El repositorio tiene cero descargas y cero likes, sin senales de uso o validacion por la comunidad.
- Riesgo de sesgos: no evaluado; al no existir evaluacion publicada, no se puede caracterizar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/a11oy-v19-substrate
- Arbol de la revision fijada (28 de noviembre): https://huggingface.co/SZLHOLDINGS/a11oy-v19-substrate/tree/1425faa622a8a5b3d6ab43b69e59393d88171d04/final
- Configuracion del adaptador: https://huggingface.co/SZLHOLDINGS/a11oy-v19-substrate/blob/1425faa622a8a5b3d6ab43b69e59393d88171d04/final/adapter_config.json
- Resumen de la ejecucion del productor: https://huggingface.co/SZLHOLDINGS/a11oy-v19-substrate/blob/1425faa622a8a5b3d6ab43b69e59393d88171d04/eval/gg-v1/summary.json
- Revision historica del 27 de noviembre: https://huggingface.co/SZLHOLDINGS/a11oy-v19-substrate/tree/1021651fad9dca00068f6d38e9a9f981cc30dbc0
- Recibo sin firma: https://huggingface.co/SZLHOLDINGS/a11oy-v19-substrate/blob/1021651fad9dca00068f6d38e9a9f981cc30dbc0/RESURRECTION_RECEIPT.json
- Modelo base referenciado: Qwen/Qwen3.5-0.8B
