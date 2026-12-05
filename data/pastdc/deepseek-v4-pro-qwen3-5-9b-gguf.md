# pastdc/DeepSeek-V4-Pro-Qwen3.5-9B-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-GGUF es una cuantizacion en formato GGUF del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B, un modelo denso de aproximadamente 9.200 millones de parametros construido sobre la arquitectura Qwen3.5 y destilado a partir de las salidas de DeepSeek-V4-Pro. El autor de esta conversion es el usuario pastdc, que publica los pesos cuantizados para su uso con llama.cpp, Ollama y otros motores compatibles con GGUF. El modelo base lo firma Jackrong y esta pensado para razonamiento, matematicas, STEM y uso de herramientas.

La relevancia de esta ficha es doble. Por un lado, ejemplifica una practica habitual en el ecosistema abierto: destilar un modelo grande propietario o de gran tamano (DeepSeek-V4-Pro) en un modelo pequeno de 9B para hacerlo desplegable en hardware modesto. Por otro, combina tecnicas de SFT, RL y GSPO (Group Sequence Policy Optimization) segun las etiquetas del repositorio, e incorpora soporte multilingue en seis idiomas: ingles, chino, coreano, japones, espanol y ruso.

Conviene advertir desde el principio que el repositorio tiene un numero de descargas muy bajo (1 en el momento de la consulta) y que el acceso esta restringido en Hugging Face, por lo que hay que aceptar condiciones antes de descargar. Ademas, no se han publicado resultados de benchmarks verificables en la informacion disponible, lo que limita cualquier evaluacion cuantitativa independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), con soporte MTP (multi-token prediction) segun etiquetas |
| Parametros totales | 9.197.093.888 (aprox. 9,2B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no especificadas en la informacion) |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 85,1 GB); el modelo base en safetensors |
| Modelo base | Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B |
| Acceso | Restringido (gated) |
| Libreria declarada | transformers |
| Tamano del repositorio | 85,1 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa heredada de la familia Qwen3.5, con 9.197.093.888 parametros totales. Las etiquetas del repositorio mencionan soporte de MTP (multi-token prediction), una tecnica de decodificacion especulativa que permite predecir varios tokens por paso y, en teoria, aumentar el throughput de generacion. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, numero de cabezas de atencion ni sobre el mecanismo exacto de atencion empleado.

En cuanto al entrenamiento, el modelo es una destilacion de DeepSeek-V4-Pro sobre una base Qwen3.5-9B. Los datasets de destilacion citados son Jackrong/DeepSeek-V4-Pro-Distilled-200K y Jackrong/DeepSeek-V4-Distill-8000x. El pipeline de entrenamiento combina SFT (supervised fine-tuning), RL (reinforcement learning) y GSPO (Group Sequence Policy Optimization), segun las etiquetas. No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo una fase de DPO adicional. Tampoco hay informacion sobre el proceso de cuantizacion aplicado por pastdc (que niveles de Q4, Q5, Q8, etc. contiene el repo de 85,1 GB).

## Capacidades

