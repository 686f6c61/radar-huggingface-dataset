# SamtyBlunk/Huihui-Qwen3.8-27B-abliterated

## Resumen

Huihui-Qwen3.8-27B-abliterated es una variante "abliterated" (sin rechazos) del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario SamtyBlunk a partir del trabajo original de huihui-ai. El proceso de abliteration elimina la direccion de activacion asociada a las respuestas de rechazo, de modo que el modelo deja de negarse a responder ante peticiones que el modelo base filtraria. Es relevante para investigadores que estudian alineamiento, seguridad y comportamiento de modelos, asi como para casos donde los rechazos por defecto resultan un obstaculo.

El modelo conserva la arquitectura del Qwen3.8-27B original (tag `qwen3_5`, pipeline image-text-to-text), con aproximadamente 27.780 millones de parametros en pesos safetensors y un repositorio de 55,6 GB. Segun la model card, solo se han ablacionado las capas 18 a 51, manteniendo intactas las 15 primeras capas, ademas de preservar sin modificar los componentes MTP y visual. Esta estrategia busca retener mas del rendimiento original frente a una abliteration completa.

La licencia declarada es Apache 2.0. El modelo no registra descargas ni likes en el momento de la consulta y fue creado el 8 de diciembre de 2026. Se distribuye en formato safetensors para su uso con transformers, y existe una version empaquetada para Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tag qwen3_5), basado en Qwen/Qwen3.8-27B |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en safetensors; version Ollama disponible) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal con capacidad image-text-to-text (procesa imagen y texto de entrada y genera texto). La intervencion aplicada es una abliteration: se calcula la direccion de rechazo en el espacio de activaciones y se proyecta fuera de las matrices de pesos correspondientes, sin reentrenamiento. Segun la model card, la version mas reciente ablaciona unicamente las capas 18 a 51, dejando las 15 primeras sin modificar para preservar capacidades; los modulos MTP (multi-token prediction) y el encoder visual no han sido alterados.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, etapas de RLHF/DPO) ni innovaciones adicionales mas alla de la propia tecnica de abliteration, descrita como una implementacion "cruda" de prueba de concepto que no emplea TransformerLens. Existe una revision anterior descargable mediante el parametro `--revision d42ca89`.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Respuestas sin rechazos ante peticiones que el modelo base filtraria (comportamiento abliterated).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.8-27B (sin datos especificos de rendimiento en la informacion disponible).
- Soporte de las etiquetas think del modelo base (modo de razonamiento), segun se deduce del codigo de ejemplo de la model card que monitoriza el cierre de dichas etiquetas.
- Integracion con transformers mediante `AutoModelForCausalLM` y `AutoTokenizer` con `trust_remote_code=True`.
- Disponibilidad de ejecucion via Ollama con el tag `huihui_ai/Qwen3.8-abliterated`.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: comparar las respuestas del modelo abliterated con las del Qwen3.8-27B original para estudiar como se distribuye la direccion de rechazo en las capas y que capacidades se degradan al eliminarla.
- Red teaming y evaluacion de robustez: generar respuestas que el modelo base rechazaria para alimentar pipelines de pruebas de seguridad y clasificadores de contenido.
- Analisis de contenido sensible en entornos controlados: procesar y resumir material textual o visual que los filtros por defecto bloquearian, con revision humana posterior.
- Prototipado de asistentes conversacionales sin filtros: iterar sobre dialogos multi-turno donde los rechazos interrumpen el flujo, en entornos de desarrollo aislados.
- Experimentos multimodales: usar la via image-text-to-text para tareas de descripcion y analisis de imagenes combinadas con instrucciones textuales, aprovechando que el encoder visual no fue modificado.
- Despliegue local con Ollama: ejecutar el modelo en infraestructura propia para pruebas de concepto sin dependencia de APIs externas, usando el tag publicado por huihui_ai.
- Benchmarking de tecnicas de abliteration: evaluar el impacto de ablacionar solo las capas 18-51 frente a una abliteration completa, comparando la revision actual con la revision `d42ca89`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55,6 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda un minimo de 64-80 GB.
- En cuantizacion de 8 bits: en torno a 28-30 GB, viable en una unica GPU de 40-48 GB.
- En cuantizacion de 4 bits: en torno a 14-16 GB, potencialmente ejecutable en GPUs consumer de 24 GB (RTX 3090, RTX 4090) con contexto limitado.
- GPUs recomendadas: A100 80 GB, H100 80 GB para precision completa; A6000/L40S 48 GB para 8 bits; RTX 4090 para cuantizaciones agresivas.
- Opciones de despliegue: transformers (segun la model card), Ollama (tag oficial `huihui_ai/Qwen3.8-abliterated`); vLLM, llama.cpp o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated | 27,78 B | no disponible | imagen-texto | Apache 2.0 | Abliteration parcial (capas 18-51) |
| Qwen/Qwen3.8-27B (base) | 27,78 B | no disponible | imagen-texto | no disponible | Modelo original con rechazos |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La comparacion con alternativas de la misma categoria no puede completarse con datos contrastados a partir de la informacion disponible.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad: el modelo puede generar contenido danino, ilegal o sensible sin filtros, lo que exige supervision humana y controles externos en cualquier despliegue.
- Al ser una implementacion "cruda de prueba de concepto", cabe esperar degradacion de capacidades respecto al modelo base, aunque la ablacion parcial busca mitigarla; no se han publicado mediciones que lo cuantifiquen.
- Riesgo elevado de alucinacion y de respuestas erroneas sin las salvaguardas del modelo original.
- La model card no documenta sesgos conocidos, idiomas soportados ni longitud de contexto; estos datos deben obtenerse del modelo base Qwen3.8-27B.
- El autor del repositorio (SamtyBlunk) no coincide con el autor original de la tecnica (huihui-ai); conviene verificar la integridad de los pesos antes de usarlos en produccion.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada al desplegador toda la responsabilidad legal y etica sobre el contenido generado.
- Cero descargas y cero likes en el momento de la consulta: no existe validacion comunitaria del artefacto.
- Requiere `trust_remote_code=True` al cargar con transformers, lo que implica ejecutar codigo del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamtyBlunk/Huihui-Qwen3.8-27B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de la tecnica de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Version Ollama: https://ollama.com/huihui_ai/Qwen3.8-abliterated
- Repositorio Ollama (releases): https://github.com/ollama/ollama/releases
