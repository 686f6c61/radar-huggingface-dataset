# Piter254/Shimmer-Pro-31B-EXL3-4.14bpw

## Resumen

Shimmer-Pro-31B-EXL3-4.14bpw es una cuantizacion en formato EXL3 (ExLlamaV3) a 4,14 bits por peso del modelo Shimmer-Pro-31B, publicado por LatitudeGames. La ficha corresponde al repositorio de Piter254, que distribuye los pesos cuantizados listos para cargar con ExLlamaV3 y ejecutar inferencia en GPU con un consumo de VRAM reducido.

El modelo base se etiqueta como familia "gemma4", lo que indica que la arquitectura deriva de la familia Gemma. El repositorio ocupa 19,7 GB y el Hub declara 9.825.296.620 parametros en los metadatos de pesos, cifra que no coincide con los 31B que sugiere el nombre del modelo base; esa discrepancia debe tenerse en cuenta al planificar el despliegue.

Es relevante ahora porque las cuantizaciones EXL3 a ~4 bits permiten ejecutar modelos de la clase 30B en GPUs de consumo alto (24 GB) con perdida de calidad contenida, y porque la licencia Apache 2.0 del repositorio facilita su uso comercial, siempre que se respeten las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma ("gemma4" segun los tags del repositorio); detalles de atencion y capas no disponibles |
| Parametros totales | 31B segun el nombre del modelo base; 9.825.296.620 segun los metadatos de pesos del Hub (dato discrepante) |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4,14 bits por peso (bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3 para ExLlamaV3) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base ni su proceso de entrenamiento: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. Los tags del repositorio apuntan a la familia Gemma ("gemma4"), y el modelo base es LatitudeGames/Shimmer-Pro-31B, del que este repositorio es una cuantizacion.

La unica innovacion tecnica documentada es la propia cuantizacion: EXL3 es el formato de cuantizacion de ExLlamaV3, disenado para comprimir pesos a un numero fraccionario de bits por peso (aqui 4,14 bpw) manteniendo la inferencia en GPU con kernels optimizados. No se especifica el metodo exacto (GPTQ-like, calibracion, grupo de cuantizacion) ni el dataset de calibracion empleado.

## Capacidades

- Generacion de texto autoregresiva en el modelo base; las capacidades concretas del modelo base no estan documentadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles.
- Inferencia optimizada en GPU mediante ExLlamaV3, con pesos ya cuantizados a 4,14 bpw.

## Casos de uso

- Inferencia local en GPU de consumo: cargar el modelo con ExLlamaV3 en una GPU de 24 GB (por ejemplo, RTX 4090) aprovechando la cuantizacion a 4,14 bpw, que reduce el peso en VRAM frente a los pesos en precision completa.
- Servicio de generacion de texto en produccion con licencia permisiva: al declararse Apache 2.0 en el repositorio, puede integrarse en backends propios, sujeto a las condiciones del modelo base.
- Prototipado rapido de aplicaciones de chat: ExLlamaV3 ofrece una API Python sencilla para levantar un endpoint de generacion con el modelo cuantizado.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir la degradacion de calidad de EXL3 a 4,14 bpw frente a los pesos originales de Shimmer-Pro-31B.
- Despliegue en estaciones de trabajo con una sola GPU: el tamano de repo de 19,7 GB permite almacenar los pesos en disco local y cargarlos en memoria de GPU sin infraestructura multinodo.
- Fine-tuning ligero o adaptadores sobre la version cuantizada: no recomendado en general para EXL3, pero el repositorio puede servir como base para experimentos de LoRA si la herramienta lo soporta (no documentado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan aproximadamente 19,7 GB en disco a 4,14 bpw; en inferencia hay que sumar la cache KV, que depende de la longitud de contexto (no disponible). Como referencia, un modelo de 31B a 4 bits suele requerir entre 20 y 24 GB de VRAM con contexto moderado.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para contexto corto o moderado; A6000 (48 GB), A100 (40/80 GB) o H100 (80 GB) para contextos largos o lotes mayores.
- GPU de consumo: si cabe en GPUs de 24 GB, siempre que el contexto y el lote se mantengan pequenos; en GPUs de 16 GB o menos es probable que no quepa.
- Opciones de despliegue: ExLlamaV3 (formato nativo), y a traves de el, integraciones como TabbyAPI o servidores compatibles con la API de OpenAI. No es compatible con llama.cpp, Ollama ni vLLM en formato EXL3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Piter254/Shimmer-Pro-31B-EXL3-4.14bpw | 31B (nombre) / 9,83B (metadatos) | no disponible | EXL3 4,14 bpw | Apache 2.0 | Hugging Face |
| LatitudeGames/Shimmer-Pro-31B (modelo base) | 31B segun el nombre | no disponible | Pesos originales | no disponible | Hugging Face |
| Otras cuantizaciones de Shimmer-Pro-31B (GGUF, AWQ, etc.) | 31B | no disponible | GGUF / AWQ / otras | segun repositorio | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 4,14 bpw introduce perdida de calidad frente a los pesos originales; no hay evaluaciones publicadas que cuantifiquen esa degradacion.
- Discrepancia de parametros: el nombre indica 31B, pero el Hub declara 9.825.296.620 parametros en los metadatos de pesos. Verificar el modelo base antes de usar el repositorio en produccion.
- La model card es minima: no hay informacion sobre contexto, idiomas, sesgos, datos de entrenamiento ni alineamiento.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay documentacion especifica para este modelo.
- Licencia: el repositorio declara Apache 2.0, pero el modelo base (LatitudeGames/Shimmer-Pro-31B) no tiene licencia documentada en la informacion disponible; conviene confirmar las condiciones del modelo base antes de un uso comercial.
- Formato propietario de ExLlamaV3: no es portable a llama.cpp, Ollama o vLLM sin reconvertir.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en comunidad ni validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Piter254/Shimmer-Pro-31B-EXL3-4.14bpw
- Modelo base: https://huggingface.co/LatitudeGames/Shimmer-Pro-31B
- ExLlamaV3 (no se ha proporcionado enlace en la informacion disponible)
