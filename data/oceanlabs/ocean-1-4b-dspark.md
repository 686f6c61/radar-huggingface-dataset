# OceanLabs/Ocean-1-4B-DSpark

## Resumen

Ocean-1-4B-DSpark es un modelo de lenguaje de tipo decoder-only publicado por OceanLabs bajo el identificador `OceanLabs/Ocean-1-4B-DSpark`, aunque su propia model card lo denomina D-Spark-4B. Se presenta como un modelo compacto de proposito general optimizado para inferencia eficiente en dispositivos pequenos, con soporte declarado de hasta 1.048.576 tokens de contexto y mas de 200 idiomas. Su interes tecnico principal reside en la arquitectura hibrida de atencion: la mayoria de capas usan sliding-window attention de 512 tokens y solo una de cada cinco es de atencion completa, lo que reduce el coste del KV-cache.

Es fundamental senalar una advertencia publicada por el propio autor el 23 de noviembre de 2026: los pesos de este repositorio son byte a byte identicos a los de `XHToken/Spark-X2.5-4B` (verificado por SHA-256 de los ficheros safetensors). Solo se han modificado la configuracion, el chat template y la documentacion, ademas del patron de capas sliding/full (4:1 en lugar de 3:1) y el valor de intermediate size (10240 en lugar de 9216). Por tanto, no existe entrenamiento adicional ni mejora de benchmarks atribuible a este repositorio.

El modelo tiene 3.920.000.000 parametros segun los safetensors, hidden size de 2560, 36 capas, 16 cabezas de atencion (4 de KV), dimension de cabeza 256 y vocabulario de 131.072 tokens, en precision bfloat16. Se distribuye con licencia Apache 2.0, lo que permite uso comercial, pero requiere `trust_remote_code=True` y la revision previa de los ficheros Python incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only hibrido con sliding-window attention (512) y capas de atencion completa dispersas; patron 4 sliding : 1 full |
| Parametros totales | 3.920.000.000 (aprox. 4,1 B segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (maximo declarado) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en bfloat16) |
| Idiomas soportados | Ingles declarado en metadatos; la model card afirma mas de 200 idiomas, sin listado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 8,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con 36 capas, hidden size 2560, intermediate size 10240, 16 cabezas de atencion y 4 cabezas KV, con dimension de cabeza 256. La innovacion declarada es el patron hibrido de atencion: cuatro capas consecutivas con sliding-window attention de 512 tokens seguidas de una capa de atencion completa, repetido a lo largo de la red y terminando en sliding. Este diseno reduce el KV-cache y el coste computacional en contextos largos, a costa de que la mayoria de capas solo vean una ventana local de 512 tokens.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o similar. La model card menciona un modo de razonamiento (thinking) activado por defecto mediante el chat template, desactivable con `chat_template_kwargs: {"enable_thinking": false}`, pero no detalla el proceso de entrenamiento que lo produce. Dado el aviso de correccion, debe asumirse que las capacidades reales son las del modelo base `XHToken/Spark-X2.5-4B`, y que cualquier afirmacion sobre entrenamiento adicional en este repositorio no esta respaldada por los pesos.

## Capacidades

- Generacion de texto conversacional y de proposito general: asistencia, redaccion y traduccion.
- Razonamiento y matematicas a nivel de modelo de 4B, sin datos de benchmark propios publicados.
- Generacion de codigo y tareas de programacion cotidiana.
- Soporte declarado de tool calling y function calling, orientado a flujos de agentes.
- Flujos agenticos multi-paso y compatibilidad con frameworks de agentes populares.
- Capacidades multilingues: la model card afirma mas de 200 idiomas, aunque los metadatos solo declaran ingles.
- Modo de razonamiento (thinking) activado por defecto via chat template, desactivable por parametro.
- Contexto largo declarado de hasta 1.048.576 tokens, con la salvedad del patron de atencion mayoritariamente local.
- Compatibilidad de despliegue con vLLM, SGLang, llama.cpp, Ollama, LM Studio y MLX en Apple Silicon; fine-tuning con Llama-Factory.

## Casos de uso

