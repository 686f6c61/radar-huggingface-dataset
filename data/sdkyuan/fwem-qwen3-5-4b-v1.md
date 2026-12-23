# sdkyuan/FWEM-Qwen3.5-4B-v1

## Resumen

FWEM-Qwen3.5-4B-v1 es un conjunto de pesos preentrenados de Fast Weight External Memory (FWEM) para el modelo base Qwen/Qwen3.5-4B, publicado por el autor sdkyuan. No se trata de un modelo completo, sino de 304,1 millones de parametros adicionales que implementan una memoria externa de pesos rapidos, pensada para ampliar la capacidad de retencion y recuperacion de informacion en contextos largos sobre el modelo Qwen3.5-4B subyacente. El repositorio ocupa 1,2 GB y se distribuye bajo licencia Apache 2.0.

La relevancia de esta publicacion radica en que propone una alternativa a las tecnicas clasicas de extension de contexto (ventanas deslizantes, compresion de KV cache o recuperacion externa basada en RAG): la memoria se integra como pesos rapidos dentro del propio modelo. El trabajo esta respaldado por el paper arXiv:2612.27029 ("Fast Weight External Memory", Yuan, Wang y Benti, 2026) y por un repositorio de codigo publico en GitHub. El modelo se publico en diciembre de 2026 y cuenta con 130 descargas y 1 like en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fast Weight External Memory (FWEM) sobre Qwen/Qwen3.5-4B; arquitectura interna del base no disponible |
| Parametros totales | 304.071.681 (pesos FWEM publicados; no incluye los parametros del modelo base Qwen3.5-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el tag "long-context" sugiere extension, pero no se especifica cifra) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo implementa Fast Weight External Memory (FWEM), un mecanismo de memoria neuronal externa basado en pesos rapidos que se acopla al modelo base Qwen/Qwen3.5-4B. Los pesos publicados (304,1 M de parametros) corresponden exclusivamente al modulo de memoria FWEM, no al modelo completo; es necesario cargar Qwen3.5-4B como base y aplicar estos pesos mediante la libreria `fwem` del autor. La model card no detalla la arquitectura interna del modulo FWEM (numero de capas, dimensiones, mecanismo de actualizacion de pesos rapidos) ni el proceso de entrenamiento.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de alineacion como RLHF o DPO. La unica referencia tecnica es el paper arXiv:2612.27029, que describe el metodo FWEM. La innovacion principal es el uso de pesos rapidos como memoria externa persistente, lo que en principio permite retener informacion mas alla de la ventana de contexto estandar sin recurrir a recuperacion externa.

## Capacidades

- Memoria externa de largo plazo: el modulo FWEM esta disenado para almacenar y recuperar informacion en contextos extensos, segun los tags "fast-weight-memory", "neural-memory" y "long-context".
- Generacion de texto: hereda las capacidades generativas del modelo base Qwen3.5-4B.
- Razonamiento y codigo: dependen del modelo base; no se documentan capacidades especificas adicionales.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Procesamiento de documentos largos con memoria persistente: el modulo FWEM permitiria mantener informacion de documentos extensos entre consultas sin reinyectar todo el contexto, util en analisis de contratos, informes o expedientes.
- Asistentes conversacionales de memoria larga: en conversaciones multi-turno prolongadas, la memoria de pesos rapidos podria retener preferencias y hechos del usuario mas alla de la ventana estandar del modelo base.
- Investigacion en mecanismos de memoria neuronal: el repositorio y el paper permiten reproducir y extender el metodo FWEM sobre modelos Qwen3.5, un caso de uso academico directo.
- Experimentos de extension de contexto sin RAG: como alternativa a pipelines de recuperacion externa, el modelo puede evaluarse en tareas de question answering sobre corpus largos donde se quiera evitar la infraestructura de un vector store.
- Prototipado de agentes con estado persistente: la memoria FWEM podria actuar como almacen de estado entre pasos de un agente, aunque no hay documentacion de soporte de tool calling.
- Evaluacion comparativa de tecnicas de memoria: util como linea base frente a metodos como memoria episodica, compresion de KV cache o ventanas deslizantes en benchmarks de contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica. Los pesos FWEM ocupan 1,2 GB en safetensors (304,1 M de parametros); a ellos se suma el modelo base Qwen3.5-4B, cuyo requisito de VRAM no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base Qwen3.5-4B y de la libreria `fwem`, sin datos publicados.
- Opciones de despliegue: la model card solo documenta la carga mediante la libreria `fwem` (`fwem.eval.fwem.load` con `HarnessConfig`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| FWEM-Qwen3.5-4B-v1 | 304,1 M (modulo FWEM) + base Qwen3.5-4B | no disponible | Apache 2.0 | Memoria externa de pesos rapidos sobre Qwen3.5-4B |
| Qwen/Qwen3.5-4B | no disponible en la informacion | no disponible | no disponible en la informacion | Modelo base sobre el que se aplica FWEM |
| Alternativas de memoria externa (RAG, KV cache comprimida) | no aplica | no disponible | variable | No son modelos comparables directamente; no hay datos de comparacion publicados |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar Qwen/Qwen3.5-4B como base y la libreria `fwem`; no funciona como un checkpoint completo de transformers.
- Documentacion muy escasa: la model card no detalla arquitectura interna, datos de entrenamiento, idiomas ni benchmarks, lo que dificulta evaluar su calidad en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; hereda los riesgos del modelo base.
- Sesgos: no documentados; dependen del modelo base Qwen3.5-4B y de los datos usados para entrenar el modulo FWEM.
- Contexto e idiomas: no se especifica la longitud de contexto efectiva ni los idiomas soportados.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B y del codigo `fwem`.
- Madurez: publicacion reciente (diciembre de 2026) con 130 descargas y 1 like; sin evidencia de uso en produccion.
- Dependencia de codigo externo: el flujo de carga depende de la API de `fwem`, que puede cambiar sin aviso.

## Enlaces

- Hugging Face: https://huggingface.co/sdkyuan/FWEM-Qwen3.5-4B-v1
- Paper: https://arxiv.org/abs/2612.27029
- Codigo: https://github.com/sdkyuanpanda/FWEM
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