- Generacion de texto conversacional multi-turno, con etiqueta `conversational` en el repositorio.
- Razonamiento explicito: el modelo esta etiquetado como `reasoning` y probablemente emplea etiquetas think para separar el proceso de razonamiento de la respuesta final.
- Matematicas y STEM: etiquetas `math` y `stem` indican entrenamiento especifico en estas areas.
- Generacion de codigo: aunque no hay etiqueta explicita de `code`, el pipeline de destilacion desde DeepSeek-V4-Pro sugiere capacidad de programacion.
- Tool use y function calling: etiquetas `tool-use` y `function-calling`, lo que permite integracion en agentes.
- Capacidades multilingues en seis idiomas: ingles, chino, coreano, japones, espanol y ruso.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su despliegue en servicios de inferencia.
- Soporte MTP para decodificacion especulativa (multi-token prediction).

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de algebra, calculo y demostraciones paso a paso, aprovechando su entrenamiento especifico en `math` y `stem`. Adecuado para herramientas educativas y tutores automaticos.
- Generacion de codigo en pipelines de CI/CD: gracias a las etiquetas `tool-use` y `function-calling`, puede integrarse como agente que consulta APIs, ejecuta tests o genera parches en un flujo automatizado.
- Atencion al cliente multilingue: con soporte para espanol, ingles, chino, coreano, japones y ruso, puede gestionar conversaciones en varios idiomas desde un unico despliegue, reduciendo la necesidad de modelos por idioma.
- Asistente de investigacion STEM: el modelo puede resumir papers, explicar conceptos tecnicos y generar hipotesis en dominios cientificos, apoyandose en su entrenamiento especializado.
- Agentes multi-paso: la combinacion de razonamiento, tool calling y MTP lo hace util para tareas que requieren planificacion y ejecucion de varias acciones encadenadas (por ejemplo, busqueda web + sintesis + redaccion).
- Despliegue en hardware de consumo: al ser un modelo de 9B en formato GGUF, puede ejecutarse en GPUs consumer (RTX 3090, 4090) o incluso en CPU con llama.cpp, lo que lo hace apto para prototipos locales y entornos con presupuesto limitado.
- Traduccion y localizacion: con seis idiomas soportados, puede emplearse para traduccion tecnica o localizacion de documentacion, aunque la calidad por par de idiomas no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K, MATH ni comparativas con otros modelos. Tampoco se dispone de datos de latencia o throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo denso de 9,2B en GGUF, las cuantizaciones Q4 requieren del orden de 5-6 GB, Q5 en torno a 6-7 GB y Q8 alrededor de 9-10 GB, aunque estas cifras no estan confirmadas en la informacion del repositorio.
- GPU recomendadas: no especificadas. Por tamano, una RTX 3090 o RTX 4090 (24 GB) permitiria ejecutar cuantizaciones altas con holgura; una RTX 4060 Ti de 16 GB o una RTX 3060 de 12 GB cubririan cuantizaciones Q4-Q5.
- Cabe en GPU consumer: previsiblemente si, en funcion de la cuantizacion elegida, aunque no hay confirmacion oficial.
- Opciones de despliegue: llama.cpp, Ollama, y motores compatibles con GGUF. El repositorio tambien declara compatibilidad con text-generation-inference y transformers, aunque el formato GGUF no es el nativo de TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-GGUF (este) | 9,2B | no disponible | Apache 2.0 | GGUF | Destilado de DeepSeek-V4-Pro, acceso gated, 1 descarga |
| Qwen3.5-9B (base) | ~9B | no disponible | no disponible | safetensors | Modelo base sobre el que se construye la destilacion |
| DeepSeek-V4-Pro | no disponible | no disponible | no disponible | no disponible | Modelo profesor del que se destila; tamano no confirmado |
| Modelos densos de 7-9B de la familia Llama o Mistral | 7-9B | variable (4K-128K) | variable | safetensors, GGUF | Alternativas genericas; no se dispone de comparacion directa de rendimiento |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated; es necesario aceptar condiciones en Hugging Face antes de descargar.
- Madurez muy baja: 1 descarga y 0 likes en el momento de la consulta, lo que impide validar la calidad de la cuantizacion o la fidelidad respecto al modelo base.
- Ausencia de benchmarks: no hay datos publicados que permitan verificar el rendimiento en MMLU, HumanEval, GSM8K u otras pruebas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la destilacion desde un modelo mayor no elimina este riesgo y puede amplificarlo si el dataset de destilacion contiene errores.
- Sesgos: no documentados. Al entrenarse sobre datos de DeepSeek-V4-Pro y Qwen3.5, puede heredar sesgos de ambos, sin que exista una evaluacion publica al respecto.
- Limitaciones de contexto e idioma: la longitud de contexto no esta especificada; el soporte multilingue se limita a seis idiomas y no hay evaluacion de calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datasets de destilacion, que podrian imponer restricciones adicionales.
- Caveat de produccion: al ser una cuantizacion GGUF de un modelo destilado, la calidad puede degradarse respecto al modelo en safetensors; se recomienda validar en el caso de uso concreto antes de desplegar.
- El repositorio ocupa 85,1 GB, lo que sugiere que contiene multiples variantes de cuantizacion; conviene revisar la lista de ficheros antes de descargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pastdc/DeepSeek-V4-Pro-Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Dataset de destilacion 200K: https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Pro-Distilled-200K
- Dataset de destilacion 8000x: https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x