- Asistente conversacional en dispositivo: el modelo cabe en GPUs de consumo y en Apple Silicon via MLX, por lo que puede ejecutarse localmente para un asistente personal sin enviar datos a la nube; el sliding-window de 512 tokens mantiene bajo el consumo de KV-cache en conversaciones largas.
- Generacion de codigo en pipelines de desarrollo: con soporte de tool calling puede integrarse en flujos de CI/CD o en editores para autocompletado y generacion de tests, verificando siempre la salida por el riesgo de codigo incorrecto.
- Agentes automatizados de tareas: su compatibilidad con frameworks de agentes y el modo thinking permiten construir agentes multi-paso para consultas a APIs, extraccion de datos o automatizacion de tramites internos, con contexto suficiente para mantener el historial de herramientas.
- Traduccion y redaccion multilingue: la afirmacion de mas de 200 idiomas lo hace apto para borradores de traduccion y redaccion en entornos con recursos limitados, aunque conviene validar la calidad en los idiomas de interes dado que solo el ingles esta declarado en metadatos.
- Procesamiento de documentos largos en local: con 1M de tokens declarados puede indexar o resumir contratos, manuales o expedientes extensos en hardware modesto, si bien la atencion mayoritariamente local limita la recuperacion de informacion muy distante; es recomendable combinar con RAG.
- Prototipado e investigacion: al ser Apache 2.0 y de tamano reducido, sirve para experimentar con fine-tuning (Llama-Factory), evaluar estrategias de atencion hibrida o comparar tecnicas de decodificacion sin coste de infraestructura elevado.
- Atencion al cliente automatizada de bajo coste: conversaciones multi-turno con contexto largo y tool calling para consultar estado de pedidos o bases de conocimiento, desplegable en vLLM o SGLang sobre una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han ejecutado benchmarks propios para este repositorio y remite a la tarjeta del modelo base `XHToken/Spark-X2.5-4B` para las puntuaciones medidas. Dado que los pesos son identicos al original, cualquier cifra del modelo base seria aplicable en teoria, pero no se dispone de esos numeros en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 8 GB solo para pesos (3,92 B parametros x 2 bytes), mas KV-cache y activaciones; en la practica se recomienda 12-16 GB para contexto moderado.
- Cuantizacion a 8 bits: unos 4 GB de pesos; a 4 bits: unos 2-2,5 GB, lo que permite ejecucion en GPUs de consumo con 6-8 GB de VRAM.
- GPU recomendadas: RTX 4090, RTX 3090, RTX 4080 para bfloat16 con contexto amplio; A100 o H100 para contexto muy largo o alto throughput; GPUs de 8 GB (RTX 3060 Ti, RTX 4060) viables con cuantizacion.
- Cabe en GPU de consumo: si, tanto en bfloat16 en tarjetas de 12 GB o mas como cuantizado en tarjetas de 6-8 GB.
- Apple Silicon: soporte declarado via MLX, adecuado para equipos con memoria unificada de 16 GB o mas.
- Opciones de despliegue: vLLM, SGLang, llama.cpp, Ollama, LM Studio, Transformers con `trust_remote_code=True`.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card afirma mejoras de TTFT y throughput frente a modelos de 4B similares gracias al mayor ratio de capas sliding-window, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ocean-1-4B-DSpark | 3,92 B | 1.048.576 | Apache 2.0 | Pesos identicos a Spark-X2.5-4B; atencion hibrida 4:1 |
| XHToken/Spark-X2.5-4B | no disponible | no disponible | no disponible | Modelo base del que proceden los pesos; unica fuente de benchmarks segun el autor |
| Otros modelos de clase 4B | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria (por ejemplo, modelos de 3-4B de otras familias) en parametros, contexto, rendimiento y disponibilidad. La comparacion mas directa y verificable es con el modelo base, del que este repositorio solo difiere en configuracion y chat template.

## Limitaciones y advertencias

- Los pesos son byte a byte identicos a `XHToken/Spark-X2.5-4B`; no hay entrenamiento adicional. Cualquier afirmacion de mejora en benchmarks debe tratarse con escepticismo y verificarse contra el modelo base.
- Riesgo de alucinacion y de generar codigo incorrecto; la propia model card recomienda verificar las salidas.
- No hay benchmarks propios medidos para este repositorio.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python incluido en el repositorio; debe revisarse antes de usarlo en produccion.
- Los contextos muy largos (hasta 1M tokens declarados) consumen mucha memoria de GPU; ademas, la mayoria de capas solo atienden una ventana de 512 tokens, por lo que la recuperacion de informacion distante puede degradarse.
- Solo el ingles esta declarado en los metadatos de idioma; la afirmacion de mas de 200 idiomas no esta respaldada por un listado ni por evaluaciones.
- Hereda los sesgos y limitaciones del modelo base, no documentados en detalle.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero LICENSE del repositorio y las condiciones del modelo base.
- El modo thinking activado por defecto puede aumentar la longitud de las respuestas y la latencia; desactivarlo si no se necesita razonamiento explicito.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OceanLabs/Ocean-1-4B-DSpark
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Licencia: https://huggingface.co/OceanLabs/Ocean-1-4B-DSpark/blob/main/LICENSE
