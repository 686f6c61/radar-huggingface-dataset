# sercetexam9/banh-mi-biet-bay-4821

## Resumen

`sercetexam9/banh-mi-biet-bay-4821` es un repositorio de Hugging Face asociado a un experimento de investigacion sobre extraccion de relaciones documentales (relation extraction) denominado MR-SpecIB, evaluado sobre el corpus Re-DocRED. El autor, `sercetexam9`, publica en la model card un procedimiento reproducible completo para descargar checkpoints, verificar su integridad, reentrenar configuraciones concretas y ejecutar la rejilla experimental completa, en lugar de una descripcion de modelo generativo convencional.

El contenido tecnico apunta a un modelo de tipo encoder basado en DeBERTa (la model card indica que DeBERTa se descarga de forma publica como backbone), afinado para la tarea de relation extraction sobre documentos largos con entidades y relaciones anotadas. El repositorio ocupa 47,3 GB, lo que sugiere que incluye pesos en formato safetensors junto con artefactos de entrenamiento y datos procesados, aunque no se detalla la distribucion exacta de ese tamano.

Es relevante ahora porque documenta un protocolo experimental con hashes de codigo y configuracion bloqueada (`code_hash`, `locked_config_hash`), verificacion SHA-256 de checkpoints y evaluacion F1 en dev con tolerancia de 0,05, lo que facilita la replicabilidad en un area (extraccion de relaciones en documentos) donde la comparabilidad entre resultados suele ser problematica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer basado en DeBERTa (backbone descargado de forma publica); detalles de capas y dimensiones no disponibles |
| Parametros totales | No disponible (la model card menciona variantes "small" y "base", sin cifras exactas) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors` por cada vuelta de entrenamiento) |

## Arquitectura y entrenamiento

La model card describe el flujo experimental de MR-SpecIB sobre Re-DocRED, no la arquitectura interna con detalle. Se infiere un encoder DeBERTa afinado para relation extraction, con un modulo propio (`mr_specib_core.py`) que implementa la variante MR-SpecIB y expone hiperparametros como `spectral_top_k` y `hub_route_degree`. El modo de entrenamiento `full` utiliza todos los pares de entidades, mientras que `holdhub` excluye los pares que contienen super-hubs para medir generalizacion fuera de distribucion por grado (Degree-OOD).

El entrenamiento se organiza en vueltas identificadas como `METODO:SEED:MODO` (por ejemplo `MR-SpecIB:41:full`), con datos, orden de batches, nombres de reemplazo e inicializacion fijados por semilla. Cada vuelta guarda `model.safetensors`, `run.json` (con metricas, hiperparametros y hashes) y `train.log`. La fuente de datos es `tonytan48/Re-DocRED` en una revision fijada en `LOCKED_CONFIG.json`, con un repositorio auxiliar `sercetexam9/ucs-ib-redocred-processed` que contiene JSON originales, caracteristicas procesadas y un conjunto Entity-Swap. No se mencionan datos de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Extraccion de relaciones entre entidades en documentos (relation extraction), tarea principal del repositorio.
- Evaluacion de generalizacion fuera de distribucion mediante el modo `holdhub` (Degree-OOD) y la opcion `--dev-ood`.
- Verificacion de integridad de checkpoints mediante SHA-256 y recalculo de F1 en dev con umbral de discrepancia de 0,05.
- Ejecucion reproducible de rejillas experimentales con control de hashes de codigo y configuracion.
- Soporte de evaluacion con conjunto Entity-Swap para analisis de robustez.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Replicacion de experimentos de relation extraction: un investigador puede descargar los checkpoints y el codigo, ejecutar `eval_checkpoint.py` sobre `run.json` y `model.safetensors`, y comprobar que el F1 en dev coincide con el reportado dentro de la tolerancia de 0,05.
- Analisis de robustez frente a super-hubs: el modo `holdhub` permite entrenar excluyendo pares con entidades de alto grado y medir la caida de rendimiento en Degree-OOD, util para estudiar sesgos estructurales en grafos de documentos.
- Comparacion controlada de metodos: las vueltas se comparan solo cuando coinciden `code_hash` (SHA-256 de `mr_specib_core.py`) y `locked_config_hash`, lo que permite auditorias de resultados entre configuraciones.
- Evaluacion de sensibilidad a hiperparametros: el script `dev_stage.py` ejecuta tuning mas tres semillas en dev con puerta de control, adecuado para seleccionar configuraciones sin tocar el conjunto de test.
- Validacion de pipelines de extraccion de relaciones en documentos largos: el modelo puede integrarse en un flujo que extraiga tripletas entidad-relacion de documentos tipo Re-DocRED, siempre que se respete la revision de datos fijada.
- Estudio de tecnicas de seleccion espectral: el hiperparametro `spectral_top_k` (por ejemplo, valor 8 en el ejemplo de la model card) permite analizar el efecto de la seleccion espectral de componentes en la tarea.
- Docencia y formacion en reproducibilidad: el repositorio sirve como ejemplo de protocolo con datos fijados por revision, hashes verificables y separacion estricta entre dev y test.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se recalcula F1 en dev y que existe una tolerancia de 0,05 frente al valor de `run.json`, pero no incluye cifras concretas de F1, precision, recall ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7 GB por vuelta para la variante small y aproximadamente 10 GB para la variante base, segun la model card; se recomienda espacio libre adicional cuando se ejecutan vueltas en paralelo.
- GPU recomendadas: la model card indica que se ejecuto con una GPU NVIDIA y torch 2.14.1+cu132; no especifica modelos concretos de GPU.
- Compatibilidad con GPU de consumo: no se confirma explicitamente, pero el requisito de 7-10 GB por vuelta es compatible con GPU de consumo de gama alta con 12 GB o mas de VRAM.
- Opciones de despliegue: el flujo documentado usa scripts propios (`eval_checkpoint.py`, `run_one.py`, `dev_stage.py`, `run_all.py`) y un notebook `UCS_IB_v16_MR_SpecIB_LLM_EndToEnd.ipynb`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Repositorio: 47,3 GB en total, por lo que se necesita espacio en disco equivalente antes de descargar checkpoints y datos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de benchmarks ni referencias a modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La model card esta redactada en vietnamita y describe un experimento de investigacion, no un modelo listo para produccion; no hay garantias de soporte ni mantenimiento.
- Licencia no disponible: no se puede asumir uso comercial permitido.
- Idiomas soportados no disponibles; el backbone DeBERTa es predominantemente ingles y el corpus Re-DocRED tambien, por lo que el rendimiento en castellano no esta caracterizado.
- Longitud de contexto no disponible; los documentos largos de Re-DocRED pueden requerir estrategias de truncado o segmentacion no documentadas.
- Riesgo de alucinacion no evaluado en la informacion disponible; al tratarse de extraccion de relaciones, el riesgo principal es de falsos positivos y negativos en tripletas.
- Los resultados en GPU no son completamente deterministas: la model card indica que reentrenar da un F1 cercano, no identico bit a bit.
- No se deben usar metricas de test para seleccionar configuracion; el protocolo completo esta en `PROTOCOL.md`.
- Los checkpoints y datos procesados pueden estar en repositorios privados y requerir token de lectura.
- El tamano del repositorio (47,3 GB) puede ser prohibitivo en entornos con disco limitado.

## Enlaces

- Hugging Face: https://huggingface.co/sercetexam9/banh-mi-biet-bay-4821
- Repositorio de checkpoints citado en la model card: https://huggingface.co/sercetexam9/ucs-ib-mr-specib-checkpoints
- Repositorio de datos procesados citado en la model card: https://huggingface.co/sercetexam9/ucs-ib-redocred-processed
- Dataset Re-DocRED: https://huggingface.co/datasets/tonytan48/Re-DocRED
