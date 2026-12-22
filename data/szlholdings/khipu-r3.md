# SZLHOLDINGS/khipu-r3

## Resumen

khipu-r3 es un adaptador LoRA (formato PEFT) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B, orientado a generacion de texto conversacional. El repositorio incluye, ademas del adaptador, un checkpoint fusionado en precision completa (`model.safetensors` + `config.json`) generado mediante una fusion en CPU del adaptador con su base declarada, segun consta en `merge_receipt.json`. La licencia declarada es Apache 2.0, heredada del modelo base.

El proyecto se presenta como parte de la familia "Amawta · linea C" y se describe como una iteracion hermana o anterior de un modelo llamado Khipu que, segun la propia model card, permanece "gated" y sin promocionar mientras no se resuelva una condicion de abstencion restringida. La evidencia publicada es deliberadamente incompleta: la model card declara que los benchmarks estandar no se han ejecutado (`NOT RUN`) y que la evaluacion held-out figura como fallida (`FAIL`), con un unico resultado declarado de 1 acierto sobre 5 en una puerta canonica propia del autor.

Su relevancia practica es limitada pero clara para quien evalua modelos: sirve como ejemplo de adaptador pequeno sobre un modelo base de 0.8B, con trazabilidad documental (recibos de entrenamiento, fusion y evaluacion) pero sin validacion independiente ni firmas criptograficas verificadas. No hay datos publicados de idiomas soportados ni de rendimiento en tareas estandar, por lo que cualquier uso en produccion exigiria evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el transformer Qwen/Qwen3.5-0.8B; el repo incluye tambien checkpoint fusionado en precision completa |
| Parametros totales | No disponible (el recuento de parametros del Hub no esta verificado; la model card marca la escala como UNKNOWN) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT y checkpoint fusionado `model.safetensors` + `config.json`) |

## Arquitectura y entrenamiento

El artefacto de registro es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-0.8B, un modelo de la familia Qwen 3.5 de 0.8B parametros. El repositorio incluye ademas una fusion completa del adaptador en su base, realizada en CPU y documentada en `merge_receipt.json`, cargable directamente con `transformers`. La model card aclara que todas las cifras declaradas corresponden al adaptador y que los bytes fusionados no anaden ninguna afirmacion ni recibo held-out propio.

Sobre el entrenamiento solo se publica un recibo (`training_receipt.laptop-blackwell.json`), lo que sugiere que se ejecuto en una GPU de portatil de arquitectura Blackwell; no se detallan numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento. Tampoco se documenta ninguna innovacion tecnica especifica (decodificacion especulativa, atencion lineal, modo de razonamiento, etc.). La model card indica que el codigo fuente procede de un repositorio GitHub (`szl-holdings/szl-forge`) sin commit fijado, y que el estado del borrador es `HUB_PR_UNMERGED`.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (`text-generation`, tarea `conversational`).
- Herencia potencial de las capacidades del modelo base Qwen3.5-0.8B; no se documentan capacidades especificas del adaptador.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub figura como no disponible).
- Capacidades especiales (modo de razonamiento con etiquetas think, vision, audio): no disponible.

## Casos de uso

- Evaluacion de adaptadores LoRA de bajo coste: el repositorio permite estudiar el flujo completo de adaptador mas fusion en CPU sobre un base de 0.8B, util como plantilla para experimentos de ajuste fino en hardware modesto.
- Prototipado conversacional en local: al partir de un modelo de 0.8B, puede ejecutarse en equipos sin GPU dedicada para pruebas de concepto de chat, siempre que se acepte la ausencia de benchmarks estandar.
- Investigacion sobre trazabilidad de artefactos: los recibos de fusion, entrenamiento y evaluacion con hashes sha256 permiten auditar la cadena de custodia de un modelo, un caso de uso metodologico mas que de rendimiento.
- Comparacion de tecnicas de fusion de adaptadores: el par adaptador + checkpoint fusionado en el mismo repo facilita medir diferencias de comportamiento entre cargar el LoRA sobre la base y cargar los pesos fusionados.
- Generacion de texto de baja latencia en entornos embebidos: un base de 0.8B con pesos safetensors es viable en CPU o GPU consumer para tareas de completado corto, aunque el rendimiento real de este adaptador no esta medido.
- Banco de pruebas de evaluacion propia: dado que los benchmarks estandar figuran como `NOT RUN`, el modelo es adecuado como sujeto para construir pipelines de evaluacion held-out antes de considerar cualquier despliegue.

