# stock-agent/research-archive

## Resumen

research-archive es un repositorio de checkpoints de investigacion publicado por el usuario stock-agent en Hugging Face. No se trata de un modelo entrenado con un objetivo de despliegue, sino de un archivo consolidado de pesos intermedios y finales procedentes de varios proyectos de investigacion, empaquetados en un unico repositorio de 854,3 GB. Cada checkpoint conserva el formato de pesos de Hugging Face (safetensors o bin) junto con su config y tokenizer, y se puede cargar indicando la subcarpeta correspondiente.

El contenido documentado en la model card se centra en dos lineas de trabajo bajo el proyecto GRACEFUL-SCALING: por un lado, runs de RL sobre Qwen3-1.7B que continuan el checkpoint daman1209arora/Reliability-1.7B-final-idk-ckpt-1500 con un objetivo denominado retry-frontier (J = q - λC) variando λ y N; por otro, runs de Qwen3-0.6B-Base con el mismo objetivo sobre GSM8K+MATH12k y DAPO. La model card indica que se iran anadiendo mas carpetas.

Su relevancia es fundamentalmente para reproducibilidad e investigacion: permite descargar subconjuntos concretos de checkpoints sin tener que reconstruir runs completos, y conserva ficheros de nivel de run (config.yaml, experiment.json, metrics.jsonl) junto a los pesos. No es un modelo listo para produccion ni para uso general: es un archivo de artefactos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de los modelos base: Qwen3-1.7B y Qwen3-0.6B-Base en las carpetas documentadas) |
| Parametros totales | no disponible como valor unico; los checkpoints documentados corresponden a modelos de 1,7B y 0,6B |
| Parametros activos | no disponible (no se documenta que los modelos base sean MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors o pytorch_model*.bin, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors y pytorch_model*.bin, con config y tokenizer por checkpoint |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: agrega checkpoints de modelos base publicos. Segun la model card, las carpetas documentadas contienen runs de RL sobre Qwen3-1.7B (continuando daman1209arora/Reliability-1.7B-final-idk-ckpt-1500) y sobre Qwen3-0.6B-Base, con un objetivo de optimizacion retry-frontier formulado como J = q - λC, explorando distintos valores de λ y N. Los runs anteriores train_118786 y train_121126 se conservan en el repositorio hybrid-diff-ar/retry-frontier-checkpoints.

La seleccion de artefactos sigue una politica explicita: se excluyen estados del optimizador y estados de entrenamiento fragmentados (ficheros solo utiles para reanudar), se conservan el paso final, varios pasos intermedios equiespaciados y cualquier paso referenciado por una evaluacion del proyecto, y se mantienen ficheros de nivel de run como config.yaml, experiment.json y metrics.jsonl. Los modelos base y datasets publicos se omiten por poder descargarse de sus fuentes originales. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni detalles de RLHF/DPO.

## Capacidades

- Almacenamiento y distribucion de checkpoints de investigacion en formato Hugging Face, cargables con AutoModelForCausalLM.from_pretrained indicando subfolder.
- Descarga selectiva de subarboles mediante hf download con patrones include, util para evitar bajar los 854,3 GB completos.
- Preservacion de metadatos de run (config.yaml, experiment.json, metrics.jsonl) junto a los pesos.
- Los checkpoints documentados heredan las capacidades de sus modelos base (Qwen3-1.7B y Qwen3-0.6B-Base), orientadas a generacion de texto y razonamiento; no se detallan capacidades adicionales en la informacion disponible.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo thinking para los artefactos archivados.

## Casos de uso

- Reproduccion de experimentos de RL: descargar el checkpoint exacto de un paso concreto de un run retry-frontier y reanudar o replicar la evaluacion con la misma configuracion.
- Analisis de curvas de entrenamiento: usar metrics.jsonl y los checkpoints intermedios equiespaciados para estudiar la evolucion del objetivo J = q - λC a lo largo de los pasos.
- Comparativa de hiperparametros: cargar runs con distintos valores de λ y N sobre Qwen3-1.7B o Qwen3-0.6B-Base y medir su efecto en tareas de razonamiento matematico (GSM8K, MATH12k).
- Investigacion sobre fiabilidad y calibracion: partir del checkpoint Reliability-1.7B-final-idk-ckpt-1500 archivado para estudiar comportamiento de abstenerse o responder ante incertidumbre.
- Auditoria de artefactos: verificar que pesos, config y tokenizer de un paso concreto son consistentes antes de publicar resultados.
- Docencia y experimentacion con recursos limitados: emplear los checkpoints de 0,6B para practicar flujos de RL y evaluacion sin necesidad de infraestructura grande.
- Archivado a largo plazo: conservar en un unico repositorio los pesos que de otro modo se perderian al limpiar discos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia, un modelo de 1,7B en fp16 requiere del orden de 3,4 GB solo para pesos, y uno de 0,6B en fp16 alrededor de 1,2 GB, sin contar cache KV ni overhead.
- GPU recomendadas: no disponible. Los tamanos de 0,6B y 1,7B son compatibles con GPU de consumo en fp16, aunque la informacion no lo confirma para estos checkpoints concretos.
- Cabe en GPU de consumo: previsiblemente si para los checkpoints de 0,6B y 1,7B, pero no disponible como dato verificado.
- Opciones de despliegue: carga via transformers con subfolder; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio completo ocupa 854,3 GB; conviene descargar solo las subcarpetas necesarias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stock-agent/research-archive | checkpoints de 0,6B y 1,7B (documentados) | no disponible | no disponible | other | Hugging Face, 854,3 GB, 0 descargas |
| Qwen3-1.7B (modelo base) | 1,7B | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face |
| Qwen3-0.6B-Base (modelo base) | 0,6B | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face |
| daman1209arora/Reliability-1.7B-final-idk-ckpt-1500 | 1,7B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa directa no es significativa: research-archive es un contenedor de artefactos, no un modelo con rendimiento propio medido. Los datos de los modelos base y del checkpoint de partida no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo listo para produccion: es un archivo de checkpoints de investigacion sin garantias de calidad ni evaluacion publicada.
- La licencia "other" no especifica terminos; es imprescindible revisar las condiciones de los modelos base (Qwen3) y del checkpoint de partida antes de cualquier uso, especialmente comercial.
- El repositorio pesa 854,3 GB; descargarlo completo puede ser inviable y conviene usar descargas selectivas por subcarpeta.
- Los checkpoints intermedios pueden estar en estados de entrenamiento no convergidos y no representar el mejor rendimiento del run.
- No se documentan idiomas soportados, contexto maximo ni sesgos; estas propiedades dependen de los modelos base.
- Riesgo de alucinacion: inherente a los modelos de lenguaje subyacentes; no hay evaluacion especifica en la informacion disponible.
- La model card advierte de que se iran anadiendo carpetas, por lo que la estructura puede cambiar con el tiempo.
- No se incluyen estados del optimizador, de modo que reanudar un entrenamiento exacto desde estos checkpoints no es posible con los ficheros archivados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stock-agent/research-archive
- Checkpoint de partida citado: https://huggingface.co/daman1209arora/Reliability-1.7B-final-idk-ckpt-1500
- Repositorio de runs anteriores citado: hybrid-diff-ar/retry-frontier-checkpoints (referenciado en la model card; no se proporciona URL completa en la informacion disponible)
