# shloksutar/fraud-detector

## Resumen

`shloksutar/fraud-detector` es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario shloksutar y publicado en Hugging Face. Se trata de un modelo de lenguaje de 1.500 millones de parametros orientado, segun su nombre, a tareas de deteccion de fraude, aunque la model card no documenta ni el conjunto de datos ni la tarea concreta de entrenamiento. El modelo se ha entrenado mediante SFT (supervised fine-tuning) con la libreria TRL de Hugging Face.

El modelo hereda la arquitectura transformer decoder-only de la familia Qwen2.5, con una ventana de contexto de 32.768 tokens en su version base (dato no confirmado en esta ficha por falta de informacion especifica del autor). Es relevante principalmente como ejemplo de ajuste fino ligero sobre un modelo pequeno, adecuado para despliegues con recursos limitados, pero su falta de documentacion, su licencia no declarada y la ausencia de benchmarks publicados limitan seriamente su uso en produccion.

La model card es practicamente una plantilla autogenerada por TRL: no describe el dataset de entrenamiento, no incluye ejemplos especificos del dominio de fraude y el unico ejemplo de uso que proporciona es una pregunta generica sobre viajes en el tiempo, lo que sugiere que el autor no ha adaptado la documentacion al proposito declarado del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; la base Qwen2.5-1.5B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, cuantificable a GGUF/AWQ mediante herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card incluye un campo `licence: license` sin valor real) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención causal estándar, normalización RMSNorm, activación SwiGLU y embeddings de tokens con peso atado. Sobre esta base se ha aplicado un ajuste fino supervisado (SFT) mediante TRL 1.16.0, con Transformers 5.20.2, PyTorch 2.11.0+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo etapas de RLHF o DPO, ni hiperparametros como learning rate, batch size o numero de epochs. Tampoco se documenta ninguna innovacion tecnica adicional. El unico dato verificable es que el entrenamiento se realizo con SFT y que el modelo se genero con la plantilla `generated_from_trainer` de Hugging Face.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de la base instruct.
- Razonamiento basico y respuesta a instrucciones en formato chat.
- Generacion de codigo y matematicas a nivel de un modelo de 1,5B (capacidad limitada).
- Soporte de tool calling y function calling: no confirmado en la model card; la base Qwen2.5-1.5B-Instruct lo soporta, pero el ajuste fino puede haber degradado esta capacidad.
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades multilingues: no documentadas; la base Qwen2.5 soporta varios idiomas, pero el ajuste fino puede haber reducido el rendimiento fuera del idioma de entrenamiento.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.
- Deteccion de fraude: proposito declarado por el nombre del modelo, pero sin documentacion ni ejemplos que lo respalden.

## Casos de uso

- Clasificacion de transacciones sospechosas: el modelo podria usarse como componente de un pipeline que recibe descripciones de transacciones y devuelve una etiqueta o justificacion, siempre que se valide con un conjunto de datos propio, ya que el autor no documenta el entrenamiento en este dominio.
- Analisis de conversaciones de soporte para detectar patrones de ingenieria social: con su ventana de contexto heredada (hasta 32.768 tokens en la base), podria procesar historiales de chat completos, aunque la falta de benchmarks impide garantizar su eficacia.
- Prototipado rapido de asistentes antifraude: al ser un modelo de 1,5B, cabe en GPUs de consumo y permite iterar rapidamente en entornos de desarrollo antes de escalar a modelos mayores.
- Generacion de informes de alertas: el modelo puede redactar resumenes en lenguaje natural a partir de datos estructurados de alertas, integrado en un sistema de gestion de casos.
- Filtrado previo en pipelines de moderacion: como primera capa de bajo coste que descarte falsos positivos antes de invocar un modelo mayor, reduciendo el coste por inferencia.
- Educacion y formacion interna: servir como ejemplo didactico de ajuste fino con TRL y SFT para equipos que quieran replicar el proceso con sus propios datos de fraude.

En todos los casos, la ausencia de documentacion sobre el dataset y de benchmarks obliga a una evaluacion propia exhaustiva antes de cualquier uso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion, ni comparaciones con la base Qwen2.5-1.5B-Instruct, ni resultados en tareas de deteccion de fraude.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3 GB de pesos mas overhead de activaciones y KV cache (unos 4-5 GB en total para contextos moderados).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,6 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 0,9 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 6 GB o mas, e incluso en CPU con llama.cpp u Ollama.
- Opciones de despliegue: transformers (pipeline), vLLM, TGI, llama.cpp y Ollama tras conversion a GGUF, ya que el repo solo incluye safetensors.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| shloksutar/fraud-detector | 1,5B | no disponible (base: 32.768) | no disponible | Hugging Face | Fine-tune SFT sin documentar |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | Hugging Face | Modelo base, documentado y con benchmarks publicados |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 | Apache 2.0 (Qwen license para algunos tamanos) | Hugging Face | Alternativa de mayor capacidad con documentacion completa |
| meta-llama/Llama-3.2-1B-Instruct | 1B | 128.000 | Llama 3.2 Community License | Hugging Face | Alternativa de tamano similar con contexto mucho mayor |

La comparativa directa de rendimiento no es posible porque el modelo ajustado no publica metricas. Frente a su base, el fine-tune puede haber mejorado en el dominio de fraude (no verificado) a costa de degradar capacidades generales, algo habitual en ajustes SFT con datasets pequenos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar de Qwen2.5, puede reproducir sesgos presentes en los datos de la base y en el dataset de ajuste, que se desconoce.
- Riesgo de alucinacion: alto en un modelo de 1,5B, especialmente si se usa fuera del dominio de entrenamiento; no hay evaluaciones que lo cuantifiquen.
- Limitaciones de contexto o idioma: la model card no especifica contexto ni idiomas; el ajuste fino puede haber reducido el soporte multilingue de la base.
- Restricciones de licencia: la licencia no esta declarada, lo que impide determinar si el uso comercial esta permitido. La base Qwen2.5-1.5B-Instruct es Apache 2.0, pero el autor no confirma la licencia del derivado.
- Documentacion insuficiente: no se describe el dataset, los hiperparametros ni la tarea exacta; el ejemplo de la model card es generico y no relacionado con fraude.
- Sin benchmarks: no hay evidencia publicada de que el modelo funcione mejor que la base en deteccion de fraude.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.
- Para produccion: se recomienda evaluar contra la base Qwen2.5-1.5B-Instruct y contra un modelo mayor antes de adoptarlo, y contactar con el autor para aclarar la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shloksutar/fraud-detector
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de TRL: https://github.com/huggingface/trl
- Documentacion de TRL: https://huggingface.co/docs/trl