## Benchmarks y rendimiento

Los datos siguientes son los unicos declarados por el autor en el `model-index` de la model card:

| Benchmark / suite | Resultado | Verificado | Notas |
|---|---|---|---|
| SZL canonical held-out gate (n=5) | pass_rate 0.2 (1/5) | No | Dataset propio del autor (`szl-canonical-held-out-gate`); recibo enlazado en el Hub |
| MMLU-Pro | NOT RUN | No | Sin recibo |
| Resto de benchmarks estandar (HumanEval, GSM8K, etc.) | NOT RUN | No | La model card indica `standard_benchmarks: NOT_RUN` |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de la puerta canonica propia del autor, con muestra de 5 casos y sin verificacion independiente. La evidencia held-out figura explicitamente como `FAIL` en la lattice de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros del Hub no esta verificado y la model card marca la escala como UNKNOWN; no deben inferirse tamanos de pesos ni VRAM a partir de el.
- El modelo base declarado es Qwen/Qwen3.5-0.8B, de 0.8B parametros, lo que en principio situa la inferencia del base en el rango de consumer GPU, pero el adaptador y el checkpoint fusionado no tienen mediciones publicadas.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible con datos verificados; el entrenamiento se documento en una GPU de portatil Blackwell segun `training_receipt.laptop-blackwell.json`.
- Opciones de despliegue: carga con `transformers` (checkpoint fusionado) y con `peft` (adaptador). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Tamano del repositorio: 6.1 GB, lo que incluye adaptador, checkpoint fusionado y activos de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| khipu-r3 | No disponible (adaptador sobre base de 0.8B) | No disponible | 1/5 en puerta canonica propia; benchmarks estandar NOT RUN | apache-2.0 | Publico en Hugging Face (280 descargas) |
| Qwen/Qwen3.5-0.8B (base) | 0.8B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | apache-2.0 | Publico en Hugging Face |
| Otros adaptadores LoRA sobre bases de menos de 1B | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria; la unica referencia solida es el propio modelo base declarado.

## Limitaciones y advertencias

- Ausencia total de benchmarks estandar: MMLU-Pro y el resto de suites figuran como `NOT RUN`; el unico resultado es 1 acierto sobre 5 en una prueba propia del autor, sin verificacion independiente.
- La evidencia held-out figura como `FAIL` en la lattice de la model card, y la firma criptografica de los recibos aparece como `GAP`.
- La model card indica que Khipu permanece "gated" y sin promocionar mientras no se resuelva una condicion de abstencion restringida; khipu-r3 se describe como iteracion hermana o anterior.
- Estado del borrador: `HUB_PR_UNMERGED`; el codigo fuente en GitHub figura como `REPO_NAMED_NO_COMMIT`, sin commits fijados.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados; al ser un adaptador sobre un base de 0.8B, cabe esperar las limitaciones tipicas de modelos de ese tamano, aunque no estan documentadas.
- Licencia Apache 2.0 declarada tanto para el base como para la tarjeta, sin obligaciones NOTICE detectadas; aun asi, la ausencia de evaluacion impide recomendarlo para produccion sin pruebas propias.
- El checkpoint fusionado no tiene recibo held-out separado y no anade ninguna garantia sobre el adaptador.
- El nombre en quechua "Amawta r3" es solo de visualizacion, propuesto en un registro de nombres; el identificador real del modelo es el del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/khipu-r3
- Revision fijada en la model card: https://huggingface.co/SZLHOLDINGS/khipu-r3/tree/b584c62c6844d1dcd9097e780221939115d755b6
- Recibo de fusion: https://huggingface.co/SZLHOLDINGS/khipu-r3/blob/b584c62c6844d1dcd9097e780221939115d755b6/merge_receipt.json
- Recibo de evaluacion: https://huggingface.co/SZLHOLDINGS/khipu-r3/blob/b584c62c6844d1dcd9097e780221939115d755b6/receipts/eval/khipu-r3-exact-bytes-eval-20261107.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/khipu-r3/blob/b584c62c6844d1dcd9097e780221939115d755b6/training_receipt.laptop-blackwell.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio GitHub citado (sin commit fijado): szl-holdings/szl-forge (no se proporciona URL directa en la informacion disponible)
