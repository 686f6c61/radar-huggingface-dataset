# psardin/Qwen3.8-27B-opencode-merged-FP8

## Resumen

Qwen3.8-27B-opencode-merged-FP8 es un modelo derivado (merge + cuantizacion) publicado por el usuario psardin en Hugging Face. Se construye fusionando el modelo base Qwen/Qwen3.8-27B con el adaptador harness-hub/Qwen3.8-27B-opencode-adapted, y posteriormente cuantizando el resultado a FP8 mediante compressed-tensors. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada imagen + texto, y la arquitectura etiquetada es qwen3_5.

El modelo no es un entrenamiento original: es una combinacion de pesos orientada a reforzar el comportamiento del modelo base en tareas de harness/opencode (entornos de agentes y generacion de codigo asistida), empaquetada en un formato FP8 que reduce el peso del repositorio a 31,3 GB para unos 27.780 millones de parametros. La licencia es Apache 2.0, heredada del modelo base.

Es relevante para desarrolladores que quieran desplegar un modelo de ~28B con capacidades de agente y vision en hardware con memoria limitada, aprovechando la cuantizacion FP8 y la compatibilidad con endpoints declarada en los tags. La informacion publica disponible es muy escasa: la model card apenas contiene metadatos y no detalla datos de entrenamiento, benchmarks ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, segun tag de Hugging Face) |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (compressed-tensors); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (cuantizacion FP8 con compressed-tensors) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla del tag qwen3_5, que apunta a la familia Qwen3.5 de transformers. El pipeline image-text-to-text sugiere un modelo multimodal con codificador de vision y decodificador de lenguaje, aunque no se especifica el numero de capas, dimensiones ocultas, tipo de atencion ni si emplea mezcla de expertos. El dato de parametros totales (27,78B) corresponde a los pesos reales del repositorio.

El proceso de creacion es un merge de dos checkpoints: el modelo base Qwen/Qwen3.8-27B y el adaptador harness-hub/Qwen3.8-27B-opencode-adapted, seguido de cuantizacion FP8. No se documentan tokens de entrenamiento, composicion del dataset, fases de RLHF/DPO ni innovaciones tecnicas adicionales. Tampoco se indica la metodologia exacta del merge (por ejemplo, SLERP, TIES o linear) ni el calibrado usado para la cuantizacion FP8.

## Capacidades

- Generacion de texto conversacional, segun el tag conversational.
- Procesamiento de imagen y texto (image-text-to-text), con salida de texto.
- Orientacion a tareas de agente y codigo por la fusion con el adaptador opencode y el tag harness.
- Compatibilidad con endpoints declarada en los tags (endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Razonamiento multi-paso y modo thinking: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades de audio: no disponible en la informacion.

## Casos de uso

- Asistencia de codigo en IDE o terminal: el merge con el adaptador opencode sugiere un ajuste hacia flujos de trabajo de agentes de codigo; puede integrarse en herramientas tipo CLI para autocompletar, explicar y refactorizar codigo, aunque la ausencia de benchmarks obliga a validarlo en el propio pipeline.
- Agentes autonomos con entrada visual: al ser image-text-to-text, puede recibir capturas de pantalla o diagramas junto con instrucciones de texto para tareas de automatizacion de interfaz o analisis de documentacion grafica.
- Procesamiento de documentacion tecnica con imagenes: extraccion y resumen de contenido a partir de paginas escaneadas o diagramas de arquitectura combinados con texto explicativo.
- Despliegue en infraestructura con memoria limitada: la cuantizacion FP8 reduce el peso a 31,3 GB, lo que facilita servirlo en GPUs de 40-48 GB frente a la version en BF16.
- Prototipado de asistentes conversacionales multimodales: el tag conversational y el pipeline image-text-to-text permiten construir demos de chat que acepten imagenes, con la cautela de validar calidad e idioma.
- Evaluacion interna de merges: util como checkpoint de referencia para comparar el efecto del adaptador opencode frente al modelo base Qwen3.8-27B en tareas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: en torno a 28-32 GB solo para pesos, mas overhead de activaciones y cache KV; con contexto largo la demanda crece de forma proporcional.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB; en GPUs de 24 GB (RTX 4090) no cabe en FP8 sin offloading o cuantizacion adicional a 4 bits.
- Cabe en consumer GPU: no de forma directa en FP8; requeriria variantes GGUF/AWQ de 4 bits no publicadas en este repositorio.
- Opciones de despliegue: transformers (libreria declarada), con soporte esperado de vLLM y TGI por el formato compressed-tensors y el tag endpoints_compatible; llama.cpp/Ollama no disponible para este checkpoint FP8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-opencode-merged-FP8 | ~27,8B | no disponible | Apache 2.0 | safetensors FP8 | Merge + cuantizacion FP8, multimodal |
| Qwen/Qwen3.8-27B (base) | ~27,8B | no disponible | Apache 2.0 | safetensors | Modelo original sin adaptador ni cuantizar |
| harness-hub/Qwen3.8-27B-opencode-adapted | no disponible | no disponible | no disponible | no disponible | Adaptador usado en el merge |

## Limitaciones y advertencias

- La model card es practicamente vacia: no hay informacion sobre datos de entrenamiento, sesgos, idiomas ni evaluacion, lo que impide garantizar comportamiento en produccion.
- Al ser un merge no validado con benchmarks, el rendimiento puede degradarse respecto al modelo base en tareas ajenas a opencode/harness.
- La cuantizacion FP8 puede introducir perdida de precision frente a BF16, especialmente en razonamiento numerico y generacion de codigo largo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; sin evaluacion publicada no puede cuantificarse.
- El repositorio tiene muy poca traccion (71 descargas, 0 likes) y un unico autor, sin garantia de mantenimiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del adaptador por si imponen restricciones adicionales.
- No se especifican idiomas soportados; el rendimiento en castellano no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/psardin/Qwen3.8-27B-opencode-merged-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
